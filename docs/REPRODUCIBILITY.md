# Reproducibility

## Path A — live (proxy graded)

### Host `uv`

```bash
cd project_full
uv sync                          # Python 3.12
uv run python scripts/proxy_smoke.py
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent heuristic --n 2 --dry-run
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent heuristic --seeds 0,1 --n 2
```

Live System One (needs Ollama):

```bash
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent system_one --model tev1:0.8b --seeds 0,1 --n 2
```

MAME extras (author machine):

```bash
uv sync --extra mame
mkdir -p roms && cp /path/to/sfiii3n.zip roms/
export SFIII_ROMS="$(pwd)/roms"
uv run python scripts/sfiii_smoke.py
```

### Docker Compose

```bash
# TA default — no ROM
docker compose --profile proxy run --rm proxy-agent \
  python scripts/proxy_smoke.py

# Author MAME — ROM required (entrypoint checks SHA256)
mkdir -p roms && cp /path/to/sfiii3n.zip roms/
docker compose --profile sfiii run --rm sfiii-agent \
  python scripts/sfiii_smoke.py
```

#### MAME record / live (author validation)

Compose profile `sfiii` can **record** via Xvfb+ffmpeg inside the image (no need to stare at a container; open the mp4 after), or **live**-forward the MAME window to your desktop.

```bash
# Build once after Dockerfile changes (ffmpeg + xvfb)
docker compose --profile sfiii build sfiii-agent

# Record smoke → video/smoke_*.mp4 (gitignored)
scripts/docker_sfiii.sh record-smoke

# Record one throttled heuristic stage (watchable clip)
scripts/docker_sfiii.sh record -- -n 1 --agent heuristic --seed 1000 --throttle \
  --out results/runs/mame_heur_seed1000_n1

# System One needs NVIDIA for live-speed decisions — pass --gpu
scripts/docker_sfiii.sh --gpu record -- -n 1 --agent system_one --model tev1:0.8b \
  --seed 1000 --throttle

# Live window on host DISPLAY (do not click/resize MAME)
scripts/docker_sfiii.sh live -- -n 1 --agent heuristic --seed 1000

# Optional: P1 vs frozen proxy wall on MAME (2P versus; not graded)
scripts/docker_sfiii.sh live -- -n 1 --agent heuristic --seed 1000 --p2 wall --throttle
```

Default MAME P2 is arcade **CPU**. `--p2 wall` starts 2P versus and drives P2 ports with the same `p2_decide` / `V` as proxy (real SFIII physics — author/demo only; graded Track A stays proxy).

Clips land under `video/` (gitignored). Scored N≥20 mirror can omit `--throttle` for speed; use `--throttle` when capturing demo footage. Default Compose Ollama is **CPU** (TA-safe). `--gpu` loads `docker-compose.gpu.yml` so tev1 stays ~40 ms/decision instead of ~2 s.

ROM policy: bind-mount only; never bake into image layers; never commit.

Expected SHA256 for `sfiii3n.zip`:

`7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416`

## Path B — replay fixtures (no live Ollama)

TAs on weak machines reproduce aggregate **outcome** metrics from committed
`experiments/fixtures/` by replaying logged skills into the deterministic proxy.
No Ollama, no ROM.

```bash
uv run python scripts/replay_decisions.py \
  --fixture experiments/fixtures/proxy_heuristic_seeds_0_1 \
  --config configs/track_a.toml
```

Fixture layout:

| File | Role |
| --- | --- |
| `decisions.jsonl` | Frozen `run_start` + `decision` events (skills + seeds) |
| `summary.json` | Frozen `{meta, summary, trials}` from the live capture |

Live `run_eval` dumps use `trial_XXX/decisions.jsonl` instead of one concatenated
file. Path B accepts either layout:

```bash
# Classic committed fixture
uv run python scripts/replay_decisions.py \
  --fixture experiments/fixtures/proxy_heuristic_seeds_0_1 \
  --config configs/track_a.toml

# Live multi-trial run dir (audit without packing)
uv run python scripts/replay_decisions.py \
  --fixture results/runs/us9_heuristic_1000_1049 \
  --config configs/track_a.toml
```

### Pack a live run → commit-ready fixture

After US9 (or any scored run), reshape a dump into Path B layout:

```bash
# Full run → fixture dir
uv run python scripts/pack_replay_fixture.py \
  --run results/runs/us9_heuristic_1000_1049 \
  --out experiments/fixtures/us9_heuristic_1000_1049 \
  --overwrite --verify

# Small TA slice from the same run
uv run python scripts/pack_replay_fixture.py \
  --run results/runs/us9_heuristic_1000_1049 \
  --out experiments/fixtures/us9_heuristic_1000_1001 \
  --seeds 1000-1001 --overwrite --verify
```

`--verify` runs `replay_decisions.py` on the packed fixture (outcome exact match).

### Tolerance

Proxy is deterministic for a fixed seed + skill sequence.

| Field class | Tolerance |
| --- | --- |
| Outcome metrics (`wins`/`losses`/`win_rate`, HP margins, `intent_counts`, per-trial `stage_result` / steps / decisions) | **Exact** match vs frozen `summary.json` |
| `config_hash` | Must match frozen meta (same `configs/track_a.toml`) |
| Latency / wall time (`latency_*`, `decision_latencies_ms`, `elapsed_s`) | **Ignored** — replay has no model call |

Exit code `0` + `tolerance check OK` means Path B reproduced the frozen aggregate within this tolerance.

Committed fixture: `experiments/fixtures/proxy_heuristic_seeds_0_1` (proxy heuristic, seeds `0,1`, N=2).

## Profiles

| Profile | Purpose |
| --- | --- |
| `proxy` | Slim Python image + Ollama dependency; headless; no ROM |
| `sfiii` | Full Dockerfile + X11; mounts `./roms:ro`; ROM checksum gate |
| `ollama` | Shared model volume (also pulled in by proxy/sfiii profiles) |

Compose Ollama is self-contained (`ollama_data` volume) and not published on the host, so a local `ollama serve` on `11434` can stay up. Agents reach it only as `http://ollama:11434` on the Compose network (`SFIII_SYSTEMONE_URL`). GPU is **opt-in** via `scripts/docker_sfiii.sh --gpu` → `docker-compose.gpu.yml` (default compose stays CPU-safe for machines without NVIDIA). Debug with `docker compose --profile proxy exec ollama ollama ps` (`100% GPU` only after `--gpu`).

## Teardown / wipe

`docker compose run --rm` only removes the one-off agent container. Services started via `depends_on` (usually `ollama`) **stay up** until you tear the project down.

```bash
# Stop & remove project containers (keeps pulled images + ollama_data models)
docker compose --profile proxy --profile sfiii down

# Full wipe: containers + anonymous/named volumes (deletes Compose Ollama models in ollama_data)
docker compose --profile proxy --profile sfiii down -v

# Optional — reclaim images if you also want a cold rebuild next time
docker compose --profile proxy --profile sfiii down -v --rmi local
```

Host `ollama serve` and `./roms/` are untouched. Re-pull models inside Compose after `down -v`.

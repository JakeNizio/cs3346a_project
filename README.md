# System One vs SFIII — lean research repo

Proxy-first graded path for comparing a locked P1 **heuristic** vs local **System One** on Street Fighter III: 3rd Strike. MAME is optional for authoring and video. DIAMBRA is not required.

**Primary claim:** under locked intent vocabulary / executor / knobs, does local System One beat a P1 heuristic on win rate / HP margin, and how does that change with model size?

## Requirements

- Linux, Python **3.12** (`uv` recommended)
- For MAME only: legal `sfiii3n.zip` (SHA256 `7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416`)
- Do **not** commit the ROM (`roms/` and `*.zip` are gitignored)

## Quick start — host `uv` (fast iteration)

```bash
cd project_full
uv sync                     # proxy / graded deps (no MAME)
# Optional MAME extras:
uv sync --extra mame

uv run python scripts/proxy_smoke.py   # headless, no ROM
uv run python scripts/run_episode.py --env proxy --agent heuristic --seed 0 --print-hash
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent heuristic --n 2 --dry-run

# MAME (author machine — ROM required)
mkdir -p roms && cp /path/to/sfiii3n.zip roms/
export SFIII_ROMS="$(pwd)/roms"
uv run python scripts/sfiii_smoke.py
uv run python scripts/sfiii_baseline.py
# Ollama ≥0.35 + tev1:0.8b — see notes/system_one_local_setup.md
uv run python scripts/sfiii_system_one.py
```

**Do not resize or click the MAME window** — MAMEToolkit dies if the window is messed with.

## Quick start — Docker Compose (TA / repro path)

```bash
# Proxy profile (default TA path — no ROM)
docker compose --profile proxy run --rm proxy-agent \
  python scripts/proxy_smoke.py

# With live System One (Compose Ollama; agents use internal ollama:11434 — not on host)
docker compose --profile proxy up -d ollama
docker compose --profile proxy run --rm proxy-agent \
  python scripts/proxy_smoke.py

# SFIII / MAME profile (ROM bind-mount; refuses start if zip missing/bad SHA)
mkdir -p roms && cp /path/to/sfiii3n.zip roms/
docker compose --profile sfiii run --rm sfiii-agent \
  python scripts/sfiii_smoke.py
```

Compose builds never bake the ROM into image layers. See [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md) (includes teardown: `compose down` / `down -v`).

## Project management & agent docs

| Doc | Purpose |
| --- | --- |
| [`PROJECT_MANAGEMENT.md`](PROJECT_MANAGEMENT.md) | User stories, AC, progress |
| [`docs/RESEARCH_PLAN.md`](docs/RESEARCH_PLAN.md) | Full locked research plan (source of truth) |
| [`docs/AGENT_CONTEXT.md`](docs/AGENT_CONTEXT.md) | How coding agents pick / finish stories |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Obs / skill contracts (US3) |
| [`docs/RESEARCH_PROTOCOL.md`](docs/RESEARCH_PROTOCOL.md) | Dev / freeze / hold-out |
| [`docs/PRIOR_LEARNINGS.md`](docs/PRIOR_LEARNINGS.md) | Distilled craft lessons (text only) |
| [`docs/COURSE_REQUIREMENTS.txt`](docs/COURSE_REQUIREMENTS.txt) | Course report / video rubric |
| [`docs/REPORT_PLAN.md`](docs/REPORT_PLAN.md) | IEEE report length, sections, figures (US11 / US11b) |
| [`report/REPORT_MANAGEMENT.md`](report/REPORT_MANAGEMENT.md) | Report user stories R0–R12 (PDF submission) |
| [`report/ORCHESTRATION.md`](report/ORCHESTRATION.md) | Subagent waves / file ownership for US11 |
| [`report/generators/README.md`](report/generators/README.md) | IEEE PDF build / revision tooling |

## Layout (lean)

```text
src/proxy_env/          # US4
src/sfiii_agent_env/    # open MAME Gymnasium facade
src/executor/           # shared intent → button plans
src/agents/             # heuristic, system_one, staged_skills (Track B)
src/eval/               # trial runner + aggregates
scripts/                # smoke / run_episode / run_eval (+ MAME helpers)
configs/                # track_a.toml, track_b.toml
experiments/            # PROTOCOL + fixtures
docs/                   # architecture, protocol, plan copy
roms/                   # local only, gitignored
```

Craft agents (`atomic_macro`, `macro_micro`, `memory`) are **not** in the graded tree.

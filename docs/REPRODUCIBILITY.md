# Reproducibility

## Path A — live (proxy graded)

### Host `uv`

```bash
cd project_full
uv sync                          # Python 3.12
uv run python scripts/proxy_smoke.py
# After US4/US6:
# uv run python scripts/run_eval.py --track A --env proxy --config configs/track_a.toml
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

ROM policy: bind-mount only; never bake into image layers; never commit.

Expected SHA256 for `sfiii3n.zip`:

`7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416`

## Path B — replay fixtures (US7)

TAs on weak machines reproduce aggregates from committed `experiments/fixtures/` without live Ollama:

```bash
# After US7:
# uv run python scripts/replay_decisions.py --fixture experiments/fixtures/... --config configs/track_a.toml
```

Tolerance for aggregate match will be documented when fixtures land.

## Profiles

| Profile | Purpose |
| --- | --- |
| `proxy` | Slim Python image + Ollama dependency; headless; no ROM |
| `sfiii` | Full Dockerfile + X11; mounts `./roms:ro`; ROM checksum gate |
| `ollama` | Shared model volume (also pulled in by proxy/sfiii profiles) |

# AGENTS — start here

Lean dual-path research repo: **proxy-first** System One vs locked heuristic on shared skill vocab `V`; MAME optional for author/video.

## Read in this order

1. **Human operator:** [`docs/OPERATOR_GUIDE.html`](docs/OPERATOR_GUIDE.html) — what *you* do each week / after each story
2. [`PROJECT_MANAGEMENT.md`](PROJECT_MANAGEMENT.md) — user stories, AC, what’s **Done** / next
3. [`docs/AGENT_CONTEXT.md`](docs/AGENT_CONTEXT.md) — non-negotiables + doc map
4. Story-specific: [`docs/RESEARCH_PLAN.md`](docs/RESEARCH_PLAN.md), [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), [`docs/RESEARCH_PROTOCOL.md`](docs/RESEARCH_PROTOCOL.md)
5. **IEEE report:** US11 first PDF [`report/build/paper.pdf`](report/build/paper.pdf) · **US11b** manual rewrite [`report/DRAFT_NOTES.md`](report/DRAFT_NOTES.md) · [`report/REPORT_MANAGEMENT.md`](report/REPORT_MANAGEMENT.md) · **US13** grading branch (keep `main`) · [`report/OPERATOR_INPUTS.md`](report/OPERATOR_INPUTS.md)

## Workflow

- Implement the highest-priority story whose dependencies are Done.
- Meet every acceptance checkbox, then update `PROJECT_MANAGEMENT.md`.
- Cursor rules under `.cursor/rules/` encode the same locks — follow them.

## Quick commands

```bash
uv sync                              # proxy deps
uv run python scripts/proxy_smoke.py
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent heuristic --n 2 --dry-run
docker compose --profile proxy run --rm proxy-agent python scripts/proxy_smoke.py
```

**Agent Shell note:** `uv run` and anything under `results/runs/` need `required_permissions: ["all"]` (sandbox breaks `.venv` + ignored dumps). See `.cursor/rules/shell-uv-sandbox.mdc`.

Do not commit `roms/` or resurrect craft Tuning agents into runtime.

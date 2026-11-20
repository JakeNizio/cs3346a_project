# Status: open MAME path (DIAMBRA superseded for runtime)

**Date.** 2026-10-28

## DIAMBRA

- Registration / license endpoint fails for new accounts (“Server connection error”).
- Known open issues on auth since 2025; engine is a closed Docker binary.
- ROM SHA256 for `sfiii3n.zip` was verified locally: `7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416`.
- `test/initial_setup_and_smoketest.md` remains useful as an API sketch, but **runtime is the open MAME stack**.

## What we run instead

| Piece | Role |
| --- | --- |
| `mametoolkit` + bundled MAME | Emulator + FIFO step API |
| `src/sfiii_agent_env` | Our Gymnasium facade (better-than-DIAMBRA API); buttons in `mame_buttons.py` |
| `scripts/sfiii_smoke.py` | Random one-stage smoke |
| `scripts/sfiii_baseline.py` | Heuristic + intent executor |

## API upgrades vs DIAMBRA (locked)

1. **Spatial state** — `own_x`, `opp_x`, `distance` (not just `side`)
2. **Episode = stage** — terminate at 2 round wins; no silent arcade continue
3. **MultiDiscrete + macros** — hadouken plan; `special_attempts` in `info`
4. **Intent hold `K`** — shared `IntentExecutor`
5. **Structured-state-first** — policy dict without requiring pixels
6. **Named characters** — `"Ken"` lock + assert after select
7. **Open RAM table** — `src/sfiii_agent_env/ram.py`
8. **No account** — Docker image mounts ROM only

## Ops warning

Resizing or clicking the MAME window breaks MAMEToolkit pipes (`Failed to read value from 'dataPipe'`). Leave the window alone during runs.

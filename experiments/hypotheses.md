# Hypotheses log (US8a template → US8b fills)

**Purpose.** One row per improve iteration before Track A freeze.  
**Dev seeds only:** `0–49`. Never touch hold-out `1000–1049` until freeze + US9.  
**Eval:** `uv run python scripts/run_eval.py …` without `--hold-out` (default = improve/dev mode).

## Allowed changes (Track A improve)

| Allowed | Forbidden |
| --- | --- |
| Soft criteria text (`SKILL_CRITERIA` / question instructions) | Editing shared vocab `V` |
| Criteria order | Proxy / MAME physics |
| Versioned `compact_state` labels (bump schema) | Editing the locked heuristic |
| Model name for size ladder (same frozen criteria) | Track B menus / staged-skills credited as Track A |
| | Craft agents, gates, post-choice rewrites |

One change per iteration. Log every row before the next edit.

## Log

| id | change | N | seeds | result | promote |
| --- | --- | --- | --- | --- | --- |
| H0 | *(baseline — fill in US8b)* | ≤15 | 0–49 | | y/n |
| H1 | | ≤15 | 0–49 | | y/n |

**Promote columns:** `y` only with config hash + git commit recorded below before any hold-out.

### Freeze / promotion record (US8b → US9)

- promote id:
- config_hash:
- git_commit:
- freeze announced (date):
- notes:

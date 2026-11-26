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
| H0 | baseline (no criteria edit): heuristic vs tev1:0.8b on fixed band | 15 | 0–14 | heur WR 0.20 (3/15), HP mean −17.2; S1 WR 0.00 (0/15), HP mean −59.8; S1 mix: cr_lk 97, walk_in 80, tick_throw 64, block 29, shoryu 3 (no hadouken/st_mp/st_mk/retreat/jump_in). runs: `results/runs/h0_heuristic_0_14`, `h0_system_one_0_14` | n |
| H1 | instructions only: 1v1 2D fighter framing + plain range-band glossary; drop Ken/SFIII/poke slang (criteria unchanged) | 15 | 0–14 | S1 WR 0.20 (3/15) vs H0 0.00 / heur 0.20; HP mean −29.9 (was −59.8). Mix shifted to block 289, walk_in 133, tick_throw 85, retreat 49, shoryu 42, cr_lk 9, st_mk 1 (still 0 hadouken). run: `results/runs/h1_system_one_0_14` | y |
| H2 | | ≤15 | 0–14 | | y/n |

**Promote:** `y` = keep as working baseline for later hyps. Fill freeze record below only when announcing Track A freeze for US9 (not for intermediate keeps).

**Git bookmarks (promote commits):** After a `promote=y`, commit the kept agent text + this log. That commit is a **bookmark for prompt/criteria files** (mainly `src/agents/system_one.py`), not a reason to hard-reset the whole repo later. To revive an older promote without losing other work:

```bash
git checkout <promote-sha> -- src/agents/system_one.py
# inspect only:
git show <promote-sha>:src/agents/system_one.py
```

`config_hash` tracks frozen toml knobs (`V`/ranges/K); `git_commit` tracks exact soft text in code. Intermediate promote ≠ US9 freeze.

## Decision notes (why promote / not)

### H0
- **Promote:** n (baseline only).
- **Why:** Establish paired heuristic vs S1 on fixed band `0–14` before any prompt edit.

### H1
- **Promote:** y (working baseline — **not** US9 freeze).
- **Background / design intent:**
  - We rejected turning criteria into disguised if-then policy (“ONLY if range=FAR… never MID/NEAR…”) — that would rewrite the heuristic in English and muddy RQ1 (claim becomes “we scripted the bot in the prompt,” not System One + soft scaffolding).
  - First lever = **question instructions** (the API’s framing field), not a criteria rewrite: define the job and the shared language the model sees.
  - Tiny decision models (`tev1:0.8b`) likely don’t get FG lore/slang: “Ken” / “Street Fighter III” / undefined “poke” / “tick” / “DP” are weak or empty signals unless explained. Prefer generic **1v1 2D fighter** framing + plain English for range bands (`THROW`/`NEAR`/`MID`/`FAR`) that already appear in `compact_state`.
  - Goal of this hyp: literacy / framing, not a band→action rule table.
- **Why promote (outcome):** Instructions-only change moved S1 from WR 0.00 / HP −59.8 → WR 0.20 / HP −29.9, matching heuristic WR on this band, without touching `V`, per-skill criteria, physics, or heuristic. Supports “clearer framing helps” as a real lever.
- **Caveats:** Mix skewed to `block` (289) — possible new collapse; still 0 `hadouken`. Not ≥+5pp vs heuristic → **do not freeze** for hold-out; keep iterating from this instructions text.
- **Refs:** `config_hash=f8a153056ebb`, `git_commit=83b3c8d` (at eval; instructions live in `src/agents/system_one.py`).

### Freeze / promotion record (US8b → US9)

- promote id:
- config_hash:
- git_commit:
- freeze announced (date):
- notes:

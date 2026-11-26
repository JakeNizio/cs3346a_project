---
name: us8b-improve
description: >-
  Explicit US8b Track A improve ritual: progress from hypotheses.md, diagnose
  strengths/weaknesses, collaborate on one allowed change, then lock → eval →
  log. Invoke by name only (/us8b-improve). Never auto-apply.
disable-model-invocation: true
---

# US8b improve ritual

Hands-on Track A improve on **dev seeds only**. One allowed change per locked iteration. Do not invent a second protocol — locks live in `experiments/hypotheses.md` and `docs/RESEARCH_PROTOCOL.md`.

## Hard rules

- Dev seeds `0–49` only. Never pass `--hold-out`. Never use `1000–1049`.
- N≤15 stages per locked iteration.
- Allowed surface only: soft criteria text / order / versioned `compact_state` labels. Primary lever: `SKILL_CRITERIA` / question instructions in `src/agents/system_one.py`.
- Forbidden as Track A improve: `V`, proxy/MAME physics, heuristic, Track B menus, craft agents, gates, post-choice rewrites.
- **No code edits until the user locks a proposal** (see phases).
- One change per lock. Log the hyp row before starting another propose cycle.

## On every invoke — Phase 0: progress

Read `experiments/hypotheses.md` and report:

| Field | How |
| --- | --- |
| Iterations logged | Rows with a non-empty `result` (include H0 baseline when filled) |
| Promoted | Count of `promote=y` |
| Last id / change | Latest filled row |
| Freeze status | Whether freeze/promotion record is filled |
| Toward goal | Reminder: promote gate ≈ ≥+5pp vs heuristic on **dev** (or clear HP-margin lift + non-collapsed skill mix) → freeze → US9 hold-out; paper success = +10pp on hold-out `tev1:0.8b` only |

Example opener:

```text
Progress: 2 iterations logged (H0–H1), 0 promoted, freeze open.
Goal: beat heuristic on dev enough to freeze, then +10pp on hold-out 0.8b.
```

If H0 baseline is empty, say so and prefer logging baseline before proposing criteria edits.

## Phase 1: diagnose (before any proposal)

Gather evidence (as available): last hyp `result`, recent `results/runs/` summary (win rate, HP margin, `intent_counts` / skill mix, latency). Skim current `SKILL_CRITERIA` in `src/agents/system_one.py`.

Output **before** candidates:

### Strengths
- What looks good (e.g. non-collapsed mix, solid FAR approach, HP margin)

### Weaknesses
- Concrete failure modes (e.g. walk_in spam, missing anti-air, throw every THROW beat, criteria contradicting bands)

Stop if evidence is missing: ask for a baseline run or path to a summary rather than guessing.

## Phase 2: propose (collaborate — no edits)

Offer **1–3** candidate changes. Each must:

1. Map to a named weakness  
2. Touch **exactly one** allowed lever (prefer criteria wording **or** order — not both)  
3. Stay inside the allowed surface  

Then **wait**. Refine with the user (tweak wording, drop a candidate, combine ideas into one atomic change). Do **not** edit files in this phase.

## Phase 3: lock → eval → log

Only when the user clearly locks (e.g. “lock H2”, “go with candidate 1”, “lock it in”):

1. Apply **that one** change.  
2. Run small-N proxy eval, e.g.:

```bash
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent system_one \
  --model tev1:0.8b --seeds 0-14 --n 15
```

   (Adjust N/seeds only within `0–49` and N≤15; never `--hold-out`.)

3. Append/update the hyp row in `experiments/hypotheses.md` (`id`, `change`, `N`, `seeds`, `result`, `promote` y/n — ask user for promote if unclear). Write **decision notes** (background intent + why y/n + caveats).  
4. On intermediate promote `y`: suggest a commit of kept agent text + hyp log (bookmark). Do **not** fill the US9 freeze record yet.  
5. On user-announced **freeze** only: fill freeze record (`config_hash`, `git_commit`, date) before any hold-out talk.  
6. Stop. Next improve = new invoke / new propose cycle.

**Git restore:** a promote commit bookmarks prompt files — revive with `git checkout <sha> -- src/agents/system_one.py`, never imply `git reset --hard` of the whole repo.

If the user aborts after lock but before eval, leave the hyp row incomplete and say so.

## Out of scope

- US9 hold-out / `--hold-out`
- Editing heuristic, physics, `V`, or Track B as “improve”
- Auto-promoting or announcing freeze without user confirmation
- Completing US8b story status unless the user asks after freeze is real

## Pointers

- Hyp log + allowed table: `experiments/hypotheses.md`
- Protocol split: `docs/RESEARCH_PROTOCOL.md`, `experiments/PROTOCOL.md`
- Story AC: `PROJECT_MANAGEMENT.md` → US8b

# Agent context — how to finish stories in this repo

Read this before implementing a user story. The locked design lives in [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md). Progress lives in [`../PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md).

## What this project is

Lean dual-path science repo:

1. **Track A (required):** locked P1 heuristic vs plain System One, **flat choice over shared skill vocab `V`**, on a ROM-free **proxy** (graded) with optional MAME mirror.
2. **Track B (if time):** same `V`, but **category → subset** choice structure (interface ablation — not more moves).
3. **P2** is a frozen deterministic wall, not a scored baseline.

Instructor sign-off: proxy is the graded path; MAME OK for author/video; DIAMBRA not required.

## Non-negotiables

- Do **not** resurrect craft agents (`atomic_macro`, `macro_micro`, `memory`) into graded runtime. Lessons → [`PRIOR_LEARNINGS.md`](PRIOR_LEARNINGS.md) text only.
- Do **not** commit `roms/`, `*.zip`, or Capcom ROM into images.
- Do **not** edit hold-out seeds / frozen configs after freeze (US8b→US9).
- Shared `V` for all scored P1s — no secret extras for Track B.
- One hypothesis change per improve iteration (US8b).
- Prefer highest-priority story whose deps are **Done**.

## Doc map (read what you need)

| Need | File |
| --- | --- |
| Full plan + AC source | `docs/RESEARCH_PLAN.md` |
| Story status / checkboxes | `PROJECT_MANAGEMENT.md` |
| Obs / `V` / compact_state | `docs/ARCHITECTURE.md` (US3) |
| Proxy P2 wall / physics | `docs/P2_POLICY.md`, `docs/PROXY_PHYSICS.md` (fight-shaped recal done 2026-11-22) |
| Dev/freeze/hold-out rules | `docs/RESEARCH_PROTOCOL.md` |
| Compose + uv commands | `README.md`, `docs/REPRODUCIBILITY.md` |
| Craft failure modes | `docs/PRIOR_LEARNINGS.md` |
| Course rubric / video | `docs/COURSE_REQUIREMENTS.txt` |
| Ollama System One setup | `notes/system_one_local_setup.md` |
| Ken moves / inputs | `notes/characters/ken.md`, `notes/sfiii_inputs.md` |
| DIAMBRA→MAME status | `test/open_mame_status.md` |
| proposal | `proposal/` |

## When finishing a story

1. Meet every AC checkbox in `PROJECT_MANAGEMENT.md`.
2. Mark the story **Done**, check boxes, add a one-line note + date.
3. **US9 Done 2026-11-26** (H43 hold-out; `results/us9_track_a_holdout.md`). **US9b Done 2026-12-01** (MAME mirror; `results/us9b_mame_mirror.md`). No further Track A criteria/instructions edits. Next: US10 if time, else US11.

## First slice order (from plan)

US1 → US3 → US2 → US4 → US5 → US6 → US7 → US8a → US8b (**frozen H43**) → US9 (**hold-out Done**, 2026-11-26) → US9b (**MAME mirror Done**, 2026-12-01). Next: **US10** (optional) / **US11**. US4b can run in parallel anytime after US1.

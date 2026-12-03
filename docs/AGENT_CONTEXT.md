# Agent context — how to finish stories in this repo

Read this before implementing a user story. The locked design lives in [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md). Progress lives in [`../PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md).

## What this project is

Lean dual-path science repo:

1. **Track A (required · Done):** locked P1 heuristic vs plain System One, **flat choice over shared skill vocab `V`**, on a ROM-free **proxy** (graded) with optional MAME mirror.
2. **Track B (RQ3 · Done 2026-12-02):** same `V`, but **category → subset** choice structure. Motivated by US8b: flat soft criteria on tiny models act like **coupled attractors** (hard to aim / huge blast radius) — staging is the controllability test, not “more moves.” Freeze: defense-first (AA above); Δ WR 0pp vs flat (`results/us10_track_b.md`).
3. **Track C (model picks category) — Cut 2026-12-02:** not implemented. Staging changed behaviour not WR; soft Prefer failed under correct buckets — low leverage vs US11. See `results/us10_track_b.md` §Track C cut.
4. **P2** is a frozen deterministic wall, not a scored baseline.

Instructor sign-off: proxy is the graded path; MAME OK for author/video; DIAMBRA not required.

## Non-negotiables

- Do **not** resurrect craft agents (`atomic_macro`, `macro_micro`, `memory`) into graded runtime. Lessons → [`PRIOR_LEARNINGS.md`](PRIOR_LEARNINGS.md) text only.
- Do **not** commit `roms/`, `*.zip`, or Capcom ROM into images.
- Do **not** edit hold-out seeds / frozen configs after freeze (US8b→US9).
- Shared `V` for all scored P1s — no secret extras for Track B.
- One hypothesis change per improve iteration (US8b).
- Prefer highest-priority story whose deps are **Done** — after US10 / US11 first PDF that is **US11b** (manual report rewrite), then **US12** / **US13**.
- **Branch policy:** never rewrite or delete `main` for grading cosmetics — **US13** is a separate grading branch; `main` stays research-transparent.
- Do **not** retune Track A H43 soft text for Track B follow-ups.

## Doc map (read what you need)

| Need | File |
| --- | --- |
| Full plan + AC source | `docs/RESEARCH_PLAN.md` |
| Story status / checkboxes | `PROJECT_MANAGEMENT.md` |
| Obs / `V` / compact_state | `docs/ARCHITECTURE.md` (US3) |
| Proxy P2 wall / physics | `docs/P2_POLICY.md`, `docs/PROXY_PHYSICS.md` (fight-shaped recal done 2026-11-22) |
| Dev/freeze/hold-out rules | `docs/RESEARCH_PROTOCOL.md` |
| Flat-menu attractor / why US10 | `experiments/hypotheses.md` (Model dynamics) |
| US10 Track B results | `results/us10_track_b.md`, `results/us10_controllability_st_mk.md` |
| Compose + uv commands | `README.md`, `docs/REPRODUCIBILITY.md` |
| Craft failure modes | `docs/PRIOR_LEARNINGS.md` |
| Course rubric / video | `docs/COURSE_REQUIREMENTS.txt` |
| IEEE report length / section plan (US11) | `docs/REPORT_PLAN.md` |
| IEEE report user stories (R0–R12) | `report/REPORT_MANAGEMENT.md` |
| Report subagent orchestration | `report/ORCHESTRATION.md` · skill `us11-report` |
| Report cite keys / operator fields | `report/references/cite_keys.md` · `report/OPERATOR_INPUTS.md` |
| Operator rewrite notes (US11b / R11) | `report/DRAFT_NOTES.md` |
| Current IEEE PDF artifact | `report/build/paper.pdf` |
| Report PDF generators | `report/generators/README.md` |
| Human operator playbook | `docs/OPERATOR_GUIDE.html` |
| Ollama System One setup | `notes/system_one_local_setup.md` |
| Ken moves / inputs | `notes/characters/ken.md`, `notes/sfiii_inputs.md` |
| DIAMBRA→MAME status | `test/open_mame_status.md` |
| proposal | `proposal/` |

## When finishing a story

1. Meet every AC checkbox in `PROJECT_MANAGEMENT.md`.
2. Mark the story **Done**, check boxes, add a one-line note + date.
3. **US9 Done 2026-11-26** (H43 hold-out; `results/us9_track_a_holdout.md`). **US9b Done 2026-12-01** (MAME mirror; `results/us9b_mame_mirror.md`). **US10 Done 2026-12-02** (Track B; `results/us10_track_b.md`). **Track C Cut.** No further Track A criteria/instructions edits. **US11** first PDF at `report/build/paper.pdf`. Next: **US11b** (manual rewrite from scratch via `report/DRAFT_NOTES.md`) → **US12** / **US13** (grading branch; keep `main`).

## First slice order (from plan)

US1 → US3 → US2 → US4 → US5 → US6 → US7 → US8a → US8b (**frozen H43**) → US9 → US9b → US10 → **US11** (first PDF) → **US11b** (manual PDF) → **US12** / **US13**. US4b in parallel.

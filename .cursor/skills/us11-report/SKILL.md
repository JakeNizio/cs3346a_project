---
name: us11-report
description: >-
  Orchestrate or implement IEEE report stories R0–R12 for the SFIII / System One
  course PDF. Use when the user asks to write the report, run US11 / US11b, execute
  report/REPORT_MANAGEMENT.md, build paper.pdf, or orchestrate report subagents.
  US11b = manual from-scratch rewrite (not agent patch); US13 = grading branch keep main.
---

# US11 IEEE report (orchestrate / implement)

## Always read first

1. [`report/ORCHESTRATION.md`](../../../report/ORCHESTRATION.md) — waves, file ownership, prompt template  
2. [`report/REPORT_MANAGEMENT.md`](../../../report/REPORT_MANAGEMENT.md) — pick highest-priority **R\*** with deps Done  
3. [`docs/REPORT_PLAN.md`](../../../docs/REPORT_PLAN.md) — length, section content, claim discipline  
4. [`report/references/cite_keys.md`](../../../report/references/cite_keys.md) — locked `\cite` keys  
5. [`report/references/starter.md`](../../../report/references/starter.md) — cite **roles**  
6. [`report/OPERATOR_INPUTS.md`](../../../report/OPERATOR_INPUTS.md) — block R9/R11 if TBD  

## Product

- Artifact: `report/build/paper.pdf` via `./report/generators/build_pdf.sh`  
- Sources: `report/ieee/` (IEEEtran)  
- No parallel Markdown paper  

## Claim locks (every turn)

- Track B = interface-only on same `V` (not more moves)  
- +10pp vs heuristic = **reported** outcome, not grade pass/fail  
- Numbers only from `results/us9_track_a_holdout.md`, `us9b_mame_mirror.md`, `us10_track_b.md` (+ controllability note if mentioned)  
- No DIAMBRA at eval; proxy graded; MAME author/video  
- H43 frozen — no Track A soft-text retune  
- No craft agents as our method  

## Orchestrating with subagents

1. Fill / confirm `OPERATOR_INPUTS.md` early (at least before R9).  
2. Run waves in `ORCHESTRATION.md` (R0 → R1∥R2 → R3∥R4∥R5 → …).  
3. Each subagent gets **one** R\* ID + ownership rules + Must-read from that story.  
4. After each wave: rebuild if possible; update checkboxes in `REPORT_MANAGEMENT.md`.  
5. R11 closes via parent **US11b** (manual rewrite from scratch + `DRAFT_NOTES.md`) — do not fake “Done” without operator.  
6. R12 marks parent US11 Done in `PROJECT_MANAGEMENT.md`. **US13** = separate grading branch; never rewrite/delete `main`.  

## Implementing a single R\*

1. Open that story’s **Must read** + AC in `REPORT_MANAGEMENT.md`.  
2. Touch only owned files.  
3. Use only keys from `cite_keys.md`.  
4. Respect page-budget notes (REPORT_PLAN).  
5. Summarize AC met; leave R12 to orchestrator.  

## Related skills

- `source-review` — deepen a seed if bib/notes wrong (do not expand shortlist without user ask).  
- Shell: `latexmk` / build script may need `required_permissions: ["all"]` if sandbox blocks TeX.

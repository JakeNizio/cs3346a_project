# Report orchestration (US11 / R0–R12)

How a parent agent should drive **subagents** to produce `report/build/paper.pdf` as planned.  
**Backlog:** [`REPORT_MANAGEMENT.md`](REPORT_MANAGEMENT.md)  
**Content law:** [`../docs/REPORT_PLAN.md`](../docs/REPORT_PLAN.md)  
**Citations:** [`references/starter.md`](references/starter.md) + [`references/cite_keys.md`](references/cite_keys.md)  
**Skill:** `.cursor/skills/us11-report/SKILL.md`

---

## Non-negotiables (inject into every subagent prompt)

1. PDF product only — LaTeX under `report/ieee/`; rebuild via `./report/generators/build_pdf.sh`.
2. Claim locks: Track B = **interface** on same `V`; +10pp is **reported**; numbers only from `results/*.md`; no DIAMBRA-at-eval; no craft agents; H43 frozen (no soft-text retune).
3. Cite only keys in [`references/cite_keys.md`](references/cite_keys.md).
4. Do **not** edit another story’s owned files (see file ownership).
5. When Done: check AC boxes + one-line note + date in `REPORT_MANAGEMENT.md` only for **your** story (orchestrator may do this if subagent can’t).

---

## Required reads (orchestrator, once)

| Order | File |
| --- | --- |
| 1 | `report/REPORT_MANAGEMENT.md` (progress + next story) |
| 2 | `docs/REPORT_PLAN.md` |
| 3 | `report/references/starter.md` § US11 shortlist |
| 4 | `report/references/cite_keys.md` |
| 5 | `report/generators/README.md` |
| 6 | `report/OPERATOR_INPUTS.md` (block R9/R11 if empty) |

Per-story “Must read” is listed under each **R\*** in `REPORT_MANAGEMENT.md`.

---

## Waves (parallelism)

| Wave | Stories | Parallel? | Notes |
| --- | --- | --- | --- |
| 0 | **R0** | No | Must finish first |
| 1 | **R1**, **R2** | Yes | Different files (`refs.bib` vs `figs/` / tables) |
| 2 | **R3**, **R4**, **R5** | Yes | Each owns one `sections/*.tex` only |
| 3a | **R6**, **R8**, **R9** | Yes | After R3+R5 for R6; after R4 for R8; R9 only after `OPERATOR_INPUTS.md` filled |
| 3b | **R7** | No | After R4 + R6 |
| 4 | **R10** | No | Full build + page gate |
| 5 | **R11** / **US11b** | Human-led | Manual rewrite from scratch (`DRAFT_NOTES.md`); not an agent patch-pass |
| 6 | **R12** | No | Mark US11 Done in parent PM; unlock US12 / US13 |

Never start R10 until R3–R9 and R1–R2 are Done.  
Never start R7 before R4 and R6 Done.

---

## File ownership (conflict avoidance)

| Path | Owner stories |
| --- | --- |
| `report/ieee/main.tex` | **R0** only (later: orchestrator one-line `\input` fixes only) |
| `report/ieee/sections/methods.tex` | R3 |
| `report/ieee/sections/results.tex` | R4 |
| `report/ieee/sections/related.tex` | R5 |
| `report/ieee/sections/intro.tex` | R6 |
| `report/ieee/sections/abstract.tex` | R7 |
| `report/ieee/sections/conclusions.tex` | R8 |
| `report/ieee/sections/appendix.tex` | R9 |
| `report/ieee/figs/*` | R2 (+ R4 captions in results.tex) |
| `report/references/refs.bib` | R1 |
| `report/generators/*` | R0 (R2 may add `make_figures.py`) |
| `report/REPORT_MANAGEMENT.md` | Orchestrator (status) — subagents may update own story only |
| `PROJECT_MANAGEMENT.md` US11 | **R12** / orchestrator at end |

If two agents need `main.tex`, **serialize** through the orchestrator.

---

## Subagent prompt template

```text
You are implementing report story {RID} only.
Repo: project_full/
Read first: report/REPORT_MANAGEMENT.md § {RID}, then that story's Must-read list.
Also: docs/REPORT_PLAN.md (page budget), report/references/cite_keys.md, report/references/starter.md (cite roles).
Do not edit files outside your ownership table in report/ORCHESTRATION.md.
Meet every AC checkbox for {RID}. Do not start other R* stories.
When finished: summarize files changed + which AC are met; do not mark R12.
Claim locks: Track B interface-only; +10pp reported; numbers from results/*.md; no DIAMBRA eval; H43 frozen.
```

---

## Human gates (orchestrator must stop)

| Gate | When | What |
| --- | --- | --- |
| Operator inputs | Before **R9** (and ideally before R0 title block) | Fill `report/OPERATOR_INPUTS.md` |
| Voice + claim audit | **R11** / **US11b** | Human writes PDF from scratch (`DRAFT_NOTES.md`); verify numbers |
| TeX install | **R0** / **R10** | If `latexmk` / IEEEtran missing, ask human to install — do not fake PDF |

---

## Definition of “as planned”

Matches `docs/REPORT_PLAN.md` + US11 AC:

- IEEE conference PDF ≥4 body + 1–2 refs pages  
- Required sections + appendix (repro, contribution, AI disclosure)  
- Figures/tables: architecture + Track A WR + size ladder  
- ≥8 cites used; shortlist roles respected  
- Numbers match `results/us9_track_a_holdout.md`, `us9b_mame_mirror.md`, `us10_track_b.md`  
- Artifact: `report/build/paper.pdf`

---

## Failure / cut order

Follow `REPORT_MANAGEMENT.md` cut order. Prefer shrinking Intro over Methods/Results. Never skip R0, R1 (≥8), R2 three assets, RQ1 table, or R11 audit.

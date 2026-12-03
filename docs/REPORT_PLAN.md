# IEEE report plan (US11)

Operational writing guide for the course PDF. **Course law** stays in [`COURSE_REQUIREMENTS.txt`](COURSE_REQUIREMENTS.txt). Story AC stays in [`../PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md) (**US11** scaffold + **US11b** manual rewrite). Condensed rubric→content map also lives in [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §10.

## Authority stack

| Priority | Source | Role |
| --- | --- | --- |
| 1 | `docs/COURSE_REQUIREMENTS.txt` | Length, IEEE template, required sections, rubric points, Dec 9 23:55 |
| 2 | US11 / **US11b** AC (`PROJECT_MANAGEMENT.md` / `RESEARCH_PLAN.md` §P3) | Figures, ≥8 cites, repro appendix, solo contribution, AI disclosure; US11b = from-scratch voice |
| 3 | `RESEARCH_PLAN.md` §10 Report map | What to claim in each section |
| 4 | `docs/OPERATOR_GUIDE.html` (US11b + US13 + submit) | Voice, grading branch keeps `main`, “numbers match `results/`” |
| 5 | `report/DRAFT_NOTES.md` | Operator naming/fix checklist for US11b |
| 6 | `report/references/starter.md` | Citation seeds → ≥8 IEEE refs |

## Exact length

| Piece | Target | Based on |
| --- | --- | --- |
| Body (Abstract → Conclusions) | **≥4 pages** (aim ~4.5 so figures don’t undershoot) | Course: “at least 4 pages + 1- or 2-pages references” |
| References | **1–2 pages**, **≥8 citations used in the paper** | Course page count + US11 “Related work ≥8 citations” / US4b |
| After body | Short appendix: reproducibility + solo contribution + AI disclosure | US11 AC (stricter than course section list) |
| Template | IEEE **conference** (2-column), submit **PDF** | Course + US11 “IEEE template” |
| 5-member exception | ≥5 body + 1–2 refs **only if** the group has 5 members | Course same paragraph |
| Solo default | Treat **4 + refs** as the floor; contribution appendix is solo labour | US11 “solo contribution”; plan assumes solo roles |
| Deadline | Course **Dec 9 23:55**; write **Dec 4–6**, aim submit Dec 7 | Course + `PROJECT_MANAGEMENT.md` schedule |

No word-count requirement — graders see **IEEE pages**, not words.

### Suggested page budget (inside the 4-page floor)

Allocation is **rubric-weighted**, not course-mandated. Grow Methods/Results first if content spills.

| Block | ~pages | Why |
| --- | --- | --- |
| Abstract + Intro | 0.75–1.0 | 5 + 10 pts |
| Related Work | 0.75–1.0 | 15 pts + ≥8 cites without eating Methods |
| Methods | 1.25–1.5 | **30 pts** — densest section |
| Results | 1.0–1.25 | **20 pts** + required figures |
| Conclusions | 0.25–0.4 | 5 pts |
| References | 1–2 | Course floor |
| Appendix (repro / contribution / AI) | as needed | US11 AC |

## Required sections (order)

Course mandates: abstract, introduction, related work, methods, experimental results, conclusions and/or discussions (`COURSE_REQUIREMENTS.txt`). US11 AC repeats the same spine.

| Section | Rubric pts | Content | Based on |
| --- | --- | --- | --- |
| **Abstract** | 5 | Problem, AI technique (System One + shared `V`), env (proxy graded / MAME optional), findings; Track B as **interface** ablation only — no overclaim | Course Abstract; Report map Abstract |
| **Introduction** | 10 | Intents vs buttons; local SLM; goals/RQs; contributions; humble generalization | Course Intro; Report map Intro |
| **Related Work** | 15 | Fighting / hierarchical AI, LLM fight benches, System One/Ollama, eval norms; ≥8 real cites from starter expansion | Course Related; US11 AC; starter clusters in RESEARCH_PLAN §10 |
| **Methods** | 30 | Contracts, locked `V`, proxy limits, P2, Track A flat vs Track B category→subset, freeze/hold-out protocol, scaffolding disclosure, model stochasticity | Course Methodology; Report map Methods; Operator Guide |
| **Results & Analysis** | 20 | Wilson/bootstrap CIs; paired Δ for RQ1 (and RQ3 if claimed); HP CIs; latency median/IQR; honest +10pp outcome; MAME caveat | Course Results; Report map Results |
| **Conclusions / Discussion** | 5 | RQ answers; local game-AI latency tradeoff; limitations + future work | Course Conclusions; Report map Conclusions |
| **Contribution / integrity** | 5 | Solo labour / roles + professionalism + **AI disclosure** | Course Individual Contribution; US11 AC |
| **Bonus (optional)** | 5 | Replay fixtures + Compose profiles / TA one-command | Course Bonus; Report map Bonus |

## Hard required figures / tables

US11 AC (not optional):

1. **Architecture** figure  
2. **Track A win-rate** figure or table (hold-out, with CIs)  
3. **Size-ladder** table  

Also US11 AC: **reproducibility appendix** (TA re-run path, config hashes). Course separately requires code for reproducibility — the appendix points at that in the PDF. Numbers in the paper must match files under `results/` (Operator Guide US11).

## Claim discipline (plan locks)

From RESEARCH_PLAN §10 + Operator Guide — not course text, but paper integrity:

- Track B = **interface / controllability** on the **same `V`**, not “more moves.”
- ≥+10pp vs heuristic is a **reported** research outcome, not a PDF pass/fail.
- Do not overclaim beyond proxy / fighter setup.
- Every table number traces to a `results/` writeup + frozen config hash.

## Citation path

1. Seeds + **US11 shortlist:** `report/references/starter.md` (curated must-cite table; local PDFs under `~/Documents/cs3346_references/`).  
2. By US11: ≥8 **formatted IEEE refs actually cited** in Related Work / Methods (shortlist: 1, 2, 3, 5, 8, Lu/A, Bellemare/C; plus vendor/GitHub 4+6 for honesty/Methods; Options/B optional).  
3. Clusters (RESEARCH_PLAN §10): HTN/fighter AI, DIAMBRA→MAME pivot honesty, LLM fight benches, hierarchical LLM+skills, System One/Ollama, locked-eval norms.

## Execution backlog

Story-level AC for the PDF (scaffold → sections → build → voice audit): [`../report/REPORT_MANAGEMENT.md`](../report/REPORT_MANAGEMENT.md).  
**Subagent orchestration:** [`../report/ORCHESTRATION.md`](../report/ORCHESTRATION.md) · skill `.cursor/skills/us11-report`.  
Locked `\cite` keys: [`../report/references/cite_keys.md`](../report/references/cite_keys.md).  
Human fields before R9/R11: [`../report/OPERATOR_INPUTS.md`](../report/OPERATOR_INPUTS.md).  
PDF generators: [`../report/generators/README.md`](../report/generators/README.md).

## Out of scope for this doc

- **Video** (3 min talk + 2 min demo) = US12 + course video rules — separate deliverable, not page count.  
- This file is the content / length plan; implement via **R\*** stories in `report/REPORT_MANAGEMENT.md`.

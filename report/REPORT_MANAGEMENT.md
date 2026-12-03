# Report management — IEEE PDF (US11)

**Scope:** Submission-worthy course report only (not the science backlog).  
**Parent story:** [`PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md) **US11**  
**Orchestration (subagents):** [`ORCHESTRATION.md`](ORCHESTRATION.md)  
**Skill:** [`.cursor/skills/us11-report/SKILL.md`](../.cursor/skills/us11-report/SKILL.md)  
**Writing law:** [`docs/REPORT_PLAN.md`](../docs/REPORT_PLAN.md)  
**Course law:** [`docs/COURSE_REQUIREMENTS.txt`](../docs/COURSE_REQUIREMENTS.txt)  
**Citations:** [`references/starter.md`](references/starter.md) · [`references/cite_keys.md`](references/cite_keys.md) · [`references/refs.bib`](references/refs.bib)  
**Human fields:** [`OPERATOR_INPUTS.md`](OPERATOR_INPUTS.md)  
**Build tooling:** [`generators/README.md`](generators/README.md)  
**Deliverable:** `report/build/paper.pdf` — IEEE conference, ≥4 body + 1–2 refs pages  
**Deadline:** aim Dec 7; firm Dec 9 23:55  
**Last updated:** 2026-12-03 (R0–R10 first PDF; human path = **US11b** manual rewrite — see `DRAFT_NOTES.md`)

Agents / orchestrators: pick the highest-priority **R\*** whose deps are **Done**. Follow [`ORCHESTRATION.md`](ORCHESTRATION.md) waves + file ownership. When **R12** is Done, mark parent **US11** Done in `PROJECT_MANAGEMENT.md`.

**Out of scope here:** US12 video / submit zip. Do not reopen Track A soft-text improve (H43 frozen).

---

## Status legend

| Status | Meaning |
| --- | --- |
| Todo | Not started |
| In progress | Actively being implemented |
| Done | Acceptance criteria met |
| Blocked | Waiting on dep / external / operator inputs |

---

## Progress summary

| ID | Title | Priority | Status | Deps |
| --- | --- | --- | --- | --- |
| R0 | IEEE scaffold + PDF generators | P0 | Done | — |
| R1 | Bibliography (`refs.bib`) from shortlist | P0 | Done | R0 |
| R2 | Required figures & tables assets | P0 | Done | R0 |
| R3 | Methods section | P1 | Done | R0, R1 |
| R4 | Results & Analysis section | P1 | Done | R0, R1, R2 |
| R5 | Related Work section | P1 | Done | R1 |
| R6 | Introduction | P1 | Done | R3, R5 |
| R7 | Abstract | P1 | Done | R4, R6 |
| R8 | Conclusions & Future Work | P1 | Done | R4 |
| R9 | Appendix: repro + contribution + AI disclosure | P1 | Done | R0 + `OPERATOR_INPUTS.md` filled |
| R10 | Full PDF build + page-count gate | P2 | Done | R3–R9, R1, R2 |
| R11 | Operator voice + claim audit | P2 | In progress | R10 |
| R12 | US11 Done handoff | P2 | Todo | R11 |

**Next up:** Parent story **[`PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md) US11b** (manual rewrite from scratch) closes **R11**; then **R12**. After PDF: **US13** grading branch (keep `main`).

**Snapshot (2026-12-03):** `report/build/paper.pdf` is the **first** R10 draft (Track A/B wording, agent prose). Do **not** lightly patch it for submit — **US11b** is write-from-scratch using [`DRAFT_NOTES.md`](DRAFT_NOTES.md) + `results/`. Optional upgrades may sit on `report/us11-upgrades`; `main` stays research history.

**Claim locks (every story):** Track B = interface-only on same `V`; +10pp is reported not grade; every number matches `results/*.md` + freeze hash `99f9572bd2c5` / H43; no Capcom ROM in artifacts; no craft agents as “our method”; `\cite` keys only from `cite_keys.md`.

---

## Source map (global)

| Need | File |
| --- | --- |
| Subagent waves / ownership | `report/ORCHESTRATION.md` |
| Length / section content / page budget | `docs/REPORT_PLAN.md` |
| Rubric points | `docs/COURSE_REQUIREMENTS.txt` |
| Cite roles | `report/references/starter.md` § US11 shortlist |
| Cite keys | `report/references/cite_keys.md` |
| RQ1 / size ladder numbers | `results/us9_track_a_holdout.md` |
| MAME caveat | `results/us9b_mame_mirror.md` |
| RQ3 | `results/us10_track_b.md`, optional `results/us10_controllability_st_mk.md` |
| Architecture / `V` | `docs/ARCHITECTURE.md` |
| Freeze / hold-out | `docs/RESEARCH_PROTOCOL.md` |
| TA commands | `docs/REPRODUCIBILITY.md` |
| Local PDFs (outside git) | `~/Documents/cs3346_references/` |
| Author / AI / contribution | `report/OPERATOR_INPUTS.md` |
| Operator rewrite checklist (R11) | `report/DRAFT_NOTES.md` |
| First / current PDF artifact | `report/build/paper.pdf` |

---

## Layout (target after R0)

```text
report/
  REPORT_MANAGEMENT.md
  ORCHESTRATION.md
  OPERATOR_INPUTS.md
  generators/              # build_pdf.sh + README
  ieee/
    main.tex
    sections/{abstract,intro,related,methods,results,conclusions,appendix}.tex
    figs/
  references/
    starter.md
    cite_keys.md
    refs.bib
  build/paper.pdf          # artifact (gitignored build dir OK)
```

---

## Locked numeric facts (do not invent)

From `results/us9_track_a_holdout.md` (proxy hold-out N=50, H43, `config_hash=99f9572bd2c5`):

| Fact | Value |
| --- | --- |
| heuristic WR | 0.34 · Wilson [0.224, 0.478] |
| tev1:0.8b WR | 0.62 · Wilson [0.482, 0.741] |
| RQ1 paired Δ WR | **+28.0pp** · bootstrap CI [+14.0, +42.0] · +10pp **PASS** |
| tev1 (~4B) WR | 0.36 |
| nimble WR | 0.74 · latency median ~209 ms vs ~41 ms for 0.8b |

From `results/us10_track_b.md`:

| Fact | Value |
| --- | --- |
| Track B staged WR | 0.62 |
| staged − flat Δ WR | **0.0pp** · CI [−16.0, +16.0] |

MAME (US9b): not graded RQ1 — cite writeup for caveat only.

---

## Page budget (from REPORT_PLAN — soft AC for body stories)

| Block | Target pages | Stories |
| --- | --- | --- |
| Abstract + Intro | 0.75–1.0 | R7 + R6 |
| Related Work | 0.75–1.0 | R5 |
| Methods | 1.25–1.5 | R3 |
| Results | 1.0–1.25 | R4 |
| Conclusions | 0.25–0.4 | R8 |
| Refs | 1–2 | R1 + cites |
| Appendix | as needed | R9 |

R10 enforces total ≥4 body + 1–2 refs. If over length, cut Intro fluff first (see cut order).

---

## P0 — Scaffold

### R0 — IEEE scaffold + PDF generators

**Priority:** P0 · **Deps:** none · **Status:** Done

**Story:** As a student, I have a reproducible IEEE conference LaTeX tree and build tooling so every revision produces the same PDF path.

**Must read:** `generators/README.md`, `ORCHESTRATION.md` ownership, `COURSE_REQUIREMENTS.txt` (IEEE template URL), `OPERATOR_INPUTS.md` (use placeholders if TBD).

**Owns:** `report/ieee/**` (create), `report/generators/build_pdf.sh`, `report/generators/README.md` (update status).

**Acceptance criteria:**

- [x] IEEEtran conference tree under `report/ieee/` with `main.tex` that compiles stub sections
- [x] Section files exist: `sections/abstract.tex`, `intro.tex`, `related.tex`, `methods.tex`, `results.tex`, `conclusions.tex`, `appendix.tex` (stubs OK)
- [x] `\bibliography` (or equivalent) points at `../references/refs.bib` (path working from build)
- [x] `./report/generators/build_pdf.sh` produces `report/build/paper.pdf` from stubs
- [x] Generators README documents deps (`latexmk` + IEEEtran), one-command build, revision workflow
- [x] Title/author use `OPERATOR_INPUTS.md` values or explicit `TBD` placeholders
- [x] No Capcom ROM paths; aux/build ignored

**Notes:** Done 2026-12-02 — TinyTeX + ieeetran under `~/.TinyTeX` (host had no TeX); build → `report/build/paper.pdf`.

---

### R1 — Bibliography from shortlist

**Priority:** P0 · **Deps:** R0 · **Status:** Done

**Story:** As a student, I have complete IEEE-ready BibTeX for all locked keys so sections can `\cite` without inventing keys.

**Must read:** `references/cite_keys.md`, `references/starter.md` shortlist, local PDFs under `~/Documents/cs3346_references/` as needed.

**Owns:** `report/references/refs.bib` only.

**Acceptance criteria:**

- [x] Every **required** key in `cite_keys.md` has complete fields (authors, title, year, venue/journal or URL) — no `TODO` left in required entries
- [x] Keys **unchanged** from `cite_keys.md` / stub `refs.bib`
- [x] Seed **7** has no bib entry; optional `sutton1999options` only if we will cite it (else leave unused)
- [x] Local filesystem PDF paths **not** committed inside bib
- [x] `refs.bib` builds with R0 bibliography pipeline (no bibtex errors on stub cites)

**Notes:** Done 2026-12-02 — all 9 required keys complete from local PDFs/arXiv; optional Options entry unused.

---

### R2 — Required figures & tables assets

**Priority:** P0 · **Deps:** R0 · **Status:** Done

**Story:** As a student, I have the three US11-required assets, regenerable where possible, matching locked results.

**Must read:** `docs/ARCHITECTURE.md`, `results/us9_track_a_holdout.md`, `REPORT_PLAN.md` figures list.

**Owns:** `report/ieee/figs/*`, optional `report/generators/make_figures.py`; may add `\input` fragments under `figs/` but **not** `results.tex` (R4 embeds).

**Locked asset choices:**

| Asset | Form | Content |
| --- | --- | --- |
| Architecture | **Figure** (TikZ preferred, else PDF/PNG) | obs → `compact_state` → skill ∈ `V` → executor → env; annotate Track A flat vs Track B category→subset |
| Track A win-rate | **LaTeX table** (not a plot) | heuristic + `tev1:0.8b` WR + Wilson CIs + paired Δ +28.0pp; optional ladder rows |
| Size ladder | **LaTeX table** | `tev1:0.8b` / `tev1` / `nimble` WR + latency median; note same H43 criteria |

**Acceptance criteria:**

- [x] Architecture figure file under `report/ieee/figs/` + compilable include snippet documented in generators README or `figs/README.md`
- [x] Win-rate table snippet (e.g. `figs/table_track_a_wr.tex`) numbers match US9 writeup exactly
- [x] Size-ladder table snippet (`figs/table_size_ladder.tex`) numbers match US9 exactly
- [x] If `make_figures.py` exists, README documents how to regenerate
- [x] Captions draft text provided as comments above tables/figure

**Notes:** Done 2026-12-02 — TikZ `architecture.tex` + two table snippets; `\usepackage{tikz}` added to `main.tex` by orchestrator.

---

## P1 — Body sections

### R3 — Methods

**Priority:** P1 · **Deps:** R0, R1 · **Status:** Done

**Story:** As a student, I have a Methods section that carries the 30-point rubric without protocol lies.

**Must read:** `REPORT_PLAN.md` Methods row, `ARCHITECTURE.md`, `RESEARCH_PROTOCOL.md`, `P2_POLICY.md`, `PROXY_PHYSICS.md` (skim), `configs/track_a.toml`, `configs/track_b.toml`, starter cite roles, `cite_keys.md`.

**Owns:** `report/ieee/sections/methods.tex` only.

**Page budget:** ~1.25–1.5 pages.

**Acceptance criteria:**

- [x] Integrated via `\input` from `main.tex` (R0 stub)
- [x] Covers all bullets: problem; locked shared `V`; proxy graded + MAME optional; frozen P2 wall; Track A flat System One vs heuristic; Track B category→subset **same `V`**; `/v1/systemone` + size ladder; freeze/hold-out `0–49` → H43 → `1000–1049`; scaffolding disclosure; model stochasticity
- [x] Cites at least: `ollama2025systemone`, `bellemare2013ale`, `palmas2022diambra` (honesty), plus others as needed
- [x] Evaluation metrics named (Wilson WR, paired Δ, HP margin, latency) — full tables left to Results
- [x] No craft agents; no confidence gating as method
- [x] Within page budget enough that R10 can still hit ≥4 total body (orchestrator may trim later)

**Notes:** Done 2026-12-02 — dense Methods; cites System One/ALE/DIAMBRA/Gymnasium/colosseum/LM Fight.

---

### R4 — Results & Analysis

**Priority:** P1 · **Deps:** R0, R1, R2 · **Status:** Done

**Story:** As a student, I report locked hold-out outcomes with CIs and honest nulls.

**Must read:** Locked numeric facts above; `results/us9_track_a_holdout.md`, `us9b_mame_mirror.md`, `us10_track_b.md`; optional controllability note; `REPORT_PLAN.md` Results row.

**Owns:** `report/ieee/sections/results.tex` only (inputs R2 table/figure snippets).

**Page budget:** ~1.0–1.25 pages.

**Acceptance criteria:**

- [x] Includes architecture figure + Track A WR table + size-ladder table (from R2)
- [x] States RQ1 +28.0pp CI and +10pp PASS as **reported** research outcome
- [x] RQ2 ladder: non-monotone (`tev1` weak; nimble strong/slow) — no “bigger always better”
- [x] RQ3 Δ WR 0.0pp CI; behaviour shift mentioned; controllability not oversold
- [x] MAME caveat: not graded RQ1
- [x] Footnote or sentence with `config_hash=99f9572bd2c5` / H43
- [x] Limitations: proxy ≠ full game; stochasticity; N=50 CI width
- [x] No numbers absent from `results/*.md`

**Notes:** Done 2026-12-02 — embeds R2 floats; locked RQ1–RQ3 numbers only.

---

### R5 — Related Work

**Priority:** P1 · **Deps:** R1 · **Status:** Done

**Story:** As a student, I situate the work with ≥8 real citations and locked honesty.

**Must read:** `starter.md` shortlist + working honesty paragraph; `cite_keys.md`; `REPORT_PLAN.md` Related row.

**Owns:** `report/ieee/sections/related.tex` only.

**Page budget:** ~0.75–1.0 pages.

**Acceptance criteria:**

- [x] Uses ≥8 distinct keys from `cite_keys.md` required set (across Related + what Methods already cites is OK for paper total; this section should itself cite most clusters)
- [x] Clusters present: hierarchy `neufeld2017htn`+`lu2013fightingice`; platform `palmas2022diambra`; LLM fight `zheng2025lmfight`+`llmcolosseum2024`; skills meta `hosch2026hierarchical`; decision model `ollama2025systemone`; eval `bellemare2013ale`+`towers2025gymnasium`
- [x] Honesty: high-level→low-level shape kept; we constrain obs/`V`/local System One — rewritten, not dump of starter paragraph
- [x] Bellemare vs Gymnasium roles not conflated
- [x] No FootsiesGym / survey pile; no seed-7 fake cite

**Notes:** Done 2026-12-02 — 9 distinct keys; honesty rewritten; Options skipped.

---

### R6 — Introduction

**Priority:** P1 · **Deps:** R3, R5 · **Status:** Done

**Story:** As a student, I define problem, motivation, RQs, contributions, and structure (10 pts).

**Must read:** `REPORT_PLAN.md` Intro; skim R3/R5 for alignment; game-dev honesty line in starter.

**Owns:** `report/ieee/sections/intro.tex` only.

**Page budget:** share ~0.75–1.0 with Abstract (Intro gets most of that).

**Acceptance criteria:**

- [x] Intents/skills vs buttons; local SLM / deployability motivation
- [x] RQ1–RQ3 stated (RQ4/MAME optional mirror only)
- [x] Contributions list matches what Methods/Results actually deliver
- [x] Humble generalization
- [x] Roadmap sentence for remaining sections
- [x] Voice may be agent draft — R11 rewrites

**Notes:** Done 2026-12-02 — agent-draft Intro; R11 voice pass pending.

---

### R7 — Abstract

**Priority:** P1 · **Deps:** R4, R6 · **Status:** Done

**Story:** As a student, I have a short Abstract with problem, technique, setting, findings — no overclaim.

**Must read:** R4 findings; `REPORT_PLAN.md` Abstract row.

**Owns:** `report/ieee/sections/abstract.tex` (or abstract block owned only here).

**Acceptance criteria:**

- [x] Mentions shared skill vocab `V`, local System One, proxy eval
- [x] Primary finding: System One (`tev1:0.8b`) improves hold-out WR vs heuristic (may cite +28pp or qualitative “substantial lift”)
- [x] Track B = interface ablation; WR null OK to state briefly
- [x] No “we beat arcade SFIII” as graded claim; no inflated generality

**Notes:** Done 2026-12-02 — agent-draft Abstract; R11 voice pass pending.

---

### R8 — Conclusions & Future Work

**Priority:** P1 · **Deps:** R4 · **Status:** Done

**Story:** As a student, I close with RQ answers, latency lesson, and honest future work.

**Must read:** R4; `us10_track_b.md` Track C cut (one sentence max).

**Owns:** `report/ieee/sections/conclusions.tex` only.

**Page budget:** ~0.25–0.4 pages.

**Acceptance criteria:**

- [x] RQ1/RQ2/RQ3 each answered tightly
- [x] Local latency / size tradeoff
- [x] Future work: controllability / MAME N / not craft agents; Track C cut optional one-liner
- [x] No new numbers

**Notes:** Done 2026-12-02 — short Conclusions; R11 voice pass pending.

---

### R9 — Appendix: reproducibility + contribution + AI disclosure

**Priority:** P1 · **Deps:** R0 · **Blocked until** `OPERATOR_INPUTS.md` identity + contribution + AI disclosure ≠ `_TBD_` · **Status:** Done

**Story:** As a student, I satisfy US11 appendix extras and contribution/integrity points.

**Must read:** `OPERATOR_INPUTS.md`, `docs/REPRODUCIBILITY.md`, US9 hash/seeds.

**Owns:** `report/ieee/sections/appendix.tex` only.

**Acceptance criteria:**

- [x] Repro: H43, `config_hash=99f9572bd2c5`, seeds `1000–1049`, pointer to Compose/uv one-liner, no ROM bake
- [x] Solo contribution text from `OPERATOR_INPUTS.md` (not invented)
- [x] AI disclosure from `OPERATOR_INPUTS.md` (not invented)
- [x] Optional bonus one-liner: replay fixtures / proxy Compose

**Notes:** Done 2026-12-02 — appendix from filled OPERATOR_INPUTS; title/author set in main.tex.

---

## P2 — Ship gate

### R10 — Full PDF build + page-count gate

**Priority:** P2 · **Deps:** R3–R9, R1, R2 · **Status:** Done

**Story:** As a student, I produce a complete IEEE PDF meeting course length and section presence.

**Must read:** `generators/README.md`, `REPORT_PLAN.md` length, this file cut order.

**Owns:** build invocation; may fix cross-section compile errors **via orchestrator** if ownership conflict — prefer minimal fixes in `main.tex` only.

**Acceptance criteria:**

- [x] `./report/generators/build_pdf.sh` succeeds
- [x] `report/build/paper.pdf` exists
- [x] Sections present: abstract, intro, related, methods, results, conclusions, appendix
- [x] Body ≥4 pages; references 1–2 pages (PDF page check)
- [x] Architecture + WR table + size ladder readable in 2-column layout
- [x] ≥8 distinct bibliography keys cited in text
- [x] No TODO/FIXME/lorem/`_TBD_` in body (title/author TBD only if operator still pending — then **Blocked**, not Done)

**Notes:** Done 2026-12-02 — 5-page PDF (body p1–4 + refs p5); 9 cites; FloatBarrier before Conclusions/Refs; expanded locked numbers for length.

---

### R11 — Operator voice + claim audit

**Priority:** P2 · **Deps:** R10 · **Status:** In progress  
**Parent user story:** **US11b** (manual rewrite from scratch) in `PROJECT_MANAGEMENT.md`

**Story:** As the human operator, I write the submission PDF myself from scratch (US11b), applying `DRAFT_NOTES.md` fixes and verifying every claim against `results/`.

**Must read:** Operator Guide US11 / US11b; [`DRAFT_NOTES.md`](DRAFT_NOTES.md); claim checklist below; current `report/build/paper.pdf` (first R10 draft — contrast only).

**Owns:** full manual body rewrite (not an agent patch-pass); rebuild.

**Acceptance criteria:**

- [ ] US11b Done (manual from-scratch PDF in operator voice)
- [ ] Claim audit:
  - [ ] All table/figure numbers match `results/us9*` / `us10*`
  - [ ] Track B = interface / same `V`
  - [ ] DIAMBRA honesty present
  - [ ] +10pp framed as reported
  - [ ] MAME not graded RQ1
  - [ ] Cite roles Bellemare vs Gymnasium OK
- [ ] Grammar/flow for Clarity 10
- [ ] Rebuild `report/build/paper.pdf`

**Notes:** Open 2026-12-03 — first PDF is R10 baseline only; closing R11 = completing **US11b**.

---

### R12 — US11 Done handoff

**Priority:** P2 · **Deps:** R11 · **Status:** Todo

**Story:** As a student, I close the report backlog and unlock US12.

**Owns:** `REPORT_MANAGEMENT.md` status; `PROJECT_MANAGEMENT.md` US11; US4b if refs used.

**Acceptance criteria:**

- [ ] R0–R11 Done (or waived with note + date)
- [ ] Final PDF path in Notes: `report/build/paper.pdf` (or documented alternate)
- [ ] Parent US11 **Done** + date + one-line note
- [ ] US4b Done if ≥8 IEEE refs used (else note gap)
- [ ] No further content edits except US12-driven typos

**Notes:** _(fill when Done)_

---

## Schedule (report-local)

| When | Stories |
| --- | --- |
| Day 0 | `OPERATOR_INPUTS.md` |
| Day 1 | R0 → R1 ∥ R2 |
| Day 1–2 | R3 ∥ R4 ∥ R5 |
| Day 2 | R6 ∥ R8 ∥ R9 → R7 |
| Day 2–3 | R10 |
| Day 3 | R11 → R12 |

See [`ORCHESTRATION.md`](ORCHESTRATION.md) for parallel waves.

---

## Cut order if behind

1. Optional `sutton1999options` / extra platform one-liners  
2. Controllability probe detail (keep RQ3 WR null + one behaviour sentence)  
3. Shrink Intro before Methods/Results  
4. **Never cut:** R0 build, R1 ≥8 cites, R2 three assets, RQ1 table, R11 audit  

---

## Relation to parent PM

| Parent | Report backlog |
| --- | --- |
| US4b bib | **R1** + cites used in **R5**/**R3** |
| US11 IEEE report | **R0–R12** |
| US12 video + package | After **R12** |

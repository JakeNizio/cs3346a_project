# Project management — System One vs SFIII

**Repo:** `project_full/` (lean science cut)  
**Plan copy:** [`docs/RESEARCH_PLAN.md`](docs/RESEARCH_PLAN.md)  
**Agent briefing:** [`docs/AGENT_CONTEXT.md`](docs/AGENT_CONTEXT.md)  
**Deadline:** Dec 7 (firm Dec 9)  
**Last updated:** 2026-12-03 (US4b Done; operator guide phases B/D + study stops closed)

Agents: pick the highest-priority story whose dependencies are **Done**. Update this file when a story’s status or AC checkboxes change.

---

## Status legend

| Status | Meaning |
| --- | --- |
| Todo | Not started |
| In progress | Actively being implemented |
| Done | Acceptance criteria met |
| Blocked | Waiting on dep / external |

---

## Progress summary

| ID | Title | Priority | Status | Deps |
| --- | --- | --- | --- | --- |
| US1 | Seed lean `project_full` | P0 | **Done** | — |
| US2 | Docker Compose profiles | P0 | **Done** | US1 |
| US3 | Freeze shared state + intent contracts | P0 | **Done** | US1 |
| US4 | ProxyEnv + stronger frozen P2 | P1 | **Done** | US3 |
| US4b | Related-work starter → bibliography | P1 | **Done** | US1 |
| US5 | Locked shared `V` + Track A agents | P1 | **Done** | US3, US4 |
| US6 | Eval harness, metrics, test sequence CLI | P1 | **Done** | US4, US5 |
| US7 | Replay + TA fixtures | P1 | **Done** | US6 |
| US8a | Improve-loop repo prep | P2 | **Done** | US6 |
| US8b | Hands-on System One improve (dev only) | P2 | **Done** | US8a |
| US9 | Scored Track A hold-out | P2 | **Done** | US6, US7, US8b |
| US9b | MAME mirror (author / video) | P2 | **Done** | US9 |
| US10 | Track B staged-skills ablation (RQ3) | P2 | **Done** | US6, US9 |
| US11 | IEEE report (agent scaffold / first PDF) | P3 | **Done** | US9 (+ US10 if claiming RQ3) |
| US11b | Manual report rewrite from scratch | P3 | Todo | US11 (first PDF + `DRAFT_NOTES.md`) |
| US12 | Video + submit package | P3 | Todo | US11b |
| US13 | Grading-ready branch (keep `main`) | P3 | Todo | US11b |

**Next up:** **US11b** (write the submission PDF yourself from scratch using `DRAFT_NOTES.md` + `results/`) → **US12** / **US13** in parallel. US11 R0–R10 first PDF stays as baseline evidence; do not treat it as final voice. US4b **Done**. RQ1 stays proxy **PASS**; RQ3 WR null (Δ 0pp) in `results/us10_track_b.md`.

**Branch policy:** `main` stays the full research-process history (hypotheses, improve loop, agent drafts). **US13** ships a separate grading branch for TAs — never rewrite or delete `main` to “look clean.”

**Track C — Cut (2026-12-02):** model-picks-category **not run**. Not because “buckets did nothing” (staging *did* change job compliance / mixes) — because (1) code-derived staging vs flat **Δ WR 0pp**, so swapping *who* picks the category is unlikely to rescue the primary scoreboard; (2) soft Prefer failed under **already-correct** buckets (`TB-C1`–`C3`); (3) hard menu control already shown (`TB-C4`); (4) calendar → US11. Detail: `results/us10_track_b.md` §Track C cut.

**Cut order if behind:** Track C (**already cut**) → never cut US4–US7 or Track A hold-out.

---

## P0 — Foundation

### US1 — Seed lean `project_full`

**Priority:** P0 · **Deps:** none · **Status:** Done (2026-11-19)

**Story:** As a researcher, I have a clean repo cut from the testbed so science work is not buried in Tuning craft.

**Acceptance criteria:**

- [x] Listed keep files copied; cut list absent from runtime
- [x] `roms/` gitignored; ROM may exist locally untracked
- [x] Scaffold dirs: `configs/`, `experiments/`, `results/`, `report/`, `docs/`, `video/`
- [x] Root README describes proxy-first + MAME optional
- [x] `uv sync` succeeds on Python 3.12

**Notes:** Craft agents (`atomic_macro`, `macro_micro`, `memory`) omitted. Eval script trimmed to `heuristic` / `system_one`. `mametoolkit` is an optional extra.

---

### US2 — Docker Compose profiles

**Priority:** P0 · **Deps:** US1 · **Status:** Done (2026-11-19)

**Story:** As a TA or author, I can run proxy or SFIII via compose profiles without baking the ROM.

**Acceptance criteria:**

- [x] `docker-compose.yml` with `proxy`, `sfiii`, `ollama` profiles
- [x] `proxy` profile runs headless smoke without ROM (`scripts/proxy_smoke.py`)
- [x] `sfiii` profile mounts `./roms:ro` and refuses start with clear error if zip missing/checksum fail (`scripts/check_rom.sh`)
- [x] Docs show both compose and host `uv` commands (README + `docs/REPRODUCIBILITY.md`)
- [x] No ROM in image layers

**Notes:** Compose profiles + ROM gate done. ProxyEnv episode landed in US4; `proxy_smoke` resets ProxyEnv.

---

### US3 — Freeze shared state + intent contracts

**Priority:** P0 · **Deps:** US1 · **Status:** Done (2026-11-21)

**Story:** As an experimenter, proxy and MAME expose one obs/intent contract so agents are env-agnostic.

**Acceptance criteria:**

- [x] Documented obs schema (§3 of plan) in `docs/ARCHITECTURE.md`
- [x] Shared skill vocabulary `V` locked in config; Track A = flat over `V`
- [x] `compact_state` schema versioned (e.g. `v1`)
- [x] Shared `MatchConfig` / toml fields: difficulty, `intent_hold_k`, seeds, model, env
- [x] Unit test: proxy sample obs keys ⊇ MAME policy keys (or fixture equality)

**Notes:** `src/contracts/` locks POLICY_OBS_KEYS, V, compact_state v1, and toml-backed MatchConfig; MAME emits add-fields; fixture test in `tests/test_obs_contract.py`.

---

## P1 — Runnable science surface

### US4 — ProxyEnv + stronger frozen P2

**Priority:** P1 · **Deps:** US3 · **Status:** Done (2026-11-22)

**Story:** As a researcher, I have a ROM-free proxy with a slightly stronger deterministic P2 wall (AI-drafted rules, then frozen).

**Acceptance criteria:**

- [x] `src/proxy_env/` Gymnasium env; stage = first to 2 round wins
- [x] P2 policy documented in `docs/P2_POLICY.md`; AI used only to draft, not at eval time
- [x] Deterministic for fixed seed; decorrelated seed factors (plan § seeds table)
- [x] Dev check: heuristic win rate vs P2 is not trivially ≈100% (record in hypotheses/notes)
- [x] `run_episode.py --env proxy --agent heuristic` completes one stage
- [x] Same seed → same trajectory hash for heuristic P1

**Notes:** ProxyEnv on shared `V` (per-skill physics + lingering hadouken); P2 frozen (far FB + dense mid); mixed seed factors; large-N heuristic WR ~0.44 (`notes/proxy_us4_dev_check.md`); trajectory hash in `tests/test_proxy_env.py`. Heuristic still intent→skill bridge until US5.

---

### US4b — Related work starter → bibliography

**Priority:** P1 (parallel with US4–US8b) · **Deps:** US1 · **Status:** **Done** (2026-12-03)

**Story:** As a student, I have a citation base so Background is not written last.

**Acceptance criteria:**

- [x] `report/references/starter.md` (or BibTeX) contains the starter list from the plan (≥8 seeds)
- [x] Expand to ≥8 formatted IEEE refs used in the paper by US11
- [x] Cite DIAMBRA→MAME pivot and System One/Ollama decision-model docs honestly

**Notes:** Locked keys in `report/references/cite_keys.md`; ≥8 cites in first PDF. US11b must keep honesty + count.

---

### US5 — Locked shared `V` + Track A agents

**Priority:** P1 · **Deps:** US3, US4 · **Status:** Done (2026-11-22)

**Story:** As a researcher, heuristic and System One share one frozen skill vocabulary and executor.

**Acceptance criteria:**

- [x] `V` documented and loaded from config; heuristic maps state → skill ∈ `V`
- [x] Track A System One: flat choice over `V_legal(state)` (no gates/rewrites)
- [x] Ollama `/v1/systemone` with configurable model name
- [x] No skill available to Track B that Track A/heuristic cannot execute
- [x] Decision JSONL written per episode

**Notes:** Heuristic + System One emit skills ∈ locked `V` (full menu; `V_legal`≡`V` v1); agent called only when `p1_needs_decision` (hold K); between-round via `round_active`; Ollama `/v1/systemone` via `--model`/`SFIII_MODEL`; Track B menus ⊆ same `V`; `DecisionLog` per episode (2026-11-22).

---

### US6 — Eval harness, metrics, test sequence CLI

**Priority:** P1 · **Deps:** US4, US5 · **Status:** Done (2026-11-22)

**Story:** As a researcher, one CLI runs the protocol metrics and refuses ambiguous runs.

**Acceptance criteria:**

- [x] `run_eval.py` writes trial + aggregate JSON with plan §5 metric schema
- [x] Flags: `--track`, `--env`, `--config`, `--seeds`, `--n`, `--agent`, `--model`
- [x] Aggregate includes win rate, HP margins, latency, specials, intent_counts, config_hash, git commit
- [x] `experiments/PROTOCOL.md` encodes the §5 sequence
- [x] Command dry-run prints plan (N, seeds, agent) without executing if `--dry-run`

**Notes:** `scripts/run_eval.py` + `eval.proxy_trial` / §5 aggregate (Wilson, HP margin CI, latency median/IQR, specials, intent_counts, config_hash, git_commit); refuses missing seeds/n, track↔config mismatch, craft agents; Track B execute wired in US10; `--dry-run` plan only (2026-11-22).

**After US6 (before US8a/b):** operator-scheduled **proxy fight-shaped recalibration** — **Done 2026-11-22** (~40% hit/chip; heuristic WR 0.420 on `0–49`; ~11.5 decisions/round). See `docs/PROXY_PHYSICS.md` and `notes/proxy_us4_dev_check.md`.

---

### US7 — Replay + TA fixtures

**Priority:** P1 · **Deps:** US6 · **Status:** Done (2026-11-22)

**Story:** As a TA on a weak machine, I can reproduce aggregate metrics without live Ollama.

**Acceptance criteria:**

- [x] `replay_decisions.py` consumes fixture JSONL + config
- [x] At least one committed fixture under `experiments/fixtures/`
- [x] Replay aggregate matches frozen summary within tolerance (document tolerance)
- [x] `docs/REPRODUCIBILITY.md` lists Path A (live) and Path B (replay)

**Notes:** Path B: `scripts/replay_decisions.py` + `experiments/fixtures/proxy_heuristic_seeds_0_1` (heuristic seeds 0,1); outcome metrics exact, latency ignored (`docs/REPRODUCIBILITY.md`) (2026-11-22).

---

## P2 — Improve then score

### US8a — Improve-loop repo prep

**Priority:** P2 · **Deps:** US6 · **Status:** Done (2026-11-26)

**Story:** As a researcher, the repo is ready for a scientific improve loop before I touch System One criteria.

**Acceptance criteria:**

- [x] `experiments/hypotheses.md` template (id, change, N, seeds, result, promote y/n) + allowed-change note (soft criteria / order / versioned compact_state labels only — not `V`, physics, heuristic, Track B menus)
- [x] Dev seeds fixed `0–49`; `run_eval.py` warns or refuses when hold-out seeds (`1000–1049`) are used in improve/dev mode unless an explicit hold-out flag is set
- [x] `experiments/PROTOCOL.md` + `docs/RESEARCH_PROTOCOL.md` point at the hyp log and US8a→US8b split
- [x] Stale setup note: `notes/system_one_local_setup.md` points at live `src/agents/system_one.py` / locked `V` (old intent-menu example marked non-graded)

**Notes:** Prep only — `hypotheses.md` template + `run_eval.py --hold-out` guard; no criteria promotion, no freeze (2026-11-26).

---

### US8b — Hands-on System One improve (dev only)

**Priority:** P2 · **Deps:** US8a · **Status:** **Done** (2026-11-26)

**Story:** As a researcher, I improve plain System One with hypotheses and small N, without contaminating hold-out.

**Acceptance criteria:**

- [x] Baseline logged (heuristic + `tev1:0.8b` plumbing / small-N on seeds `0–49`) in `experiments/hypotheses.md`
- [x] Each improve iteration = one allowed Track A change; N≤15 on `0–49`; row recorded (result + promote y/n)
- [x] Promotion recorded with config hash (+ git commit) before any hold-out
- [x] No staged-skills / menu / physics / heuristic edits credited as Track A improve
- [x] Freeze announced when promoting to US9 (no further Track A criteria edits after freeze)

**Notes:** Soft criteria in `SKILL_CRITERIA` / question instructions are the primary lever. Size ladder uses the same frozen criteria. **Freeze:** H43 jump→AA instructions-only on H39/H38 criteria stack; `config_hash=99f9572bd2c5`; see `experiments/hypotheses.md` freeze record (2026-11-26).

---

### US9 — Scored Track A hold-out

**Priority:** P2 · **Deps:** US6, US7, US8b (freeze done) · **Status:** **Done** (2026-11-26)

**Story:** As a researcher, I obtain the paper’s main table under locked settings.

**Acceptance criteria:**

- [x] ≥50 stages per challenger on proxy hold-out seeds `1000–1049`
- [x] Challengers: heuristic, tev1:0.8b, tev1, nimble (unload between loads)
- [x] Per-agent: win rate + Wilson 95% CI; HP margin mean + 95% CI; latency median [IQR]
- [x] Paired Δ (`tev1:0.8b` − heuristic) with bootstrap 95% CI; +10pp pass/fail on **0.8b only**
- [x] MAME mirror ≥20 per key agent or documented shortfall → **split to US9b** (shortfall then closed)
- [x] Config hashes match freeze record

**Notes:** Proxy table in `results/us9_track_a_holdout.md` + `results/us9_paired.json`. Primary: `tev1:0.8b` WR 0.62 vs heuristic 0.34 → **+28pp** (bootstrap CI [+14, +42]) — **PASS**. Ladder: tev1 0.36, nimble 0.74. Paired helper: `scripts/paired_holdout.py`. MAME details → **US9b**.

---

### US9b — MAME mirror (author / video)

**Priority:** P2 · **Deps:** US9 · **Status:** **Done** (2026-12-01)

**Story:** As a researcher, I have a real-SFIII sanity/video mirror of the frozen Track A challengers without treating it as the graded RQ1 table.

**Acceptance criteria:**

- [x] Docker path: `scripts/docker_sfiii.sh record-smoke` writes `video/*.mp4`
- [x] N≥20 heuristic + `tev1:0.8b` on seeds `1000–1019` (`sfiii_eval_trials.py`, `--p2 wall`, uncapped)
- [x] Table + paired Δ documented (`results/us9b_mame_mirror.md`, `results/us9b_mame_paired.json`); `results/us9_track_a_holdout.md` MAME section updated
- [x] Short throttled clip path for US12: `video/us12_mame_heuristic_seed1000_wall.mp4`
- [x] No Track A criteria/physics retune from MAME outcomes (proxy remains graded)

**Notes:** Heuristic WR 0.15 · `tev1:0.8b` WR 0.20 · paired Δ **+5pp** CI [−10, +20] (not RQ1). Raw dumps gitignored under `results/runs/us9b_mame_*_1000_1019/`. Smoke clip: `video/smoke_20261202T031118Z.mp4`.

---

### US10 — Track B staged-skills ablation (RQ3)

**Priority:** P2 · **Deps:** US6, US9 (H43 frozen) · **Status:** Done (2026-12-02)

**Story:** As a researcher, I test whether **category → subset of the same `V`** makes tiny System One more **controllable** (and possibly stronger) than flat choice — interface ablation, not RQ1.

**Motivation (locked interest):** US8b showed soft criteria on a flat menu are not local patches: they change relative pull and snap into discrete band attractors; “clearer description” often fails or has huge blast radius (`experiments/hypotheses.md` Model dynamics; H39↔H41 no clean dial). Staging shrinks the competition set per decision. Same moves; no craft gates/rewrites.

**Acceptance criteria:**

- [x] `staged_skills` agent: category → menu ⊆ **same `V`** → pick skill
- [x] Primary contrast: Track B vs Track A at `tev1:0.8b`, same `V`, paired Δ + bootstrap 95% CI
- [x] Methods/Discussion: matched action space; choice structure only; cite flat-menu controllability failure as why RQ3 matters
- [x] Config frozen (commit + `track_b.toml`); category/skill histograms logged
- [x] Optional secondary: one teach package comparing edit locality flat vs staged — or WR-only if calendar forces, stated honestly *(TB-C1–C3 Prefer no-ops; TB-C4 menu MID-no-had blast-radius anecdote — `results/us10_controllability_st_mk.md`)*
- [x] No craft agents in graded tree; PRIOR_LEARNINGS text only; **no** Track A soft-text retune from Track B work
- [x] Suitable short clip path documented for video

**Notes:** Freeze = defense-first (AA above) + trimmed AA/defense menus; hold-out Δ WR 0.0pp; behaviour + TB-C probes; `results/us10_track_b.md` (2026-12-02).

---

## P3 — Deliverables

### US11 — IEEE report (agent scaffold / first PDF)

**Priority:** P3 · **Deps:** US9 (US10 if claiming ablation) · **Status:** **Done** (2026-12-03)

**Story:** As a student, I produce a rubric-shaped first IEEE PDF (agent-assisted scaffold) so US11b can rewrite from a known baseline.

**Writing guide:** [`docs/REPORT_PLAN.md`](docs/REPORT_PLAN.md) (length, section plan, figures, authority stack).  
**Report backlog (R0–R12):** [`report/REPORT_MANAGEMENT.md`](report/REPORT_MANAGEMENT.md) — **R0–R10 Done**; **R11/R12** close with **US11b**.  
**First PDF (R10 baseline):** [`report/build/paper.pdf`](report/build/paper.pdf) — Track A/B agent draft; not final voice.  
**Your rewrite checklist:** [`report/DRAFT_NOTES.md`](report/DRAFT_NOTES.md).  
**Operator fields:** [`report/OPERATOR_INPUTS.md`](report/OPERATOR_INPUTS.md) (filled; replace Temp identity before submit).

**Acceptance criteria (scaffold):**

- [x] Sections: abstract, intro, related work, methods, results, conclusions
- [x] ≥4 pages + 1–2 refs; IEEE template
- [x] Figures: architecture, Track A win-rate, size-ladder table
- [x] Reproducibility appendix + solo contribution + AI disclosure (drafted)
- [x] Related work ≥8 citations
- [ ] `report/REPORT_MANAGEMENT.md` **R12** Done — **deferred to US11b** (submission PDF)

**Notes:** Scaffold Done 2026-12-03 (R0–R10). Final voice + R12 = **US11b**.

---

### US11b — Manual report rewrite from scratch

**Priority:** P3 · **Deps:** US11 (first PDF + notes available) · **Status:** Todo

**Story:** As a student, I write the IEEE report myself from scratch (not an agent patch-pass), applying my fixes so the submitted PDF is in my voice and claim-safe.

**Inputs (read, don’t paste blindly):**
- Numbers / locks: `results/us9_track_a_holdout.md`, `results/us9b_mame_mirror.md`, `results/us10_track_b.md`
- Voice + naming fixes: [`report/DRAFT_NOTES.md`](report/DRAFT_NOTES.md)
- First draft for contrast only: [`report/build/paper.pdf`](report/build/paper.pdf)
- Length / rubric: [`docs/REPORT_PLAN.md`](docs/REPORT_PLAN.md), [`docs/COURSE_REQUIREMENTS.txt`](docs/COURSE_REQUIREMENTS.txt)
- Identity / disclosure: [`report/OPERATOR_INPUTS.md`](report/OPERATOR_INPUTS.md) (replace Temp fields)

**How this differs from US11 R11:** Do **not** “apply notes on top of agent LaTeX.” Rebuild section-by-section in your wording (new or heavily rewritten source). Agent draft is a checklist of what must appear, not the text to keep.

**Acceptance criteria:**

- [ ] New/substantially rewritten IEEE body: abstract, intro, related work, methods, results, conclusions
- [ ] `DRAFT_NOTES.md` fixes applied (naming, expectations, teachability framing, what to omit)
- [ ] ≥4 pages + 1–2 refs; ≥8 real citations used
- [ ] Figures/tables present; every number matches `results/*.md` + H43 / `config_hash=99f9572bd2c5`
- [ ] Claim locks: Track B interface-only; +10pp reported; MAME not graded RQ1; no craft-as-method; DIAMBRA honesty
- [ ] Reproducibility appendix + solo contribution + AI disclosure (real identity)
- [ ] Submission PDF at `report/build/paper.pdf` (or path noted) rebuilt from the manual sources
- [ ] `report/REPORT_MANAGEMENT.md` R11/R12 checkboxes updated when this story Done

**Notes:** _(fill when Done)_

---

### US12 — Video + submit package

**Priority:** P3 · **Deps:** US11b · **Status:** Todo

**Story:** As a student, I submit the 5-minute video and runnable artifact by Dec 7.

**Acceptance criteria:**

- [ ] 3 min talk + 2 min demo (proxy compare + MAME clip)
- [ ] Package: PDF (US11b), repo URL/zip, video, repro notes
- [ ] README one-command TA path works on proxy profile

---

### US13 — Grading-ready branch (keep `main`)

**Priority:** P3 · **Deps:** US11b · **Status:** Todo

**Story:** As a student, I publish a clean branch TAs can grade from (results, PDF, clear run paths) while leaving `main` intact so the full research process stays transparent.

**Branch policy (non-negotiable):**
- Create a **new** branch (suggested name: `submit/grading` or `release/ta`) from a known good commit.
- **Do not** force-push, rewrite, or delete `main`. `main` remains the lab notebook (improve loop, hypotheses, agent drafts, WIP).
- Grading branch may drop or hide noisy WIP; it must still include scored `results/*.md`, frozen configs, and the TA proxy path.

**Acceptance criteria:**

- [ ] New branch exists and is pushed (or packaged) without altering `main` history
- [ ] Top-level README (or `GRADING.md`) with cold-start TA path: proxy Compose / `uv` smoke + one eval dry-run; pointer to `docs/REPRODUCIBILITY.md`
- [ ] Scored writeups present: `results/us9_track_a_holdout.md`, `results/us9b_mame_mirror.md`, `results/us10_track_b.md` (+ controllability note if claimed)
- [ ] Frozen Track A config + hash documented (`configs/track_a.toml`, `99f9572bd2c5` / H43)
- [ ] Submission PDF from US11b included (`report/build/paper.pdf`)
- [ ] No Capcom ROM / `roms/` / secrets; craft agents not presented as graded method
- [ ] Short “what to ignore on `main`” note for TAs (optional but preferred): research WIP vs this branch
- [ ] Link/branch name recorded in US12 package notes

**Notes:** _(fill when Done — branch name + tip commit)_

---

## Schedule (from plan)

| When | Stories |
| --- | --- |
| Nov 19–21 | US1–US3 |
| Nov 22–25 | US4–US7 (+ US4b bib in parallel) |
| Nov 26 | US8a |
| Nov 26–28 | US8b |
| Nov 28–Dec 1 | US9 |
| Dec 1 | US9b (MAME mirror) |
| Dec 1–3 | US10 |
| Dec 3–6 | US11 first PDF → **US11b** manual rewrite |
| Dec 6–7 | **US13** grading branch (parallel OK) |
| Dec 7 | US12 video + submit |

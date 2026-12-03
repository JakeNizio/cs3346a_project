---
name: SFIII Research Plan
overview: Lean dual-path science repo in project_full — proxy primary + MAME author/video; proposal-faithful Track A; Track B staged-skills ablation (not craft atomic); Docker Compose profiles; prioritized user-story backlog with acceptance criteria.
todos:
  - id: US1
    content: "US1: Seed lean project_full (copy/keep/cut list)"
    status: pending
  - id: US2
    content: "US2: Docker Compose profiles (proxy / sfiii / ollama)"
    status: pending
  - id: US3
    content: "US3: Freeze shared state + intent contracts"
    status: pending
  - id: US4
    content: "US4: ProxyEnv + stronger frozen P2 (AI-drafted rules, then locked)"
    status: pending
  - id: US4b
    content: "US4b: Starter related-work bib + expand to ≥8 citations (parallel)"
    status: completed
  - id: US5
    content: "US5: Locked Track A heuristic + plain System One"
    status: pending
  - id: US6
    content: "US6: Eval harness, metrics schema, test sequence"
    status: pending
  - id: US7
    content: "US7: Decision-log replay + TA fixtures"
    status: pending
  - id: US8a
    content: "US8a: Improve-loop repo prep (hypotheses.md + hold-out guard)"
    status: completed
  - id: US8b
    content: "US8b: Hands-on System One improve (dev seeds only) + freeze"
    status: completed
  - id: US9
    content: "US9: Scored Track A hold-out (≥50) proxy"
    status: completed
  - id: US9b
    content: "US9b: MAME mirror N≥20 (author/video; not RQ1)"
    status: completed
  - id: US10
    content: "US10: Track B staged-skills agent + ablation (frozen)"
    status: completed
  - id: US11
    content: "US11: IEEE report scaffold / first PDF"
    status: completed
  - id: US11b
    content: "US11b: Manual report rewrite from scratch"
    status: pending
  - id: US12
    content: "US12: Video + submit package"
    status: pending
  - id: US13
    content: "US13: Grading-ready branch (keep main)"
    status: pending
isProject: false
---

# System One vs SFIII — Lean Research Plan + Backlog

**Locked design:** dual path (**1A**), proposal-faithful main study + **staged-skills** Track B ablation (**2A**, redesigned — not freeze craft `atomic_macro`).  
**Instructor:** sign-off confirmed (proxy graded path; MAME OK for author/video; DIAMBRA not required).  
**Hardware:** RTX 5060 Ti 16 GB VRAM → full size ladder planned: `tev1:0.8b`, `tev1` (~4B), `nimble` (~9B; ~10 GB — fits). Load one model at a time for hold-out.  
**Deadline:** Dec 7 (firm Dec 9).  
**Primary claim:** under locked intent vocab / executor / knobs, does local System One beat a P1 heuristic on win rate / HP margin, and how does that change with model size?

Acceptance criteria below mean **protocol fidelity**, not “must beat +10pp.” Pass/fail of the success criterion is a reported result.

### Ablation in one paragraph (RQ3 / Track B)

**Ablation** = same eval, change one system, measure the delta. Track A = System One **flat** over shared `V` vs heuristic. Track B = System One **staged** (category→subset of same `V`). RQ3: does staging help on a matched move set — on **win rate and/or controllability**? Old craft atomic is PRIOR_LEARNINGS only. Track C (model picks category) = **Cut 2026-12-02** after US10 evidence.

**Author motivation (post-US8b, 2026-12-01):** Flat soft criteria on `tev1:0.8b` behaved like a **coupled attractor system**, not local if-then patches (`experiments/hypotheses.md` Model dynamics; H39↔H41 “no clean dial”). Wording changes reweight the whole menu and snap into discrete range scripts, so “clearer description → intended behavior” often fails. Track B tests whether **category → small menu ⊆ same `V`** shrinks competition at each decision so soft teaching is more aimable. Same moves; only choice structure changes. Null WR with clearer local edit response is still a valid RQ3 finding.

### Opponent intent: emergent (default)

**Do not** run a separate System One “classify opponent as rushing/zoning” loop in Track B v1. Situation comes from **state** (`range`, `opp_air`, HP, meter) → category → skill menu. Opponent style, if any, is **emergent** in skill histograms over a stage. Track C model-picks-category **Cut**; opponent-label soft bias also unrun.

---

## 1. What to remove, keep, consolidate

Experimentation stacked features without a freeze. `project_full` is a **lean science cut**, not a mirror of every Tuning artifact.

### Remove from the graded/runtime path (do not port as active code paths)

| Cut | Why |
| --- | --- |
| Live DIAMBRA runtime | Dead (auth/license). Keep one short status note only |
| Bulk `Tuning/runs/` | Huge, non-reproducible craft outputs |
| Open-ended Tuning chat loop as the research method | Replaced by §4 scientific loop |
| Opponent lore files as runtime deps (`Tuning/opponents/*.md`) | Optional appendix material only |
| `scripts/_probe_char_select.py` as a deliverable | Keep only if needed for MAME maintenance |
| Dual entry scripts with overlapping names | Consolidate to one eval CLI |
| Soft “keep iterating until Ken looks good” success metric | Replaced by locked Track A metrics |

### Keep (copy into `project_full`)

- `src/sfiii_agent_env/`, `src/executor/`, `src/agents/{heuristic,system_one}.py` only (plus new `staged_skills.py` later)
- `src/eval/`, `src/logging_util/`
- Core scripts (smoke / baseline / system_one / eval) — then rename/consolidate
- `pyproject.toml`, `uv.lock`, `Dockerfile`, `.gitignore`
- `proposal/`, short DIAMBRA→MAME status (`test/open_mame_status.md`)
- `notes/system_one_local_setup.md`, `notes/sfiii_inputs.md`, `notes/characters/ken.md`
- Condensed learnings: one `docs/PRIOR_LEARNINGS.md` distilled from `Tuning/LEARNINGS.md` (craft atomic lessons as text only)
- **Do not copy into graded runtime:** `atomic_macro.py`, `macro_micro.py`, `memory.py` (dead craft clutter) — extract any reusable executor macros into `executor/` / skill plans if needed

### Consolidate

| From | Into |
| --- | --- |
| `sfiii_smoke` / `proxy_smoke` / many one-offs | `scripts/run_episode.py --env {proxy,mame} --agent …` |
| `sfiii_eval_trials.py` + future compare | `scripts/run_eval.py --track {A,B} --env … --config …` |
| Scattered MatchConfig defaults | `configs/track_a.toml`, `configs/track_b.toml` |
| `notes/CONTEXT.md` + implementation_plan + project_log | `docs/ARCHITECTURE.md` + `docs/RESEARCH_PROTOCOL.md` (single source of truth) |
| macro_micro / craft atomic as “main” agents | Track A = plain System One; Track B = **new staged-skills agent**; craft agents **omitted** from graded tree (PRIOR_LEARNINGS text only) |
| Docker one-off + host uv | **Compose profiles** (§5) |

### ROM policy

- Allowed: copy `sfiii3n.zip` onto the machine / into a local `roms/` bind mount for author MAME profile
- Forbidden: commit the zip; bake into image layers; push to GitHub
- `.gitignore` must include `roms/`, `*.zip`, `sfiii3n.zip`

### Target tree

```text
project_full/
  src/
    proxy_env/           # NEW
    sfiii_agent_env/     # kept, slimmed docs
    executor/
    agents/              # heuristic, system_one, staged_skills (Track B)
    eval/
    logging_util/
  scripts/
    run_episode.py
    run_eval.py
    replay_decisions.py
  configs/
    track_a.toml
    track_b.toml
  experiments/
    PROTOCOL.md
    fixtures/            # small replay JSONL
  results/               # committed summaries only
  report/                # IEEE source
  video/
  docs/
    ARCHITECTURE.md
    RESEARCH_PROTOCOL.md
    REPRODUCIBILITY.md
    PRIOR_LEARNINGS.md
  docker-compose.yml
  Dockerfile
  Dockerfile.proxy       # slim, no MAME deps if useful
  roms/                  # local only, gitignored
  proposal/
```

---

## 2. Research questions and tracks (unchanged intent)

| ID | Question |
| --- | --- |
| **RQ1** | Under locked scaffolding and **shared move set `V`**, does System One beat the P1 heuristic on **stage win rate** (primary) and **mean HP margin** (secondary)? |
| **RQ2** | How does quality change across `tev1:0.8b` → `tev1` → `nimble`? |
| **RQ3** | Does a **staged (category→subset) interface** improve vs **flat choice over the same `V`** — on stage outcomes **and/or** soft-criteria controllability (smaller edit blast radius)? |
| **RQ4** | Do rankings hold on MAME vs proxy? |

### Claim language (transparency — locked)

- **Shared move set (locked):** All scored P1 agents — heuristic, Track A System One, Track B System One — execute from the **same frozen vocabulary `V`** (same executor macros). No agent gets secret extras.
- **RQ1:** Heuristic vs System One choosing from **flat `V`** (or a fixed alias of `V`) + frozen soft criteria. Attribute to **System One + frozen criteria**, not “the model alone.”
- **RQ3:** Track B vs Track A System One on **the same `V`** — only the *choice structure* changes (flat menu vs category→subset). Not “more moves.” Report paired Δ WR **and** (when claimed) edit/controllability evidence from the hyp log + staged improve notes.
- Soft criteria / code-derived categories are **declared scaffolding**.
- Env seed makes **proxy dynamics** reproducible; System One outputs may still vary — report as limitation unless decoding can be pinned.

### Why same moves (methodology)

Fair agent comparison requires a **matched action space**. Giving Track B jump-ins/shoryu the others lack makes wins uninterpretable. Hierarchy is still a real RQ: same skills, different decision interface — motivated by flat-menu **controllability** failure modes on tiny models (US8b), not by wanting a stronger move set.

| Track | Agent | Env | Role | Status |
| --- | --- | --- | --- | --- |
| **A** | heuristic vs System One, **flat choice over shared `V`** × sizes | Proxy graded; MAME mirror | Main paper (RQ1/RQ2) | **Required · Done** |
| **B** | System One, **category→subset of same `V`** (code-derived category) | Proxy (+ MAME clip) | Interface ablation (RQ3): WR + controllability | **Done 2026-12-02** (Δ WR 0pp; TB-C soft Prefer failed; menu MID-no-had anecdote) |
| **C** | Same as B, but **model picks category** | Proxy | Who chooses the bucket? | **Cut 2026-12-02** (see §Track C) |

Success criterion (reported, not AC): ≥+10pp win rate vs heuristic for at least one size.

### P2 = locked wall (not scored)

**P1** is the challenger we score (heuristic or System One). **P2** is a fixed opponent policy that does **not** change between conditions — a “wall” you throw every P1 at so comparisons are fair. On proxy, P2 is the deterministic scripted policy (§7). On MAME, P2 is the arcade CPU at locked difficulty. We never claim “we beat P2 cleverly” as the research result; we claim “P1_A vs P1_B against the same P2.”

### Specials vs supers (in `V`)

| Term | In `V` | Meter |
| --- | --- | --- |
| **Specials** | `hadouken`, `shoryu` (motion skills) | Not SA stocks; proxy may still gate simply |
| **Supers (SA)** | **Out of `V` for v1** (keep ≤12 skills; no sa1–sa3) | N/A |

Everyone shares the same specials in `V`; nobody gets exclusive SA access.

### How seeds affect interactions (explicit)

Dev `0–49` vs hold-out `1000–1049` are disjoint **episode IDs** (not “edits”).

**Proxy (fully under our control) — seed S on `reset` sets** (deterministic; **decorrelated** + **well-mixed** factors — do not drive everything from `S % 3`, and do not assign opening distance in `S // 27` blocks):

| Effect | How |
| --- | --- |
| Episode identity | Logged as `seed=S`; hold-out never reuses dev S |
| P2 throw-mix phase | `phase_throw = _mix(S, salt_throw) % 3` |
| P2 special cadence phase | `phase_special = _mix(S, salt_special) % N` |
| P2 hold length | `K_p2 = [4,6,8][_mix(S, salt_k) % 3]` — independent salt |
| Opening spacing | `open_dist = DIST_TABLE[_mix(S, salt_dist) % len(DIST_TABLE)]` |
| Opening side | `_mix(S, salt_side) % 2` |
| Timer start (optional) | `TIMER_TABLE[_mix(S, salt_timer) % len]` |
| Trajectory reproducibility | Same S + same **deterministic** P1 (heuristic) → identical path; System One may still vary (see transparency) |

Implementation: `src/proxy_env/seeds.py`. Goal: every 50-seed band (dev / hold-out) sees an approximately uniform mix of distances/sides — not stratified win-rate by band.

**Proxy — seed does *not* change (locked across the study):** P1 `intent_hold_k`, P1 intent vocab, heuristic constants, System One prompts/weights, P2 *rule table* (the if/else policy), damage formula, success criterion.

**Why seed may vary P2 `K_p2` but not P1 `intent_hold_k`:** P1’s K is a **method knob** — changing it mid-ladder changes the research condition. P2’s K is part of **episode diversity** of the wall; for a given S, heuristic and System One still face the identical P2.

**MAME — seed is weaker / partial:**

| Effect | How |
| --- | --- |
| Gymnasium `np_random` | Seeded on `reset` (wrappers / any numpy draws we add) |
| Arcade CPU | **Not fully controlled** by our seed; difficulty locked; treat MAME N as external validity with possible residual stochasticity |
| Character / stage setup | Locked Ken + difficulty; not seed-varied |

Methods must say: proxy tables are seed-reproducible; MAME tables are best-effort under locked difficulty.

### Generalization beyond fighters (report)

Yes — **Intro + Discussion**, not a separate experiment. Frame: game AI often needs **high-level decisions under uncertainty** with local/offline models; fighting games are a stress test (huge action space, partial observability, hard real-time). Claim transfer: intent/skill layers + local decision models for NPCs, directors, or tool-assisted designers **without** cloud APIs — with the caveat that proxy/MAME results do not automatically transfer to other genres. One short subsection is enough; do not expand scope into a second domain study.

### Shared vocabulary `V` (locked for all scored P1s)

Freeze a small set of named skills (example — finalize in US3/US5, keep ≤12):

`walk_in`, `retreat`, `block`, `st_mp`, `st_mk`, `cr_lk`, `jump_in_jmk`, `hadouken`, `shoryu`, `tick_throw`

- Every skill has one executor plan.
- Heuristic: rules → one skill in `V`.
- Track A System One: **one** choice question over **all legal skills in `V`** (filter only hard preconditions: e.g. no SA without meter — same filter for everyone).
- Track B System One: category → **subset of `V`** → pick one (subsets partition/cover `V`; no skills outside `V`).
- Temporary illegal options (e.g. none in v1 if no air-only skills beyond jump_in) dropped for **all** agents the same way.

proposal’s old six “intents” are narrative ancestors only; **scored path is shared `V` skills**.

### Track A — flat choice over `V`

```text
obs → compact_state → System One picks skill ∈ V_legal(state) → executor
```

### Track B — staged choice over same `V`

```text
obs → compact_state
    → category = f(state)
    → menu = MENU[category] ⊆ V   # ≤6, all members ∈ V
    → System One picks skill ∈ menu
    → executor
```

**v1 category derivation (no opponent classifier):**

Priority order (first match wins):

| Condition | Category |
| --- | --- |
| `opp_air` | `anti_air` |
| `own_hp` LOW / hp_danger | `defense` |
| range FAR | `far` |
| range MID | `mid` |
| range NEAR/THROW | `close` |

AA above defense so jump responses are not hard-locked when low HP.

**Frozen menus (US10; all ⊆ `V`):**

| Category | Skills |
| --- | --- |
| `anti_air` | `shoryu`, `block` |
| `defense` | `block`, `retreat` |
| `far` | `walk_in`, `hadouken`, `jump_in_jmk` |
| `mid` | `st_mk`, `cr_lk`, `hadouken`, `walk_in` |
| `close` | `cr_lk`, `tick_throw`, `st_mp`, `shoryu` |

**What we drop from craft atomic:** opponent labels, 29-tool menus with extras, saturation gates, rewrites.

**Why stage (controllability hypothesis):** On flat Track A, soft criteria change **relative pull** across the whole menu; the agent settles into **band attractors** (fragile equilibria). Same-band rivals and “win-skill” edits have huge blast radius; there is often **no continuous dial** between desired mixes (see hyp Model dynamics). Staging forces an earlier **job** choice so skill criteria compete inside a ≤6 menu — predicted to make teaching more local without adding moves or craft gates.

**Improve loop for Track B:** only category rules / criteria / which subset maps where — **not** adding moves outside `V`. Track A is frozen (H43); do not retune Track A soft text to “help” Track B.

### Track C design — model picks category (**Cut 2026-12-02**)

Same `V` and menus as Track B; System One also picks category. Was optional / cut-first; **now cut**.

**Decision (informed, post-US10):** Do not implement. Tentative “buckets had no effect” is too coarse — staging changed behaviour/compliance without moving WR. Better cut reasons from US10 evidence:

1. **Primary metric:** code-derived category→menu vs flat **Δ WR 0.0pp** CI [−16, +16]. If *correct* buckets don’t move stage WR, asking the tiny model to choose the bucket is unlikely to fix RQ3 WR.
2. **Soft controllability already failed under correct buckets:** Prefer ladder `TB-C1`–`C3` left `st_mk` at 0% on flat *and* staged. Track C adds a wrong-category failure mode; it does not address soft-text inertness inside the menu.
3. **Hard interface control already probed:** `TB-C4` (MID menu drop `hadouken`) shows menu membership controls the script at severe WR cost — C does not add that claim.
4. **Calendar:** Dec 4–6 = US11; firm Dec 9. Opportunity cost beats a third interface variant.

Write in Discussion only as “optional who-picks-category left unrun; evidence from B suggests low leverage.” Do not invent Track C results.

---

## 3. State fields — keep / remove / add

Goal: give the agent the best chance **without** pixels or leaky future info. Tiny models need **bucketed** text (`compact_state`), but the env should expose clean raw fields so proxy and MAME match.

### Keep (raw obs contract — both envs)

| Field | Why |
| --- | --- |
| `own_health`, `opp_health` | Core score / danger |
| `own_stun`, `opp_stun` | Pressure / stun threat |
| `own_super`, `own_super_count`, `own_super_max` | Meter / SA readiness |
| `timer` | Round urgency |
| `own_side`, `opp_side` | Facing |
| `own_x`, `opp_x`, `distance` | Range bands (critical) |
| `own_y`, `opp_y` | Derive air (anti-air / jump) |
| `own_wins`, `opp_wins` | Stage progress |
| `stage` | Logging only |

### Remove from policy inputs (may still exist in env/info)

| Field | Action |
| --- | --- |
| `frame` / pixels | Never in Track A policy |
| Character name strings in decision prompt | Lock Ken; do not distract tev1 |
| Per-opponent lore / Tuning notes | Not in obs |
| Raw exclusive tool histories inside env | Not required for staged-skills v1 |

### Add (both envs; proxy must simulate)

| Field | Spec | Why (best chance) |
| --- | --- | --- |
| `own_air`, `opp_air` | bool, derived from Y delta (≥16 like current code) **or** explicit proxy flag | Anti-air / no-throw-vs-air; already in `compact_state` but should be first-class |
| `round_active` | bool (health ≥ 0 both) | Avoid garbage intents between rounds |
| `meter_stock_ready` | bool | Clear SA signal for small models |
| `p2_intent` (proxy only, optional debug) | **Never** feed to P1 agent | Leak test only |

### Agent-facing `compact_state` (Track A — locked string schema)

Keep the proven bucketed form (raw ints collapse `tev1:0.8b`):

`range={THROW|NEAR|MID|FAR}; own_hp={LOW|MID|HIGH}; opp_hp=…; meter_ready={YES|NO}; hp_danger={YES|NO}; score={AHEAD|EVEN|BEHIND}; own_air=…; opp_air=…; timer=…; wins=W-L`

**Range semantics are locked; raw cutoffs may differ by env:**

| Locked (same everywhere) | Per-env (calibrate, then freeze) |
| --- | --- |
| Band **names** and meaning: THROW / NEAR / MID / FAR | Numeric thresholds on that env’s `distance` units |
| Same bands for heuristic, Track A, Track B on a given env | e.g. MAME may keep THROW≤55, NEAR≤80, FAR>140 (current world-x); proxy may use different ints if its space is scaled |

Calibrate proxy thresholds so bands *feel* like throw/poke/walk ranges, document both tables in config (`ranges.proxy` / `ranges.mame`), freeze before hold-out. Agents only see the **bucket**, so System One criteria stay portable (“only approach when FAR”) across envs.

---

## 4. How to seed and improve the agent (scientific loop)

Replace “play → vibe → patch → short eval” with a **dev / freeze / hold-out** protocol.

```mermaid
flowchart LR
  seed[Seed v0 prompts from heuristic bands]
  dev[Dev seeds 0-49 small N]
  hyp[One hypothesis change]
  gate[Gate check vs heuristic on dev]
  freeze[Freeze config commit hash]
  hold[Hold-out seeds 1000+]
  report[Write table once]
  seed --> dev --> hyp --> gate
  gate -->|fail or unclear| hyp
  gate -->|pass protocol| freeze --> hold --> report
```

### Rules

1. **Seed v0** from the heuristic’s decision surface: same range/HP/meter bands in `INTENT_CRITERIA` / `compact_state` — not from atomic gates.
2. **One change per iteration** (prompt wording OR criteria order OR single threshold) — never mix.
3. **Dev budget:** ≤15 stages per candidate on seeds `0–49` (proxy). Record hypothesis ID in `experiments/hypotheses.md`.
4. **Promotion gate:** candidate beats heuristic on **dev** by ≥5pp **or** shows clear HP-margin lift with non-collapsed intent histogram — then freeze.
5. **Hold-out:** only frozen configs run seeds `1000–1049` (≥50). **No edits** after freeze.
6. **Size ladder:** freeze prompts on `tev1:0.8b` first; larger models get the **same** criteria (no per-model retune) for RQ2 fairness.
7. **Track B staged skills:** build + improve under same rules; freeze menus/skill plans before hold-out. Do not resurrect craft gate forests.
8. **Failure analysis is science:** if hold-out fails +10pp, report it; optional one pre-registered follow-up (e.g. criteria order) with a new freeze id — not infinite craft.

### What “improve” is allowed to touch

| Allowed in Track A | Forbidden in Track A |
| --- | --- |
| Soft criteria text | Vocab gates that hide intents |
| Criteria order | Post-choice intent rewrites |
| compact_state labels (if versioned) | Expanding to staged-skills menus |
| Model name (ladder) | Editing heuristic mid-study |

| Allowed in Track B | Forbidden in Track B (v1) |
| --- | --- |
| Skill menu membership / plans | Opponent-intent classifier as required path |
| Soft skill criteria | Recent-tool saturation `vocab_off` gates |
| Code-derived category rules (versioned) | Flat 29-tool menu |

---

## 5. Metrics and statistics (locked)

### Design principle

Same hold-out seeds for every P1 → **paired** comparisons. Report **effects + 95% CIs**, not a p-value festival. Scientifically meaningful, course-scale.

### Pre-registered contrasts

| ID | Contrast | Primary number |
| --- | --- | --- |
| **RQ1** | `tev1:0.8b` (primary model) vs heuristic | Δ win rate (pp) + 95% CI; +10pp pass/fail |
| **RQ2** | `tev1:0.8b` → `tev1` → `nimble` (exploratory ladder) | Win rate + Wilson CI each; latency; no pairwise NHST |
| **RQ3** | Track B vs Track A at **same** model (`tev1:0.8b` primary) | Δ win rate + 95% CI (paired) |
| **RQ4** | Proxy vs MAME ranking of the same agents | Qualitative + small-N tables; no heavy tests |

`tev1` / `nimble` are **ladder / exploratory** for the +10pp claim — do not pick “best model” after seeing data for the success criterion.

### Locked suite (what goes in Results)

**Per agent / condition (N=50 proxy hold-out):**

| Metric | How to report |
| --- | --- |
| Stage win rate | Point estimate + **Wilson 95% CI** |
| Mean final HP margin (and mean round margin if logged) | Mean + **95% CI** (t-interval on stage-level margins; bootstrap OK if coded once) |
| Decision latency | **Median [IQR]**; mean optional footnote |
| Skill mix | Counts + dominant-skill share / entropy (collapse check) |

**Paired contrasts (same seeds):**

| Contrast | How to report |
| --- | --- |
| S1 − heuristic (RQ1) | Δ win rate (pp) with **paired bootstrap 95% CI** over the 50 seeds (resample seeds; for each seed use that seed’s win/loss for each agent) |
| Track B − Track A (RQ3) | Same paired Δ + bootstrap CI at `tev1:0.8b` |
| HP margin Δ | Mean difference + 95% CI (paired t or bootstrap on per-seed margins) |

**Practical threshold:** +10pp on **primary model `tev1:0.8b`** vs heuristic — pass/fail in abstract/results. Not a p-value.

**Latency:** table by model size; Discussion = accuracy vs real-time local game AI (no significance tests).

### Explicitly out of scope

- Independent two-proportion z-tests (wrong for paired seeds)
- Testing every model vs heuristic for “significance”
- ANOVA / multiple-comparison correction mazes
- Special-success as a formal endpoint
- Treating CI non-overlap alone as proof without stating uncertainty limits

### Uncertainty honesty (Methods one-liner)

Wilson/bootstrap CIs reflect **stage sampling** variability. Local System One may still vary across re-runs; default = **one** pass per condition. If time: second pass on `tev1:0.8b` only as sensitivity (report, don’t cherry-pick).

### Metrics plumbing (eval JSON)

- Per trial: seed, win/loss, HP margins, latency stats, skill counts  
- Aggregate: win rate + Wilson CI; margin mean + CI; latency median/IQR; paired Δ tables for RQ1/RQ3  
- Metadata: config_hash, git_commit, env, model, range-threshold id, `n_stages`

### Test sequence (exact order)

1. **Unit/smoke:** proxy reset/step deterministic; heuristic one stage; System One one stage with Ollama  
2. **Sanity N=5** proxy: heuristic + tev1:0.8b (dev seeds) — plumbing only  
3. **Dev ladder** (seeds 0–49, N≤15): iterate plain System One per §4  
4. **Freeze** Track A configs (`configs/track_a.toml` + commit)  
5. **Hold-out Track A proxy** N≥50 seeds `1000–1049`: heuristic → tev1:0.8b → tev1 → nimble (16 GB: full ladder; unload between models)  
6. **MAME mirror** same configs; **target N≥20** stages per key challenger (document if less); not the main table  
7. **Replay fixtures** from one frozen proxy heuristic (or decisions) run for TAs  
8. **Track B** vs Track A S1 on same `V` — separate table + Wilson CIs  
9. **Figures** from `results/` only after hold-out  

Never interleave Tuning patches between steps 5–8.

---

## 6. Environment setup — Docker Compose profiles

Yes: one `docker-compose.yml` with profiles.

| Profile | Services | Purpose |
| --- | --- | --- |
| `proxy` | `proxy-agent` (slim Python image) | TA default; no ROM; headless eval |
| `ollama` | `ollama` (+ volume for models) | Shared by proxy/sfiii when live System One needed |
| `sfiii` | `sfiii-agent` (current Dockerfile + X11/Xvfb) | Author MAME; bind-mount `./roms:/roms:ro` |

Example shape:

```yaml
# conceptual — implement in US2
services:
  ollama:
    profiles: ["ollama", "proxy", "sfiii"]
    image: ollama/ollama
    volumes: [ollama_data:/root/.ollama]
    ports: ["11434:11434"]
  proxy-agent:
    profiles: ["proxy"]
    build: { dockerfile: Dockerfile.proxy }
    depends_on: [ollama]
    environment: [OLLAMA_HOST=http://ollama:11434]
    volumes: [.:/app, ./results:/app/results]
  sfiii-agent:
    profiles: ["sfiii"]
    build: { dockerfile: Dockerfile }
    depends_on: [ollama]
    volumes: [.:/app, ./roms:/roms:ro, /tmp/.X11-unix:/tmp/.X11-unix]
    environment: [SFIII_ROMS=/roms, DISPLAY]
```

Usage:

```bash
docker compose --profile proxy run --rm proxy-agent \
  python scripts/run_eval.py --track A --env proxy --config configs/track_a.toml

docker compose --profile sfiii run --rm sfiii-agent \
  python scripts/run_eval.py --track A --env mame --config configs/track_a.toml
```

Host `uv` remains supported for fast iteration; Compose is the **documented TA/repro path**.

Copy ROM locally: `mkdir -p roms && cp /path/to/sfiii3n.zip roms/` (gitignored). Verify SHA256 `7239b5eb005488db22ace477501c574e9420c0ab70aeeb0795dfeb474284d416`.

---

## 7. Locked P2 scripted policy (proxy) — slightly stronger wall

P2 is the **wall**, not the scored baseline. Must be deterministic given seed + step. **Not** a live System One opponent (that would confound RQ1).

### How we make P2 stronger without much complexity

1. **AI-draft, human-freeze:** use an LLM once to propose a compact rule table (anti-air, punish whiff, meter use, low-HP threatened block, mid poke, throw mix) → rewrite as pure Python → **freeze** in `docs/P2_POLICY.md` + code. No online AI for P2 during scored runs.
2. Stay in the **same 6-intent + executor** space as Track A (fair physics timescale).
3. Target: P2 should beat a **random / noop** P1 easily and give the Track A heuristic a non-trivial fight (heuristic win rate not ≈100% on proxy). Tune on **dev seeds only**, then freeze before hold-out.
4. This also hardens RQ1/RQ3: gaps are less likely to be “P2 was a punching bag.”

### Design

- Same intent vocabulary + **same executor** as P1 — P2 uses holds (`K_p2` seed-selected from `{4,6,8}`)
- P1 `intent_hold_k` locked in `track_a.toml`
- Pure function of public state + seed-derived phases (no live coin-flips)

### Concrete v1 skeleton (refine via AI-draft → freeze; document final in `docs/P2_POLICY.md`)

```text
every P2 decision tick:
  if not round_active: no-op
  threatened = (distance <= NEAR)

  if opp_air and distance <= NEAR:
      special (DP-like) if allowed else attack          # anti-air priority
  elif own_health < LOW and threatened:
      block                                             # only while threatened
  elif own_health < LOW and distance > FAR:
      approach
  elif distance > FAR:
      approach
  elif distance > NEAR:
      attack                                            # mid poke pressure
  elif distance <= THROW:
      throw every 3rd tick else attack                  # phase from seed
  else:
      attack

  # overlays (still deterministic):
  if meter ready and distance <= NEAR and not opp_air and not (low and threatened):
      special                                           # meter punish / pressure
  # optional light “whiff punish”: if P1 just finished a long special commit and distance NEAR → attack
```

**Low-HP:** block only when low **and** threatened; otherwise still contest.

Proxy physics: distance from approach/retreat; band damage; block reduces damage; specials meter-gated; keep formulas simple and frozen.

### How proxy interaction rules are decided

They are **authored and frozen**, not extracted from Capcom frame data.

1. **Start from shared abstractions** already in the project: range bands, HP, meter, air flag, skill commitments (`V`), hold K.  
2. **Write a tiny resolution table** (who takes damage when): e.g. attack vs block in-range → chip/reduced; attack vs non-block in-range → hit; shoryu vs air → anti-air; throw vs grounded close → throw; fireball vs approach on timer/range → hit.  
3. **Optional AI draft** of that table for coverage — then **human edits** and freezes numbers in `docs/PROXY_PHYSICS.md` + code.  
4. **Calibrate on dev seeds only** so heuristic vs P2 isn’t trivial; do **not** retune proxy physics after Track A freeze.  
5. **Never claim** the table equals 3s frame data.

### What can transfer to ROM / what cannot

| Can transfer (hypothesis) | Cannot transfer |
| --- | --- |
| Decision stack: state → skill ∈ `V` → executor | Exact damage, advantage, whiff punish timing |
| Relative ranking of agents under locked protocol | “This hadouken is -5 on block” |
| Whether staged vs flat choice helps small models (WR and/or soft-teach controllability) | Combo routes, hitbox-specific tech |
| Latency / size ladder trends (maybe) | Arcade CPU behavior details |

**RQ4 is the transfer check:** run the **same agents/configs** on MAME. If rankings agree, the *decision-layer* finding is more credible. If they disagree, say so — proxy was a reproducible lab, not a physics twin. Transfer is **structural**, not pixel/frame fidelity.

### Link to critique #3 (resolved by shared `V`)

Stronger P2 helps all tracks. Heuristic asymmetry from “extra moves” is **removed**: heuristic uses the same `V`. RQ3 is pure interface (flat vs staged) on identical skills.

---

## 8. Locked P1 heuristic (scored baseline)

Rewrite heuristic to emit **skills ∈ `V`**, not a poorer move set. Same range/HP logic, mapped onto shared skills, e.g.:

```text
NEAR=80, FAR=140, THROW=55, LOW_HEALTH=50

if between-round: walk_in (executor no-ops)
if own_hp < LOW:
  THROW → tick_throw; FAR → retreat; else st_mp / cr_lk
elif meter/special ready and distance ≤ NEAR: hadouken or shoryu per rules
elif distance ≤ THROW: tick_throw
elif distance > FAR: walk_in
elif distance > NEAR: walk_in or st_mk
else: st_mp
```

Freeze in `configs/track_a.toml`. Do **not** change heuristic after Track A freeze. System One may still prefer `block` / `jump_in_jmk` more often — that’s policy, not missing buttons.

---

## 9. Prioritized user-story backlog

Dependencies flow downward. Agents should pick the highest priority story whose deps are Done.

### P0 — Foundation

#### US1 — Seed lean `project_full`
**Priority:** P0  
**Deps:** none  
**Story:** As a researcher, I have a clean repo cut from the testbed so science work is not buried in Tuning craft.  
**AC:**
- [ ] Listed keep files copied; cut list absent from runtime
- [ ] `roms/` gitignored; ROM may exist locally untracked
- [ ] Scaffold dirs: `configs/`, `experiments/`, `results/`, `report/`, `docs/`, `video/`
- [ ] Root README describes proxy-first + MAME optional
- [ ] `uv sync` succeeds on Python 3.12

#### US2 — Docker Compose profiles
**Priority:** P0  
**Deps:** US1  
**Story:** As a TA or author, I can run proxy or SFIII via compose profiles without baking the ROM.  
**AC:**
- [ ] `docker-compose.yml` with `proxy`, `sfiii`, `ollama` profiles
- [ ] `proxy` profile runs headless smoke without ROM
- [ ] `sfiii` profile mounts `./roms:ro` and refuses start with clear error if zip missing/checksum fail
- [ ] Docs show both compose and host `uv` commands
- [ ] No ROM in image layers

#### US3 — Freeze shared state + intent contracts
**Priority:** P0  
**Deps:** US1  
**Story:** As an experimenter, proxy and MAME expose one obs/intent contract so agents are env-agnostic.  
**AC:**
- [ ] Documented obs schema (§3) in `docs/ARCHITECTURE.md`
- [ ] Shared skill vocabulary `V` locked in config; Track A = flat over `V`
- [ ] `compact_state` schema versioned (e.g. `v1`)
- [ ] Shared `MatchConfig` / toml fields: difficulty, `intent_hold_k`, seeds, model, env
- [ ] Unit test: proxy sample obs keys ⊇ MAME policy keys (or fixture equality)

### P1 — Runnable science surface

#### US4 — ProxyEnv + stronger frozen P2
**Priority:** P1  
**Deps:** US3  
**Story:** As a researcher, I have a ROM-free proxy with a slightly stronger deterministic P2 wall (AI-drafted rules, then frozen).  
**AC:**
- [ ] `src/proxy_env/` Gymnasium env; stage = first to 2 round wins
- [ ] P2 policy documented in `docs/P2_POLICY.md`; AI used only to draft, not at eval time
- [ ] Deterministic for fixed seed; decorrelated seed factors (§ seeds table)
- [ ] Dev check: heuristic win rate vs P2 is not trivially ≈100% (record in hypotheses/notes)
- [ ] `run_episode.py --env proxy --agent heuristic` completes one stage
- [ ] Same seed → same trajectory hash for heuristic P1

#### US4b — Related work starter → bibliography
**Priority:** P1 (parallel with US4–US8b)  
**Deps:** US1  
**Status:** Done (2026-12-03)  
**Story:** As a student, I have a citation base so Background is not written last.  
**AC:**
- [x] `report/references/starter.md` (or BibTeX) contains the starter list below (≥8 seeds)
- [x] Expand to ≥8 formatted IEEE refs used in the paper by US11
- [x] Cite DIAMBRA→MAME pivot and System One/Ollama decision-model docs honestly

#### US5 — Locked shared `V` + Track A agents
**Priority:** P1  
**Deps:** US3, US4  
**Story:** As a researcher, heuristic and System One share one frozen skill vocabulary and executor.  
**AC:**
- [ ] `V` documented and loaded from config; heuristic maps state → skill ∈ `V`
- [ ] Track A System One: flat choice over `V_legal(state)` (no gates/rewrites)
- [ ] Ollama `/v1/systemone` with configurable model name
- [ ] No skill available to Track B that Track A/heuristic cannot execute
- [ ] Decision JSONL written per episode

#### US6 — Eval harness, metrics, test sequence CLI
**Priority:** P1  
**Deps:** US4, US5  
**Status:** Done (2026-11-22) — see `PROJECT_MANAGEMENT.md`  
**Story:** As a researcher, one CLI runs the protocol metrics and refuses ambiguous runs.  
**AC:**
- [x] `run_eval.py` writes trial + aggregate JSON with §5 metric schema
- [x] Flags: `--track`, `--env`, `--config`, `--seeds`, `--n`, `--agent`, `--model`
- [x] Aggregate includes win rate, HP margins, latency, specials, intent_counts, config_hash, git commit
- [x] `experiments/PROTOCOL.md` encodes the §5 sequence
- [x] Command dry-run prints plan (N, seeds, agent) without executing if `--dry-run`

#### US7 — Replay + TA fixtures
**Priority:** P1  
**Deps:** US6  
**Story:** As a TA on a weak machine, I can reproduce aggregate metrics without live Ollama.  
**AC:**
- [x] `replay_decisions.py` consumes fixture JSONL + config
- [x] At least one committed fixture under `experiments/fixtures/`
- [x] Replay aggregate matches frozen summary within tolerance (document tolerance)
- [x] `docs/REPRODUCIBILITY.md` lists Path A (live) and Path B (replay)

### P2 — Improve then score

#### US8a — Improve-loop repo prep
**Priority:** P2  
**Deps:** US6  
**Story:** As a researcher, the repo is ready for a scientific improve loop before I touch System One criteria.  
**Status:** **Done** (2026-11-26)  
**AC:**
- [x] `experiments/hypotheses.md` template (id, change, N, seeds, result, promote y/n) + allowed-change note
- [x] Dev seeds fixed `0–49`; scripts warn/refuse hold-out seeds in improve mode unless explicit hold-out flag
- [x] PROTOCOL docs point at hyp log and US8a→US8b split
- [x] Stale setup note points at live `system_one.py` / locked `V`

#### US8b — Hands-on System One improve (dev only)
**Priority:** P2  
**Deps:** US8a  
**Status:** **Done** (2026-11-26) — frozen on **H43** (`config_hash=99f9572bd2c5`, freeze commit `875cb42`)  
**Story:** As a researcher, I improve plain System One with hypotheses and small N, without contaminating hold-out.  
**AC:**
- [x] Baseline logged; each iteration = one allowed Track A change; N≤15 on `0–49`
- [x] Promotion recorded with config hash (+ commit) before any hold-out
- [x] No staged-skills / menu / physics / heuristic edits credited as Track A improve
- [x] Freeze announced when promoting to US9

#### US9 — Scored Track A hold-out
**Priority:** P2 · **Status:** Done (2026-11-26)  
**Deps:** US6, US7, US8b (freeze done)  
**Story:** As a researcher, I obtain the paper’s main table under locked settings.  
**AC:**
- [x] ≥50 stages per challenger on proxy hold-out seeds `1000–1049`
- [x] Challengers: heuristic, tev1:0.8b, tev1, nimble (unload between loads)
- [x] Per-agent: win rate + Wilson 95% CI; HP margin mean + 95% CI; latency median [IQR]
- [x] Paired Δ (`tev1:0.8b` − heuristic) with bootstrap 95% CI; +10pp pass/fail on **0.8b only**
- [x] MAME mirror ≥20 per key agent or documented shortfall → **US9b**
- [x] Config hashes match freeze record

**Notes:** Table `results/us9_track_a_holdout.md`. RQ1: `tev1:0.8b` − heuristic **+28pp** (CI [+14, +42]) — **PASS**. MAME → **US9b**.

#### US9b — MAME mirror (author / video)
**Priority:** P2 · **Status:** Done (2026-12-01)  
**Deps:** US9  
**Story:** As a researcher, I have a real-SFIII sanity/video mirror without treating it as graded RQ1.  
**AC:**
- [x] Docker `record-smoke` writes `video/*.mp4`
- [x] N≥20 heuristic + `tev1:0.8b` seeds `1000–1019` (`--p2 wall`)
- [x] Table + paired Δ: `results/us9b_mame_mirror.md` / `results/us9b_mame_paired.json`; holdout MAME section updated
- [x] Short throttled US12 clip path under `video/`
- [x] No Track A criteria/physics retune from MAME (proxy remains graded)

**Notes:** Heuristic WR 0.15 · `tev1:0.8b` 0.20 · paired +5pp CI [−10, +20] (not RQ1).

#### US10 — Track B staged-skills ablation
**Priority:** P2  
**Deps:** US6; after US9 freeze (H43 locked)  
**Status:** Done (2026-12-02) — paired Δ WR 0.0pp CI [−16, +16]; see `results/us10_track_b.md`.  
**Story:** As a researcher, I test whether staging the same `V` makes tiny System One **more controllable** (and possibly stronger) than flat choice — RQ3, not RQ1.  
**Motivation:** US8b flat-menu improve showed coupled attractors / no clean soft dial (`experiments/hypotheses.md`).  
**AC:**
- [x] `staged_skills` agent: category → menu ⊆ **same `V`** → pick skill
- [x] Primary contrast: Track B vs Track A at `tev1:0.8b`, same `V`, paired Δ + bootstrap 95% CI
- [x] Methods/Discussion state: matched action space; ablation is choice structure only; cite flat-menu controllability failure as motivation
- [x] Config frozen (commit + `track_b.toml`); category/skill histograms logged
- [x] Optional secondary: one documented teach package (e.g. AA) comparing edit locality flat vs staged — or honest “WR-only” if calendar forces
- [x] No craft agents in graded tree; PRIOR_LEARNINGS text only; no Track A soft-text retune
- [x] Suitable short clip path documented for video

### P3 — Deliverables

#### US11 — IEEE report (agent scaffold / first PDF)
**Priority:** P3  
**Deps:** US9 (US10 if claiming ablation)  
**Status:** Done (2026-12-03)  
**Story:** As a student, I produce a rubric-shaped first IEEE PDF (agent-assisted scaffold).  
**Report backlog:** [`../report/REPORT_MANAGEMENT.md`](../report/REPORT_MANAGEMENT.md) (R0–R10 Done; R11/R12 via **US11b**).  
**AC:**
- [x] Sections: abstract, intro, related work, methods, results, conclusions
- [x] ≥4 pages + 1–2 refs; IEEE template
- [x] Figures: architecture, Track A win-rate, size-ladder table
- [x] Reproducibility appendix + solo contribution + AI disclosure
- [x] Related work ≥8 citations
- [ ] `report/REPORT_MANAGEMENT.md` R12 Done — deferred to **US11b**

#### US11b — Manual report rewrite from scratch
**Priority:** P3  
**Deps:** US11 (first PDF + `report/DRAFT_NOTES.md`)  
**Story:** As a student, I write the submission IEEE PDF myself from scratch with my fixes — not an agent patch on the draft.  
**AC:**
- [ ] Substantially rewritten body in operator voice; `DRAFT_NOTES.md` applied
- [ ] Numbers match `results/*.md`; claim locks held
- [ ] Rebuilt `report/build/paper.pdf`; R11/R12 updated

#### US12 — Video + submit package
**Priority:** P3  
**Deps:** US11b  
**Story:** As a student, I submit the 5-minute video and runnable artifact by Dec 7.  
**AC:**
- [ ] 3 min talk + 2 min demo (proxy compare + MAME clip)
- [ ] Package: PDF, repo URL/zip, video, repro notes
- [ ] README one-command TA path works on proxy profile

#### US13 — Grading-ready branch (keep `main`)
**Priority:** P3  
**Deps:** US11b  
**Story:** As a student, I publish a clean TA grading branch with results and clear run paths while leaving `main` as the transparent research history.  
**AC:**
- [ ] New branch (e.g. `submit/grading`); `main` not rewritten/deleted
- [ ] Grading README / cold proxy path; scored `results/` + frozen hash; US11b PDF; no ROM/secrets

---

## 10. Report map (condensed)

**Full length, page budget, authority stack, and claim discipline:** [`REPORT_PLAN.md`](REPORT_PLAN.md) (US11 writing guide). Condensed rubric→content map below.

| Rubric | Plan coverage |
| --- | --- |
| Abstract (5) | RQ1 result + envs + Track B as **interface** ablation; no overclaim |
| Intro (10) | Intents vs buttons; local SLM; contributions; humble generalization |
| Related work (15) | Starter list below + US4b expansion |
| Methods (30) | Contracts, proxy limits, MAME pivot, tracks, protocol, P2, scaffolding disclosure, model stochasticity |
| Results (20) | Wilson CIs; paired Δ for RQ1/RQ3; HP CIs; latency median/IQR; MAME caveat |
| Conclusions (5) | RQ answers; local game-AI latency tradeoff |
| Contribution (5) | Solo labour appendix |
| Bonus | Replay fixtures + compose profiles |

### Starter related work (US4b seeds — expand, don’t stop here)

| Cluster | Seed sources |
| --- | --- |
| Fighting-game / hierarchical AI | Neufeld et al., HTN Fighter (FightingICE / HTN planning, CEEC 2017) |
| Fighting RL platforms | Palmas et al., DIAMBRA Arena (arXiv:2210.10595); note our DIAMBRA→open MAME pivot |
| LLM / VLM fight benchmarks | LM Fight Arena (Mortal Kombat II, arXiv:2510.08928); llm-colosseum (SFIII + LLMs, GitHub OpenGenerativeAI) |
| Hierarchical LLM + skills | Hierarchical Control in Multi-Agent Games: LLM planning + RL skills (arXiv:2606.20014) — cite as adjacent hierarchy pattern |
| Local decision models | Ollama System One / decision-model docs; tev1 & nimble model cards; system-one.dev NPC action demo |
| Eval methodology | Win rate + remaining health margins (as in LM Fight Arena); Gymnasium-style locked configs / seeds |

Also cite: proposal-era Gymnasium/ALE-style “locked eval” norms briefly; FootsiesGym / FightingICE only if space.

---

## 11. Schedule vs backlog

| When | Stories |
| --- | --- |
| Nov 19–21 | US1–US3 |
| Nov 22–25 | US4–US7 (+ US4b bib in parallel) |
| Nov 26 | US8a |
| Nov 26–28 | US8b |
| Nov 28–Dec 1 | US9 |
| Dec 1 | US9b (MAME mirror) |
| Dec 1–3 | US10 |
| Dec 3–6 | US11 first PDF → US11b manual rewrite |
| Dec 6–7 | US13 grading branch (parallel OK) |
| Dec 7 | US12 |

**Cut order if behind:** Track C (model-picks-category) — **already cut 2026-12-02** → shorter Track B N → MAME N reduction (keep proxy ≥50 Track A) → never cut US4–US7 or Track A hold-out.

---

## 12. First execution slice (when you approve)

1. US1 seed lean `project_full`  
2. US3 contract docs + toml stubs  
3. US2 compose profiles  
4. US4 ProxyEnv + P2  

US8b freeze Done (H43, 2026-11-26). US9 / US9b / US10 Done (2026-12-02). Track C **Cut**. Next = **US11b** (manual PDF) → US12 / US13; no Tuning-style retune after freeze. `main` stays research-transparent.

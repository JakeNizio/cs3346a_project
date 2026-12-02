# US10 — Track B staged-skills ablation (RQ3)

**Date:** 2026-12-02  
**Primary claim:** interface effect only — **same H43 soft text** as Track A; only choice structure + frozen menus change.  
**Freeze:** author-trimmed menus in `configs/track_b.toml` · shared MatchConfig `config_hash=99f9572bd2c5` (same V / bands / HP as Track A)  
**Dev sanity:** seeds `0–14` (N=15) → WR 0.80 · `results/runs/us10_dev_staged_0_14/`  
**Hold-out:** seeds `1000–1049` (N=50) · `--hold-out`  
**Env:** proxy · model `tev1:0.8b`  
**Contrast:** Track B `staged_skills` vs Track A flat `system_one` (US9 dump)

Paired JSON: `results/us10_paired.json`.  
Raw hold-out dump: `results/runs/us10_staged_tev1_0.8b_1000_1049/`.

**Menus (frozen):**

| Category | Skills |
| --- | --- |
| `anti_air` | `shoryu`, `block` |
| `defense` | `block`, `retreat` |
| `far` | `walk_in`, `hadouken`, `jump_in_jmk` |
| `mid` | `st_mk`, `cr_lk`, `hadouken`, `walk_in` |
| `close` | `cr_lk`, `tick_throw`, `st_mp`, `shoryu` |

Draft plan menus had `st_mp` in AA and `cr_lk` in defense; author trimmed those as interface definition (not a soft-text edit). An earlier hold-out on draft menus is superseded by this freeze.

## Methods (interface ablation)

- **Matched action space:** both challengers execute from the **same frozen skill vocab `V`**.
- **Ablation:** Track A = flat choice over `V`; Track B = code-derived **category → menu ⊆ V** → pick.
- **Soft text:** Track B reuses Track A **H43** criteria/instructions on the smaller menu. **No** Track A soft-text retune.
- **Category (v1):** `opp_air` → `anti_air`; else LOW own HP → `defense`; else FAR / MID / close.
- **Motivation:** US8b flat-menu soft teaching acted like coupled attractors (`experiments/hypotheses.md`). RQ3 asks whether staging changes outcomes and/or controllability; this table is the **outcome / interface** half.

## Dev sanity (pre-freeze)

| Run | Seeds | WR | Notes |
| --- | --- | ---: | --- |
| **Frozen: defense-first + trimmed menus** | `0–14` | **0.80** | `us10_dev_staged_0_14` — promote |
| FAR before defense | `0–14` | 0.53 | walk_in spam / long games — reject |
| FAR+MID before defense | `0–14` | 0.67 | defense almost unused — reject |
| Defense = low+threatened (≤NEAR) | `0–14` | 0.73 | close to freeze WR — not taken |
| Block on every menu | `0–14` | 0.73 | slight WR drop vs freeze — reject |

Not hard-locked when low HP: `opp_air` still wins over defense.

## Primary contrast (hold-out RQ3)

| Challenger | WR | Wilson 95% CI | HP margin mean [95% CI] | Latency median [IQR] ms |
| --- | ---: | --- | --- | --- |
| Track A flat (`tev1:0.8b`, US9) | 0.62 | [0.482, 0.741] | +8.34 [−0.90, 17.58] | 41.2 [40.8, 41.6] |
| Track B staged (`tev1:0.8b`) | 0.62 | [0.482, 0.741] | +14.42 [+5.04, 23.80] | 22.0 [21.5, 24.0] |

### Paired Δ (Track B − Track A; same seeds; bootstrap 10k)

| Contrast | Δ WR (pp) | Bootstrap 95% CI | HP Δ mean [95% CI] |
| --- | ---: | --- | --- |
| **staged − flat (`tev1:0.8b`)** | **0.0** | **[−16.0, +16.0]** | +6.1 [−3.7, +15.9] |

```bash
uv run python scripts/paired_holdout.py \
  --treatment results/runs/us10_staged_tev1_0.8b_1000_1049 \
  --control results/runs/us9_tev1_0.8b_1000_1049 \
  --label 'Track B staged − Track A flat (tev1:0.8b)'
```

## Similarities vs differences (hold-out)

Machine-readable companion: `results/us10_behaviour_compare.json`  
(Job labels = Track B category rules applied **retrospectively** to both agents’ decisions.)

### Similarities

| What | Flat (Track A) | Staged (Track B) |
| --- | ---: | ---: |
| Stage WR | **0.62** (31/50) | **0.62** (31/50) |
| Paired Δ WR | — | **0.0pp** CI [−16, +16] |
| Model / soft text / `V` | H43 · `tev1:0.8b` · same `V` | same |
| Anti-air when `opp_air` | **100%** `shoryu` (152/152) | **100%** `shoryu` (210/210) |
| MID job attractor | **100%** `hadouken` | **100%** `hadouken` |
| Dead skills (0 uses) | `st_mk`, `cr_lk`, `jump_in_jmk` | same three |
| Decisions / stage | ~17.7 | ~16.7 |

Same headline WR does **not** mean identical games: only **32/50** seeds share the same win/loss; each side uniquely wins **9** seeds.

### Differences (scoreboard + mix)

| What | Flat | Staged | Δ (staged − flat) |
| --- | ---: | ---: | ---: |
| Mean HP margin | +8.34 | +14.42 | **~+6.1** (CI includes 0) |
| `walk_in` share | 19.5% | 5.7% | **−13.7pp** |
| `st_mp` share | 19.9% | 8.0% | **−11.9pp** |
| `block` share | 12.3% | 20.9% | **+8.6pp** |
| `tick_throw` share | 6.4% | 13.0% | **+6.6pp** |
| `shoryu` share | 19.0% | 25.1% | **+6.1pp** |
| `hadouken` share | 21.2% | 26.4% | **+5.3pp** |

**State occupancy** (derived categories) also diverges because fights play out differently: flat spends more time in `defense`/`close`; staged more in `anti_air`/`mid`.

## Behavioural analysis — “follows suggested jobs?”

**Hypothesis:** staging makes the agent follow the suggested job behaviours more closely than flat choice, even with identical soft text.

**How we measured:** for every decision, derive the Track B category from state (`opp_air` → AA; else LOW HP → defense; else FAR/MID/close). Ask whether the chosen skill sits in that category’s **frozen menu**. For staged this is **1.0 by construction** (the agent cannot leave the menu). For flat it is the informative rate: *would this pick have been legal under the staged job?*

### Job-menu compliance (retrospective)

| Derived job | Flat in-menu rate | Staged in-menu rate |
| --- | ---: | ---: |
| `anti_air` | 1.000 | 1.000 |
| `mid` | 1.000 | 1.000 |
| `far` | 1.000 | 1.000 |
| `close` | 1.000 | 1.000 |
| **`defense` (LOW HP, grounded)** | **0.420** | **1.000** |
| **Overall** | **0.807** | **1.000** |

Support for the hypothesis is **concentrated in defense**: when low HP, flat still often picks offense/approach (`walk_in` 111, `hadouken` 32, `st_mp` 24) instead of `block`/`retreat`. Staged is forced onto the defense menu (`block` 175, `retreat` 6). That lines up with staged’s higher mean HP margin at the same WR — more “when hurt, guard” behaviour.

### Within-job scripts (same soft text)

| Job | Flat mix | Staged mix | Read |
| --- | --- | --- | --- |
| AA | mono `shoryu` | mono `shoryu` | Both already obey AA soft advice; staging adds no AA rate lift here |
| MID | mono `hadouken` | mono `hadouken` | Same MID attractor |
| FAR | mono `walk_in` | `walk_in` + `hadouken` | Staging **opens** distance offense inside the FAR job (flat never fireballs at FAR in this dump) |
| close | jab-led (`st_mp` > grab) | grab-led (`tick_throw` > `st_mp`) | Same menu, different pull — staging changes close economy |
| defense | mixed / often off-job | almost pure `block` | Clearest “follow the job” effect |

### Bottom line on the hypothesis

- **Yes, partially.** Staging enforces job-appropriate skills where flat most often violates the suggested defence behaviour under identical English.
- **Not “more obedient everywhere.”** On AA and MID, flat was already a hard attractor that matched the staged menus; compliance was already ~100%.
- **Behaviour ≠ WR.** Closer job-following changed the *script* (less walk-in spam, more block/AA/grab/fireball share, better HP point estimate) without moving hold-out WR.
- **Caveat:** staged 100% menu compliance is structural. The scientific contrast is flat’s **off-job** rate under the same labels — especially defense at **58% off-menu**.

## Discussion

Null **Δ WR** under matched soft text — staging alone did not improve stage outcomes vs flat on this hold-out. Valid RQ3 interface finding. Descriptive analysis supports a weaker but real claim: **staging changes which soft-criteria jobs the tiny model can actually obey**, chiefly by removing off-job options when low HP, and by reshaping FAR/close mixes.

**Optional secondary (controllability):** see `results/us10_controllability_st_mk.md` + hyp `TB-C1`–`TB-C4`. Soft Prefer ladder (C1–C3) left `st_mk` at 0% on flat and staged. Menu anecdote (C4): drop MID `hadouken` (kept on FAR) woke `cr_lk`/`st_mk` but WR 0.80→0.27. H43 soft text and freeze menus restored after probes.

## Track C cut (2026-12-02)

**Decision:** do **not** run Track C (model picks category). RQ3 closes on Track B + controllability anecdotes.

**Not** “choosing buckets had no effect.” Staging *did* change job compliance and skill mixes; it did **not** move hold-out WR.

**Why cut anyway (evidence-ranked):**

| # | Evidence | Implication for Track C |
| --- | --- | --- |
| 1 | Staged vs flat **Δ WR 0pp** under code-derived categories | Who picks the bucket is unlikely to rescue the primary scoreboard |
| 2 | Soft Prefer `TB-C1`–`C3` failed with **already-correct** buckets | Soft-teach inertness is inside-menu; wrong-category risk doesn’t fix Prefer |
| 3 | Menu edit `TB-C4` already showed hard interface control (+ blast radius) | C doesn’t strengthen that claim |
| 4 | Calendar → US11 (IEEE) by Dec 4–6 | Opportunity cost |

Paper: optional footnote / Discussion “left unrun; low expected leverage after B.” No Track C agent or eval runs.

## Clip path (US12)

| Path | Role |
| --- | --- |
| `results/runs/us10_staged_tev1_0.8b_1000_1049/trial_000/decisions.jsonl` | Seed 1000 Track B decisions |
| `video/us10_track_b_proxy_seed1000.mp4` | Intended short proxy Track B clip |
| `video/us12_mame_heuristic_seed1000_wall.mp4` | Existing MAME author clip (US9b) |

## Artifacts

| Path | Role |
| --- | --- |
| `configs/track_b.toml` | Frozen menus + shared V |
| `src/agents/staged_skills.py` | `staged_skills` agent |
| `results/runs/us10_dev_staged_0_14/` | Dev sanity |
| `results/runs/us10_staged_tev1_0.8b_1000_1049/` | Hold-out Track B |
| `results/runs/us9_tev1_0.8b_1000_1049/` | Track A flat control |
| `results/us10_paired.json` | Paired Δ JSON |
| `results/us10_behaviour_compare.json` | Flat vs staged job-compliance / mix stats |
| `results/us10_controllability_st_mk.md` | TB-C1–C4 soft Prefer + MID-no-had anecdote |

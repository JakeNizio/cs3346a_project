# Hypotheses log (US8a template → US8b fills)

**Purpose.** One row per improve iteration before Track A freeze.  
**Dev seeds only:** `0–49`. Never touch hold-out `1000–1049` until freeze + US9.  
**Eval:** `uv run python scripts/run_eval.py …` without `--hold-out` (default = improve/dev mode).

## Allowed changes (Track A improve)

| Allowed | Forbidden |
| --- | --- |
| Soft criteria text (`SKILL_CRITERIA` / question instructions) | Editing shared vocab `V` |
| Criteria order | Proxy / MAME physics |
| Versioned `compact_state` labels (bump schema) | Editing the locked heuristic |
| Model name for size ladder (same frozen criteria) | Track B menus / staged-skills credited as Track A |
| | Craft agents, gates, post-choice rewrites |

One change per iteration. Log every row before the next edit.

## Log

| id | change | N | seeds | result | promote |
| --- | --- | --- | --- | --- | --- |
| H0 | baseline (no criteria edit): heuristic vs tev1:0.8b on fixed band | 15 | 0–14 | heur WR 0.20 (3/15), HP mean −17.2; S1 WR 0.00 (0/15), HP mean −59.8; S1 mix: cr_lk 97, walk_in 80, tick_throw 64, block 29, shoryu 3 (no hadouken/st_mp/st_mk/retreat/jump_in). runs: `results/runs/h0_heuristic_0_14`, `h0_system_one_0_14` | n |
| H1 | instructions only: 1v1 2D fighter framing + plain range-band glossary; drop Ken/SFIII/poke slang (criteria unchanged) | 15 | 0–14 | S1 WR 0.20 (3/15) vs H0 0.00 / heur 0.20; HP mean −29.9 (was −59.8). Mix shifted to block 289, walk_in 133, tick_throw 85, retreat 49, shoryu 42, cr_lk 9, st_mk 1 (still 0 hadouken). run: `results/runs/h1_system_one_0_14` | y |
| H2 | criteria only (`st_mp`): plain NEAR pressure wording (prefer active offense over endless block; leave room for defense; avoid alone at THROW) — no if-then flags | 15 | 0–14 | S1 WR 0.33 (5/15) vs H1 0.20 / heur 0.20; HP mean −43.3 (was −29.9). Mix: block 281, walk_in 123, tick_throw 112, st_mk 35, shoryu 23, cr_lk 17, retreat 11; **still 0 st_mp / 0 hadouken**. NEAR still ~all block. run: `results/runs/h2_system_one_0_14` | n |
| H3 | criteria only (`block`): situational defense (expect hit / pressure / behind) — not default just because close; leave room for attacks when unthreatened | 15 | 0–14 | S1 WR 0.07 (1/15) vs H1 0.20 / heur 0.20; HP mean −51.3 (was −29.9). Mix: block 231, retreat 96, shoryu 45, cr_lk 43, tick_throw 33, walk_in 15; **still 0 st_mp / 0 hadouken**. NEAR n collapsed (33; block 21 / shoryu 12); MID block 106/114; FAR retreat collapse 96/111. run: `results/runs/h3_system_one_0_14` | n |
| H4 | attempted criteria-order (offense before `block` in `SKILL_CRITERIA`); H1 wording kept | 15 | 0–14 | **Invalid test — experimental procedure.** Emit still followed `V` (`system_one_questions` ignored dict key order). Outcome identical to H1 (WR 0.20, HP −29.9, same mix) because **nothing reached the model**, not because order was tried and failed. run: `results/runs/h4_system_one_0_14` | n |
| H5 | criteria-order (real): emit follows `SKILL_CRITERIA` declaration order + offense before `block`; H1 prose unchanged | 15 | 0–14 | S1 WR 0.00 (0/15) vs H1 0.20; HP −53.3 (was −29.9). Mix: tick_throw 140, st_mp 51, retreat 34, block 16, walk_in 12, hadouken 4. THROW 100% tick_throw; NEAR opened (st_mp 17 / block 16) but MID tick_throw 49 + FAR retreat-heavy. run: `results/runs/h5_system_one_0_14` | n |
| H6 | criteria-order (narrow): `st_mp`/`st_mk`/`cr_lk` before `block`; `tick_throw` last; movement early; H1 prose unchanged | 15 | 0–14 | S1 WR 0.00 (0/15) vs H1 0.20; HP −60.8 (was −29.9). Mix: st_mp 69, block 54, cr_lk 41, tick_throw 39, walk_in 35, shoryu 32, retreat 13 (0 st_mk/hadouken). **No ≥85% collapse.** NEAR open (st_mp 22 / block 19); THROW split cr_lk/tick_throw/shoryu (not grab mono); FAR walk_in-led. Games still short (FAR n=52 vs H1 182). run: `results/runs/h6_system_one_0_14` | y (scaffold) |
| H7 | criteria only (`st_mp`): soft close-pressure / anti-spam wording (original B — less if-then); H6 order + other H1 prose kept | 15 | 0–14 | S1 WR 0.00 (0/15) vs H6 0.00 / H1 0.20; HP −67.3 (was −60.8). Mix: cr_lk 109, block 53, tick_throw 35, st_mp 31, walk_in 25, shoryu 11. **st_mp NEAR 22→0; MID-only 31/31.** NEAR became block 21 / cr_lk 16. run: `results/runs/h7_system_one_0_14` | n |
| H8 | criteria only (`st_mp`): H2 NEAR re-anchor wording; H6 order + other H1 prose kept | 15 | 0–14 | S1 WR 0.00 (0/15) vs H6 0.00 / H1 0.20; HP −61.9 (≈ H6 −60.8). Mix: block 271, st_mp 85, tick_throw 47, cr_lk 41, shoryu 24, walk_in 20. **NEAR st_mp held 21** (vs H7 erase) but MID still 56; NEAR block-heavy 61/82; FAR approach thinned (walk_in 20, retreat 0). run: `results/runs/h8_system_one_0_14` | n |
| H9 | criteria only (`cr_lk`): plain soft “on the ground / safe; not jumping / need defend” (option C); H6 order + other H1 prose kept | 15 | 0–14 | S1 WR **0.33** (5/15) vs H6 0.00 / H1 0.20 / heur 0.20; HP mean **−29.5** (was H6 −60.8; ≈ H1 −29.9). Mix: block 162, walk_in 80, st_mp 72, shoryu 58, tick_throw 44, retreat 18; **cr_lk 41→0**. THROW gained block 46 (was 0); FAR walk_in-led 80/18; NEAR st_mp thinned 22→10. No ≥85% collapse. run: `results/runs/h9_system_one_0_14` | y |

**Promote:** `y` = keep as working baseline for later hyps. That can be an **outcome** keep (WR/HP lift, e.g. H1) or a **scaffold** keep (mix/mechanism worth building on even if WR/HP regressed — mark `y (scaffold)` in the table and spell out why in notes). Fill freeze record below only when announcing Track A freeze for US9 (not for intermediate keeps).

**Git bookmarks (promote commits):** After a `promote=y`, commit the kept agent text + this log. That commit is a **bookmark for prompt/criteria files** (mainly `src/agents/system_one.py`), not a reason to hard-reset the whole repo later. To revive an older promote without losing other work:

```bash
git checkout <promote-sha> -- src/agents/system_one.py
# inspect only:
git show <promote-sha>:src/agents/system_one.py
```

`config_hash` tracks frozen toml knobs (`V`/ranges/K); `git_commit` tracks exact soft text in code. Intermediate promote ≠ US9 freeze.

## Decision notes (why promote / not)

### H0
- **Promote:** n (baseline only).
- **Why:** Establish paired heuristic vs S1 on fixed band `0–14` before any prompt edit.

### H1
- **Promote:** y (working baseline — **not** US9 freeze).
- **Background / design intent:**
  - We rejected turning criteria into disguised if-then policy (“ONLY if range=FAR… never MID/NEAR…”) — that would rewrite the heuristic in English and muddy RQ1 (claim becomes “we scripted the bot in the prompt,” not System One + soft scaffolding).
  - First lever = **question instructions** (the API’s framing field), not a criteria rewrite: define the job and the shared language the model sees.
  - Tiny decision models (`tev1:0.8b`) likely don’t get FG lore/slang: “Ken” / “Street Fighter III” / undefined “poke” / “tick” / “DP” are weak or empty signals unless explained. Prefer generic **1v1 2D fighter** framing + plain English for range bands (`THROW`/`NEAR`/`MID`/`FAR`) that already appear in `compact_state`.
  - Goal of this hyp: literacy / framing, not a band→action rule table.
- **Why promote (outcome):** Instructions-only change moved S1 from WR 0.00 / HP −59.8 → WR 0.20 / HP −29.9, matching heuristic WR on this band, without touching `V`, per-skill criteria, physics, or heuristic. Supports “clearer framing helps” as a real lever.
- **Caveats:** Mix skewed to `block` (289) — possible new collapse; still 0 `hadouken`. Not ≥+5pp vs heuristic → **do not freeze** for hold-out; keep iterating from this instructions text.
- **Refs:** `config_hash=f8a153056ebb`, `git_commit=83b3c8d` (at eval; instructions live in `src/agents/system_one.py`).

### H2
- **Promote:** n (reverted `st_mp` to H1 text — working baseline stays H1).
- **Background / design intent:**
  - Target weakness: NEAR poke death (H1: NEAR ≈108/110 `block`, heuristic heavy on `st_mp`).
  - Lever = one `SKILL_CRITERIA["st_mp"]` rewrite only (instructions / other criteria untouched).
  - Kept soft literacy (NEAR pressure vs endless turtling; defense still allowed) — rejected if-then flags (`hp_danger=NO`) and “never block” framing from earlier drafts.
  - Locked wording (for retry): *“A basic NEAR attack for close pressure when you want to push rather than sit still. Prefer it as active offense at NEAR over endless blocking; still leave room for defense when threatened. Avoid relying on it alone at THROW.”*
- **Outcome:** WR 0.33 (+13pp vs heuristic on this band) but HP worsened (−43.3 vs H1 −29.9 / heur −17.2). **Intended skill never fired** (`st_mp` still 0); spillover was `st_mk` at MID (35) + more `tick_throw`. Block collapse intact (281; NEAR still almost all block).
- **Why not promote:** Mechanism miss + worse HP; do not keep as baseline. WR bump alone is not enough attribution while `st_mp` count stays 0.
- **Follow-up (do not lose):** **Retry this exact `st_mp` string after a `block`-criteria-only hyp** that actually opens NEAR. Hypothesis: soft `st_mp` text is invisible under block monoculture but may help (and the WR lift may reappear more cleanly) once defense is less sticky. Sequence: H1 → block-alone → re-apply H2 `st_mp` as its own row.
- **Caveats:** N=15 noise; do **not** freeze (mix still collapsed; HP not a clear lift).
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=2643c616` (working-tree criteria; uncommitted at run).

### H3
- **Promote:** n (reverted `block` to H1 text — working baseline stays H1).
- **Background / design intent:**
  - Target weakness: NEAR/MID block monoculture (H1: NEAR block 108/110; H2 showed `st_mp`-alone cannot open NEAR).
  - Lever = one `SKILL_CRITERIA["block"]` rewrite only (instructions / other criteria untouched).
  - Soft literacy: defense when expecting a hit / under pressure / behind — not the default just for being close; leave room for attacks when unthreatened. No if-then flags.
  - Locked wording: *“Defensive hold when you expect to get hit — often at THROW or NEAR under pressure or when behind. Situational, not the default just because you are close; leave room for attacks when you are not threatened.”*
- **Outcome:** WR/HP both worse vs H1. Block count fell (289→231) but **not** into `st_mp` (still 0). Spillover: more `cr_lk` at THROW, more `shoryu`, and a **FAR retreat collapse** (walk_in 133→15; retreat 49→96) — approach broke, so NEAR sample shrank (110→33) instead of becoming poke-rich. MID still ~all block (106/114). Many blocks still under `hp_danger=NO`.
- **Why not promote:** Mechanism miss on intended NEAR open + collateral FAR retreat spam + worse WR/HP. Do not keep as baseline.
- **Next run (H4 plan):** criteria-order only — keep H1 wording; reorder `SKILL_CRITERIA` so `st_mp` / `st_mk` / `cr_lk` (and preferably other offense) appear **before** `block`. No prose edits. Goal: test presentation-order bias on `tev1:0.8b` without re-triggering H3’s FAR-retreat spillover.
- **Follow-up (do not lose):**
  1. That reorder hyp (above) — first thing on next `/us8b-improve` lock.
  2. Prior H2 note still stands: retry exact H2 `st_mp` string only after a hyp that actually opens NEAR (order trial may or may not count).
  3. If rewriting `block` again: avoid “when behind” as a broad invite — H3 blocked heavily on `score=BEHIND` even with `hp_danger=NO`; also watch FAR/`retreat` coupling when defense text softens.
- **Caveats:** N=15 noise; do **not** freeze.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4859e5ec` (working-tree criteria; uncommitted at run).

### H4
- **Promote:** n (reverted `SKILL_CRITERIA` key order to H1 — working baseline stays H1).
- **Status:** **Failed experimental procedure**, not a negative result on order bias. Kept in the log so we don’t repeat the same mistake; do **not** cite H4 as evidence that presentation order is inert.
- **Background / design intent:**
  - Target: presentation-order bias on `tev1:0.8b` (block listed before pokes may sticky-pick defense).
  - Intended lever = **criteria order only** — H1 prose unchanged; offense keys before `block`.
- **What went wrong:** `system_one_questions` rebuilt criteria with `{s: … for s in skills}`, so payload order stayed `V` even after reordering `SKILL_CRITERIA` keys. The model never saw a different order.
- **Outcome:** Bit-identical to H1 (WR/HP/mix/per-seed) because the intervention was a no-op on the wire.
- **Why not promote:** Procedure miss — nothing to keep. Baseline remains H1.
- **Follow-up:** Done as H5 (real order test). H2 `st_mp` retry / soft `block` v2 still open for later cycles.
- **Caveats:** Do **not** freeze; do not treat H4 as an order-bias finding.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=831adbfb` (working-tree; uncommitted at run).

### H5
- **Promote:** n (reverted offense-before-`block` key order to H1; **kept** emit-follows-`SKILL_CRITERIA` wiring — under H1 key order that is behaviorally H1 and makes future order edits real). Working baseline stays H1.
- **Background / design intent:**
  - Fix H4 procedure: `system_one_questions` now emits criteria in `SKILL_CRITERIA` declaration order (append any skills missing from the map).
  - Same scientific lever as intended H4: offense before `block`; H1 prose unchanged. No `V` edit.
- **Outcome:** Order **did** reach the model. `st_mp` finally non-zero (51; NEAR 17/36 vs H1 0). Block crash (289→16). But WR 0.00 / HP −53.3 — collapse moved to **THROW `tick_throw` 91/91** and MID `tick_throw` 49/84; FAR approach weakened (walk_in 12 vs 133); `shoryu` 0; fewer decisions overall (games die fast).
- **Why not promote:** Mechanism half-hit (NEAR poke open) but net much worse vs H1/heuristic; new grab monoculture. Do not keep offense-first order as baseline.
- **Follow-up (do not lose):**
  1. Order lever is real now — future order hyps only need to reorder `SKILL_CRITERIA` keys.
  2. Offense-first overshot toward early `tick_throw`/`st_mp` in the map; a narrower reorder (e.g. only `st_mp`/`st_mk`/`cr_lk` before `block`, leave `tick_throw` after) is a candidate.
  3. H2 `st_mp` text retry is more plausible now that NEAR can open via order — but only after a promote-worthy open, not from this WR-0 row.
  4. Soft `block` v2 (avoid “behind”) still available.
- **Caveats:** N=15 noise; do **not** freeze. Confirms presentation order matters on `tev1:0.8b`, not that offense-first is good.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=831adbfb` (working-tree; uncommitted at run).

### H6
- **Promote:** y (**scaffold** — keep poke-before-`block` order as working baseline for later **criteria** hyps; emit-follows-`SKILL_CRITERIA` wiring kept). **Not** an outcome keep; **not** US9 freeze.
- **Background / design intent:**
  - H5 showed presentation order is real on `tev1:0.8b`: full offense-before-`block` opened NEAR (`st_mp` finally non-zero) but collapsed THROW to 100% `tick_throw` and killed WR/HP. Mechanism half-hit; grab early in the list looked like the overshoot.
  - Hypothesis: tiny choice models overweight **early** options. Keep the NEAR-open lever (pokes before `block`) but **demote grab** so it is not in the same early bucket as the poke trio.
  - Narrow order (locked): `walk_in → retreat → st_mp → st_mk → cr_lk → block → jump_in_jmk → hadouken → shoryu → tick_throw`. H1 prose unchanged. One lever = order only.
  - Why these three before `block`: they are the intended NEAR/MID pressure set (heuristic is `st_mp`-heavy on the same seeds); they do not require THROW the way `tick_throw` does; leaving grab last tests whether H5’s monoculture was list-position, not “any offense early.”
  - Why keep movement early / specials after `block`: avoid a second variable (H5’s FAR retreat flip / specials bundled into “offense-first”). Isolate poke-vs-turtle ordering.
  - Expected success shape: NEAR `st_mp` non-zero without THROW grab mono; FAR still walk_in-led; WR/HP ≥ H1. Failure shapes: still turtles → need criteria; grab still collapses → affinity not position; WR up / mechanism miss → do not promote.
- **Outcome:** Mechanism matched the success *shape* on mix — NEAR open (22/19 st_mp/block), THROW split (39/39/23 cr_lk/tick_throw/shoryu), FAR walk_in-led (35/13), **no band ≥85% collapse**, `st_mp` 69 / `cr_lk` 41. But WR 0.00 / HP −60.8 (worse than H1 and slightly worse than H5). Games still short vs H1. `st_mk` stayed 0; `hadouken` 0. Loss drivers (not mix collapse): THROW **0** `block`; `cr_lk` often under `hp_danger`/`opp_air`; `st_mp` mostly MID not NEAR; `shoryu` attempts with 0 recorded successes.
- **Why promote (scaffold) despite WR drop:** Operator decision after review — band mix is finally tunable (skills fire in the right ranges often enough that soft criteria can target *when*). Reverting to H1 would hide those skills under block monoculture again (H2 lesson). Keep H6 **order** as substrate; next iterations = **one criteria edit at a time** on top. H1 remains the last **outcome** bookmark (WR-matched heuristic) if scaffold path fails and we need to roll prose/order back.
- **Why not freeze:** WR/HP worse than heuristic; wrong-context offense; N=15. Scaffold ≠ +5pp gate.
- **Follow-up (do not lose):**
  1. Next `/us8b-improve`: criteria-only on H6 order — priority candidates: `st_mp` (NEAR not MID mash), `cr_lk` (not into air/danger), or THROW/`block` (restore situational guard without H3 FAR-retreat spillover).
  2. Do **not** change order again in the same lock as a criteria edit.
  3. If criteria-on-scaffold still cannot recover toward H1 WR/HP, revisit rolling back to H1 outcome baseline (`git checkout <H1-promote-sha> -- src/agents/system_one.py` or re-declare H1 order).
- **Caveats:** N=15 noise; do **not** freeze. Confirms narrow order opens a non-collapsed mix; does **not** claim poke-before-`block` alone is a path to +5pp.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=a1684c6` (working-tree order; uncommitted at run).

### H7
- **Promote:** n (reverted `st_mp` to H1 text — working baseline stays H6 scaffold order + H1 prose).
- **Background / design intent:**
  - Target weakness: H6 `st_mp` MID mash (47 MID / 22 NEAR) with NEAR already open via order.
  - Lever = one `SKILL_CRITERIA["st_mp"]` rewrite only (H6 order / other criteria / instructions untouched).
  - Locked wording = original B (role + habit, soft anti-spam, less band→rule than “prefer at NEAR / at MID…”): *“A short standing poke for close pressure when you want to push rather than sit still. Use it as active offense in tight space; don't spam it as your only answer every beat once there is more room to work. Still leave room for defense when threatened, and don't treat it as your whole plan at grab distance.”*
  - Rejected for this lock: shorter B / ultra-short (length as possible later hyp); A/C with stronger range cues.
- **Outcome:** WR still 0; HP slightly worse (−67.3 vs H6 −60.8). **Mechanism inverted:** intended NEAR poke **vanished** (`st_mp` NEAR 22→0); remaining `st_mp` is **100% MID** (31). Spillover = `cr_lk` surge (41→109) eating THROW/NEAR/MID; FAR approach thinned (walk_in 35→25; retreat 13→2). No ≥85% collapse, but scaffold’s NEAR `st_mp` open was lost.
- **Why not promote:** Wrong-direction mechanism on the targeted skill + worse HP; do not keep as baseline.
- **Follow-up (do not lose):**
  1. Soft anti-spam / “more room” / “grab distance” without an explicit NEAR cue may have *suppressed* close `st_mp` and handed beats to early-list `cr_lk` — next `st_mp` retry should probably re-anchor NEAR (H2-ish or candidate A) rather than pure B.
  2. **Length hyp still open:** same idea, shortened B vs original B — but only after a wording that preserves NEAR `st_mp`; don’t burn length on a dead mechanism.
  3. H6 follow-ups still live: `cr_lk` criteria (danger/air) — now more urgent after H7 spillover; THROW/`block` situational guard.
  4. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15 noise; do **not** freeze. Confirms long soft `st_mp` text can move mix without improving WR — and can erase the scaffold’s NEAR open.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=3d90e50d` (working-tree criteria; uncommitted at run).

### H8
- **Promote:** n (reverted `st_mp` to H1 text — working baseline stays H6 scaffold order + H1 prose).
- **Background / design intent:**
  - Target weakness: H6 `st_mp` MID mash (47 MID / 22 NEAR); H7 soft anti-spam erased NEAR `st_mp` (22→0).
  - Lever = one `SKILL_CRITERIA["st_mp"]` rewrite only (H6 order / other criteria / instructions untouched).
  - Locked wording = exact H2 NEAR re-anchor (explicit NEAR cue, soft offense-over-turtle, defense allowed, avoid alone at THROW): *“A basic NEAR attack for close pressure when you want to push rather than sit still. Prefer it as active offense at NEAR over endless blocking; still leave room for defense when threatened. Avoid relying on it alone at THROW.”*
  - Rationale vs H7 B: re-anchor NEAR so scaffold open is preserved; H2 follow-up note said retry this string once NEAR can open via order.
- **Outcome:** WR still 0; HP ≈ H6 (−61.9 vs −60.8). **NEAR `st_mp` preserved** (21 vs H6 22) — H7 erase avoided. MID mash not fixed (56 MID / 21 NEAR). Collateral: **block surge** 54→271 (NEAR 61/82 block-led; FAR block 52; many under `hp_danger=YES` BEHIND); walk_in 35→20; retreat 13→0. No ≥85% collapse, but approach + defense balance worse than H6.
- **Why not promote:** Intended MID→NEAR shift did not land; WR/HP flat-to-worse; block/FAR collateral. Do not keep as baseline.
- **Follow-up (do not lose):**
  1. H2/`st_mp` soft-pressure family looks exhausted on this scaffold for MID mash — next hyps prefer other skills: **`cr_lk`** (danger/air) or narrow **`block`** (THROW/NEAR guard without FAR-retreat / without BEHIND invite).
  2. Length hyp on `st_mp` still open only if a new NEAR-preserving angle appears; don’t burn it on another H2 paraphrase.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15 noise; do **not** freeze. Confirms H2 text can keep NEAR `st_mp` under H6 order without recovering WR — and can re-inflate block.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=3d90e50d` (working-tree criteria; uncommitted at run).

### H9
- **Promote:** y (outcome keep — **not** US9 freeze). Working baseline = H6 order + H9 `cr_lk` + other H1 prose.
- **Background / design intent:**
  - Target weakness: H6 `cr_lk` into danger/air (39/41 at THROW; many `hp_danger=YES`, incl. `opp_air=YES`).
  - Lever = one `SKILL_CRITERIA["cr_lk"]` rewrite only (H6 order / other criteria / instructions untouched).
  - Locked wording = plain option C (no poke/tick/grounded jargon): *“Low attack at THROW or NEAR only when the opponent is on the ground and you are safe. Not for jumping opponents or when you need to defend.”*
  - After H7/H8 exhausted `st_mp` family; H8 follow-up priority was `cr_lk` next.
- **Style model (operator lock for later criteria hyps):** Treat H9’s length + specificity as the default template — ~1–2 short sentences, everyday words / range-band names the model already sees, soft prefer/avoid (role + habit), **not** token `if-then` flags (`hp_danger=YES`…), FG slang, or long multi-clause policy. Prefer this over H2/H7 long prose and over A’s paren/token form unless a later hyp explicitly tests those.
- **Outcome:** Big lift vs scaffold and heuristic on this band — WR 0.33 (+13pp vs heur), HP −29.5 (H6 −60.8 → H1 territory). **Intended skill vanished** (`cr_lk` 0). Spillover looks useful: THROW `block` 0→46; FAR approach healthier (walk_in 80); games longer. NEAR poke thinned (st_mp 22→10; block-led). Still 0 `hadouken`; `shoryu` attempts up with 0 recorded successes.
- **Why promote (outcome):** Clears ~≥+5pp WR vs heuristic on this N=15 band while keeping non-collapsed mix and recovering HP to last outcome-bookmark level — first scaffold-path row that beats heur WR. Mechanism is “remove bad `cr_lk` contexts” via total suppress + defense/approach fill, not “smarter `cr_lk` use.”
- **Why not freeze:** N=15; HP still worse than heur (−29.5 vs −17.2); `cr_lk` erase may be overshoot; NEAR poke weaker than H6; no hold-out yet.
- **Follow-up (do not lose):**
  1. Next `/us8b-improve`: criteria-only on this baseline; draft candidates in **H9 style** (see Style model). Priority leftovers: NEAR turtle / `st_mp` MID mash, soft `block` without BEHIND invite, or `hadouken` literacy — one skill per lock.
  2. Optional later: gentler `cr_lk` that preserves *some* grounded THROW use if zero-count hurts the paper story — still keep H9 length/spec.
  3. Do **not** change order in the same lock as a criteria edit.
  4. Bookmark commit recommended (agent text + this log); not freeze.
- **Caveats:** N=15 noise; do **not** freeze. Confirms plain soft `cr_lk` constraints can move WR on this scaffold — attribution is “less bad low-poke,” not “correct low-poke.”
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=3d90e50d` (working-tree criteria; uncommitted at run).

### Freeze / promotion record (US8b → US9)

- promote id:
- config_hash:
- git_commit:
- freeze announced (date):
- notes:

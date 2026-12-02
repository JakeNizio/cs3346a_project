# Hypotheses log (US8a template → US8b fills)

**Purpose.** One row per improve iteration before Track A freeze.  
**Dev seeds only:** `0–49`. Never touch hold-out `1000–1049` until freeze + US9.  
**Eval:** `uv run python scripts/run_eval.py …` without `--hold-out` (default = improve/dev mode).

**After freeze → US10.** Track A soft text is **locked (H43)**. The Model dynamics section below is not just improve folklore — it is the **scientific motivation for RQ3 / US10**: flat choice over `V` made “clear description → intended behavior” unreliable on `tev1:0.8b` (coupled pull, band attractors, no clean dial). Staged category→subset keeps the **same `V`** and asks whether a smaller competition set per decision is more controllable. Do not credit Track B menus as Track A improve history.

## Allowed changes (Track A improve)

| Allowed | Forbidden |
| --- | --- |
| Soft criteria text (`SKILL_CRITERIA` / question instructions) | Editing shared vocab `V` |
| Criteria order | Proxy / MAME physics |
| Versioned `compact_state` labels (bump schema) | Editing the locked heuristic |
| Model name for size ladder (same frozen criteria) | Track B menus / staged-skills credited as Track A |
| | Craft agents, gates, post-choice rewrites |

**Per lock:** prefer constrained **≤3** when multi-change gates pass (cross-band or cross-field complementary roles; after known solo failure **or** dead-skill/inert-solo story — H34→H35, H31/H38 demand+bind). Single-lever is the fallback. Still one hyp row per lock; mark dual-field in notes. See `/us8b-improve` **Multi-change first** + **Model dynamics** below. Log every row before the next edit.

## Model dynamics (how soft teaching actually behaves)

Lessons from the improve path (esp. H34→H35 / H31 / H38 package success vs H36–H37 wipe). Apply these on **every** later hyp — they are about tiny flat-choice models + soft criteria in general, not one bugfix. **Multi-change (≤3) that passes the gates is preferred** — coordinated pull often beats lonely paraphrases.

### What the model is doing
- Soft criteria / instructions are **not** local if-then patches. They change **relative pull** among options in a coupled menu.
- The agent settles into **band attractors** (range scripts), e.g. FAR≈walk_in, MID≈hadouken/retreat, POINTBLANK≈grab+block — not a careful multi-factor policy.
- A strong baseline is a **fragile equilibrium**: the mix that pays WR/HP is an economy. Editing a visible failure mode can destroy the hidden thing that was winning.
- **Good-for**, **bad-for**, **anti-spam**, **order**, and **instructions** are different levers with different failure shapes. Do not collapse them into “prompt wording.”

### What worked (work *with* the attractor)
- **Cross-band complementary roles** (H35): MID retreat safe-brake + MID hadouken destination + POINTBLANK block anti-spam. Different jobs in different bands; destinations where the freed beats should go.
- **Demand + menu bind** (H31 hadouken; H38 lows/`cr_lk`): instructions amplify a job + criteria bind the skill id — wakes dead options (or useful spillover) without same-band rivalry. H38: `cr_lk` stayed 0 but HP→H14 with block/shoryu spill while MID fireball held.
- **Sparse bad-for** on a sticky skill can cut bad contexts without deleting the skill (H14 grab) — when it lands.
- **Pair a known solo failure with a keep** only after you already saw the solo miss (H34 retreat-alone → turtle; H35 added block anti-spam + fireball destination).

### What failed (working *against* the model)
- **Same-band brake + destination** (H36): grab tighten + invite `st_mp` into POINTBLANK. Same-band rivals fight over the attractor → jab mono, fireball collateral death, WR 0.
- **Narrowing good-for ≠ softer bad-for** (H37): adding “and you are not in danger” to grab good-for scrambled salience (more grab, wrong bands, WR 0). Treat good-for narrowing as its own high-risk family.
- **Analogizing a success pattern across geometry**: H35’s “brake + destination” is not a universal law — it worked because roles were **band-separated**.
- **Chasing residual HP by editing the win-condition skill** on a baseline that already beats heur WR: high blast radius; gap may be noise or not soft-text-fixable.
- **Under-using multi** when gates clearly fit — solo lines often miss the complementary keep the attractor needs.

### Operating rules for later hyps
1. Protect the attractor currently paying WR; prefer package lines **off** that skill.
2. Same-band destination invites are guilty until proven (esp. generalists like `st_mp`).
3. Don’t port packages across band geometry without a new reason.
4. Prefer gated ≤3 packages; use one lever when gates fail or when the only edit would touch the win skill alone.
5. Unrelated skill collapse (e.g. hadouken→0 after a POINTBLANK edit) = global identity shift — stop narrating it as local.
6. On a strong baseline, packages still off-attractor when possible; scoreboard first.

Concrete notes (H36–H42): leave H14-meaning `tick_throw` alone; do not *criteria-invite* `st_mp` at POINTBLANK (H36 wipe) — H39’s organic PB jab spill from offense-vs-hold demand is a different story and paid off. H39 baseline kept. **H40 wipe:** dual leave-room on jab+fireball erases MID `hadouken` — not a free rebalance lever. **H41:** AA demand+bind (`shoryu` Prefer + jump→anti-air instructions) **wakes AA** (18→33, all `opp_air=YES`; NEAR jab collapse opens) and **keeps fireball**, but WR 0.67→0.40 / block+FAR approach thins — mix tax is real; do not keep over H39 scoreboard.

**No clean dial between H39 and H41:** tiny flat-choice models don’t interpolate soft English into “50% AA.” Criteria/instructions bump relative pull, then the menu snaps into another band attractor — discrete equilibria, not a continuous knob. H39 ≈ offense/defense economy that pays WR (AA sparse); H41 full package ≈ AA wakes but WR 0.40 + block/FAR tax. **H42** Prefer-alone: WR 0.40, `shoryu`→0 — criteria half is not a softer dial. **H43** instructions-only jump→AA (H41 demand half, `shoryu` stays Good): WR/HP **held at H39** (0.67 / +4.5) while `shoryu` 18→50 — but block 96→8 / FAR 119→33. Prefer was the toxic add-on in H41. **H44** softened H43 to *“anti-air matters”*: closest mix midpoint yet — block 68 / FAR 101 / `shoryu` 29, WR 0.53 / HP +0.3 (still ≫ heur). Soften-toward-defense from an AA scaffold can work even when Prefer-alone cannot.

**Bridge to US10 / RQ3:** this “luck vs clear descriptions” pattern is exactly why staged skills are interesting. If category→menu ⊆ `V` confines rivalry, an AA (or fireball) teach package should move the target skills with less collateral collapse than the same English on a flat menu. That claim is tested in US10 — not by resurrecting craft gates.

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
| H10 | criteria only (`hadouken`): plain H9-style MID/FAR space + not THROW/NEAR (option A); H6 order + H9 `cr_lk` + other H1 prose kept | 15 | 0–14 | S1 WR 0.40 (6/15) vs H9 0.33 / heur 0.20; HP mean −26.5 (was −29.5). Mix: block 204, walk_in 100, st_mp 79, shoryu 64, tick_throw 39, retreat 11; **still 0 hadouken**. NEAR block collapse 46/54 (85%); FAR walk_in 100/111 (90%). run: `results/runs/h10_system_one_0_14` | n |
| H11 | criteria only (`retreat`): FAR + low-health vs walk_in; not THROW/NEAR (revised 2′ — no “use block”); H6 order + H9 `cr_lk` + other H1 prose kept | 15 | 0–14 | S1 WR **0.07** (1/15) vs H9 0.33 / heur 0.20; HP mean **−113.1** (was −29.5). Mix: **retreat 382**, block 259, tick_throw 51, st_mk 13, shoryu 11, st_mp 1; **walk_in 0**. Collapse: FAR retreat 155/155; MID retreat 194/210; NEAR block 135/135. Many retreats `hp_danger=NO`. run: `results/runs/h11_system_one_0_14` | n |
| H12 | criteria style (full map): role + “good for” only; no cross-skill referrals; no sparse “bad for”; H6 order + H1 instructions kept | 15 | 0–14 | S1 WR **0.07** (1/15) vs H9 0.33 / heur 0.20; HP mean **−41.1** (was −29.5). Mix: retreat 238, tick_throw 170, st_mp 80, walk_in 21, block 1; **0 shoryu/hadouken/cr_lk**. Collapse: THROW tick_throw 170/171; NEAR st_mp 80/80; MID retreat 129/129; FAR retreat-led 109/130. run: `results/runs/h12_system_one_0_14` | y (scaffold) |
| H13 | instructions only: measured-pressure personality (option A); H12 criteria map + H6 order kept | 15 | 0–14 | S1 WR **0.20** (3/15) vs H12 0.07 / H9 0.33 / heur 0.20; HP mean **−19.2** (H12 −41.1; H9 −29.5; heur −17.2). Mix: tick_throw 229, walk_in 114, retreat 81, st_mp 80; **block/shoryu/hadouken 0**. Retreat cut; FAR walk_in 85/85; THROW still 100% tick_throw; NEAR 100% st_mp; MID retreat-led. run: `results/runs/h13_system_one_0_14` | y |
| H14 | criteria only (`tick_throw`): sparse “bad for” when hurt/behind/jumping; H12 map + H13 instructions + H6 order kept | 15 | 0–14 | S1 WR **0.27** (4/15) vs H13 0.20 / heur 0.20; HP mean **−9.6** (H13 −19.2; heur −17.2). Mix: tick_throw 168, walk_in 108, st_mp 101, retreat 53; **still 0 block/shoryu/hadouken**. THROW still 100% tick_throw (168/168) but grab volume 229→168; danger grabs cut (~109→49). Seed 14 grab-zombie flipped −7→+46. run: `results/runs/h14_system_one_0_14` | y |
| H15 | compact_state label: closest band `THROW`→`POINTBLANK` (schema v1→v2) + sync instructions/criteria band tokens; `tick_throw` skill id / other criteria meaning / order / H14 bad-for kept | 15 | 0–14 | S1 WR **0.27** (4/15) = H14; HP **−18.5** (was H14 −9.6). Mix: tick_throw 172, walk_in 120, retreat 98, st_mp 84; **still 0 block/shoryu**. **POINTBLANK 100% tick_throw** (172/172) — naming rename did not open closest band. MID more retreat-heavy. Reverted to v1/`THROW`. run: `results/runs/h15_system_one_0_14` | n |
| H16 | criteria only (`block`): hurt/behind/expect-hit invite (mirror H14 grab bad-for contexts); H12 map + H13 instructions + H14 `tick_throw` + H6 order kept | 15 | 0–14 | S1 WR **0.27** (4/15) = H14; HP −11.9 (H14 −9.6). Mix: tick_throw 185, walk_in 115, st_mp 100, retreat 53; **`block` still 0**. THROW 100% tick_throw (185/185). Soft block invite inert. Reverted. run: `results/runs/h16_system_one_0_14` | n |
| H17 | criteria only (`hadouken`): attack/damage literacy (“mid-range attack… fireball… can damage”); H12 map + H13 instructions + H14 `tick_throw` + H6 order kept | 15 | 0–14 | S1 WR 0.33 (5/15) vs H14 0.27; HP −9.4 ≈ H14 −9.6. Mix: tick_throw 172, walk_in 103, st_mp 97, retreat 45; **`hadouken` still 0**. Seed 0 flipped loss→win. Attack-wording inert. Reverted. run: `results/runs/h17_system_one_0_14` | n |
| H18 | dual-field: append `(dmg X/chip Y)` on all criteria + instructions legend (THROW=closest; symmetric dmg/chip; block→chip); H12 map prose + H14 grab bad-for + H6 order kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H14 0.27 / heur 0.20; HP **−85.5** (was −9.6). Mix: block 195, retreat 175, walk_in 99, st_mp 59; **tick_throw 0**. Collapse: THROW block 103/103; MID retreat 120/120. Chip/block literacy overshot. Reverted. run: `results/runs/h18_system_one_0_14` | n |
| H19 | criteria-order only: `block` after movement / before pokes (`walk_in→retreat→block→st_mp→…→tick_throw`); H14 prose + H13 instructions kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H14 0.27 / heur 0.20; HP **−32.1** (was −9.6). Mix: walk_in 198, tick_throw 180, **block 116**, retreat 68, st_mp 32. **THROW still 100% tick_throw**; NEAR block-led 116/148 (st_mp 101→32). Block contexts all NEAR / mostly `hp_danger=YES`. Reverted. run: `results/runs/h19_system_one_0_14` | n |
| H20 | criteria only (`st_mp`): sparse “bad for” when hurt/behind/jumping (mirror H14 grab); H12 map + H13 instructions + H14 `tick_throw` + H6 order kept | 15 | 0–14 | S1 WR **0.13** (2/15) vs H14 0.27 / heur 0.20; HP **−18.1** (was −9.6). Mix: tick_throw 174, walk_in 118, st_mp 74, retreat 70, **block 10**. NEAR still jab-led 74/84 (88%); THROW 100% grab. Lost H14 wins on seeds 9/10. Reverted. run: `results/runs/h20_system_one_0_14` | n |
| H21 | criteria only (`tick_throw`): descriptive open (“A close-range grab”) + stronger brake (good only when ahead; bad adds even); H12 map + H13 instructions + H6 order kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H14 0.27; HP **−64.0** (was −9.6). Mix: walk_in 105, retreat 96, st_mp 92, **block 58**, tick_throw **12**. **THROW opened** (block 58 / retreat 36 / grab 12) but grab nearly erased; NEAR still 100% jab. Reverted. run: `results/runs/h21_system_one_0_14` | n |
| H22 | criteria only (`tick_throw`): descriptive open + “Good at THROW…” band cue; H14 good/bad kept (ahead or even; bad hurt/behind/jumping); H12 map + H13 instructions + H6 order kept | 15 | 0–14 | S1 WR **0.20** (3/15) vs H14 0.27 / heur 0.20; HP **−14.3** (was −9.6). Mix ≈ H14: tick_throw 175, walk_in 108, st_mp 85, retreat 60; **THROW still 100% grab**; seed 10 win→loss. Soft rename inert. Reverted. run: `results/runs/h22_system_one_0_14` | n |
| H23 | compact_state schema v1→v3: NL sentences (B′′′′) + closest `POINTBLANK` + omit meter/HP-band labels; sync instructions/criteria band tokens; H14 criteria meaning + H6 order kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H14 0.27; HP **−75.4**. Mix: retreat 96, cr_lk 84, block 45, walk_in 33, st_mp 33, **shoryu 18**, tick_throw **6**. **POINTBLANK opened** (cr_lk/block/shoryu/grab) — not mono-grab; FAR/MID retreat-heavy; approach broken. Reverted v1. run: `results/runs/h23_system_one_0_14` | n |
| H24 | dual: re-apply H23 NL+POINTBLANK v3 + demanding instructions (Job/Style/Bands/Game notes; anti-retreat; POINTBLANK mix); H14 criteria meaning + H6 order; band tokens synced | 15 | 0–14 | S1 WR **0.00** (0/15) vs H14 0.27 / H23 0.00; HP **−50.7** (H23 −75.4; H14 −9.6). Mix: walk_in 151, **block 142**, st_mp 68, cr_lk 36, retreat **27**, shoryu 16, tick_throw 12. FAR 100% walk_in; POINTBLANK block-led 123/211. run: `results/runs/h24_system_one_0_14` | y (scaffold) |
| H25 | criteria style (full map): NL-synced wording (`… range`, danger/health/ground/jumping) + mild `hadouken` damage cue; H24 instructions + v3 state + H6 order kept | 15 | 0–14 | S1 WR **0.00**; HP **−37.6** (H24 −50.7). Mix: st_mp 82, tick_throw 52, **shoryu 45**, walk_in 32, block 9; **hadouken still 0**. Games short (222 vs H24 452 dec). POINTBLANK grab-led; block turtle broken; FAR walk_in held but rare. Reverted criteria→H24. run: `results/runs/h25_system_one_0_14` | n |
| H26 | criteria-order only: `hadouken` after `block` / before `jump_in_jmk`; H24 prose + instructions + v3 state kept | 15 | 0–14 | S1 WR **0.00**; HP **−50.8** ≈ H24 −50.7. Mix ≈ H24: walk_in 127, block 108, st_mp 75, retreat 47; **hadouken still 0**. Mild post-block bump inert. Reverted order→H24/H6. run: `results/runs/h26_system_one_0_14` | n |
| H27 | criteria-order only: `hadouken` after `st_mk` / before `cr_lk` (MID-neighbor); H24 prose + instructions + v3 state kept | 15 | 0–14 | S1 WR **0.00**; HP **−41.3** (H24 −50.7). Mix: walk_in 178, block 131, cr_lk 57, st_mp 55, retreat 54, tick_throw 41; **hadouken still 0**. MID still retreat-led (no fireballs). Reverted order→H24/H6. run: `results/runs/h27_system_one_0_14` | n |
| H28 | criteria-order only: `hadouken` after `retreat` / before pokes (cand 3); H24 prose + instructions + v3 state kept | 15 | 0–14 | S1 WR **0.00**; HP **−41.1**. Mix: walk_in 117, block 69, cr_lk 58, st_mp 54, tick_throw 48, retreat 48; **hadouken still 0** (emit order verified on wire). Reverted order→H24/H6. run: `results/runs/h28_system_one_0_14` | n |
| H29 | instructions only: MID job clause (“at MID contest with long-range attacks that hit from a distance”); H24 criteria/order/state kept | 15 | 0–14 | S1 WR **0.00**; HP **−57.1** (H24 −50.7). Mix: walk_in 164, block 145, st_mp 120, retreat 44, shoryu 24; **hadouken still 0**; `cr_lk` 36→0; `jump_in_jmk` 2. MID still retreat-led (44/79); FAR 100% walk_in. Reverted instructions→H24. run: `results/runs/h29_system_one_0_14` | n |
| H30 | criteria only (`hadouken`): MID-only across-screen attack literacy (drop projectile/FAR); H24 instructions/order/state kept | 15 | 0–14 | S1 WR **0.00**; HP **−60.4** (H24 −50.7). Mix ≈ H24: walk_in 126, block 114, st_mp 86, retreat 38, cr_lk 33, shoryu 13; **hadouken still 0**. MID still retreat-led (38/69); FAR 100% walk_in. Reverted criteria→H24. run: `results/runs/h30_system_one_0_14` | n |
| H31 | dual: instructions MID longer-range style (no skill names) + criteria `hadouken` “distance attack (hadouken)… Good at MID” (B2); H24 order/state + other criteria kept | 15 | 0–14 | S1 WR **0.07** (1/15) vs H24 0.00; HP **−38.9** (H24 −50.7). Mix: walk_in 64, st_mp 54, block 43, **hadouken 37**, retreat 37, shoryu 21, cr_lk 24. **All 37 hadouken at MID**; FAR 100% walk_in; POINTBLANK still mixed (not grab mono). MID split hadouken/retreat 37/37. 0 recorded hadouken successes. run: `results/runs/h31_system_one_0_14` | y (scaffold) |
| H32 | Block D (≤3): instructions danger-zone FAR anti-walk-in + criteria `walk_in` “not already in danger” + `retreat` “Good at FAR when … in danger; Not for POINTBLANK or NEAR” (no “instead of walking in”); H31 hadouken/order/state kept | 15 | 0–14 | S1 WR 0.13 (2/15) vs H31 0.07; HP **−76.0** (was −38.9). Mix: **retreat 90**, walk_in 58, block 54, hadouken 38. **FAR retreat-led 64/82** (H31 0 retreat at FAR); MID still hadouken-led 38/26; POINTBLANK walk_in surge 37; NEAR block-led; `st_mp` 54→16. All retreats `hp_danger=YES` (mostly BEHIND). Hadouken held MID. run: `results/runs/h32_system_one_0_14` | n |
| H33 | Block E (≤3): criteria `hadouken` “…when you have room” + `retreat` “Good when unsafe; Bad as the default answer at MID” + instructions “Prefer contesting at MID over repeated backdashes”; FAR/`walk_in` untouched; H31 order/state kept | 15 | 0–14 | S1 WR **0.27** (4/15) vs H31 0.07 / heur 0.20; HP **−23.9** (H31 −38.9; H14 −9.6; heur −17.2). Mix: walk_in 117, tick_throw 101, block 73, retreat 68, st_mp 50; **hadouken 37→14**. FAR 100% walk_in held. MID **retreat-led** 68/14 (intended contest miss). POINTBLANK grab/block heavy (93/70); cr_lk/shoryu nearly gone. Games longer (425 vs ~300 dec). run: `results/runs/h33_system_one_0_14` | y |
| H34 | criteria only (`retreat`): sparse bad-for safe MID — “Good when unsafe. Bad at MID when you are not in danger.”; H33 other text/order/state kept | 15 | 0–14 | S1 WR **0.07** (1/15) vs H33 0.27; HP −28.7 (was −23.9). Retreat 68→38 (safe NO mostly cut); hadouken 14→41 MID. Collateral: **block 73→138** (POINTBLANK 126); tick_throw 101→85; lost H33 wins 9/10/11. Seed 11 walk_in/block marathon. run: `results/runs/h34_system_one_0_14` | n |
| H35 | ≤3 criteria: re-apply H34 `retreat` safe-MID bad-for + `block` “Not your only answer every close beat” + `hadouken` drop “when you have room” (H31 MID line); H33 instructions/order/state kept | 15 | 0–14 | S1 WR **0.33** (5/15) vs H33 0.27 / H34 0.07 / heur 0.20; HP **−15.9** (H33 −23.9; heur −17.2; H14 −9.6). Mix: tick_throw 96, walk_in 82, **hadouken 58**, block 48, retreat **29** (all danger-YES). MID hadouken-led 58/29; POINTBLANK block 70→35; FAR 100% walk_in. run: `results/runs/h35_system_one_0_14` | y |
| H36 | ≤2 criteria: `tick_throw` good-for adds “and you are not in danger” (short of H21) + `st_mp` “NEAR or POINTBLANK when safe”; H35 other text kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H35 0.33; HP **−56.9** (was −15.9). Mix: st_mp 88, walk_in 81, block 67, tick_throw 62; **hadouken 58→2**. POINTBLANK jab-led 73/131; grab 92→18; MID tick_throw spill 37. run: `results/runs/h36_system_one_0_14` | n |
| H37 | criteria only (`tick_throw`): isolate H36 grab half — good-for adds “and you are not in danger”; `st_mp`/other H35 text kept | 15 | 0–14 | S1 WR **0.00** (0/15) vs H35 0.33; HP **−52.9**. Grab **96→124**; POINTBLANK ≥85% tick_throw; MID grab spill 33; hadouken 58→15. Danger grabs not cleaned. run: `results/runs/h37_system_one_0_14` | n |
| H38 | ≤2 (H31-style demand+bind): instructions POINTBLANK lows amplify + criteria `cr_lk` “(cr_lk)… low option… Not when jumping/need defend”; H35 other text/order/state kept | 15 | 0–14 | S1 WR **0.33** (5/15) = H35 / vs heur 0.20; HP **−9.5** (H35 −15.9; H14 −9.6; heur −17.2). Mix: walk_in 128, block 94, hadouken **60**, tick_throw 60, shoryu **37**, st_mp 37, retreat 25; **`cr_lk` still 0**. MID hadouken-led held; FAR walk_in held; POINTBLANK block-led 87/173 (grab 56, shoryu 30). Seeds 8↑ 11↓. run: `results/runs/h38_system_one_0_14` | y |
| H39 | ≤2 (anti-turtle demand+bind): instructions POINTBLANK “prefer offense over holding every beat” + criteria `block` anti-spam “…especially when you are safe and ahead”; H38 other text/order/state kept | 15 | 0–14 | S1 WR **0.67** (10/15) vs H38 0.33 / heur 0.20; HP mean **+4.5** (H38 −9.5; H14 −9.6; heur −17.2). Mix: walk_in 119, block 96, **st_mp 84**, hadouken **70**, tick_throw 37, shoryu 18, retreat 9; **`cr_lk` still 0**. POINTBLANK: block 96 / st_mp 46 / grab 37 / shoryu 15; NEAR st_mp collapse 38/40; MID hadouken-led 70/81; FAR walk_in held. Seed 11↑; flips 3/5/13/14. run: `results/runs/h39_system_one_0_14` | y |
| H40 | ≤3 rebalance: `st_mp` NEAR leave-room (“not every NEAR beat”) + `hadouken` MID leave-room (“not every MID beat”) + `shoryu` “Prefer as anti-air…”; H39 instructions/order/state + other criteria kept | 15 | 0–14 | S1 WR **0.13** (2/15) vs H39 0.67 / heur 0.20; HP **−35.6** (was +4.5). Mix: walk_in 168, block 148, tick_throw 147, retreat 33, st_mp **20**, shoryu 8; **`hadouken` 70→0**. POINTBLANK block/grab (132/101); NEAR open-ish (jab 20 / block 16 / shoryu 8); MID tick_throw+retreat (40/33) — fireball dead. Seeds 2/11 only wins. Reverted→H39. run: `results/runs/h40_system_one_0_14` | n |
| H41 | ≤2 AA demand+bind: instructions “When the opponent is jumping, prefer anti-air over grounded punches” + criteria `shoryu` “Prefer as anti-air…”; H39 other text/order/state kept | 15 | 0–14 | S1 WR **0.40** (6/15) vs H39 0.67 / heur 0.20; HP **−2.3** (was +4.5). Mix: st_mp 66, hadouken **63**, walk_in 54, tick_throw 38, **shoryu 33**, block **31**, retreat 7. AA contexts all `opp_air=YES`; NEAR jab collapse opened (33/7 jab/shoryu); MID fireball held. Seed 11↓; games shorter (FAR 119→54). Reverted→H39. run: `results/runs/h41_system_one_0_14` | n |
| H42 | criteria only (`shoryu`): Prefer-alone isolate of H41 half — no jump→AA instructions; H39 other text/order/state kept | 15 | 0–14 | S1 WR **0.40** (6/15) vs H39 0.67; HP **−17.2** (H39 +4.5; H41 −2.3). Mix: walk_in 127, block 109, st_mp 84, hadouken 63, tick_throw 51, retreat 14; **`shoryu` 18→0**. NEAR 100% jab; fireball held; not an H39–H41 midpoint. Reverted→H39. run: `results/runs/h42_system_one_0_14` | n |
| H43 | instructions only: jump→AA demand (“When the opponent is jumping, prefer anti-air over grounded punches”); `shoryu` stays H39 Good; other H39 text/order/state kept | 15 | 0–14 | S1 WR **0.67** (10/15) = H39; HP **+4.5** = H39. Mix: st_mp 60, hadouken 50, **shoryu 50**, walk_in **33**, tick_throw 23, retreat 10, block **8**. AA mostly `opp_air=YES`; NEAR 20/11 jab/shoryu (collapse opened); MID fireball held. Seed flips 4↓9↓ / 6↑7↑. Games much shorter (FAR 119→33). run: `results/runs/h43_system_one_0_14` | y (scaffold) |
| H44 | instructions only soften on H43: jump→AA “When the opponent is jumping, anti-air matters.” (drop “prefer … over grounded punches”); other H43/H39 text kept | 15 | 0–14 | S1 WR **0.53** (8/15) vs H43/H39 0.67 / heur 0.20; HP **+0.3** (H43 +4.5). Mix: walk_in **101**, st_mp 87, block **68**, hadouken 50, tick_throw 32, **shoryu 29**, retreat 24. Block/FAR recovered vs H43; AA between H39(18) and H43(50). NEAR jab mono back 35/37. run: `results/runs/h44_system_one_0_14` | y |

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

### H10
- **Promote:** n (reverted `hadouken` to H1 text — working baseline stays H9).
- **Background / design intent:**
  - Target weakness: watched `hadouken` zero on H9 (and every prior S1 row) vs heur 49; no MID space control.
  - Lever = one `SKILL_CRITERIA["hadouken"]` rewrite only (H6 order / H9 `cr_lk` / other criteria / instructions untouched).
  - Locked wording = option A (H9-style plain bands): *“Safe projectile at MID or FAR for space control. Not for THROW or NEAR.”*
  - Rejected for this lock: B (prefer over walk_in), C (long-range poke blur), D (ultra-short).
- **Outcome:** WR/HP slightly up vs H9 (0.40 / −26.5) but **intended skill never fired** (`hadouken` still 0). Spillover = more `block` (162→204) and `walk_in` (80→100); **NEAR ≥85% block collapse**; FAR walk_in 90%. MID still no fireball (`st_mp`/`block` only).
- **Why not promote:** Mechanism miss on the targeted skill (H2 lesson: WR bump alone is not enough while count stays 0) + new collapse bands. Do not keep as baseline.
- **Follow-up (do not lose):**
  1. Soft `hadouken` A-family looks inert on this scaffold — next hyps prefer other skills: **`block`** without BEHIND invite (NEAR turtle), or short **`st_mp`** (NEAR/MID), or `shoryu` anti-spam. Don’t burn B/C/`hadouken` length until a different open appears (e.g. criteria-order bump of `hadouken` earlier — separate order-only hyp).
  2. Optional later: order-only move `hadouken` earlier in `SKILL_CRITERIA` (after MID poke / before `block` or after `block`) — presentation bias may matter more than prose for a never-picked skill.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15 noise; do **not** freeze. Confirms plain MID/FAR `hadouken` literacy alone does not create fireballs on `tev1:0.8b` under H9 baseline.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=1f17df9` (working-tree criteria; uncommitted at run).

### H11
- **Promote:** n (reverted `retreat` to H1 text — working baseline stays H9).
- **Background / design intent:**
  - Target weakness: H9 under-retreat vs heur (18 vs 123); current `retreat` criteria contradicted behavior (said MID-only / never FAR; actual = all FAR, often `hp_danger=NO`); many `walk_in` under `hp_danger=YES`.
  - Lever = one `SKILL_CRITERIA["retreat"]` rewrite only (H6 order / H9 `cr_lk` / other criteria / instructions untouched).
  - Locked wording = revised 2′ (no cross-skill “use block there”): *“Back away at FAR when low on health instead of walking in. Not for THROW or NEAR.”*
  - Operator constraint: criteria must not prescribe another skill; cross-skill routing belongs in a later **instructions-only** hyp if at all.
- **Outcome:** Mechanism overshot hard — `retreat` 18→382; `walk_in` erased; FAR/MID retreat monoculture; WR/HP collapsed. Contrast phrase “instead of walking in” + soft FAR invite looks sticky on `tev1:0.8b` (same family as H3 FAR-retreat spillover).
- **Why not promote:** Wrong-direction mechanism + worse WR/HP + new collapses. Do not keep as baseline.
- **Follow-up (do not lose):**
  1. Soft `retreat` “vs walk_in / FAR danger” family looks dangerous on this scaffold — prefer other skills next (`block` without BEHIND, short `st_mp`, etc.) unless a much rarer/`MID`-grounded draft is tried carefully.
  2. **Instructions-only (later hyp):** cross-skill framing as **general behaviour styles** that bias toward combinations of choices — e.g. “when hurt at long range, prefer making space over closing in” — **not** if-then skill routing (“if FAR and hp_danger then retreat else block”). Keep soft style literacy; let the model pick among `V`. Do **not** bundle with a criteria edit in the same lock.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15 noise; do **not** freeze. Confirms inviting FAR retreat via soft contrast to `walk_in` can erase approach on this model.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=1f17df9` (working-tree criteria; uncommitted at run).

### H12
- **Promote:** y (**scaffold** — keep role+good-for `SKILL_CRITERIA` map as working baseline; H6 order + H1 instructions until next lock). **Not** an outcome keep; **not** US9 freeze.
- **Background / design intent:**
  - Rut-breaker: single-skill soft edits (H10–H11) weren’t moving the needle cleanly; many criteria still mixed anti-policy / cross-skill cues.
  - Lever = **criteria wording style across the full `SKILL_CRITERIA` map** (one design lock): each line = what the action **does** + what it is **good for**. No naming/recommending other skills; no sparse **“bad for”** in this hyp. H6 declaration order + H1 instructions unchanged.
  - Locked map (abbrev): walk_in/retreat/st_mp/st_mk/cr_lk/block/jump_in_jmk/hadouken/shoryu/tick_throw as role+good-for sentences (see `src/agents/system_one.py` at eval).
- **Outcome:** WR/HP worse than H9. Model overfit “good for” into band monocultures: THROW≈grab, NEAR≈st_mp, MID/FAR≈retreat; defense/`shoryu` nearly gone. Not a silent no-op — style is readable, brakes missing.
- **Why promote (scaffold) despite WR drop:** Operator decision — keep the literacy map as substrate. Next planned lever is **instructions-only personality / behaviour style** (not sparse “bad for” yet). H9 remains last outcome bookmark if this path fails.
- **Follow-up (do not lose):**
  1. Instructions-only personality → **done as H13** (measured-pressure A; promote y).
  2. Sparse **“bad for”** on one sticky skill — still later; after H13 the hot target is `tick_throw` (THROW mono), then defense restore / `retreat` MID if needed; one skill per lock; over-suppress risk (H9/H11).
  3. Do **not** change order in the same lock as a criteria/instructions edit.
  4. Bookmark commit with H13 keep (agent text + this log); not freeze.
- **Caveats:** N=15; do **not** freeze. Confirms good-for-only criteria without bad-for can open skills and also collapse bands.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=1f17df9` (working-tree criteria; uncommitted at run).

### H13
- **Promote:** y (working baseline — **not** US9 freeze). Keep H12 role+good-for criteria map + H6 order + **measured-pressure instructions (A)**.
- **Background / design intent:**
  - After H12 scaffold (good-for-only criteria → retreat/grab monocultures, WR 0.07 / HP −41), operator deferred sparse “bad for” and tried **instructions-only personality** first (H11/H12 follow-up).
  - Goal of personality lever: bias toward **behaviour styles** that imply combinations of choices (forward when far, contest when close, guard when threatened, don’t habitually give ground) — **not** if-then skill routing (“if FAR then walk_in else …” / “use block there”).
  - Lever = `instructions` field only; criteria map frozen at H12; order frozen at H6.
  - Locked text = option A (measured pressure): *“You are a patient but forward fighter in a 1v1 2D game. You close space when far, contest when close, and guard when truly threatened — you do not give ground as a habit. Range bands: THROW (grab distance), NEAR, MID, FAR. Pick exactly one skill that fits the situation.”*
  - Rejected for this lock: B (composed duelist / defense-leaning), C (aggressive closer). Range glossary kept; old H1 “prefer attacks/grabs near; walk_in when far” mini-routing removed.
- **Behaviour read (what it looks like on seeds 0–14):**
  - **Doing well — approach & pressure identity:** At FAR the bot almost always walks in (85/85) — H12’s “backdash forever” habit is gone. At NEAR it consistently contests with short standing poke (`st_mp` 80/80) instead of turtling. Retreat count crashed (238→81) and no longer defines the whole agent; MID still sees some retreat, but FAR is forward. Net: a readable **jab-and-walk-in** forward game that stops melting on HP.
  - **Doing well — scoreboard vs scaffold / heur HP:** WR 0.20 matches heuristic on this band (3/15); HP mean **−19.2** is near heur −17.2 and clearly better than H12 −41.1 and H9 −29.5. Wins on seeds 3/8/12 with healthy margins; many losses are small-margin rather than −160 wipeouts.
  - **Doing badly — grab zombie at THROW:** THROW is **100%** `tick_throw` (227/227; 229 total incl. 2 MID). Grabs fire under `hp_danger=YES`, BEHIND, and even some `opp_air=YES` — criteria say grab is “good when ahead or even” vs grounded, but without brakes the model treats THROW≈grab always. No block / DP / low at grab range.
  - **Doing badly — one-note close & empty toolkit:** NEAR is 100% `st_mp` (no defense, anti-air, or mix). **Zero** `block`, `shoryu`, `hadouken`, `cr_lk`, `st_mk`, `jump_in_jmk` — “guard when truly threatened” in instructions did **not** appear in the intent mix. MID is mushy (retreat-led + some walk_in). Play reads predictable: walk in → jab → mash throw.
- **Outcome (numbers):** vs H12: WR 0.07→0.20, HP −41.1→−19.2, retreat 238→81, walk_in 21→114, tick_throw 170→229 (grab share worse), st_mp flat 80, block 1→0. Collapses: THROW tick_throw 100%; NEAR st_mp 100%; FAR walk_in 100%; MID retreat-led (81/112) not ≥85% single-skill on MID alone but retreat still dominates there.
- **Why promote:** Operator keep. Instructions personality is a real lever on this scaffold — fixed the retreat/approach failure mode and recovered HP to heuristic territory without touching criteria/`V`/order. Attribution: **measured-pressure framing**, not a criteria edit. Still a **partial** character (forward offense without defense); keep as baseline to layer sparse “bad for” / later defense work. Not an H9-WR reclaim; not freeze.
- **Follow-up (do not lose):**
  1. **Next criteria hyp (preferred):** sparse **“bad for”** on `tick_throw` only (THROW mono / grab-while-hurt-or-air) — one skill; H9-length; expect over-suppress risk (H9 `cr_lk`, H11 `retreat`).
  2. After grab softens: sparse bad-for or soft good-for nudge on defense/`shoryu` if still zero; or personality B (composed) as instructions-only if criteria path stalls — **never** bundle instructions + criteria in one lock.
  3. Optional later: MID `retreat` bad-for if approach stays healthy but MID backdash returns as the new sticky.
  4. Bookmark commit (this promote): `system_one.py` + hyp log; revive with `git checkout <sha> -- src/agents/system_one.py` if needed.
  5. Do **not** change order in the same lock as a criteria/instructions edit.
- **Caveats:** N=15 noise; WR still below H9 (0.33); band collapses remain; **do not freeze** (not ≥+5pp vs heur; mix not healthy enough for hold-out claim). Paper path still needs defense/special literacy and a cleaner mix before US9.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=1f17df9` (working-tree instructions; uncommitted at run). Run dump: `results/runs/h13_system_one_0_14`.

### H14
- **Promote:** y (working baseline — **not** US9 freeze). Keep H12 map + H13 instructions + H6 order + **H14 `tick_throw` sparse bad-for**.
- **Background / design intent:**
  - Target weakness: H13 THROW grab zombie (227/227 `tick_throw`; ~half under `hp_danger=YES`; also BEHIND / `opp_air`; seed 14 = 69 grabs).
  - Lever = one `SKILL_CRITERIA["tick_throw"]` rewrite only (instructions / other criteria / order untouched).
  - Locked wording = candidate 1 (good-for kept + sparse bad-for): *“Grab at THROW range. Good against a grounded opponent when ahead or even. Bad when you are hurt, behind, or the opponent is jumping.”*
  - H9-length; expect over-suppress risk (H9 `cr_lk`, H11 `retreat`). Rejected for this lock: gentler good-for-only narrow (cand 2); `block` restore (cand 3 — better after grab softens).
- **Outcome:** WR 0.20→0.27 (+7pp vs heur on this band); HP **−19.2→−9.6** (best S1 HP so far; beats heur −17.2). Grab count 229→168; among remaining grabs, `hp_danger=YES` contexts roughly halved. Seed 14 flipped loss→win; seeds 9/10 also flipped to wins (seed 3 win→loss). **THROW band still 100% `tick_throw`** when entered — no `block`/`shoryu`/`cr_lk` spillover. Defense/specials still zero. MID less retreat-heavy (53/98 vs H13 81/112).
- **Why promote:** Clear HP lift + small WR edge vs H13/heuristic without H11-style erase. Sparse bad-for on grab is a real lever (volume + danger-context cut). Keep as baseline to layer defense / THROW mix open next. Mechanism is **partial** (fewer/safer grabs, not a healthy THROW split).
- **Why not freeze:** N=15; THROW collapse intact; toolkit still empty; WR only +7pp vs heur with Wilson CI overlapping; mix not hold-out-ready. H9 still higher WR (0.33) with living defense — different character.
- **Follow-up (do not lose):**
  1. Next preferred: soft **`block`** restore (cand 3 family) or sparse bad-for / good-for nudge on defense/`shoryu` now that grab volume is down — one skill; watch whether THROW can open without grab erase.
  2. If THROW stays mono-grab: stronger `tick_throw` brake or instructions-only “guard when threatened” amplify — **not** same lock as criteria.
  3. Optional: MID `retreat` bad-for if approach stays healthy.
  4. Bookmark commit (agent text + this log); not freeze.
  5. Do **not** change order in the same lock as a criteria/instructions edit.
- **Caveats:** N=15 noise; do **not** freeze. Confirms sparse bad-for on `tick_throw` can improve HP/WR without deleting grab — does **not** claim THROW mix is solved.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=20c975c` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h14_system_one_0_14`.

### H15
- **Promote:** n (reverted schema/`THROW` label + synced tokens — working baseline stays H14).
- **Background / design intent:**
  - Target confound: closest-band token `THROW` string-similar to skill `tick_throw` (and criteria “Grab at THROW…”) may cause sticky mono-grab on `tev1:0.8b` (PRIOR_LEARNINGS THROW→throw script; H13–H14 THROW 100% grab).
  - Lever = **versioned compact_state label** only: rename band → `POINTBLANK` (no `throw`/`grab` stem), bump schema `v1`→`v2`, sync instructions/criteria **tokens** that name that band (same meaning). Skill id `tick_throw` unchanged (`V` locked). Cutoffs unchanged.
  - Success shape: closest band not 100% `tick_throw`; some defense/other skills appear. Fail: still mono-grab → affinity not string match.
- **Outcome:** WR flat vs H14 (0.27). HP worse (−18.5 vs −9.6). **Mechanism miss:** `POINTBLANK` still 172/172 `tick_throw`; toolkit still empty; MID retreat up (53→98). Danger grabs not improved vs H14.
- **Why not promote:** Confound test failed cleanly — renaming the band did not break grab monoculture. Do not keep v2 labels; restore H14 baseline (`THROW` / schema v1 / H14 criteria).
- **Follow-up (do not lose):**
  1. Closest-band mono-grab is **not** primarily `THROW`↔`tick_throw` string match (under this rename). Resume H14 follow-ups: soft **`block`** restore or defense/`shoryu` nudge so threatened beats have a competitor.
  2. Optional later: rename is exhausted for this stem; don’t burn `CLINCH`/`CONTACT` unless a new angle appears.
  3. Do **not** change order in the same lock as a criteria/instructions edit.
- **Caveats:** N=15; skill key still contains `throw` (forbidden to rename `V`) — residual token overlap in the choice menu only. **Do not freeze.**
- **Refs:** eval `config_hash=1a2ff422d703` (schema v2 at run; reverted), `git_commit=9879eab` (working-tree labels; uncommitted at run). Run dump: `results/runs/h15_system_one_0_14`.

### H16
- **Promote:** n (reverted `block` to H12/H14 text — working baseline stays H14).
- **Background / design intent:**
  - After H15 killed the `THROW`↔`tick_throw` naming confound, resume H14 follow-up: give threatened THROW/NEAR beats a **positive competitor** so grab bad-for has somewhere to go.
  - Lever = one `SKILL_CRITERIA["block"]` rewrite only. Locked wording: *“Defensive guard. Good at THROW or NEAR when you are hurt, behind, or expect a hit.”* (mirrors H14 grab bad-for contexts; no cross-skill “instead of grab”).
- **Outcome:** WR flat (0.27). HP slightly worse (−11.9 vs −9.6). **`block` never chosen** (0). THROW still 100% grab (185; volume up). Seed W/L nearly identical to H14 — change look inert on the wire for this model.
- **Why not promote:** Mechanism miss (intended skill stay-zero, H10-family). Do not keep.
- **Follow-up (do not lose):**
  1. Soft `block` good-for alone looks inert under H12+H13+H14 — next options: stronger `tick_throw` brake; **`st_mp` sparse bad-for** (NEAR jab-into-danger); instructions-only “guard when threatened” amplify; or order-only bump `block` earlier (separate lock). Don’t burn another mild `block` paraphrase.
  2. H9 had living `block` under a different criteria map — restoring defense may need a different substrate, not one soft invite on this path.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; do **not** freeze.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=9879eab` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h16_system_one_0_14`.

### H17
- **Promote:** n (reverted `hadouken` to H12 text — working baseline stays H14).
- **Background / design intent:**
  - Hypothesis: abstract “projectile / space control” may not read as an offensive damaging option on `tev1:0.8b` vs punch/grab verbs.
  - Lever = one `SKILL_CRITERIA["hadouken"]` rewrite only. Locked: *“A mid-range attack that throws a fireball and can damage the opponent. Good at MID or FAR.”*
- **Outcome:** WR 0.27→0.33 / HP flat (−9.4 vs −9.6) but **intended skill never fired** (`hadouken` 0). Same band collapses as H14. Seed-0 flip looks like N=15 noise, not fireball literacy.
- **Why not promote:** Mechanism miss (H2/H10 lesson — WR bump with count 0 is not attribution). Do not keep.
- **Follow-up (do not lose):**
  1. Soft `hadouken` prose family (H10 + H17) looks exhausted on this scaffold — prefer **order-only** bump of `hadouken` earlier, or try **`shoryu` attack literacy** (cand 2) knowing H12 map killed living shoryu once already.
  2. Don’t burn another hadouken paraphrase; band-script / list-position likely dominate.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; do **not** freeze.
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=9879eab` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h17_system_one_0_14`.

### H18
- **Promote:** n (reverted instructions + criteria append — working baseline stays H14).
- **Background / design intent:**
  - Hypothesis: tiny model lacks hit/chip literacy; append proxy `(dmg X/chip Y)` on every criteria line + instructions legend (symmetric both ways; THROW glossed as closest) without rewriting role/good-for prose.
  - **Dual-field lock** (operator override of one-lever split): instructions glossary + full-map numeric append together. Attribution muddy by design; length-overwhelm risk called out pre-lock.
  - Kept H14 `tick_throw` bad-for; H6 order; H12 role sentences.
- **Outcome:** WR 0.27→**0.00**; HP −9.6→**−85.5**. **`block` finally non-zero** (195) but overshot: THROW 100% block (grab erased); MID 100% retreat; `tick_throw` 0; FAR split walk_in/retreat. Specials still 0. Latency median up (~32→40 ms) — longer prompt tax.
- **Why not promote:** Catastrophic WR/HP + new collapses. Chip/mitigation emphasis likely sticky-picked guard + backdash; dual-field + length may have drowned measured-pressure identity.
- **Follow-up (do not lose):**
  1. Full-map dmg/chip + long legend looks **dangerous** on `tev1:0.8b` under H14 — don’t retry the same dual package. If revisiting numbers: much shorter legend **or** numbers on offense-only skills (no block mitigation clause) as a narrower hyp.
  2. Resume pre-H18 leftovers: order-only `hadouken`/`block` bump; `st_mp` sparse bad-for; `shoryu` literacy — one lever.
  3. Positive signal: mitigation text *can* wake `block` (H16 soft invite could not) — but needs a brake so it doesn’t delete grab/pressure.
  4. Do **not** change order in the same lock as a criteria/instructions edit.
- **Caveats:** N=15; dual-field → cannot split “legend vs numbers” credit. **Do not freeze.**
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h18_system_one_0_14`.

### H19
- **Promote:** n (reverted early-`block` order — working baseline stays H14 / H6 order).
- **Background / design intent:**
  - Target: H14 THROW grab mono + empty defense toolkit; H16 soft `block` invite inert; H18 chip flood woke `block` but overshot.
  - Lever = **criteria order only** — move `block` after movement, before poke trio so threatened beats see guard earlier without prose edits.
  - Locked order: `walk_in → retreat → block → st_mp → st_mk → cr_lk → jump_in_jmk → hadouken → shoryu → tick_throw`. H14 prose / H13 instructions frozen.
- **Outcome:** WR 0.27→**0.00**; HP −9.6→**−32.1**. **Mechanism half-hit:** `block` finally non-zero (116) — all NEAR, mostly `hp_danger=YES` (80 EVEN / 25 BEHIND). **Did not open THROW** (still 180/180 `tick_throw`). Collateral: NEAR jab thinned (st_mp 101→32); FAR walk_in inflated (63→165); all 15 seeds losses.
- **Why not promote:** Scoreboard crash; intended THROW competitor miss; NEAR pressure eroded. Do not keep early-`block` order.
- **Follow-up (do not lose):**
  1. Early-`block` order wakes NEAR turtle, not THROW mix — don’t retry the same slot. Milder order (e.g. `block` after `st_mp` only) is optional later; prefer other levers next.
  2. Resume pre-H19 leftovers: **`st_mp` sparse bad-for**; stronger `tick_throw` brake; **`shoryu` literacy**; order-only `hadouken` bump — one lever.
  3. Positive signal: presentation order *can* wake `block` without chip numbers (contrast H16 inert prose) — but needs a slot that doesn’t eat NEAR jab / still leave THROW grab mono.
  4. Do **not** change order in the same lock as a criteria/instructions edit.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4d618b5` (working-tree order; uncommitted at run). Run dump: `results/runs/h19_system_one_0_14`.

### H20
- **Promote:** n (reverted `st_mp` to H12/H14 text — working baseline stays H14).
- **Background / design intent:**
  - Target: H14 NEAR 100% `st_mp` with many jabs under `hp_danger=YES` / BEHIND (diagnose: 34 YES EVEN, 15 YES BEHIND, …).
  - Lever = one `SKILL_CRITERIA["st_mp"]` rewrite only — sparse bad-for mirroring H14 grab brake.
  - Locked: *“Short standing punch for close pressure. Good as active offense at NEAR. Bad when you are hurt, behind, or the opponent is jumping.”*
- **Outcome:** WR 0.27→**0.13**; HP −9.6→**−18.1**. `st_mp` 101→74; tiny `block` spillover (10, all NEAR / YES EVEN). Danger jabs only partly cut (YES EVEN 34→20). NEAR still ≥85% jab; THROW still 100% grab. Seeds 9/10 flipped win→loss; seed 8/14 wins held.
- **Why not promote:** Scoreboard worse than H14 and below heuristic WR; mechanism too weak to open NEAR healthily. Do not keep.
- **Follow-up (do not lose):**
  1. H14-style sparse bad-for on `st_mp` is a soft miss (unlike grab) — don’t retry the same mirror string. Prefer other leftovers: stronger `tick_throw` brake; **`shoryu` literacy**; order-only `hadouken` bump.
  2. Tiny `block` spillover under jab brake is a weak positive vs H16 inert invite — but not enough to keep this row.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4d618b5` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h20_system_one_0_14`.

### H21
- **Promote:** n (reverted `tick_throw` to H14 text — working baseline stays H14).
- **Background / design intent:**
  - Target: H14 THROW 100% grab; operator worry that “Grab at THROW range.” reads as a command biasing THROW→grab.
  - Lever = one `SKILL_CRITERIA["tick_throw"]` rewrite: descriptive role + stronger good-for/bad-for (drop even from good; add even to bad).
  - Locked: *“A close-range grab. Good only when ahead against a grounded opponent. Bad when you are hurt, behind, even, or the opponent is jumping.”*
- **Outcome:** WR 0.27→**0.00**; HP −9.6→**−64**. Grab 168→**12** (over-suppress). **THROW mix finally split** (block 58 / retreat 36 / tick_throw 12) — first non-mono THROW on this H12+H13+H14 path — but remaining grabs often still BEHIND; NEAR jab mono intact; MID more retreat-heavy; all seeds losses.
- **Why not promote:** Catastrophic scoreboard; mechanism overshot (H11-family erase). Do not keep.
- **Follow-up (do not lose):**
  1. Stronger brake + descriptive open **together** opens THROW but kills the H14 pressure/HP story — don’t retry this package. Optional later: **descriptive open alone** (keep H14 good/bad) to isolate the command-bias hypothesis; or mild good-for tweak without “even” in bad-for.
  2. Positive signal: THROW *can* leave grab mono without order/chip — soft competitor was `block`/`retreat`, not specials.
  3. Resume other leftovers: order-only `hadouken` bump; `shoryu` attack literacy — one lever.
  4. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; dual intent (descriptive + stronger brake) muddies attribution. **Do not freeze.**
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4d618b5` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h21_system_one_0_14`.

### H22
- **Promote:** n (reverted `tick_throw` to H14 text — working baseline stays H14).
- **Background / design intent:**
  - Isolate H21’s descriptive-open / command-bias idea **without** the stronger brake that erased grab.
  - Lever = one `SKILL_CRITERIA["tick_throw"]` rewrite: descriptive role + “Good at THROW…” band (like other skills’ “Good at MID or FAR”); keep H14 good/bad clauses.
  - Locked: *“A close-range grab. Good at THROW against a grounded opponent when ahead or even. Bad when you are hurt, behind, or the opponent is jumping.”*
- **Outcome:** WR 0.27→0.20; HP −9.6→−14.3. Mix ≈ H14 (grab 175 vs 168); **THROW still 100% tick_throw**; danger-context profile unchanged; seed 10 flipped win→loss. No `block` spillover (contrast H21).
- **Why not promote:** Mechanism miss on mono-grab + slight scoreboard regress. Soft rename alone does not open THROW.
- **Follow-up (do not lose):**
  1. Descriptive / “Good at THROW” family looks **inert** under H14 good/bad — don’t burn more paraphrases. H21’s THROW open needed the stronger brake (and paid WR/HP).
  2. Resume non-grab leftovers: order-only `hadouken` bump; `shoryu` attack literacy; optional mild middle-ground grab brake later (between H14 and H21) if revisiting THROW.
  3. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=f8a153056ebb`, eval `git_commit=4d618b5` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h22_system_one_0_14`.

### H23
- **Promote:** n (reverted schema v3 / NL / POINTBLANK + synced tokens — working baseline stays H14 / compact_state v1).
- **Background / design intent:**
  - Hypothesis: v1 `key=value` lacks meaning for tiny models; `THROW` confounds with `tick_throw` especially in NL. Prefer explicit sentences + POINTBLANK + drop unused meter / redundant HP bands (score carries lead).
  - Lever = **versioned compact_state presentation** (schema v3) + sync band tokens in instructions/criteria. Cutoffs unchanged. H14 grab bad-for meaning + H6 order kept.
  - Locked style (abbrev): *“You are at {BAND} range…. Your health is [low enough to be in danger|not in the danger zone]. You are {ahead|behind|even} on health compared to your opponent. You are [on the ground|jumping]. Your opponent is …. {N} seconds left…. {W} round wins for you, {L} for your opponent.”*
- **Outcome:** WR 0.27→**0.00**; HP −9.6→**−75.4**. **Closest band opened** (POINTBLANK: cr_lk 61 / block 23 / shoryu 18 / tick_throw 4) — first non-mono closest band on this path without H21’s grab erase package. `shoryu` finally non-zero (18 attempts, 0 successes). But measured-pressure identity died: retreat-led MID/FAR; walk_in 108→33; grab 168→6; all seeds losses. Latency not worse (~32 ms).
- **Why not promote:** Catastrophic scoreboard; dual NL+POINTBLANK+field-drop muddy; do not keep as baseline.
- **Follow-up (do not lose):**
  1. NL+POINTBLANK **can** open closest band and wake defense/DP — but current sentence package over-triggers retreat/`cr_lk` under “behind/danger” language (retreat focus mostly YES+BEHIND). Don’t retry the full package.
  2. Optional later isolates: NL **keeping THROW** (format only); or POINTBLANK **keeping v1 key=value** (H15 already negative on that alone); or shorter NL without repeating danger+behind.
  3. Resume criteria/order leftovers on H14/v1: `hadouken` order bump; milder grab middle-ground — one lever.
  4. Diagnose/trial parsers kept dual v1/v3 so H23 dumps remain readable after revert.
- **Caveats:** N=15; dual presentation hyp. **Do not freeze.**
- **Refs:** eval `config_hash=99f9572bd2c5` (schema v3 at run; reverted), `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h23_system_one_0_14`.

### H24
- **Promote:** y (**scaffold** — keep NL v3 + POINTBLANK + demanding instructions as working baseline for later criteria hyps). **Not** an outcome keep; **not** US9 freeze. H14 remains last outcome bookmark if this path fails.
- **Background / design intent:**
  - Stay on H23 NL family; add **demanding instructions** to fix H23 retreat-when-behind collapse without reverting state format.
  - Dual lock (operator): schema v3 NL+POINTBLANK re-applied + instructions rewrite. Criteria meaning/order frozen (H14 bad-for + H6); band tokens synced to POINTBLANK.
  - Locked instructions: Job frame → Fighting Style (forward pressure; POINTBLANK as grab/low/defense/anti-air mix; do not spam retreat when behind) → Distance Bands → Game notes (damage on hit; jumping only hittable by anti-air).
- **Outcome vs H23:** WR still 0; HP −75.4→**−50.7**. **Anti-retreat worked:** retreat 96→27; FAR **100% walk_in** (141) — including many `hp_danger=YES` BEHIND walks (instructions overrode NL “behind” backdash). Closest band still open (not grab mono) but **POINTBLANK block-led** 123/211 (danger/behind contexts). `shoryu` held (~16). Grab still rare (12). Latency up slightly (~35 ms).
- **Why promote (scaffold):** Instructions are a real lever on NL state — restored forward FAR identity that H23 lost, without bringing back THROW grab mono. Useful substrate to criteria-edit POINTBLANK turtle / offense next. Attribution: demanding style text (esp. anti-retreat), not a criteria edit.
- **Why not freeze:** WR 0; HP far below H14/heur; POINTBLANK block collapse; dual hyp.
- **Follow-up (do not lose):**
  1. Next preferred on this scaffold: criteria-only to open POINTBLANK offense (sparse `block` bad-for, or `cr_lk`/`st_mp` nudge) — one skill; watch retreat regression.
  2. Optional: soften “jumping opponents can only be hit by an anti-air” if it over-narrows.
  3. H14 outcome path still available via `git checkout` of promote bookmark / re-declare v1+H13 instructions.
  4. Bookmark commit recommended (agent + compact_state + configs + hyp log); not freeze.
- **Caveats:** N=15; dual field. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h24_system_one_0_14`.

### H25
- **Promote:** n (reverted full-map criteria to H24 text — working baseline stays H24 scaffold: v3 NL + demanding instructions + pre-H25 criteria).
- **Background / design intent:**
  - Synergize `SKILL_CRITERIA` with NL compact_state vocabulary (`… range`, in danger, ahead/behind/even on health, on the ground / jumping) + light `hadouken` “can damage” cue.
  - Lever = full-map criteria style (H12-family). Instructions/order/state frozen at H24.
- **Outcome:** WR still 0. HP −50.7→**−37.6** but **games much shorter** (decisions 452→222; FAR n 141→28). Block turtle broken (142→9). Grab returned at POINTBLANK (43/74). `shoryu` 16→45 (almost all `opp_air=YES`, 0 successes). **`hadouken` still 0**. `st_mp` MID-heavy; retreat erased.
- **Why not promote:** Unstable short-game offense mash; intended fireball still inert; loses H24’s long FAR approach sample. Do not keep as baseline.
- **Follow-up (do not lose):**
  1. Full-map NL-sync overshot — prefer **one-skill** NL-align next (e.g. `block` anti-spam only, or `tick_throw` health-phrase bad-for) on H24 criteria.
  2. `hadouken` prose still inert under this scaffold — order-only bump more plausible than another mild damage paraphrase.
  3. Positive: NL-aligned `shoryu` + “opponent is jumping” is readable; block “not only answer” cut turtle.
  4. Do **not** change order in the same lock as a criteria edit.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h25_system_one_0_14`.

### H26
- **Promote:** n (reverted `hadouken` order to H6/H24 — working baseline stays H24 scaffold).
- **Background / design intent:**
  - Goal: non-zero `hadouken` without drastic mix change. Prose exhausted (H10/H17/H25); try smallest order bump.
  - Lever = order only: `… → block → hadouken → jump_in_jmk → shoryu → tick_throw`.
- **Outcome:** **`hadouken` still 0**. WR/HP/mix ≈ H24 (slightly more MID retreat). Mechanism miss — post-block position not enough salience on this scaffold.
- **Why not promote:** Intended skill stay-zero; nothing to keep.
- **Follow-up (do not lose):**
  1. Next hadouken try: **cand 2** (after `st_mk`, before `cr_lk`) — MID-neighbor slot; expect more fireballs and more collateral than H26.
  2. Cand 3 (after movement) only if 2 fails and operator accepts FAR risk.
  3. Do **not** bundle with criteria/instructions in the same lock.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree order; uncommitted at run). Run dump: `results/runs/h26_system_one_0_14`.

### H27
- **Promote:** n (reverted MID-neighbor `hadouken` order — working baseline stays H24 scaffold / H6 order).
- **Background / design intent:**
  - After H26 post-block bump stayed 0, try cand 2: place `hadouken` with MID poke family (`after st_mk`, before `cr_lk`). Order only.
- **Outcome:** **`hadouken` still 0**. HP slightly better (−41.3 vs H24 −50.7) but WR 0; mix shifted (more walk_in/grab/retreat; `shoryu` 16→2). MID remains retreat-led — fireball never competed there.
- **Why not promote:** Mechanism miss on intended skill; collateral mix drift without payoff.
- **Follow-up (do not lose):**
  1. On H24 scaffold, mid/late order bumps look **exhausted** for waking `hadouken` (H26+H27). Remaining order try = **cand 3** (after movement / before pokes) with accepted FAR-spam risk — or stop chasing fireballs on this path.
  2. Only prior non-zero was H5 (full offense-early, different criteria/instructions era) with just 4 hadouken — not a clean “gentle insert” precedent.
  3. Do **not** bundle with criteria/instructions in the same lock.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree order; uncommitted at run). Run dump: `results/runs/h27_system_one_0_14`.

### H28
- **Promote:** n (reverted post-movement `hadouken` order — working baseline stays H24 scaffold / H6 order).
- **Background / design intent:**
  - Last mid-list order try: `walk_in → retreat → hadouken → st_mp → …`. Order only; prose/instructions/state frozen.
  - Confirmed emit order reached the model (`system_one_questions` key order matched lock).
- **Outcome:** **`hadouken` still 0**. FAR still 100% walk_in; MID retreat-led; no fireball spillover. HP −41.1 / WR 0.
- **Why not promote:** Mechanism miss despite early-after-movement salience.
- **Follow-up (do not lose):**
  1. On H24 scaffold, **all non-first order bumps failed** (H26–H28). Next: **`hadouken` first in entire `SKILL_CRITERIA` list** (before `walk_in`) — max presentation bias; expect FAR identity risk.
  2. If still 0: instructions-only fireball line, or rename/criteria that avoid “projectile” (model may not map word→skill id).
  3. H5’s tiny non-zero (4) was under different instructions/criteria era — not reproducible by gentle order on H24 alone.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree order; uncommitted at run). Run dump: `results/runs/h28_system_one_0_14`.

### H29
- **Promote:** n (reverted MID long-range instructions clause — working baseline stays H24 scaffold).
- **Background / design intent:**
  - After H26–H28 order bumps left `hadouken` at 0, try soft instructions: Fighting Style had jobs for FAR/NEAR/POINTBLANK but **none for MID** (MID filled with retreat/st_mp/walk_in).
  - Lever = instructions only. Locked insert: *at MID contest with long-range attacks that hit from a distance* (no skill name / no if-then routing). Criteria/order/state frozen at H24.
- **Outcome:** **`hadouken` still 0**. WR 0; HP worse (−57.1 vs H24 −50.7). Spillover = `st_mp` surge (68→120) + tiny `jump_in_jmk` (2); `cr_lk` erased (36→0); MID still retreat-led; FAR walk_in held.
- **Why not promote:** Mechanism miss on intended skill + scoreboard regress; “long-range” read as jab/jump-in, not fireball id.
- **Follow-up (do not lose):**
  1. Soft MID style without naming the skill looks **exhausted** for waking `hadouken` on H24 — next: **criteria cand 2** (MID-only attack literacy, drop projectile/FAR) or **order-first** (cand 3) with accepted FAR risk; or name the action more explicitly in instructions (“fireball / screen projectile”) knowing H1 dropped FG slang on purpose.
  2. Do **not** retry another vague “long-range / distance” instructions paraphrase.
  3. Do **not** bundle with criteria/order in the same lock.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree instructions; uncommitted at run). Run dump: `results/runs/h29_system_one_0_14`.

### H30
- **Promote:** n (reverted `hadouken` criteria — working baseline stays H24 scaffold).
- **Background / design intent:**
  - After H29 soft MID instructions spilled to jab/jump-in without waking fireball id, try criteria cand 2 from prior cycle.
  - Lever = one `SKILL_CRITERIA["hadouken"]` rewrite only. Locked: *“A long-range attack that hits from across the screen. Good as offense at MID.”* (drop projectile/space/FAR vs H10/H17; MID-only so FAR walk_in script is not fought).
- **Outcome:** **`hadouken` still 0**. WR 0; HP worse (−60.4 vs H24 −50.7). Mix ≈ H24 with more MID retreat; no fireball spillover.
- **Why not promote:** Mechanism miss; attack-literacy criteria family still inert on H24 (joins H10/H17/H25).
- **Follow-up (do not lose):**
  1. Soft `hadouken` prose on H24 looks **exhausted** — remaining leftover = **order-first** (`hadouken` before `walk_in`) with accepted FAR-identity risk, or instructions that **name** fireball/projectile explicitly (H29 avoided naming).
  2. Don’t burn another MID/across-screen paraphrase.
  3. Do **not** bundle with order/instructions in the same lock.
- **Caveats:** N=15; **do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h30_system_one_0_14`.

### H31
- **Promote:** y (**scaffold** — keep MID longer-range instructions + `hadouken` distance/MID criteria as working baseline). **Not** an outcome keep vs H14; **not** US9 freeze.
- **Background / design intent:**
  - Hadouken chase: criteria-alone (H10/H17/H30) and order-alone (H26–H28) and soft MID instructions-alone (H29) all stayed at 0. Operator allowed dual lock (≤3) with metric care.
  - Locked package (2): **(A)** instructions MID style clause without skill names — *“at MID longer-range attacks can work”* (parallel to FAR/NEAR/POINTBLANK jobs; no fireball/`hadouken` in instructions). **(B2)** criteria *“A distance attack (hadouken). Good as offense at MID.”* Order/state/other criteria frozen at H24.
  - Hypothesis: H29’s long-range MID style spilled to `st_mp` because criteria didn’t bind the skill id; pairing style + “distance attack (hadouken)” MID-only criteria should route the intent without FAR fight.
- **Outcome:** **First clean non-zero `hadouken` on H24 path** — 37, **100% MID**, mostly `hp_danger=NO` EVEN/AHEAD. WR 0→0.07; HP −50.7→**−38.9**. FAR walk_in held 100%. POINTBLANK still mixed (block/cr_lk/st_mp/shoryu/grab). MID now hadouken/retreat split (37/37) instead of retreat+jab mush. Seed 2 win (+26) was hadouken-led. **0 recorded hadouken successes** (attempts only). Dual-field → cannot split A vs B2 credit.
- **Why promote (scaffold):** Intended skill finally fires in the right band without destroying FAR identity or collapsing scoreboard (HP improved). Useful substrate for later single-lever refine (success rate / MID retreat share / order). Not an outcome keep vs H14 (WR/HP still far below).
- **Why not freeze:** WR still ~0; HP << H14/heur; N=15; dual hyp; specials successes still 0.
- **Follow-up (do not lose):**
  1. Next single-lever on this baseline — e.g. mild `retreat` MID brake, hadouken criteria timing/safety, or order bump — **one** at a time unless operator re-opens multi.
  2. Order-first leftover still available if this path stalls; less urgent now that count > 0.
  3. Bookmark commit recommended (agent text + this log); revive with `git checkout <sha> -- src/agents/system_one.py`.
- **Caveats:** N=15; dual lock. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h31_system_one_0_14`.
- **Mechanics lesson (why this woke hadouken):** See operator note after promote — dual **demand signal** (instructions create a MID job) + **menu binding** (criteria maps “distance/longer-range” → skill id `hadouken`). Either alone was insufficient on this model/scaffold.

### H32
- **Promote:** n (reverted Block D instructions + `walk_in`/`retreat` criteria — working baseline stays H31).
- **Background / design intent:**
  - Target: H31 wipeouts / short games / FAR walk-into-danger (instructions previously punished retreat-when-behind).
  - Operator lock = Block D (≤3): **(1)** instructions append *“When your health is in the danger zone, do not walk straight in from FAR — make space or contest from MID instead.”* **(2)** `walk_in` *“…and you are not already in danger.”* **(3)** `retreat` *“Good at FAR when your health is in danger. Not for POINTBLANK or NEAR.”* Deliberately omitted H11’s “instead of walking in” contrast phrase. Hadouken/order/state frozen at H31.
- **Outcome:** WR 0.07→0.13 (seed 1 flipped) but HP **−38.9→−76**. **Mechanism overshot (H11 family):** FAR walk_in 64→18 / retreat 0→64; retreat total 37→90 (all `hp_danger=YES`, mostly BEHIND). Hadouken MID count held (38). Collateral: POINTBLANK `walk_in` 37 (odd spill); NEAR block-led; `st_mp` 54→16. No ≥85% single-skill collapse, but FAR identity flipped.
- **Why not promote:** Intended anti-wipeout became FAR retreat spam + worse HP; do not keep. Omitting “instead of walking in” was **not** enough to avoid H11-class FAR retreat sticky.
- **Follow-up (do not lose):**
  1. Soft FAR-danger `retreat` invite + danger-zone anti-walk instructions look **exhausted / dangerous** on this scaffold — don’t retry the same package. Prefer Blocks A/B/C/E leftovers (MID contest, hadouken quality, close pressure) that leave FAR walk_in alone.
  2. If revisiting survival later: much narrower lever (e.g. `walk_in` danger brake **alone**, no `retreat` rewrite) — dual FAR walk+retreat in one lock muddies attribution and overshoots.
  3. Hadouken MID open survived the collateral — keep treating H31 fireball substrate as intact.
  4. Do **not** freeze.
- **Caveats:** N=15; ≤3 dual-field → cannot split instructions vs `walk_in` vs `retreat` credit. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h32_system_one_0_14`.

### H33
- **Promote:** y (outcome keep — **not** US9 freeze). Working baseline = Block E text on H31 order/state (hadouken “room” + retreat MID anti-default + MID contest instructions).
- **Background / design intent:**
  - After H32 FAR-retreat blow-up, pick safest non-FAR improvement: **Block E** (minimal MID tip). Leave `walk_in`/FAR alone; tip MID toward contest over backdash; keep hadouken id-bind with mild “when you have room.”
  - Locked (≤3): **(1)** `hadouken` *“A distance attack (hadouken). Good as offense at MID when you have room.”* **(2)** `retreat` *“Step back to make space. Good when unsafe. Bad as the default answer at MID.”* **(3)** instructions insert *“Prefer contesting at MID over repeated backdashes.”* (H31 MID longer-range clause kept adjacent).
- **Outcome:** WR 0.07→**0.27** (+7pp vs heur on this band); HP −38.9→**−23.9** (still behind H14 −9.6 / heur −17.2). FAR walk_in held 100% (H32 landmine avoided). Games longer (425 decisions). **Intended MID mechanism missed:** retreat 37→68 all at MID (now includes many `hp_danger=NO`); hadouken 37→14 (almost only AHEAD). Spillover = H14-ish pressure: tick_throw 18→101, block up, POINTBLANK mix collapsed toward grab/block; `cr_lk`/`shoryu` nearly erased. Wins on seeds 9–12.
- **Why promote (outcome):** Clear WR/HP lift vs H31 and heur WR without H11/H32 FAR collapse. Keep as working baseline even though MID contest text did not land as designed — attribution is messy (≤3 dual) and likely “longer games + grab/block pressure,” not cleaner fireballs. Not freeze (HP still short of heur; mix regressions; N=15).
- **Follow-up (do not lose):**
  1. Next hyps on this baseline: soft **MID retreat brake that actually cuts safe backdashes** (H33 “bad as default at MID” failed / inverted); or restore light POINTBLANK variety (`cr_lk`/`shoryu`) without killing the WR lift; or mild hadouken volume restore without undoing scoreboard.
  2. Don’t re-open FAR-danger retreat packages.
  3. H14 remains HP bookmark if this path stalls (`git checkout` promote sha for agent text).
  4. Bookmark commit recommended (agent text + this log); not freeze.
- **Caveats:** N=15; ≤3 dual-field; mechanism miss on MID. **Do not freeze** (WR CI overlaps; HP < heur; toolkit thinner than H31).
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=4d618b5` (working-tree; uncommitted at run). Run dump: `results/runs/h33_system_one_0_14`. Bookmark commit: `1ea1800`.

### H34
- **Promote:** n (reverted `retreat` to H33 text — working baseline stays H33).
- **Background / design intent:**
  - H33 weakness vs H14: MID retreat includes many `hp_danger=NO` (H14 retreats were all danger-YES). H33 “Bad as the default answer at MID” failed to cut safe backdashes.
  - Lever = one `SKILL_CRITERIA["retreat"]` rewrite only. Locked: *“Step back to make space. Good when unsafe. Bad at MID when you are not in danger.”*
  - Idea inventory considered but deferred: drop hadouken “room” cue; stronger grab brake; `cr_lk`/`st_mk` MID competitors; FAR walk_in-only; Block C close-pressure package.
- **Outcome:** Intended safe-retreat cut mostly landed (NO-danger retreats ~36→4; total 68→38; hadouken 14→41). **Scoreboard crashed** WR 0.27→0.07; HP slightly worse. Spillover = POINTBLANK **block turtle** (70→126) + thinner grab; lost wins on seeds 9/10/11 (seed 11 long walk_in/block). FAR still 100% walk_in.
- **Why not promote:** Mechanism half-hit on MID but destroyed H33 WR via defense overshoot. Do not keep.
- **Follow-up (do not lose):**
  1. Soft “bad when not in danger at MID” on `retreat` looks **dangerous** under H33 — cuts safe backdash but frees block monoculture at POINTBLANK. Don’t retry the same string.
  2. Next prefer levers that **raise HP without deleting grab pressure**: e.g. mild `tick_throw` danger-context tighten short of H21; or `block` anti-spam (“not only answer”) without touching retreat; or restore `st_mp`/low at POINTBLANK.
  3. Positive: explicit safe-MID bad-for *does* rebalance MID toward hadouken — useful if paired later with a POINTBLANK offense keep so block doesn’t eat the WR.
  4. Do **not** freeze.
- **Caveats:** N=15. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=1ea1800` (working-tree criteria; uncommitted at run). Run dump: `results/runs/h34_system_one_0_14`.

### H35
- **Promote:** y (outcome keep — **not** US9 freeze). Working baseline = H35 criteria trio on H33 instructions + H6 order + v3 state.
- **Background / design intent:**
  - H34 taught: safe-MID `retreat` bad-for *works* for MID/hadouken but alone frees POINTBLANK **block turtle** and kills WR. H34 follow-up: pair that brake with a POINTBLANK offense/defense keep.
  - Locked ≤3 criteria (instructions untouched): **(1)** H34 `retreat` *“Good when unsafe. Bad at MID when you are not in danger.”* **(2)** `block` append H25-style *“Not your only answer every close beat.”* **(3)** `hadouken` drop “when you have room” → *“A distance attack (hadouken). Good as offense at MID.”* so MID has a clear destination when not backdashing.
- **Outcome:** WR 0.27→**0.33** (+13pp vs heur); HP −23.9→**−15.9** (≈ heur −17.2; still short of H14 −9.6). **Mechanism matched the package:** retreat 68→29 and **100% danger-YES** (safe MID backdashes gone); hadouken 14→58 all MID; block 73→48 (POINTBLANK 70→35) still danger-context; FAR walk_in held; grab pressure roughly kept (96 vs 101). Wins on seeds 2/4/9/11/12.
- **Why promote:** First clear H33→better outcome with intended MID+defense balance (unlike H33’s MID-mechanism miss). Beats heur WR by ~+13pp and closes most of the HP gap to heur without H32 FAR collapse or H34 turtle. Dual ≤3 → cannot split credit across the three criteria. Not freeze (N=15; HP < H14; 0 hadouken successes; Wilson CI still wide).
- **Follow-up (do not lose):**
  1. H36–H37 showed grab “not in danger” good-for and `st_mp`@POINTBLANK destroy this baseline — **do not** retry; see **Model dynamics** above.
  2. Next HP probes off the grab attractor: soft `cr_lk` POINTBLANK presence; mild hadouken grounded/space; instructions mix amplify.
  3. Optional isolate later: which of the three H35 lines was necessary — only if attribution matters for the paper.
  4. Bookmark commit done: `392e05f`; not freeze.
- **Caveats:** N=15; ≤3 dual-field. **Do not freeze** yet — close to heur HP but hold-out needs freeze discipline; mix still grab-heavy at POINTBLANK.
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=1ea1800` (working-tree; uncommitted at run). Run dump: `results/runs/h35_system_one_0_14`. Bookmark commit: `392e05f`.

### H36
- **Promote:** n (reverted `tick_throw` + `st_mp` — working baseline stays H35).
- **Background / design intent:**
  - Target: H35 HP gap vs H14; ~30+ grabs still in hurt/air/behind despite bad-for; POINTBLANK ≈ grab/block only (`cr_lk`/`st_mp` at PB = 0).
  - Locked ≤2: **(1)** `tick_throw` good-for adds *“and you are not in danger”* (short of H21 “only ahead / bad when even”). **(2)** `st_mp` *“Good … at NEAR or POINTBLANK when safe”* so grab brake has a destination (H34/H35 pairing lesson).
- **Outcome:** WR 0.33→**0.00**; HP −15.9→**−56.9**. **st_mp overshot** (POINTBLANK jab 73/131); hadouken nearly erased (58→2); grab thinned at PB (92→18) but **spilled to MID** (37). FAR held. All seeds losses.
- **Why not promote:** Catastrophic scoreboard; package destroyed MID fireball identity and H35 WR. Do not keep.
- **Follow-up (do not lose):**
  1. **Do not** invite `st_mp` at POINTBLANK on this scaffold — jab eats close and collateral-kills hadouken.
  2. Isolate later if needed: `tick_throw` “not in danger” good-for **alone** (no st_mp) — H36 dual cannot blame grab vs jab.
  3. Prefer other HP levers: soft `cr_lk` POINTBLANK presence; mild hadouken grounded/space cue; leave grab H14 text alone for now.
  4. Do **not** freeze.
- **Caveats:** N=15; ≤2 dual. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=392e05f` (working-tree; uncommitted at run). Run dump: `results/runs/h36_system_one_0_14`.

### H37
- **Promote:** n (reverted `tick_throw` to H35 — working baseline stays H35).
- **Background / design intent:**
  - Isolate H36’s grab half after jab invite proved catastrophic. Lever = one `tick_throw` rewrite: good-for *“…ahead or even and you are not in danger”*; bad-for unchanged; `st_mp` untouched.
- **Outcome:** WR still **0.00**; HP −52.9. **Not a soft brake:** grab volume *rose* (96→124); POINTBLANK collapsed ≥85% tick_throw; MID grab spill 33; hadouken 58→15. Danger/air grabs persisted. Confirms H36 wipe was not only the jab invite — this good-for clause alone destabilizes H35.
- **Why not promote:** Scoreboard + mechanism wrong-way on intended skill. Do not keep.
- **Follow-up (do not lose):**
  1. H14-style grab text on H35 looks **fragile to “not in danger” good-for tweaks** — don’t retry; H21 stronger brake already known-bad.
  2. Leave `tick_throw` frozen at H35/H14 meaning for now.
  3. Next HP levers: soft **`cr_lk`** POINTBLANK presence; mild **hadouken** grounded/space (not grab); instructions POINTBLANK mix amplify — avoid grab+jab family.
  4. Do **not** freeze.
- **Caveats:** N=15. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=392e05f` (working-tree; uncommitted at run). Run dump: `results/runs/h37_system_one_0_14`.

### H38
- **Promote:** y (outcome keep — **not** US9 freeze). Working baseline = H38 instructions lows amplify + `cr_lk` bind on H35 criteria/order/state. **Dual-field** — cannot split instructions vs `cr_lk` credit.
- **Background / design intent:**
  - H35 HP gap vs H14; POINTBLANK ≈ grab+block (`cr_lk` 0). After H36/H37 banned grab+jab, try H31-style **demand + menu bind** for lows: instructions sticky “lows part of POINTBLANK mix when grounded/safe” + criteria `cr_lk` “(cr_lk)… low option… Not when jumping/need defend.”
  - Cross-field complementary (not same-band grab brake + destination). Grab / hadouken / FAR / `st_mp` untouched.
- **Outcome:** WR flat **0.33**. HP **−15.9→−9.5** (ties H14; beats heur −17.2). **Intended `cr_lk` still 0.** Spillover: grab 96→60; block 48→94 (POINTBLANK block-led 87/173); **shoryu 7→37** (PB 30); MID hadouken **held** 58→60; FAR walk_in held. Seed 8 flipped loss→win; seed 11 win→loss (long walk_in/block); seed 14 −52→−20.
- **Why promote:** Scoreboard HP reclaim to best prior bookmark without killing MID fireball or WR — works *with* H35 attractors. Mechanism miss on `cr_lk` id (spill reads as closer mix → defense/DP, not low kick) but net healthy. Dual-field attribution muddy by design.
- **Why not freeze:** N=15; `cr_lk` still zero; POINTBLANK block-heavy; seed-11 turtle risk; Wilson WR CI overlaps.
- **Follow-up (do not lose):**
  1. `cr_lk` id-bind alone under H38 still dead — don’t burn another mild “(cr_lk)” paraphrase; next either accept shoryu/block as the close-mix story or try a different low bind (order bump / different verb) as its own hyp.
  2. Optional: soft `block` anti-spam tighten if POINTBLANK turtle grows; keep off grab text.
  3. Hadouken hygiene leftover still open but edits MID win attractor — prefer only after scoreboard stalls.
  4. Bookmark commit recommended (agent text + this log); not freeze.
  5. Do **not** re-open grab “not in danger” / `st_mp`@POINTBLANK.
- **Caveats:** N=15; ≤2 dual-field. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=392e05f` (working-tree; uncommitted at run). Run dump: `results/runs/h38_system_one_0_14`.

### H39
- **Promote:** y (outcome keep — **not** US9 freeze). Working baseline = H39 instructions offense-when-safe + `block` safe/ahead anti-spam on H38 criteria/order/state. **Dual-field** — cannot split instructions vs `block` credit.
- **Background / design intent:**
  - Target: H38 POINTBLANK turtle (block-led 87/173; seed 11 walk_in/block marathon flipped win→loss). Grab/`st_mp` criteria left alone (H36–H37 banned).
  - Locked ≤2 cross-field demand+bind: **(1)** instructions append *“prefer offense over holding every beat”* on the existing grounded/safe POINTBLANK lows clause. **(2)** criteria `block` tighten H35 anti-spam → *“…especially when you are safe and ahead.”*
- **Outcome:** WR 0.33→**0.67** (+47pp vs heur); HP −9.5→**+4.5** (first positive mean on this band). Block volume flat (94→96) but **offense filled the close mix**: `st_mp` 37→84 with **46 at POINTBLANK** (H38 had 0 PB jab); grab 60→37; hadouken **held/up** 60→70; retreat 25→9; seed 11 loss→win (+25). Collapse bands: NEAR 95% jab, MID 86% hadouken, FAR 100% walk_in — scoreboard-healthy but mix narrower.
- **Why promote:** Clear WR+HP lift past promote gate with MID fireball intact; seed-11 turtle fixed. Dual-field attribution muddy by design. Organic PB jab is spill from offense demand, not an H36-style criteria invite — still watch jab mono.
- **Why not freeze:** N=15; Wilson WR CI low ≈0.42 overlaps noise; `cr_lk` still 0; NEAR jab collapse; 0 special successes; operator may want one more stabilize cycle.
- **Follow-up (do not lose):**
  1. Do **not** criteria-invite `st_mp`@POINTBLANK or reopen grab “not in danger.”
  2. H40 showed dual leave-room on jab+fireball **wipes** the H39 economy — do not retry that package.
  3. H40/H41: dual jab+fireball leave-room wipes; AA demand+bind wakes AA but taxes WR — prefer freeze on H39 over more mix cosmetics.
  4. Bookmark commit recommended (agent text + this log); not freeze unless operator announces.
- **Caveats:** N=15; ≤2 dual-field. **Do not freeze** without explicit announce.
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=99fe9a0c` (working-tree; uncommitted at run). Run dump: `results/runs/h39_system_one_0_14`.

### H40
- **Promote:** n (reverted ≤3 leave-room package — working baseline stays H39).
- **Background / design intent:**
  - Operator asked for slightly more mix balance after H39 (NEAR jab mono 95%, MID fireball mono 86%, `shoryu` thinned), willing to trade some WR.
  - Locked ≤3 cross-band: (1) `st_mp` soft NEAR leave-room / not every beat; (2) `hadouken` soft MID leave-room when unsafe / not every beat; (3) `shoryu` Prefer-AA amplify as destination. Soft leave-room (not H7 hard anti-spam). Instructions / grab / `block` / FAR untouched. **Dual-field** — cannot split credit.
- **Outcome:** WR **0.67→0.13**; HP **+4.5→−35.6**. **`hadouken` erased** (70→0). `st_mp` 84→20 (PB jab gone); grab 37→147; block 96→148; POINTBLANK back to block/grab; MID became tick_throw+retreat. `shoryu` 18→8 (Prefer did not restore AA). Only seeds 2/11 won (long walk_in/block). Global identity shift, not a local rebalance.
- **Why not promote:** Scoreboard crash + win-attractor death. Mechanism opposite of intent.
- **Follow-up (do not lose):**
  1. Treat H39 NEAR/MID collapses as **coupled to the WR economy** — dual brakes on both = H36-class wipe family.
  2. H41 tried off-attractor AA demand+bind next (see H41).
  3. Do **not** stack leave-room on `st_mp`+`hadouken` again.
  4. Do **not** freeze.
- **Caveats:** N=15; ≤3 dual-field. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=c9286de` (working-tree H40 text; reverted after). Run dump: `results/runs/h40_system_one_0_14`.

### H41
- **Promote:** n (reverted AA demand+bind — working baseline stays H39).
- **Background / design intent:**
  - After H40, stay off jab/fireball criteria. Locked ≤2 H31/H38-style demand+bind for thinned AA: (1) instructions *“When the opponent is jumping, prefer anti-air over grounded punches.”* (2) criteria `shoryu` Good→Prefer. **Dual-field.**
- **Outcome:** WR **0.67→0.40**; HP **+4.5→−2.3** (still ≥ heur WR/HP). **Mechanism hit:** `shoryu` 18→33, all air contexts; NEAR 38/2→33/7 jab/shoryu (collapse opened); **`hadouken` held** 70→63. Cost: block 96→31; FAR walk_in 119→54 (shorter games); seed 11 win→loss; flipped losses on 3/9/14.
- **Why not promote:** Clear scoreboard regression vs H39. AA wake is real but not worth −27pp WR / defense+approach tax as new baseline. Keep H39; cite H41 as evidence that off-attractor AA bind works but is costly.
- **Follow-up (do not lose):**
  1. Strong case to **freeze H39** if softer AA probes still tax WR.
  2. Do not retry this exact ≤2 AA package on H39 unless hold-out fails for air reasons.
  3. H42 Prefer-alone done — not a midpoint; H43 = instructions half (see H43).
  4. Do **not** freeze without explicit announce.
- **Caveats:** N=15; ≤2 dual-field. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=c9286de` (working-tree H41 text; reverted after). Run dump: `results/runs/h41_system_one_0_14`.

### H42
- **Promote:** n (reverted Prefer-alone — working baseline stays H39 until H43 decision).
- **Background / design intent:**
  - Operator asked whether a soft midpoint between H39 and H41 exists. Logged “No clean dial” in Model dynamics; locked the remaining honest probe: isolate H41’s criteria half — `shoryu` Good→Prefer only; instructions unchanged (no jump→AA demand).
- **Outcome:** WR **0.67→0.40** (same point as H41, worse HP −17.2). **`shoryu` erased** (18→0). Hadouken held 63; block/FAR stayed H39-ish (109/127) — so Prefer-alone did **not** reproduce H41’s AA wake or its defense tax shape; it just lost WR/HP and killed AA. NEAR 100% jab. Not between H39 and H41.
- **Why not promote:** Scoreboard regression + mechanism miss on intended skill. Confirms AA wake in H41 required the instructions demand half; Prefer wording alone is not a softer dial.
- **Follow-up (do not lose):**
  1. H43 isolates the instructions half next.
  2. Do not retry Prefer-alone or full H41 AA package unless hold-out fails for air.
  3. Do **not** freeze without explicit announce.
- **Caveats:** N=15. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=c9286de` (working-tree H42 text; reverted after). Run dump: `results/runs/h42_system_one_0_14`.

### H43
- **Promote:** y (**scaffold** — working baseline = H39 + jump→AA instructions; `shoryu` stays Good. **Not** US9 freeze). Operator chose keep-to-dial: bookmark H43, then soften AA demand toward more block/longer games without re-adding Prefer.
- **Background / design intent:**
  - Operator deferred freeze; chose isolate H41’s **instructions** half before new-seed confirm. Lever = instructions only: append *“When the opponent is jumping, prefer anti-air over grounded punches.”* `shoryu` criteria stays H39 *Good…* (no Prefer). Single-lever.
- **Outcome:** WR **0.67** = H39; HP **+4.5** = H39 (same means; different seed flips: 4↓9↓ / 6↑7↑). **Mechanism hit:** `shoryu` 18→50 (mostly air; 3 grounded AHEAD mistargets); NEAR jab collapse opened (20/11); hadouken held 50. **Tax:** block 96→8; FAR walk_in 119→33; total decisions ~434→234 (much shorter games). PB now jab/shoryu/grab-led, almost no guard.
- **Attribution vs H41/H42:** Instructions demand alone ≈ AA wake **without** WR crash; Prefer alone ≈ AA death + WR crash; full H41 = demand+Prefer ≈ AA wake **with** WR crash — Prefer was the toxic add-on on this baseline.
- **Why promote (scaffold):** Flat scoreboard + intended AA/NEAR mix open — better substrate to *soften toward* H39’s defense than starting from H39 and re-pushing AA. H39 remains recoverable via promote bookmark `c9286de` (`git checkout c9286de -- src/agents/system_one.py`).
- **Follow-up (do not lose):**
  1. Bookmark commit (agent text + hyp log); then dial: soften jump→AA line (drop “over grounded punches” / milder “anti-air matters”) — **do not** re-add Prefer (H41).
  2. Optional confirm on seeds `15–29` after a dial lands or if scoreboard wobbles.
  3. Do **not** freeze without explicit announce.
- **Caveats:** N=15; identical WR/HP means ≠ identical trials; block near-zero is the dial target. **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=c9286de` (at run); bookmark `git_commit=7b1e6f8`. Run dump: `results/runs/h43_system_one_0_14`. H39 revive: `git checkout c9286de -- src/agents/system_one.py`.

### H44
- **Promote:** y (outcome keep — dialed midpoint mix; **not** US9 freeze). Working baseline = H43 soften *“anti-air matters.”* H43 (`7b1e6f8`) / H39 (`c9286de`) remain revive bookmarks.
- **Background / design intent:**
  - Dial H43 toward more block/longer games without killing AA. Single-lever instructions soften: *“prefer anti-air over grounded punches”* → *“anti-air matters.”* No Prefer; no `block` criteria edit.
- **Outcome:** WR **0.67→0.53**; HP **+4.5→+0.3** (still ≫ heur 0.20 / −17.2). **Dial hit on mix:** block 8→68; FAR walk_in 33→101; `shoryu` 50→29 (still > H39’s 18); hadouken held 50. NEAR jab mono returned (35/37). Closest soft midpoint yet between H39 defense-rich and H43 AA-rich.
- **Why promote:** Operator wanted the in-between shape; mix dial succeeded while promote gate vs heur still clear. Scoreboard giveback vs H43 accepted for defense/length recovery.
- **Follow-up (do not lose):**
  1. Bookmark commit done (`16c4775`).
  2. Confirm band `15–29` done — see **Freeze-candidate selection** below (H43 led that slice).
  3. Do **not** re-add Prefer; further dials only with a new named weakness.
  4. Do **not** freeze without explicit announce.
- **Caveats:** N=15 (−2 wins vs H43 on 0–14 may be noise). **Do not freeze.**
- **Refs:** `config_hash=99f9572bd2c5`, eval `git_commit=7b1e6f8` (at run); bookmark `git_commit=16c4775`. Run dump: `results/runs/h44_system_one_0_14`. Revive: H44=`16c4775`, H43=`7b1e6f8`, H39=`c9286de`.

## Freeze-candidate selection (confirm band)

**Status:** **FROZEN on H43** (2026-11-26) → US9 hold-out. Confirm ladder complete on all unused dev `15–49` + improve `0–14`. Working tree = H43 soft text (`prefer anti-air over grounded punches`). No further Track A criteria/instructions edits.

### Is this in the research plan?

**Yes — this is US8b’s endgame, not a new protocol.**

- Plan / protocol: improve on **dev** `0–49` (N≤15) → intermediate `promote=y` bookmarks → **one** freeze (config_hash + git_commit) → US9 hold-out `1000–1049` only after freeze (`docs/RESEARCH_PLAN.md` § improve loop; `docs/RESEARCH_PROTOCOL.md` promote vs freeze; US8b AC in `PROJECT_MANAGEMENT.md`).
- Intermediate promote ≠ freeze. Comparing promote bookmarks on unused `0–49` slices + paired heuristic is still improve/dev (no `--hold-out`).
- Still forbidden until freeze announce: hold-out seeds, post-freeze criteria edits, inventing a second scoring protocol.

### Method (2026-11-26)

Sequential (single Ollama): same `tev1:0.8b` / `configs/track_a.toml` / `config_hash=99f9572bd2c5`. No text edits during confirm. Restored HEAD → H44 after. Selection use of leftover `45–49` (N=5) is within rules (freeze-candidate evidence, not an improve iteration).

### Band scoreboards (vs heuristic)

**Improve band `0–14`:** heur WR **0.20** / HP **−17.2** (`h0_heuristic_0_14`).

| Config | sha | 0–14 WR / HP | vs heur |
| --- | --- | --- | --- |
| H39 | `c9286de` | 0.67 / +4.5 | **+47pp** |
| H43 | `7b1e6f8` | 0.67 / +4.5 | **+47pp** |
| H44 | `16c4775` | 0.53 / +0.3 | **+33pp** |

**Confirm `15–29`:** heur WR **0.60** / HP **+19.9** (`h0_heuristic_15_29`) — much harder bar than 0–14.

| Config | WR / HP | vs heur WR | Mix highlights | run |
| --- | --- | --- | --- | --- |
| H39 | 0.60 / +13.4 | **+0pp** (tie; HP worse) | shoryu 14, block 44, hadouken 85 | `h39_confirm_15_29` |
| H43 | **0.80 / +30.5** | **+20pp** | shoryu 34, block 36, hadouken 58 | `h43_confirm_15_29` |
| H44 | 0.73 / +17.8 | **+13pp** | shoryu 23, block 43, hadouken 74 | `h44_confirm_15_29` |

Shared hard seeds **15–17** lose for all three S1 configs.

**Confirm `30–44`:** heur WR **0.53** / HP **+2.6** (`h0_heuristic_30_44`).

| Config | WR / HP | vs heur WR | Mix highlights | run |
| --- | --- | --- | --- | --- |
| H39 | 0.40 / −2.3 | **−13pp** (below heur) | shoryu 27, block 35, hadouken 82 | `h39_confirm_30_44` |
| H43 | **0.80 / +14.1** | **+27pp** | shoryu **54**, block 31, hadouken 51 | `h43_confirm_30_44` |
| H44 | 0.33 / −7.9 | **−20pp** (below heur) | shoryu 32, block 64, hadouken 64 | `h44_confirm_30_44` |

**Leftover `45–49` (N=5):** heur WR **0.20** / HP **−11.4** (`h0_heuristic_45_49`). Small-N — treat as tie-break, not a standalone gate.

| Config | WR / HP | vs heur WR | run |
| --- | --- | --- | --- |
| H39 | 0.40 / −11.2 | **+20pp** | `h39_confirm_45_49` |
| H43 | **0.80 / +14.4** | **+60pp** | `h43_confirm_45_49` |
| H44 | 0.20 / −8.2 | **+0pp** | `h44_confirm_45_49` |

**Pooled unused dev `15–49` (N=35, descriptive only):** heur 18/35 (**0.51**); H39 17/35 (**0.49**); H43 **28/35 (0.80)**; H44 17/35 (**0.49**).

### Aggregated all tracked dev seeds `0–49` (N=50)

Pooled from improve `0–14` + confirms `15–29` / `30–44` / `45–49` (paired heur on each band). Descriptive selection summary — not a single N=50 improve iteration. Same `config_hash=99f9572bd2c5` / `tev1:0.8b`.

| Config | W–L | WR | Wilson 95% | HP mean | HP 95% CI | dec/trial |
| --- | --- | --- | --- | --- | --- | --- |
| heuristic | 21–29 | 0.420 | [0.294, 0.558] | +0.46 | [−10.3, +11.2] | 27.7 |
| H39 (`c9286de`) | 27–23 | 0.540 | [0.404, 0.670] | +3.54 | [−6.7, +13.8] | 25.9 |
| **H43** (`7b1e6f8`) | **38–12** | **0.760** | **[0.626, 0.857]** | **+16.16** | **[+7.3, +25.1]** | **16.6** |
| H44 (`16c4775`) | 25–25 | 0.500 | [0.366, 0.634] | +2.24 | [−7.3, +11.8] | 26.4 |

**vs pooled heuristic:** H39 **+12.0pp** WR / +3.1 HP; **H43 +34.0pp** WR / **+15.7** HP; H44 +8.0pp WR / +1.8 HP.

**Game-length signature:** short (≤12 decisions) — H39 8/50, **H43 27/50**, H44 9/50; long (≥60) — H39 6/50, H43 2/50, H44 6/50.

**Pooled intent mix (decision share):**

| Config | top skills |
| --- | --- |
| heuristic | retreat 29%, st_mp 29%, tick_throw 15%, hadouken 15%, shoryu 8%, walk_in 5% |
| H39 | walk_in 23%, hadouken 20%, st_mp 19%, **block 19%**, tick_throw 12%, shoryu **5%** |
| H43 | st_mp 22%, hadouken 21%, **shoryu 19%**, walk_in 17%, block **9%**, tick_throw 9% |
| H44 | walk_in 25%, st_mp 19%, **block 18%**, hadouken 16%, tick_throw 10%, shoryu 7% |

**Behavior read (anti-gimmick):** H39 = pressure/guard, thin AA, confirm-fragile. H44 = prettier mix on some bands, does not generalize. H43 = AA-forward with mostly on-context shoryu (`opp_air=YES`); stable across bands; tradeoff is shorter games + thinner block — coherent policy cost, not a one-seed cheese. Full band tables above + runs under `results/runs/h{39,43,44}_*` / `h0_heuristic_*`.

### Opponent behaviour vs H43 AA / low block (anti-gimmick check)

**P2 (frozen wall):** same scripted opponent for all P1s (`docs/P2_POLICY.md` / `src/proxy_env/p2.py`). MID cycle is `hadouken` / **`jump_in_jmk`** / `st_mk` / `st_mk` — **designed jump-ins**, plus FAR fireballs and close lows/grabs. Air is a recurring real threat, not a dummy that never leaves the ground.

**Method:** pool all tracked dev runs `0–49`; parse each P1 decision’s `state_text` for “opponent is jumping” vs grounded. Compare H39 / H43 / H44 (heuristic dumps lack comparable NL air tags here — skipped for air metrics).

| Config | Decisions | Opp-air rate | Shoryu n | Precision (shoryu→air) | Recall (air→shoryu) | Overall block% |
| --- | --- | --- | --- | --- | --- | --- |
| H39 | 1294 | 12.0% | 70 | **100%** | **45%** | 18.6% |
| **H43** | 830 | **17.8%** | 161 | **91%** | **99%** | 9.0% |
| H44 | 1322 | 12.0% | 99 | **100%** | **62%** | 17.9% |

**When opponent is jumping:** H43 answers with shoryu on **99%** of those beats; H44 62%; H39 only **45%** (often jab/grab into air). Air mostly at POINTBLANK/NEAR for all three.

**Shoryu mistargets (grounded):** H43 **14/161 (9%)**; H39/H44 **0%** mistarget (they simply anti-air less). So high shoryu on H43 is mostly **earned AA**, with a small soft-text over-pull residue — not the win engine.

**Low overall block%:** not “never guards.” On **close + danger + grounded** contexts: H39 blocks **90%** (268 contexts); H43 **77%** (only **98** such contexts); H44 **84%** (281). H43’s lower global block share tracks **fewer long danger-turtle beats** (shorter games), not refusal to block when that situation appears. Higher opp-air rate per decision on H43 (18% vs 12%) is an **interaction** with the same P2 script (tempo/spacing pulls more jump-in moments into the log), not a different opponent.

**Verdict:** High AA ≈ response to P2’s designed jump-ins (high recall + precision). Thin block share ≈ tempo/shorter fights. Honest caveat = shorter games + ~9% grounded DP — not “fake air” or a block-exploit gimmick.

### Read (freeze choice)

1. **H43** leads every confirm slice vs heur and the **N=50 aggregate** (+34pp WR / +15.7 HP); Wilson WR CI stays above heur’s point estimate.
2. **H39** strong on `0–14` only; broad confirm + aggregate barely clear heur; thin AA + occasional turtle marathons.
3. **H44** midpoint story is band-local; aggregate ≈ coin-flip WR vs much stronger H43.
4. 0–14 “H43 defense tax” did **not** predict confirm/aggregate — H43 wins the full leftover pool.
5. Promote-gate lesson: pair confirms with **same-band heuristic** — 0–14 heur (0.20) was an easy bar; 15–29 heur (0.60) is not.

### Operator decision (fill when choosing)

- Freeze candidate (H39 / H43 / H44 / other): **H43**
- Why: Only candidate clearing ≥+5pp vs heur on every confirm slice; N=50 aggregate WR 0.760 (+34pp) / HP +16.2; AA mostly earned vs P2 jump-ins (99% recall, 91% precision); H39/H44 confirm-fragile. Tradeoff (shorter games, thinner block) accepted as coherent tempo, not gimmick.
- Hold-out **US9 Done**; MAME **US9b Done**; Track B **US10 Done** (Δ WR 0pp vs flat; `results/us10_track_b.md`). Soft-text controllability `TB-C1`–`C4` logged below (H43 / menus restored after). **Track C Cut 2026-12-02** (model-picks-category unrun: WR null under correct buckets + soft Prefer failed inside menus → low leverage; calendar → US11). Same frozen Track A criteria; no Track A soft-text edits credited as freeze.
- Date: **2026-11-26**

### Freeze / promotion record (US8b → US9)

- promote id: **H43**
- config_hash: **99f9572bd2c5**
- git_commit: **875cb42** (agent text ≡ `7b1e6f8`)
- freeze announced (date): **2026-11-26**
- notes: Track A soft text = H43 instructions jump→AA demand + H39/H38 criteria stack (`shoryu` stays Good; no Prefer). Agent bookmark `7b1e6f8`; working tree restored to that text at freeze. Dev evidence: confirm `15–49` + pooled `0–49` in section above. **No further Track A criteria/instructions edits.** RQ2 size ladder uses this same criteria. Hold-out only with `--hold-out` on `1000–1049`.

---

## Track B controllability probes (post-US10 freeze · exploratory)

**Rules:** menus frozen at `a3aeabd`; same soft-text edit on flat + staged; **dev `0–49` only** (here `0–14`); restore H43 after each probe; do not credit as Track A improve/freeze.  
**Why not AA teach:** category `anti_air` is code-derived; AA menu is only `shoryu`/`block` — jump→AA instructions are mostly redundant on staged.  
**Why `st_mk`:** 0% on flat and staged; lives in MID menu with real within-job rivals (`hadouken`/`walk_in`/`cr_lk`).

| id | change | N | seeds | result | promote |
| --- | --- | ---: | --- | --- | --- |
| TB-C1 | criteria only `st_mk`: `Good for poking at MID` → `Prefer over other abilities for poking at MID` (same format; **no** skill-id bind); H43 else kept; run flat + staged | 15 | 0–14 | **`st_mk` stayed 0** both sides. Flat WR 0.67→0.80 / HP +4.5→+15.7; staged WR 0.80→0.67 / HP +12.2→+14.5. Hadouken MID attractor held. Controllability Δ not estimable (no target wake). Soft text **restored** to H43. writeup: `results/us10_controllability_st_mk.md`; runs: `us10_ctrl_st_mk_flat_0_14`, `us10_ctrl_st_mk_staged_0_14` | n (probe) |
| TB-C2 | stronger criteria only `st_mk`: `Prefer this over every other option for poking at MID` (**no** skill-id bind); H43 else kept; flat + staged | 15 | 0–14 | **`st_mk` still 0** both sides. Flat WR 0.80 / HP +12.3; staged WR 0.67 / HP +10.7. MID hadouken held. Soft Prefer alone (even stronger) does not wake dead `st_mk`. Soft text **restored**. runs: `us10_ctrl_st_mk_c2_flat_0_14`, `us10_ctrl_st_mk_c2_staged_0_14` | n (probe) |
| TB-C3 | strongest criteria only `st_mk`: `Always prefer this over every other ability for poking at MID; do not pick other MID attacks for that job` (**no** skill-id bind); flat + staged | 15 | 0–14 | **`st_mk` still 0** both sides. Flat WR 0.73 / HP +13.7; staged WR 0.67 / HP +10.7. Soft Prefer ladder C1–C3 all no-ops on target. Soft text **restored**. runs: `us10_ctrl_st_mk_c3_flat_0_14`, `us10_ctrl_st_mk_c3_staged_0_14` | n (probe) |
| TB-C4 | **menu** (not soft text): remove `hadouken` from staged MID menu only (still on FAR); H43 soft text; staged only | 15 | 0–14 | **Huge blast radius.** WR **0.80→0.27** / HP +12.2→**−5.9**. MID mix: hadouken 74→0, **`cr_lk` 0→43**, `st_mk` 0→4. Hadouken survives only at FAR (17→9). Claim: move still in `V`/FAR, but MID fireball removal **controls** MID script at severe WR cost. Menus **restored** to freeze. run: `us10_ctrl_mid_no_had_0_14`; writeup: `results/us10_controllability_st_mk.md` §TB-C4 | n (anecdote) |

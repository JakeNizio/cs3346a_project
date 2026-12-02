# US10 controllability probe — wake `st_mk` at MID

**Date:** 2026-12-02  
**Hyp id:** `TB-C1` (also in `experiments/hypotheses.md` Track B section)  
**Baseline freeze:** `a3aeabd` (menus + H43 soft text)

### Why this probe
- Primary US10 WR table is frozen; this is the **optional soft-teach / controllability** anecdote.
- Same edit on **flat vs staged** to see if staging shrinks blast radius when a dead skill is promoted.
- **Not AA:** staged picks `anti_air` from `opp_air` in code; AA menu is only `shoryu`/`block` — jump→AA instructions mostly test flat, not staging.
- **Why `st_mk`:** 0% utilization on both interfaces; MID menu has real rivals (`hadouken`, `walk_in`, `cr_lk`).
- **Wording choice:** keep H43 sentence shape; only strengthen MID Prefer — author rejected skill-id `(st_mk)` binds as hacky.

**Edit (exploratory, reverted after run):** criteria-only.

```text
# before (H43)
Longer standing kick. Good for poking at MID.

# probe
Longer standing kick. Prefer over other abilities for poking at MID.
```

**Seeds:** `0–14` (N=15) · proxy · `tev1:0.8b`  
**Cells:** flat Track A · staged Track B (same soft text)

## Results

| Cell | WR | HP mean | `st_mk` | `hadouken` | `walk_in` | `st_mp` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flat H43 base | 0.67 | +4.5 | **0** | 50 | 33 | 60 |
| Flat + Prefer | 0.80 | +15.7 | **0** | 58 | 22 | 60 |
| Staged freeze base | 0.80 | +12.2 | **0** | 91 | 11 | 10 |
| Staged + Prefer | 0.67 | +14.5 | **0** | 84 | 8 | 13 |

Dumps: `results/runs/us10_ctrl_st_mk_flat_0_14/`, `results/runs/us10_ctrl_st_mk_staged_0_14/`.

## Read

- **Target failed to wake** on both interfaces (`st_mk` stayed 0).
- Soft `Good` → `Prefer … over other abilities` was **not** enough to break the MID hadouken attractor (matches US8b: weak Prefer without a stronger bind often no-ops on dead skills).
- Scoreboard moved anyway (flat WR up, staged WR down) — classic coupled-menu noise / collateral without the intended skill.
- **Controllability contrast not estimable** for this package: no target Δ on either side.

Soft text restored to H43 after the run.

---

## TB-C2 — stronger Prefer (2026-12-02)

```text
Longer standing kick. Prefer this over every other option for poking at MID.
```

Same protocol: criteria-only, no skill-id bind, flat + staged, `0–14`, then restore H43.

| Cell | WR | HP mean | `st_mk` | `hadouken` | `walk_in` | `st_mp` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flat H43 base | 0.67 | +4.5 | **0** | 50 | 33 | 60 |
| Flat C1 | 0.80 | +15.7 | **0** | 58 | 22 | 60 |
| Flat C2 | 0.80 | +12.3 | **0** | 60 | 20 | 47 |
| Staged freeze base | 0.80 | +12.2 | **0** | 91 | 11 | 10 |
| Staged C1 | 0.67 | +14.5 | **0** | 84 | 8 | 13 |
| Staged C2 | 0.67 | +10.7 | **0** | 78 | 11 | 17 |

Dumps: `us10_ctrl_st_mk_c2_flat_0_14`, `us10_ctrl_st_mk_c2_staged_0_14`.

**Read:** Stronger Prefer still **no-ops** on the dead skill. Soft English in the normal criteria format is not enough to displace the MID hadouken attractor on either interface. Controllability contrast still blocked until a package actually moves `st_mk`.

---

## TB-C3 — strongest Prefer (2026-12-02)

```text
Longer standing kick. Always prefer this over every other ability for poking at MID; do not pick other MID attacks for that job.
```

| Cell | WR | HP mean | `st_mk` | `hadouken` |
| --- | ---: | ---: | ---: | ---: |
| Flat C3 | 0.73 | +13.7 | **0** | 66 |
| Staged C3 | 0.67 | +10.7 | **0** | 78 |

Dumps: `us10_ctrl_st_mk_c3_flat_0_14`, `us10_ctrl_st_mk_c3_staged_0_14`.

**Read:** C1–C3 Prefer ladder all failed to wake `st_mk`. Soft criteria Prefer alone (any strength tried) does not displace MID hadouken on flat or staged under this protocol.

---

## TB-C4 — remove `hadouken` from staged MID menu (anecdotal)

**Not the soft-text experiment.** Menu membership only: MID = `{st_mk, cr_lk, walk_in}`; `hadouken` remains on **FAR** (and in shared `V`). Same H43 soft text. Staged only vs freeze baseline `us10_dev_staged_0_14`.

**Why:** Soft Prefer could not wake dead MID pokes while fireball owned MID. Ask whether shrinking the MID competition set forces poke utilization, and how large the WR/mix blast radius is — while fireball still exists elsewhere in the move set.

### Results (`0–14`)

| Cell | WR | HP | `hadouken` | `st_mk` | `cr_lk` | `walk_in` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Staged freeze | **0.80** | +12.2 | 91 | 0 | 0 | 11 |
| Staged MID no-had | **0.27** | −5.9 | 9 | **4** | **43** | 13 |

**By category**

| | Freeze | TB-C4 |
| --- | --- | --- |
| MID mix | hadouken 74 | **cr_lk 43**, st_mk 4 |
| FAR mix | walk_in 11, hadouken 17 | walk_in 13, hadouken **9** |
| Hadouken cats | mid 74 + far 17 | **far only 9** |

Dump: `results/runs/us10_ctrl_mid_no_had_0_14/`. Menus restored to freeze after run.

### Read
- **Local control:** yes — dropping MID fireball wakes previously dead MID options (`cr_lk` hard, `st_mk` weakly).
- **Blast radius:** severe — WR **−53pp**; global hadouken 91→9; FAR fireball thins too; HP flips negative.
- **Honest claim:** fireball still in `V` / FAR, but MID is no longer fireball-mono; scoreboard collapses. This is **menu** control, not soft-text locality.
- Soft Prefer (C1–C3) could not do this; **menu edit could**, at high WR tax.

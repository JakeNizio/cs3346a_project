# Proxy physics — US4 baseline (per-skill `V`)

Authored lab rules for the ROM-free proxy. **Not** Capcom frame data — roles approximate SFIII so the jump to MAME stays structural (same skill names / range bands).  
Code: `src/proxy_env/physics.py`, `src/proxy_env/seeds.py`, `src/proxy_env/env.py`.

## Operator decision (2026-11-22) — fight-shaped recalibration

US5 live System One review showed stages finishing in ~2–3 skill commits per round (`intent_hold_k=6`, current hit table). That is **too coarse** vs SFIII-shaped fights for the paper story.

**Decision:** after **US6** (eval harness + metrics), before Track A **freeze** / US8 prompt loop / US9 hold-out:

1. Recalibrate proxy toward longer rounds (more decisions per round) — prefer **lower hit/chip** and/or slightly softer tick pressure; keep shared `V` and P2 *rule structure*.
2. Re-run the US4 gate on **dev seeds only** (`0–49`): heuristic WR not trivially ≈100%; update `notes/proxy_us4_dev_check.md`.
3. Update this file’s skill table to match code; then treat numbers as frozen until hold-out.
4. Do **not** mix physics edits with System One criteria edits in the same hypothesis iteration.
5. Do **not** retune proxy physics after Track A freeze.

Until that pass, tables below are the **US4 shipping baseline** (known short rounds).

## Space & HP

| Knob | Value | Notes |
| --- | --- | --- |
| Stage X | 0–400 | World-x units |
| `max_hp` | **160** | Canonical scale (same as MAME / `[health]`) |
| Walk / retreat step | 12 | Per tick |
| Jump-in step | 16 | `jump_in_jmk` closes faster |
| Ground Y / air Y | 0 / 24 | Air ≥16 ΔY → `own_air` / `opp_air` |

## Range bands (`[ranges.proxy]`)

| Band | Cutoff |
| --- | --- |
| THROW | ≤ 55 |
| NEAR | ≤ 80 |
| MID | ≤ 140 |
| FAR | > 140 |

## Skill table (locked `V`)

Defaults with throw=55, near=80, far=140. Built by `build_skill_table(ranges)`.

| Skill | Max range | Hit / chip | Notes (SFIII-ish role) |
| --- | --- | --- | --- |
| `walk_in` | — | 0 | Approach |
| `retreat` | — | 0 | Back off |
| `block` | — | 0 | Guard (retreat step); reduces incoming to chip |
| `cr_lk` | throw+10 (65) | 8 / 2 | Short low / tick setup |
| `st_mp` | NEAR (80) | 12 / 3 | Default confirm poke |
| `st_mk` | MID mid ((n+f)/2 ≈110) | 14 / 3 | Longer standing poke |
| `jump_in_jmk` | NEAR | 14 / 2 | Forward jump; airborne 4 ticks |
| `hadouken` | FAR; min throw+5 | 10 / 2 | Fireball; whiffs point-blank; **lingers 3 ticks** after hold so walk-ins still eat it |
| `shoryu` | NEAR | 20 / 4 (+10 vs air) | DP / anti-air; rises 3 ticks |
| `tick_throw` | THROW | 18 / 0 | Fails vs air or block |

**Specials in `V` do not spend meter** (matches SFIII motions; SA stocks stay out of `V` for v1). Meter still builds on hits for obs parity.

## Seed factors (opening / wall diversity)

Deterministic **mixed** mapping (`proxy_env.seeds._mix(S, salt)`), not blocky `S // 27`.  
Each factor uses its own salt → approximately uniform inside any 50-seed band (dev / hold-out).

| Effect | How |
| --- | --- |
| `phase_throw` | `_mix(S, salt_throw) % 3` |
| `phase_special` | `_mix(S, salt_special) % 5` |
| `K_p2` | `K_P2_TABLE[_mix(S, salt_k) % 3]` ∈ {4,6,8} |
| `open_dist` | `DIST_TABLE[_mix(S, salt_dist) % 6]` ∈ {90,110,130,150,170,200} |
| Opening side | `_mix(S, salt_side) % 2` |
| Timer start | `TIMER_TABLE[_mix(S, salt_timer) % 3]` ∈ {90,95,99} |

Same seed S → same factors always. **Locked across seeds:** P1 `intent_hold_k`, P2 rule table, skill damage rows, shared `V`.

## Stage rules

- Episode = **stage** = first to **2** round wins.
- Round ends on KO (`health ≤ 0`) or timer / step safety cap.
- Timeout: higher HP wins; equal HP → P1 (deterministic).
- Double KO: higher **pre-hit** HP wins; exact tie → P1.

## Transfer honesty

Proxy matches **decision-layer** skill identity + rough range/damage roles. Exact frames/advantage still will not match MAME — RQ4 checks ranking transfer.

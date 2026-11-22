# P2 policy (proxy wall) — frozen US4

**Role:** deterministic scripted opponent for all scored P1s. Not a baseline we claim to “beat cleverly.”  
**Runtime:** pure Python. AI used **only** to draft rule coverage; **no** LLM at eval time.

Source skeleton: [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §7. Code: `src/proxy_env/p2.py`.  
**Frozen strength:** far fireballs (every 3rd) + dense mid (`hadouken` / `jump_in_jmk` / `st_mk`).

## Shared skill vocabulary `V`

P2 picks **skills from the same locked `V`** as scored P1s (`contracts.vocabulary` / `configs/track_a.toml`):

`walk_in`, `retreat`, `block`, `st_mp`, `st_mk`, `cr_lk`, `jump_in_jmk`, `hadouken`, `shoryu`, `tick_throw`

Proxy physics resolves each skill with its own range/damage row ([`PROXY_PHYSICS.md`](PROXY_PHYSICS.md)) so the graded env and MAME share move **names** and rough **roles**.

P2 hold length is **seed-selected** `K_p2 ∈ {4, 6, 8}` (episode diversity).  
P1 `intent_hold_k` stays locked in `configs/track_a.toml` (method knob).

Until US5, the heuristic still emits 6 intents; `run_episode` maps them to default skills (`attack`→`st_mp`, `special`→`hadouken`, …).

## Seed-derived phases (decorrelated + well-mixed)

| Factor | Formula |
| --- | --- |
| `phase_throw` | `_mix(S, salt) % 3` |
| `phase_special` | `_mix(S, salt) % 5` |
| `K_p2` | `[4,6,8][_mix(S, salt) % 3]` |
| Opening spacing / side / timer | independent salts — see `docs/PROXY_PHYSICS.md` / `proxy_env.seeds` |

Do **not** use blocky `S // 27` distance (it stratified win rate by seed band).

## Decision table (pressure = 2)

```text
if not round_active: walk_in

if opp_air and distance <= NEAR:
    → shoryu
elif own_health < LOW and threatened:
    → block
elif own_health < LOW and distance > FAR:
    → walk_in
elif distance > FAR:
    → hadouken every 3rd else walk_in          # pressure ≥1
elif distance > NEAR:                           # MID
    → hadouken / jump_in_jmk / st_mk / st_mk    # %4 denser mid
elif distance <= THROW:
    → tick_throw every 3rd else cr_lk
else:                                           # NEAR
    → shoryu every 8th else st_mp
```

**Low-HP:** block only when low **and** threatened; otherwise still contest.

## Freeze rule

Do not edit this table after Track A freeze (US8→US9). Tune only on **dev seeds** `0–49` before freeze.

# Architecture (contracts)

**Status:** stub seeded in US1 — **freeze in US3**.

Source detail: [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §2–§3, §7–§8.

## Dual path

```text
Track A: obs → compact_state → skill ∈ V_legal(state) → executor → env
Track B: obs → compact_state → category=f(state) → menu ⊆ V → skill → executor
```

Env backends: **proxy** (graded) | **mame** (author/video). Same obs contract for policy keys.

## Shared skill vocabulary `V` (draft — lock in US3/US5)

See `configs/track_a.toml` `[vocabulary].skills`:

`walk_in`, `retreat`, `block`, `st_mp`, `st_mk`, `cr_lk`, `jump_in_jmk`, `hadouken`, `shoryu`, `tick_throw`

Supers (SA) are **out of `V` for v1**.

## Raw obs fields (keep)

`own_health`, `opp_health`, `own_stun`, `opp_stun`, `own_super`, `own_super_count`, `own_super_max`, `timer`, `own_side`, `opp_side`, `own_x`, `opp_x`, `distance`, `own_y`, `opp_y`, `own_wins`, `opp_wins`, `stage`

## Add (both envs)

`own_air`, `opp_air`, `round_active`, `meter_stock_ready`  
(`p2_intent` proxy-only debug — never feed to P1)

## `compact_state` schema `v1` (draft)

```text
range={THROW|NEAR|MID|FAR}; own_hp={LOW|MID|HIGH}; opp_hp=…;
meter_ready={YES|NO}; hp_danger={YES|NO}; score={AHEAD|EVEN|BEHIND};
own_air=…; opp_air=…; timer=…; wins=W-L
```

Band **names** locked; numeric thresholds per env in `configs/track_a.toml` `[ranges.*]`.

## Packages

| Path | Role |
| --- | --- |
| `src/proxy_env/` | ROM-free Gymnasium env (US4) |
| `src/sfiii_agent_env/` | Open MAME facade |
| `src/executor/` | Skill/intent → button plans + hold K |
| `src/agents/` | `heuristic`, `system_one`, later `staged_skills` |
| `src/eval/` | Trials + aggregates |
| `src/logging_util/` | Decision JSONL |

## TODO for US3

- [ ] Finalize obs schema tables here (not only in the plan)
- [ ] Lock `V` + `compact_state` version string
- [ ] Align `MatchConfig` / toml field names
- [ ] Unit test: proxy obs keys ⊇ MAME policy keys

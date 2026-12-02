# Architecture (contracts)

**Status:** contracts frozen US3 (2026-11-21); Track A agents on shared `V` in US5; eval harness US6 (2026-11-22).

Source detail: [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §2–§3, §7–§8.  
Code: `src/contracts/` (`POLICY_OBS_KEYS`, `MatchConfig`, `V`, `V_legal`, `compact_state` v1); agents in `src/agents/`.

## Dual path

```text
Track A: obs → compact_state → skill ∈ V (= V_legal v1) → executor → env
Track B: obs → compact_state → category=f(state) → menu ⊆ V → skill → executor
```

Env backends: **proxy** (graded) | **mame** (author/video). Same policy obs keys for both.

Track A choice mode is **flat over `V`** (`vocabulary.track_a_choice = "flat_over_V"`). Track B is interface-only (category → subset of the same `V`).

## Shared skill vocabulary `V` (locked)

Loaded from `configs/track_a.toml` / `track_b.toml` `[vocabulary].skills` (identical sets):

`walk_in`, `retreat`, `block`, `st_mp`, `st_mk`, `cr_lk`, `jump_in_jmk`, `hadouken`, `shoryu`, `tick_throw`

- Every scored P1 (heuristic, Track A System One, Track B) uses this `V` only.
- Supers (SA) are **out of `V` for v1**.
- `V_legal(state)` ≡ full `V` in v1 (no agent-side menu filter). Whiffs (e.g. throw vs air) stay choosable; physics resolves them.
- Between-round dead time: env `round_active` + episode loop skips the agent (do not shrink `V`).
- Heuristic and Track A System One emit **skills ∈ `V`**. Track A = flat choice over full `V`; no vocab gates / post-choice rewrites.
- Shared executor: proxy → `skill_to_action`; MAME → `executor.SkillExecutor` (one plan per skill in `V`).
- Decision JSONL per episode: `logging_util.DecisionLog` (`skill` field).

## Raw obs schema (plan §3)

### Keep (policy inputs — both envs)

| Field | Why |
| --- | --- |
| `own_health`, `opp_health` | Core score / danger |
| `own_stun`, `opp_stun` | Pressure / stun threat |
| `own_super`, `own_super_count`, `own_super_max` | Meter / SA readiness |
| `timer` | Round urgency |
| `own_side`, `opp_side` | Facing |
| `own_x`, `opp_x`, `distance` | Range bands |
| `own_y`, `opp_y` | Derive / cross-check air |
| `own_wins`, `opp_wins` | Stage progress |
| `stage` | Logging |

### Add (both envs; proxy must simulate)

| Field | Spec | Why |
| --- | --- | --- |
| `own_air`, `opp_air` | bool; Y delta ≥16 **or** explicit flag | Anti-air / no-throw-vs-air |
| `round_active` | bool (`health ≥ 0` both) | Avoid garbage intents between rounds |
| `meter_stock_ready` | bool (`own_super_count > 0`) | Clear SA signal for small models |

Constant: `contracts.obs.POLICY_OBS_KEYS` = keep ∪ add.

### Remove from policy inputs (may still exist in env/info)

| Field | Action |
| --- | --- |
| `frame` / pixels | Never in Track A policy |
| `own_character`, `opp_character` | Lock Ken; do not put in decision prompt |
| `p2_intent` | Proxy-only debug — **never** feed to P1 |

## `compact_state` schema `v1` (locked)

Version string: `configs/track_*.toml` → `[compact_state].schema_version = "v1"`  
Builder: `contracts.format_compact_state(obs, throw=…, near=…, far=…)`.

US8b H15 briefly tested schema `v2` with closest band `POINTBLANK` (naming confound vs `tick_throw`) and **reverted** — mono-grab persisted. Labels remain versionable; current graded string is v1.

```text
range={THROW|NEAR|MID|FAR}; own_hp={LOW|MID|HIGH}; opp_hp=…;
meter_ready={YES|NO}; hp_danger={YES|NO}; score={AHEAD|EVEN|BEHIND};
own_air={YES|NO}; opp_air={YES|NO}; timer=…; wins=W-L
```

| Locked everywhere | Per-env (then freeze) |
| --- | --- |
| Band **names** THROW / NEAR / MID / FAR (versionable; see H15) | Distance cutoffs in `[ranges.proxy]` / `[ranges.mame]` |
| Same bands for heuristic, Track A, Track B on a given env | Calibrate so bands *feel* like throw/poke/walk |
| **HP scale + band ints** (one table) | — do **not** split by env |

### Canonical HP scale (locked)

Both proxy and MAME must emit `own_health` / `opp_health` on the **same** scale before banding. Freeze once in `[health]` / `contracts.HealthScale`:

| Knob | Value | Meaning |
| --- | --- | --- |
| `max_hp` | 160 | Full bar (SFIII / MAME). Proxy damage in these units. |
| `low` | 50 | → `own_hp=LOW` / `hp_danger=YES` |
| `mid` | 100 | → `own_hp=MID` below this, else HIGH |
| `score_margin` | 20 | AHEAD/BEHIND if HP gap `>` this |

If an env’s internal units differ, **scale at the env boundary** — never add `[health.proxy]` / `[health.mame]`. Distance may still use per-env cutoffs; HP may not.

## Shared `MatchConfig` / toml

`contracts.MatchConfig` ← `contracts.load_match_config("configs/track_a.toml")`.

| Field | Toml path |
| --- | --- |
| `difficulty` | `[match].difficulty` |
| `intent_hold_k` | `[match].intent_hold_k` |
| `env` | `[match].env` (`proxy` \| `mame`) |
| `model` | `[model].name` |
| `seeds` | `[seeds].dev`, `hold_out_start`, `hold_out_n` |
| `skills` / Track A mode | `[vocabulary].skills`, `track_a_choice` |
| `health` (shared) | `[health].max_hp`, `low`, `mid`, `score_margin` |
| `compact_state_schema` | `[compact_state].schema_version` |

MAME runtime still uses `sfiii_agent_env.config.MatchConfig` for ROM/emulator knobs (`roms_path`, `frame_ratio`, …). Research / eval knobs go through `contracts.MatchConfig`.

## Packages

| Path | Role |
| --- | --- |
| `src/contracts/` | Obs keys, `V`, compact_state v1, shared MatchConfig |
| `src/proxy_env/` | ROM-free Gymnasium env + frozen P2 (US4) |
| `src/sfiii_agent_env/` | Open MAME facade |
| `src/executor/` | `SkillExecutor` (V → buttons) + legacy `IntentExecutor` |
| `src/agents/` | `heuristic`, `system_one` (flat over `V`), `staged_skills` (Track B) |
| `src/eval/` | Proxy/MAME trials + §5 aggregates (`scripts/run_eval.py`) |
| `src/logging_util/` | Decision JSONL |

## Proxy wall (US4)

- Stage = first to 2 round wins; HP on canonical `max_hp=160`.
- Action space = Discrete over locked **`V`**; per-skill range/damage rows (SFIII-ish roles).
- P2 also picks from `V`: [`P2_POLICY.md`](P2_POLICY.md) · physics: [`PROXY_PHYSICS.md`](PROXY_PHYSICS.md).
- Decorrelated seed factors: `proxy_env.seeds.derive_seed_factors`.
- Episode CLI: `scripts/run_episode.py --env proxy --agent {heuristic,system_one}` (skills ∈ `V`; decide only when `p1_needs_decision`; JSONL under `results/runs/`).
- Eval CLI: `scripts/run_eval.py --track A --env proxy --config configs/track_a.toml --agent … --seeds/--n` (trial + aggregate JSON; `--dry-run` prints plan).
- Replay CLI (US7 Path B): `scripts/replay_decisions.py --fixture experiments/fixtures/…` **or** a live `results/runs/…` dump — no Ollama; outcome metrics must match frozen summary exactly (latency ignored). Pack live → fixture: `scripts/pack_replay_fixture.py --run … --out experiments/fixtures/…`.
- Proxy damage table: **fight-shaped recal done 2026-11-22** (~40% of US4 hit/chip; `docs/PROXY_PHYSICS.md`). Freeze before US9 — no further physics edits after Track A freeze.

## Contract test

`tests/test_obs_contract.py`: proxy sample obs keys ⊇ MAME policy keys (fixture equality on `POLICY_OBS_KEYS`).  
`tests/test_proxy_env.py`: determinism + trajectory hash (US4).  
`tests/test_agents_v.py`: shared `V`, heuristic/System One skills, Track B menus ⊆ `V`, decision JSONL (US5).  
`tests/test_eval_harness.py`: dry-run / refuse ambiguous / §5 summary schema (US6).  
`tests/test_replay_fixtures.py`: committed fixture + replay tolerance check (US7).

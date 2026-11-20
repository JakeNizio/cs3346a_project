# Ken

P1 is **locked to Ken**. Motions assume facing right (numpad); code always uses `dirs(side)`.

General notation / indices: [`../sfiii_inputs.md`](../sfiii_inputs.md).

---

## Specials

| Move | Motion | Button | Role | Wired? |
| --- | --- | --- | --- | --- |
| **Hadouken** | 236 (QCF) | LP / MP / HP | fireball / MID poke | **Yes** — `MACRO_HADOUKEN`, default `special` (MP). Leading neutral frame clears leftover forward so QCF ≠ DP. |
| **Shoryuken** | 623 (DP) | LP / MP / HP | anti-air / reversal | **Yes** — `MACRO_SHORYUKEN` via model choice `shoryuken` (session 7+); executor realizes as `special`. |
| **Tatsumaki Senpukyaku** (tatsu / hurricane) | 214 (QCB) | LK / MK / HK | advancing kick / okizeme | **Yes** — `MACRO_TATSUMAKI` (MK); model choice on `AtomicMacroSystemOneAgent`. |
| **(Air) tatsu** | j.214 + K | kick | air mobility | **Yes** — `MACRO_AIR_TATSUMAKI` (same QCB+MK buffer; fire when `own_air=YES`). |

Strength notes (game, not code):

- L hadouken: slower / shorter; H: faster / farther (exact 3s frame data varies by version).
- L shoryu: less invuln / weaker AA; H: more damage, more whiff punish.

---

## Super Arts (need stock)

Which SA Ken has depends on character-select SA slot (our harness typically freezes **SA1** — confirm in menus / `MatchConfig` before citing numbers).

| SA (common labels) | Rough motion | Wired? |
| --- | --- | --- |
| SA1 — Shoryu Reppa (multi DP) | 236236 + P | **Yes** — `MACRO_SA1` (needs stock in-game; soft-gated via `meter_ready` on atomic agent) |
| SA2 — Shinryuken (rising) | 214214 + K (check chart) | **Yes** — `MACRO_SA2` (needs stock; soft `meter_ready`) |
| SA3 — Shippu Jinrai Kyaku | 236236 + K (check chart) | **Yes** — `MACRO_SA3` (needs stock; soft `meter_ready`) |

Hadouken/DP/tatsu do **not** need meter (see Tuning L-07). SA macros still require a super stock to connect in-game.

---

## Normals we care about for policy

| Situation | Typical tool | Our intent today |
| --- | --- | --- |
| MID poke | far MP / fireball | `st_mp` or `hadouken` (atomic); legacy `attack` → st.MP |
| Anti-air | shoryu / standing HK | `shoryuken` or `st_hk` |
| Throw / tick | LP+LK / cr.LK | `throw` / `cr_lk` |
| Abare / panic | DP | `shoryuken` |
| Jump-in | j.MK / j.HP | `j_mk` / `j_hp` (jump-forward + button) |
| Advancing / okizeme | tatsu | `tatsumaki` |
| Confirm / low | cr.LK → … | `cr_lk` (atomic agent) |

Full normal enum on `AtomicMacroSystemOneAgent`: `st_{lp,mp,hp,lk,mk,hk}`, `cr_*`, `j_*` — realized as executor `attack` + `last_attack_macro` via `normal_plan()` in `actions.py`.

### Policy coverage (tuning must re-check)

Tuning-review inventories **used / wired-unused / documented-unwired** against this file + [`../sfiii_inputs.md`](../sfiii_inputs.md) every eval. Updating **Wired?** when macros land is part of the same change that adds executor support. Competitor-facing notes live under [`../../Tuning/opponents/`](../../Tuning/opponents/), not here.

---

## Target combos / links (reference only)

**Not executed** — and will **not** emerge from chaining single atomic intents (Tuning L-25). Each micro pick is one tool held for `intent_hold_k`; there is no confirm/cancel layer. Combos need canned multi-hit `macro_plan`s (one model-facing atom) or a hit-confirm follow-up queue.

Examples to wire later as named atoms:

- Close MP → HP (target combo)
- Cr.LK → hadouken (confirm)
- Jump-in → st.MP → special

---

## Macro sequences in code

```text
hadouken (side-aware):
  (0,0) → (7,0) → (df,0) → (fwd, 2=MP) → pad neutrals
  # leading neutral avoids approach→QCF buffering into DP

shoryuken (side-aware):
  (fwd,0) → (7,0) → (df, 2=MP) → pad neutrals

tatsumaki / air_tatsumaki (side-aware):
  (7,0) → (db,0) → (back, 5=MK) → pad neutrals

sa1 (236236+MP):
  (0,0) → (7,0) → (df,0) → (fwd,0) → (7,0) → (df,0) → (fwd, 2=MP)

sa2 (214214+MK):
  (7,0) → (db,0) → (back,0) → (7,0) → (db,0) → (back, 5=MK)

sa3 (236236+MK):
  (0,0) → (7,0) → (df,0) → (fwd,0) → (7,0) → (df,0) → (fwd, 5=MK)
```

Defined in [`src/sfiii_agent_env/actions.py`](../../src/sfiii_agent_env/actions.py). Full atomic menu agent: [`src/agents/atomic_macro.py`](../../src/agents/atomic_macro.py).

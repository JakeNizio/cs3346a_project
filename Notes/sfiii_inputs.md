# SFIII 3rd Strike — general inputs

Fighting-game notation + how it maps onto this repo’s `MultiDiscrete([move, attack])` space.

**Character movelists** (specials, SAs, what’s wired) live under [`characters/`](characters/) — start with [`characters/ken.md`](characters/ken.md).

Code sources of truth:

| Topic | File |
| --- | --- |
| Move / attack indices | [`src/sfiii_agent_env/actions.py`](../src/sfiii_agent_env/actions.py) |
| MAME button names | [`src/sfiii_agent_env/mame_buttons.py`](../src/sfiii_agent_env/mame_buttons.py) |
| Intent → buttons | [`src/executor/executor.py`](../src/executor/executor.py) |
| Motion macros | `macro_plan()` in `actions.py` |

---

## Numpad directions (facing right)

```text
7 8 9     up-back  up  up-forward
4 5 6     back   neutral  forward
1 2 3     down-back  down  down-forward
```

Facing left: mirror left/right (4↔6, 1↔3, 7↔9). In code we use `dirs(own_side)` so forward/back/down-forward/down-back flip with side.

---

## Buttons (6-button)

| Shorthand | Full name | Strength |
| --- | --- | --- |
| LP | Jab Punch | light |
| MP | Strong Punch | medium |
| HP | Fierce Punch | heavy |
| LK | Short Kick | light |
| MK | Forward Kick | medium |
| HK | Roundhouse Kick | heavy |

Common pairs:

| Notation | Meaning |
| --- | --- |
| LP+LK | Throw (when close) / tech |
| MP+MK | Dual medium (index 8 in our space) |
| HP+HK | Dual heavy (index 9 in our space) |

---

## Motions (classic)

| Name | Numpad (facing right) | Also written |
| --- | --- | --- |
| QCF | 236 | ↓↘→ |
| QCB | 214 | ↓↙← |
| DP / shoryu | 623 | →↓↘ |
| HCF | 41236 | ←↙↓↘→ |
| HCB | 63214 | →↘↓↙← |
| Charge B–F | [4]6 | hold ←, then → |
| Charge D–U | [2]8 | hold ↓, then ↑ |

Strength of the punch/kick on the end usually picks L/M/H version of the special.

---

## 3rd Strike-specific systems

| System | Input / note |
| --- | --- |
| **Block** | Hold back (standing) or down-back (crouching). Highs need standing block; lows need crouch block. |
| **Throw** | Close + LP+LK (direction toward opp helps). |
| **Tech throw** | LP+LK as the throw connects. |
| **Parry (tanden)** | Tap forward (high) or down (low) on hit timing — **not** a held block. We do not emit parry macros yet. |
| **Super Art** | Character-specific motion + button; needs **super stock(s)**. SA slot is chosen at character select. |
| **EX / TC** | Target Combos and character-specific routes — document per character when wired. |

---

## This project’s action indices

`MultiDiscrete([9, 10])` — same layout as DIAMBRA-style SF wrappers.

### Move (index → direction)

| Index | Facing right | Facing left | Numpad (P1 left) |
| --- | --- | --- | --- |
| 0 | neutral | neutral | 5 |
| 1 | left | left | 4 |
| 2 | left+up | left+up | 7 |
| 3 | up | up | 8 |
| 4 | up+right | up+right | 9 |
| 5 | right | right | 6 |
| 6 | right+down | right+down | 3 |
| 7 | down | down | 2 |
| 8 | down+left | down+left | 1 |

When `own_side == 0` (P1 on left): **forward=5**, **back=1**, **down-forward=6**.  
When `own_side == 1` (P1 on right): **forward=1**, **back=5**, **down-forward=8**.

### Attack (index → buttons)

| Index | Buttons | Shorthand |
| --- | --- | --- |
| 0 | (none) | — |
| 1 | Jab Punch | LP |
| 2 | Strong Punch | MP |
| 3 | Fierce Punch | HP |
| 4 | Short Kick | LK |
| 5 | Forward Kick | MK |
| 6 | Roundhouse Kick | HK |
| 7 | LP + LK | throw / tech |
| 8 | MP + MK | dual medium |
| 9 | HP + HK | dual heavy |

### Intent → plan (current executor)

| Intent | Plan | Notes |
| --- | --- | --- |
| `approach` | forward × K | walk in |
| `retreat` / `block` | back × K | same buttons; labels differ in logs |
| `attack` | neutral + MP × K | standing medium punch (Ken default) |
| `throw` | forward + LP+LK × K | needs THROW/NEAR range |
| `special` | character motion macro | agent may set `last_special_macro` |

Default hold `K = intent_hold_k` (usually 6 env steps; each step already spans `frame_ratio` emu frames).

This table is the **policy menu**, not the full hardware space above. Tuning-review must inventory gaps vs [`characters/ken.md`](characters/ken.md) every eval (used / wired-unused / documented-unwired) and may wire **one** new realizable tool when a failure needs it.

**Full atomic menu agent:** [`src/agents/atomic_macro.py`](../src/agents/atomic_macro.py) exposes movement (`approach` / `retreat` / `block` / `throw`), every standing/crouching/jump normal (`st_*` / `cr_*` / `j_*` LP–HK via `normal_plan` + `last_attack_macro`), and every Ken special/SA (`hadouken` / `shoryuken` / `tatsumaki` / `air_tatsumaki` / `sa1` / `sa2` / `sa3`). Eval flag: `--agent atomic`.

Character-specific which macro `special` uses → see [`characters/`](characters/).

---

## Adding another character

1. Add `Notes/characters/<name>.md` (copy Ken’s tables: specials, SA, Wired?, macros).  
2. Link it from [`characters/README.md`](characters/README.md).  
3. New `MACRO_*` names in `actions.py` + `macro_plan` branches.  
4. Point executor / agent `last_special_macro` at them.  
5. Keep notation numpad-facing-right; always resolve through `dirs(side)` in code.

---

## Glossary

| Term | Meaning |
| --- | --- |
| Whiff | Attack missed (no hit / no block) |
| Meaty | Attack timed to hit as opp wakes / leaves invuln |
| Okizeme | Offense on their wakeup |
| Footsie | Mid-range spacing / poke game |
| AA | Anti-air |
| DP | Dragon punch motion / shoryuken-class move |
| QCF / QCB | Quarter-circle forward / back |

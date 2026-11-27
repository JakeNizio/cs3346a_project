from __future__ import annotations

import numpy as np
from sfiii_agent_env.mame_buttons import Actions

# MultiDiscrete: [move 0-8, attack 0-9] — DIAMBRA-compatible layout.
MOVE_ACTIONS: dict[int, list[Actions]] = {
    0: [],
    1: [Actions.P1_LEFT],
    2: [Actions.P1_LEFT, Actions.P1_UP],
    3: [Actions.P1_UP],
    4: [Actions.P1_UP, Actions.P1_RIGHT],
    5: [Actions.P1_RIGHT],
    6: [Actions.P1_RIGHT, Actions.P1_DOWN],
    7: [Actions.P1_DOWN],
    8: [Actions.P1_DOWN, Actions.P1_LEFT],
}

ATTACK_ACTIONS: dict[int, list[Actions]] = {
    0: [],
    1: [Actions.P1_JPUNCH],
    2: [Actions.P1_SPUNCH],
    3: [Actions.P1_FPUNCH],
    4: [Actions.P1_SKICK],
    5: [Actions.P1_FKICK],
    6: [Actions.P1_RKICK],
    7: [Actions.P1_JPUNCH, Actions.P1_SKICK],
    8: [Actions.P1_SPUNCH, Actions.P1_FKICK],
    9: [Actions.P1_FPUNCH, Actions.P1_RKICK],
}

# Same MultiDiscrete layout for P2 ports (2P versus / scripted wall).
MOVE_ACTIONS_P2: dict[int, list[Actions]] = {
    0: [],
    1: [Actions.P2_LEFT],
    2: [Actions.P2_LEFT, Actions.P2_UP],
    3: [Actions.P2_UP],
    4: [Actions.P2_UP, Actions.P2_RIGHT],
    5: [Actions.P2_RIGHT],
    6: [Actions.P2_RIGHT, Actions.P2_DOWN],
    7: [Actions.P2_DOWN],
    8: [Actions.P2_DOWN, Actions.P2_LEFT],
}

ATTACK_ACTIONS_P2: dict[int, list[Actions]] = {
    0: [],
    1: [Actions.P2_JPUNCH],
    2: [Actions.P2_SPUNCH],
    3: [Actions.P2_FPUNCH],
    4: [Actions.P2_SKICK],
    5: [Actions.P2_FKICK],
    6: [Actions.P2_RKICK],
    7: [Actions.P2_JPUNCH, Actions.P2_SKICK],
    8: [Actions.P2_SPUNCH, Actions.P2_FKICK],
    9: [Actions.P2_FPUNCH, Actions.P2_RKICK],
}


def decode_multidiscrete(action: np.ndarray | list[int] | tuple[int, int]) -> list[Actions]:
    move, attack = int(action[0]), int(action[1])
    return list(MOVE_ACTIONS.get(move, [])) + list(ATTACK_ACTIONS.get(attack, []))


def decode_multidiscrete_p2(
    action: np.ndarray | list[int] | tuple[int, int],
) -> list[Actions]:
    move, attack = int(action[0]), int(action[1])
    return list(MOVE_ACTIONS_P2.get(move, [])) + list(
        ATTACK_ACTIONS_P2.get(attack, [])
    )


def dirs(side: int) -> tuple[int, int, int, int, int]:
    """Forward, back, df, db, up-forward move indexes (own_side 0=left)."""
    forward = 5 if side == 0 else 1
    back = 1 if side == 0 else 5
    down_forward = 6 if side == 0 else 8
    down_back = 8 if side == 0 else 6
    up_forward = 4 if side == 0 else 2
    return forward, back, down_forward, down_back, up_forward


# Attack button indexes (MultiDiscrete attack axis).
BTN_LP, BTN_MP, BTN_HP = 1, 2, 3
BTN_LK, BTN_MK, BTN_HK = 4, 5, 6

# Named normal atoms → attack button. Prefix selects posture (st/cr/j).
NORMAL_BUTTON: dict[str, int] = {
    "st_lp": BTN_LP,
    "st_mp": BTN_MP,
    "st_hp": BTN_HP,
    "st_lk": BTN_LK,
    "st_mk": BTN_MK,
    "st_hk": BTN_HK,
    "cr_lp": BTN_LP,
    "cr_mp": BTN_MP,
    "cr_hp": BTN_HP,
    "cr_lk": BTN_LK,
    "cr_mk": BTN_MK,
    "cr_hk": BTN_HK,
    "j_lp": BTN_LP,
    "j_mp": BTN_MP,
    "j_hp": BTN_HP,
    "j_lk": BTN_LK,
    "j_mk": BTN_MK,
    "j_hk": BTN_HK,
}

ALL_NORMAL_MACROS: frozenset[str] = frozenset(NORMAL_BUTTON)

# Named motion macros as sequences of (move, attack) pairs.
MACRO_HADOUKEN = "hadouken"
MACRO_SHORYUKEN = "shoryuken"
MACRO_TATSUMAKI = "tatsumaki"
MACRO_AIR_TATSUMAKI = "air_tatsumaki"
MACRO_SA1 = "sa1"  # Shoryu Reppa — 236236 + P
MACRO_SA2 = "sa2"  # Shinryuken — 214214 + K
MACRO_SA3 = "sa3"  # Shippu Jinrai Kyaku — 236236 + K

ALL_SPECIAL_MACROS: frozenset[str] = frozenset(
    {
        MACRO_HADOUKEN,
        MACRO_SHORYUKEN,
        MACRO_TATSUMAKI,
        MACRO_AIR_TATSUMAKI,
        MACRO_SA1,
        MACRO_SA2,
        MACRO_SA3,
    }
)


def _pad_motion(
    motion: list[tuple[int, int]], hold_k: int
) -> list[tuple[int, int]]:
    pad = max(0, hold_k - len(motion))
    return motion + [(0, 0)] * pad


def normal_plan(name: str, side: int, hold_k: int) -> list[tuple[int, int]]:
    """Standing / crouching / jump-forward normal button plans."""
    if name not in NORMAL_BUTTON:
        raise KeyError(f"unknown normal: {name}")
    btn = NORMAL_BUTTON[name]
    _forward, _back, _df, _db, up_forward = dirs(side)
    k = max(1, hold_k)
    if name.startswith("st_"):
        return [(0, btn)] * k
    if name.startswith("cr_"):
        return [(7, btn)] * k  # hold down + button
    if name.startswith("j_"):
        # Jump-forward, then swing while still holding up-forward.
        rise = max(2, k // 3)
        swing = max(1, k - rise)
        return [(up_forward, 0)] * rise + [(up_forward, btn)] * swing
    raise KeyError(f"unknown normal posture: {name}")


def macro_plan(name: str, side: int, hold_k: int) -> list[tuple[int, int]]:
    forward, back, down_forward, down_back, _uf = dirs(side)
    if name == MACRO_HADOUKEN:
        # Leading neutral clears a leftover forward (approach) so QCF does not
        # buffer into DP / shoryuken by accident.
        motion = [(0, 0), (7, 0), (down_forward, 0), (forward, 2)]
        return _pad_motion(motion, hold_k)
    if name == MACRO_SHORYUKEN:
        # Ken DP: forward → down → down-forward + MP (anti-air).
        motion = [(forward, 0), (7, 0), (down_forward, 2)]
        return _pad_motion(motion, hold_k)
    if name in (MACRO_TATSUMAKI, MACRO_AIR_TATSUMAKI):
        # QCB + MK. Air version is the same buffer; agent should fire when airborne.
        motion = [(7, 0), (down_back, 0), (back, 5)]
        return _pad_motion(motion, hold_k)
    if name == MACRO_SA1:
        # 236236 + MP (Shoryu Reppa). Needs super stock in-game.
        motion = [
            (0, 0),
            (7, 0),
            (down_forward, 0),
            (forward, 0),
            (7, 0),
            (down_forward, 0),
            (forward, 2),
        ]
        return _pad_motion(motion, hold_k)
    if name == MACRO_SA2:
        # 214214 + MK (Shinryuken). Needs super stock in-game.
        motion = [
            (7, 0),
            (down_back, 0),
            (back, 0),
            (7, 0),
            (down_back, 0),
            (back, 5),
        ]
        return _pad_motion(motion, hold_k)
    if name == MACRO_SA3:
        # 236236 + MK (Shippu Jinrai Kyaku). Needs super stock in-game.
        motion = [
            (0, 0),
            (7, 0),
            (down_forward, 0),
            (forward, 0),
            (7, 0),
            (down_forward, 0),
            (forward, 5),
        ]
        return _pad_motion(motion, hold_k)
    raise KeyError(f"unknown macro: {name}")

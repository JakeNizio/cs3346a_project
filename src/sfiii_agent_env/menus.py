from __future__ import annotations

from typing import TypedDict

from sfiii_agent_env.mame_buttons import Actions

from sfiii_agent_env.characters import CHAR_NAME_TO_ID


class Step(TypedDict):
    wait: int
    actions: list[Actions]


def game_settings(frame_ratio: int, difficulty: int) -> list[Step]:
    """Service-menu difficulty + factory-ish defaults (from sfiii-gym)."""
    steps: list[Step] = [
        {"wait": 0, "actions": [Actions.SERVICE]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
        {
            "wait": int(10 / frame_ratio),
            "actions": [Actions.P1_JPUNCH, Actions.P1_FPUNCH],
        },
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
    ]
    if (difficulty % 8) < 3:
        steps.extend(
            Step(wait=int(10 / frame_ratio), actions=[Actions.P1_LEFT])
            for _ in range(3 - (difficulty % 8))
        )
    else:
        steps.extend(
            Step(wait=int(10 / frame_ratio), actions=[Actions.P1_RIGHT])
            for _ in range((difficulty % 8) - 3)
        )
    steps.extend(
        [
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_DOWN]},
            {"wait": int(10 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
        ]
    )
    return steps


def _ken_select_steps(frame_ratio: int) -> list[Step]:
    """
    Character select path for Ken.

    After Start, cursor settles on Alex. One LEFT wraps to Ken on the top row.
    Confirmed by probe: left x1 => Ken(11). Assert characterP1 after fight start.
    """
    w = int(120 / frame_ratio)
    return [
        {"wait": int(180 / frame_ratio), "actions": []},  # settle on select
        {"wait": w, "actions": [Actions.P1_LEFT]},
        {"wait": w, "actions": [Actions.P1_JPUNCH]},
        {"wait": int(60 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
        {"wait": int(60 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
    ]


def new_game(frame_ratio: int, character: str = "Ken") -> list[Step]:
    if character not in CHAR_NAME_TO_ID:
        raise ValueError(f"unsupported character: {character}")
    if character != "Ken":
        raise NotImplementedError("only Ken select path is implemented")

    steps: list[Step] = [
        {"wait": 0, "actions": [Actions.SERVICE]},
        {"wait": int(30 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(30 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
        {"wait": int(300 / frame_ratio), "actions": [Actions.COIN_P1]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.COIN_P1]},
        {"wait": int(60 / frame_ratio), "actions": [Actions.P1_START]},
    ]
    steps.extend(_ken_select_steps(frame_ratio))
    return steps


def _tap(frame_ratio: int, actions: list[Actions], settle: int = 50) -> list[Step]:
    """Short press then settle — SFIII select needs a release gap between nudges."""
    press = max(1, int(12 / frame_ratio))
    gap = max(1, int(settle / frame_ratio))
    return [
        {"wait": press, "actions": actions},
        {"wait": gap, "actions": []},
    ]


def _ken_versus_select_steps(frame_ratio: int) -> list[Step]:
    """Dual Ken: P1 Alex→LEFT; P2 Ryu→RIGHT×4 (DIAMBRA order), then confirms/SA."""
    steps: list[Step] = [{"wait": int(120 / frame_ratio), "actions": []}]
    # P1: Alex → Ken
    steps.extend(_tap(frame_ratio, [Actions.P1_LEFT]))
    # P2: Ryu → Gouki → Yun → Yang → Ken
    for _ in range(4):
        steps.extend(_tap(frame_ratio, [Actions.P2_RIGHT]))
    # Character confirm + Super Art confirms (both ports)
    for wait in (120, 60, 60):
        steps.extend(
            _tap(
                frame_ratio,
                [Actions.P1_JPUNCH, Actions.P2_JPUNCH],
                settle=wait,
            )
        )
    return steps


def new_versus_game(frame_ratio: int, character: str = "Ken") -> list[Step]:
    """2P human-vs-human start so scripted wall can drive P2 ports (no CPU).

    Attract → credits → P1 start → join with P2 start on char select (not
    simultaneous starts — that stays 1P arcade).
    """
    if character not in CHAR_NAME_TO_ID:
        raise ValueError(f"unsupported character: {character}")
    if character != "Ken":
        raise NotImplementedError("only Ken select path is implemented")

    steps: list[Step] = [
        {"wait": 0, "actions": [Actions.SERVICE]},
        {"wait": int(30 / frame_ratio), "actions": [Actions.P1_UP]},
        {"wait": int(30 / frame_ratio), "actions": [Actions.P1_JPUNCH]},
        {"wait": int(300 / frame_ratio), "actions": [Actions.COIN_P1]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.COIN_P1]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.COIN_P2]},
        {"wait": int(10 / frame_ratio), "actions": [Actions.COIN_P2]},
        {"wait": int(60 / frame_ratio), "actions": [Actions.P1_START]},
        {"wait": int(180 / frame_ratio), "actions": []},
        {"wait": int(30 / frame_ratio), "actions": [Actions.P2_START]},
        {"wait": int(120 / frame_ratio), "actions": []},
    ]
    steps.extend(_ken_versus_select_steps(frame_ratio))
    return steps

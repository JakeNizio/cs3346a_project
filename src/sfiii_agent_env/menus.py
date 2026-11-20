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

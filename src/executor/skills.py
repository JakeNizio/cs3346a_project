"""Shared skill executor — maps locked ``V`` skills → button plans (US5).

Proxy graded path uses ``proxy_env.physics.skill_to_action`` (Discrete over ``V``).
This executor is the MAME/button plan side of the same vocabulary — same skill
names, no Track-B-only moves.
"""

from __future__ import annotations

from collections import deque

import numpy as np

from contracts.vocabulary import DEFAULT_SKILLS

# V skill → named macro / normal used by sfiii_agent_env.actions.
_SKILL_NORMAL: dict[str, str] = {
    "st_mp": "st_mp",
    "st_mk": "st_mk",
    "cr_lk": "cr_lk",
    "jump_in_jmk": "j_mk",
}

_SKILL_SPECIAL: dict[str, str] = {
    "hadouken": "hadouken",
    "shoryu": "shoryuken",
}


def skill_plan(skill: str, side: int, hold_k: int) -> list[tuple[int, int]]:
    """One executor plan per skill in ``V`` (same macros for Track A / B / heuristic).

    Lazy-imports ``sfiii_agent_env.actions`` so proxy-only installs never need
    ``mametoolkit`` until a MAME button plan is actually built.
    """
    from sfiii_agent_env.actions import dirs, macro_plan, normal_plan

    k = max(1, hold_k)
    forward, back, _df, _db, _uf = dirs(side)

    if skill == "walk_in":
        return [(forward, 0)] * k
    if skill in ("retreat", "block"):
        return [(back, 0)] * k
    if skill == "tick_throw":
        # 3s throw: LP+LK (attack 7). Forward helps grab attempts on contact.
        return [(forward, 7)] * k
    if skill in _SKILL_NORMAL:
        return normal_plan(_SKILL_NORMAL[skill], side, k)
    if skill in _SKILL_SPECIAL:
        return macro_plan(_SKILL_SPECIAL[skill], side, k)
    return [(0, 0)] * k


class SkillExecutor:
    """Maps skills ∈ ``V`` → MultiDiscrete button plans held for K steps."""

    def __init__(self, hold_k: int = 6) -> None:
        self.hold_k = hold_k
        self.queue: deque[tuple[int, int]] = deque()
        self.last_skill: str | None = None

    def clear(self) -> None:
        self.queue.clear()
        self.last_skill = None

    def empty(self) -> bool:
        return len(self.queue) == 0

    def enqueue(self, skill: str, own_side: int) -> None:
        if skill not in DEFAULT_SKILLS:
            skill = "walk_in"
        self.last_skill = skill
        for pair in skill_plan(skill, own_side, self.hold_k):
            self.queue.append(pair)

    def pop(self) -> np.ndarray:
        if not self.queue:
            return np.array([0, 0], dtype=np.int64)
        return np.array(self.queue.popleft(), dtype=np.int64)

    def plan(self, skill: str, side: int) -> list[tuple[int, int]]:
        return skill_plan(skill, side, self.hold_k)

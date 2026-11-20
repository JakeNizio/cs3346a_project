from __future__ import annotations

from collections import deque

import numpy as np

from sfiii_agent_env.actions import (
    ALL_NORMAL_MACROS,
    ALL_SPECIAL_MACROS,
    MACRO_HADOUKEN,
    dirs,
    macro_plan,
    normal_plan,
)
from executor.intents import Intent


class IntentExecutor:
    """Maps intents → MultiDiscrete button plans held for K steps."""

    def __init__(self, hold_k: int = 6):
        self.hold_k = hold_k
        self.queue: deque[tuple[int, int]] = deque()
        self.last_intent: Intent | None = None
        self.last_special_macro: str = MACRO_HADOUKEN
        self.last_attack_macro: str | None = None

    def clear(self) -> None:
        self.queue.clear()
        self.last_intent = None

    def empty(self) -> bool:
        return len(self.queue) == 0

    def enqueue(
        self,
        intent: Intent,
        own_side: int,
        *,
        special_macro: str | None = None,
        attack_macro: str | None = None,
    ) -> None:
        self.last_intent = intent
        for pair in self.plan(
            intent,
            own_side,
            special_macro=special_macro,
            attack_macro=attack_macro,
        ):
            self.queue.append(pair)

    def pop(self) -> np.ndarray:
        if not self.queue:
            return np.array([0, 0], dtype=np.int64)
        return np.array(self.queue.popleft(), dtype=np.int64)

    def plan(
        self,
        intent: Intent,
        side: int,
        *,
        special_macro: str | None = None,
        attack_macro: str | None = None,
    ) -> list[tuple[int, int]]:
        forward, back, _df, _db, _uf = dirs(side)
        k = self.hold_k
        if intent == "approach":
            self.last_attack_macro = None
            return [(forward, 0)] * k
        if intent in ("retreat", "block"):
            self.last_attack_macro = None
            return [(back, 0)] * k
        if intent == "attack":
            macro = attack_macro if attack_macro in ALL_NORMAL_MACROS else "st_mp"
            self.last_attack_macro = macro
            return normal_plan(macro, side, k)
        if intent == "throw":
            self.last_attack_macro = None
            # 3s throw: LP+LK (attack 7). Forward helps grab attempts on contact.
            return [(forward, 7)] * k
        if intent == "special":
            self.last_attack_macro = None
            macro = special_macro or MACRO_HADOUKEN
            if macro not in ALL_SPECIAL_MACROS:
                macro = MACRO_HADOUKEN
            self.last_special_macro = macro
            return macro_plan(macro, side, k)
        self.last_attack_macro = None
        return [(0, 0)] * k

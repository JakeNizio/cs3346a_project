from __future__ import annotations

from typing import Literal

Intent = Literal["approach", "retreat", "attack", "block", "special", "throw"]

INTENTS: tuple[Intent, ...] = (
    "approach",
    "retreat",
    "attack",
    "block",
    "special",
    "throw",
)

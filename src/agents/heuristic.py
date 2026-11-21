from __future__ import annotations

from typing import Any

from contracts.compact_state import LOW_HEALTH
from executor.intents import Intent

# Tunable range bands in raw world-x units (verified after first runs).
# HP uses canonical scale (max 160) — see contracts.HealthScale / configs [health].
NEAR_DISTANCE = 80
FAR_DISTANCE = 140
THROW_DISTANCE = 55


def heuristic(state: dict[str, Any]) -> Intent:
    own_h = int(state["own_health"])
    opp_h = int(state["opp_health"])
    if own_h < 0 or opp_h < 0:
        return "approach"  # executor / loop should no-op until live

    own_super = int(state["own_super"])
    own_count = int(state["own_super_count"])
    own_max = int(state["own_super_max"])
    distance = int(state["distance"])

    # Low HP: don't turtle forever. Space out, grab if they're stuck on you.
    if own_h < LOW_HEALTH:
        if distance <= THROW_DISTANCE:
            return "throw"
        if distance > NEAR_DISTANCE:
            return "retreat"
        return "attack"

    if own_super >= 100 and own_count < own_max and distance <= NEAR_DISTANCE:
        return "special"

    if distance <= THROW_DISTANCE:
        return "throw"
    if distance > FAR_DISTANCE:
        return "approach"
    if distance > NEAR_DISTANCE:
        return "approach"
    return "attack"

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
    """Locked P1 baseline (plan §8). Still emits intents; proxy maps → ``V`` skills.

    Motion specials (hadouken / shoryu) do not require SA stocks — matches SFIII
    and proxy ``V`` physics. US5 will emit skills ∈ ``V`` directly.
    """
    own_h = int(state["own_health"])
    opp_h = int(state["opp_health"])
    if own_h < 0 or opp_h < 0:
        return "approach"  # executor / loop should no-op until live

    distance = int(state["distance"])
    opp_air = bool(state.get("opp_air", False))

    # Low HP: don't turtle forever. Space out, grab if they're stuck on you.
    if own_h < LOW_HEALTH:
        if distance <= THROW_DISTANCE:
            return "throw"
        if distance > NEAR_DISTANCE:
            return "retreat"
        return "attack"

    # Anti-air / close DP — bridge maps special+air → shoryu.
    if opp_air and distance <= NEAR_DISTANCE:
        return "special"

    # Fireball space (MID): bridge maps special → hadouken.
    if NEAR_DISTANCE < distance <= FAR_DISTANCE:
        return "special"

    if distance <= THROW_DISTANCE:
        return "throw"
    if distance > FAR_DISTANCE:
        return "approach"
    # NEAR: poke (→ st_mp).
    return "attack"

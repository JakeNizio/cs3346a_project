"""Locked P1 heuristic — state → skill ∈ shared ``V`` (US5 / plan §8)."""

from __future__ import annotations

from typing import Any

from contracts.compact_state import LOW_HEALTH
from contracts.vocabulary import DEFAULT_SKILLS

# Tunable range bands in raw world-x units (verified after first runs).
# HP uses canonical scale (max 160) — see contracts.HealthScale / configs [health].
NEAR_DISTANCE = 80
FAR_DISTANCE = 140
THROW_DISTANCE = 55


def heuristic(
    state: dict[str, Any],
    *,
    throw: int = THROW_DISTANCE,
    near: int = NEAR_DISTANCE,
    far: int = FAR_DISTANCE,
    low_health: int = LOW_HEALTH,
    skills: tuple[str, ...] = DEFAULT_SKILLS,
) -> str:
    """Map obs → one skill in ``V`` (same set Track A / B / System One execute).

    Soft preferences only — no menu filters / post-choice rewrites. Episode loops
    should skip calling this when ``round_active`` is false.
    """
    _ = skills
    own_h = int(state["own_health"])
    distance = int(state["distance"])
    opp_air = bool(state.get("opp_air", False))

    # Low HP: don't turtle forever. Space out, grab if they're stuck on you.
    if own_h < low_health:
        if distance <= throw:
            return "tick_throw"
        if distance > near:
            return "retreat"
        return "st_mp"

    # Anti-air preference (throw vs air still allowed — physics whiffs it).
    if opp_air and distance <= near:
        return "shoryu"

    if near < distance <= far:
        return "hadouken"
    if distance <= throw:
        return "tick_throw"
    if distance > far:
        return "walk_in"
    return "st_mp"

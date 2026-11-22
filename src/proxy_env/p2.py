"""Frozen deterministic P2 wall — picks skills from locked ``V``.

US4 freeze: far fireballs (every 3rd) + dense mid pressure. Documented in
``docs/P2_POLICY.md``. No LLM at eval time. Do not retune after Track A freeze.
"""

from __future__ import annotations

from contracts.compact_state import LOW_HEALTH
from contracts.config import RangeBands
from proxy_env.seeds import ProxySeedFactors

Skill = str


def p2_decide(
    *,
    own_health: int,
    opp_health: int,
    distance: int,
    opp_air: bool,
    own_super: int,
    round_active: bool,
    decision_tick: int,
    factors: ProxySeedFactors,
    ranges: RangeBands,
) -> Skill:
    """Pure function of public state + seed phases → skill ∈ V."""
    _ = (opp_health, own_super)

    if not round_active:
        return "walk_in"

    throw = ranges.throw
    near = ranges.near
    far = ranges.far
    threatened = distance <= near
    low = own_health < LOW_HEALTH

    if opp_air and distance <= near:
        return "shoryu"

    if low and threatened:
        return "block"

    if low and distance > far:
        return "walk_in"

    # Far: hadouken every 3rd commit, else approach.
    if distance > far:
        if (decision_tick + factors.phase_special) % 3 == 0:
            return "hadouken"
        return "walk_in"

    # Mid: denser mix — hadouken / jump-in / st_mk / st_mk.
    if distance > near:
        phase = (decision_tick + factors.phase_special) % 4
        if phase == 0:
            return "hadouken"
        if phase == 1:
            return "jump_in_jmk"
        return "st_mk"

    # Throw range.
    if distance <= throw:
        if (decision_tick + factors.phase_throw) % 3 == 0:
            return "tick_throw"
        return "cr_lk"

    # NEAR: mostly st_mp; occasional shoryu.
    if (decision_tick + factors.phase_special) % 8 == 0:
        return "shoryu"
    return "st_mp"

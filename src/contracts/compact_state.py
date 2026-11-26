"""Agent-facing compact_state schema v3 (US8b H23/H24 NL presentation)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from contracts.obs import derive_air_flags

COMPACT_STATE_SCHEMA_VERSION: str = "v3"

# Locked band *names*; distance cutoffs are per-env (ranges.proxy / ranges.mame).
# v3: closest band is POINTBLANK (not THROW) to reduce grab-name confound in NL.
RANGE_BANDS: tuple[str, ...] = ("POINTBLANK", "NEAR", "MID", "FAR")
HP_BANDS: tuple[str, ...] = ("LOW", "MID", "HIGH")
SCORE_BANDS: tuple[str, ...] = ("AHEAD", "EVEN", "BEHIND")
YES_NO: tuple[str, ...] = ("YES", "NO")


@dataclass(frozen=True)
class HealthScale:
    """Canonical HP scale — both proxy and MAME emit on this; one band table.

    Do **not** add per-env HP cutoffs. If an env uses different internal units,
    scale at the env boundary before writing ``own_health`` / ``opp_health``.
    """

    max_hp: int = 160  # matches SFIII / MAME bar
    low: int = 50
    mid: int = 100
    score_margin: int = 20


DEFAULT_HEALTH: HealthScale = HealthScale()

# Back-compat aliases (agents / heuristic).
LOW_HEALTH: int = DEFAULT_HEALTH.low
MID_HEALTH: int = DEFAULT_HEALTH.mid
SCORE_MARGIN: int = DEFAULT_HEALTH.score_margin
MAX_HP: int = DEFAULT_HEALTH.max_hp


def _hp_band(hp: int, health: HealthScale) -> str:
    if hp < health.low:
        return "LOW"
    if hp < health.mid:
        return "MID"
    return "HIGH"


def _range_band(distance: int, *, throw: int, near: int, far: int) -> str:
    if distance <= throw:
        return "POINTBLANK"
    if distance <= near:
        return "NEAR"
    if distance <= far:
        return "MID"
    return "FAR"


def _score_band(own_h: int, opp_h: int, health: HealthScale) -> str:
    if own_h > opp_h + health.score_margin:
        return "AHEAD"
    if opp_h > own_h + health.score_margin:
        return "BEHIND"
    return "EVEN"


def _range_phrase(band: str) -> str:
    if band == "POINTBLANK":
        return "POINTBLANK range (closest)"
    return f"{band} range"


def _danger_phrase(*, in_danger: bool) -> str:
    if in_danger:
        return "Your health is low enough to be in danger."
    return "Your health is not in the danger zone."


def _score_phrase(band: str) -> str:
    if band == "AHEAD":
        return "You are ahead on health compared to your opponent."
    if band == "BEHIND":
        return "You are behind on health compared to your opponent."
    return "You are even on health compared to your opponent."


def _air_phrase(*, subject: str, airborne: bool) -> str:
    # subject: "You are" | "Your opponent is"
    if airborne:
        return f"{subject} jumping."
    return f"{subject} on the ground."


def _wins_phrase(own: int, opp: int) -> str:
    own_word = "win" if own == 1 else "wins"
    return f"{own} round {own_word} for you, {opp} for your opponent."


def format_compact_state(
    obs: Mapping[str, Any],
    *,
    throw: int = 55,
    near: int = 80,
    far: int = 140,
    health: HealthScale | None = None,
) -> str:
    """Build the v3 natural-language compact_state from raw obs + range cutoffs.

    Same underlying buckets as v1 (cutoffs unchanged). Presentation: plain
    sentences; closest band POINTBLANK; omit meter and own/opp HP band labels.
    """
    h = health or DEFAULT_HEALTH
    own_h = int(obs["own_health"])
    opp_h = int(obs["opp_health"])
    distance = int(obs["distance"])

    if "own_air" in obs and "opp_air" in obs:
        own_air = bool(obs["own_air"])
        opp_air = bool(obs["opp_air"])
    else:
        own_y = int(obs.get("own_y", 0))
        opp_y = int(obs.get("opp_y", 0))
        own_air, opp_air = derive_air_flags(own_y, opp_y)

    band = _range_band(distance, throw=throw, near=near, far=far)
    score = _score_band(own_h, opp_h, h)
    timer = int(obs.get("timer", 0))
    own_wins = int(obs.get("own_wins", 0))
    opp_wins = int(obs.get("opp_wins", 0))

    return " ".join(
        [
            f"You are at {_range_phrase(band)}.",
            _danger_phrase(in_danger=own_h < h.low),
            _score_phrase(score),
            _air_phrase(subject="You are", airborne=own_air),
            _air_phrase(subject="Your opponent is", airborne=opp_air),
            f"{timer} seconds left on the timer.",
            _wins_phrase(own_wins, opp_wins),
        ]
    )

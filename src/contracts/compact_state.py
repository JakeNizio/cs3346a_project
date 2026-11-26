"""Agent-facing compact_state schema v1 (US3 freeze)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from contracts.obs import derive_air_flags

COMPACT_STATE_SCHEMA_VERSION: str = "v1"

# Locked band *names*; distance cutoffs are per-env (ranges.proxy / ranges.mame).
# H15 tested THROW→POINTBLANK (schema v2) and reverted — naming confound not causal.
RANGE_BANDS: tuple[str, ...] = ("THROW", "NEAR", "MID", "FAR")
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
        return "THROW"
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


def format_compact_state(
    obs: Mapping[str, Any],
    *,
    throw: int = 55,
    near: int = 80,
    far: int = 140,
    health: HealthScale | None = None,
) -> str:
    """Build the locked v1 compact_state string from raw obs + env range cutoffs."""
    h = health or DEFAULT_HEALTH
    own_h = int(obs["own_health"])
    opp_h = int(obs["opp_health"])
    distance = int(obs["distance"])
    own_count = int(obs.get("own_super_count", 0))
    own_super = int(obs.get("own_super", 0))

    if "meter_stock_ready" in obs:
        meter_ready = "YES" if obs["meter_stock_ready"] else "NO"
    else:
        meter_ready = "YES" if (own_count > 0 or own_super >= 96) else "NO"

    if "own_air" in obs and "opp_air" in obs:
        own_air = "YES" if obs["own_air"] else "NO"
        opp_air = "YES" if obs["opp_air"] else "NO"
    else:
        own_y = int(obs.get("own_y", 0))
        opp_y = int(obs.get("opp_y", 0))
        oa, pa = derive_air_flags(own_y, opp_y)
        own_air = "YES" if oa else "NO"
        opp_air = "YES" if pa else "NO"

    return (
        f"range={_range_band(distance, throw=throw, near=near, far=far)}; "
        f"own_hp={_hp_band(own_h, h)}; "
        f"opp_hp={_hp_band(opp_h, h)}; "
        f"meter_ready={meter_ready}; "
        f"hp_danger={'YES' if own_h < h.low else 'NO'}; "
        f"score={_score_band(own_h, opp_h, h)}; "
        f"own_air={own_air}; "
        f"opp_air={opp_air}; "
        f"timer={int(obs.get('timer', 0))}; "
        f"wins={int(obs.get('own_wins', 0))}-{int(obs.get('opp_wins', 0))}"
    )

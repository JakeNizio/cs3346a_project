"""Raw observation key contract — plan §3 keep/add (US3 freeze)."""

from __future__ import annotations

from typing import Any

# Keep (raw obs — both envs). Policy inputs for heuristic / System One.
_KEEP_OBS_KEYS: tuple[str, ...] = (
    "own_health",
    "opp_health",
    "own_stun",
    "opp_stun",
    "own_super",
    "own_super_count",
    "own_super_max",
    "timer",
    "own_side",
    "opp_side",
    "own_x",
    "opp_x",
    "distance",
    "own_y",
    "opp_y",
    "own_wins",
    "opp_wins",
    "stage",
)

# Add (both envs; proxy must simulate). First-class so tiny models need less deriving.
_ADD_OBS_KEYS: tuple[str, ...] = (
    "own_air",
    "opp_air",
    "round_active",
    "meter_stock_ready",
)

POLICY_OBS_KEYS: frozenset[str] = frozenset(_KEEP_OBS_KEYS + _ADD_OBS_KEYS)

# MAME may also emit character strings / frames — never required for graded policy.
MAME_POLICY_OBS_KEYS: frozenset[str] = POLICY_OBS_KEYS

# Proxy-only debug; never feed to P1.
PROXY_ONLY_DEBUG_KEYS: frozenset[str] = frozenset({"p2_intent"})

# Y delta ≥16 matches current compact_state / cps3-hitboxes convention.
AIR_Y_DELTA: int = 16


def derive_air_flags(own_y: int, opp_y: int) -> tuple[bool, bool]:
    ground = min(own_y, opp_y)
    own_air = own_y >= ground + AIR_Y_DELTA
    opp_air = opp_y >= ground + AIR_Y_DELTA
    return own_air, opp_air


def derive_round_active(own_health: int, opp_health: int) -> bool:
    return own_health >= 0 and opp_health >= 0


def derive_meter_stock_ready(own_super_count: int) -> bool:
    return int(own_super_count) > 0


def proxy_sample_obs() -> dict[str, Any]:
    """Deterministic fixture obs with the full policy key set (no ROM / no ProxyEnv).

    Health uses the canonical ``max_hp=160`` scale (see ``contracts.HealthScale``).
    """
    return {
        "own_health": 160,
        "opp_health": 160,
        "own_stun": 0,
        "opp_stun": 0,
        "own_super": 0,
        "own_super_count": 0,
        "own_super_max": 1,
        "timer": 99,
        "own_side": 0,
        "opp_side": 1,
        "own_x": 100,
        "opp_x": 200,
        "distance": 100,
        "own_y": 0,
        "opp_y": 0,
        "own_wins": 0,
        "opp_wins": 0,
        "stage": 1,
        "own_air": False,
        "opp_air": False,
        "round_active": True,
        "meter_stock_ready": False,
    }

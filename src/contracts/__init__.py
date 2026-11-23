"""Shared obs / skill / MatchConfig contracts (locked US3).

Agents and both envs (proxy, MAME) consume these — do not diverge per backend.
"""

from __future__ import annotations

from contracts.compact_state import (
    COMPACT_STATE_SCHEMA_VERSION,
    DEFAULT_HEALTH,
    HealthScale,
    LOW_HEALTH,
    MAX_HP,
    MID_HEALTH,
    SCORE_MARGIN,
    format_compact_state,
)
from contracts.config import MatchConfig, load_match_config
from contracts.obs import (
    MAME_POLICY_OBS_KEYS,
    POLICY_OBS_KEYS,
    PROXY_ONLY_DEBUG_KEYS,
    proxy_sample_obs,
)
from contracts.vocabulary import (
    DEFAULT_SKILLS,
    V_legal,
    legal_skills,
    load_skills,
    track_a_choice_mode,
)

__all__ = [
    "COMPACT_STATE_SCHEMA_VERSION",
    "DEFAULT_HEALTH",
    "DEFAULT_SKILLS",
    "HealthScale",
    "LOW_HEALTH",
    "MAME_POLICY_OBS_KEYS",
    "MAX_HP",
    "MID_HEALTH",
    "MatchConfig",
    "POLICY_OBS_KEYS",
    "PROXY_ONLY_DEBUG_KEYS",
    "SCORE_MARGIN",
    "V_legal",
    "format_compact_state",
    "legal_skills",
    "load_match_config",
    "load_skills",
    "proxy_sample_obs",
    "track_a_choice_mode",
]

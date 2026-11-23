"""Shared skill vocabulary V — locked for all scored P1s (US3/US5)."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

import tomllib

# Locked ≤12 skills; supers (SA) out of V for v1. Same set for Track A / B / heuristic.
DEFAULT_SKILLS: tuple[str, ...] = (
    "walk_in",
    "retreat",
    "block",
    "st_mp",
    "st_mk",
    "cr_lk",
    "jump_in_jmk",
    "hadouken",
    "shoryu",
    "tick_throw",
)

# Track A = one flat choice over V (plan: V_legal). Track B = category → menu ⊆ V.
TRACK_A_CHOICE_MODE: str = "flat_over_V"


def track_a_choice_mode() -> str:
    return TRACK_A_CHOICE_MODE


def load_skills(config_path: str | Path | None = None) -> tuple[str, ...]:
    """Load V from track toml `[vocabulary].skills`, else DEFAULT_SKILLS."""
    if config_path is None:
        return DEFAULT_SKILLS
    path = Path(config_path)
    with path.open("rb") as f:
        data: dict[str, Any] = tomllib.load(f)
    skills = data.get("vocabulary", {}).get("skills")
    if not skills:
        return DEFAULT_SKILLS
    return tuple(str(s) for s in skills)


def legal_skills(
    obs: Mapping[str, Any] | None = None,
    skills: tuple[str, ...] = DEFAULT_SKILLS,
) -> tuple[str, ...]:
    """``V_legal(state)`` — full shared ``V`` (v1: no agent-side menu filter).

    Bad / whiffing choices (e.g. throw vs air) stay on the menu; physics resolves
    them. Between-round dead time is handled by the env / episode loop via
    ``round_active`` (do not call the agent), not by shrinking ``V``.
    """
    _ = obs
    return tuple(skills)


# Alias matching plan / ARCHITECTURE naming.
V_legal = legal_skills

"""Track B staged-skills — category → menu ⊆ same ``V`` → System One pick (US10).

Interface ablation only: same shared skill vocabulary and soft skill criteria as
Track A; choice structure is category → ≤6-skill menu. No craft gates/rewrites.
"""

from __future__ import annotations

import os
from typing import Any, Mapping

import httpx

from agents.system_one import system_one_questions
from contracts.compact_state import (
    DEFAULT_HEALTH,
    HealthScale,
    format_compact_state,
)
from contracts.vocabulary import DEFAULT_SKILLS

DEFAULT_MODEL = "tev1:0.8b"
DEFAULT_URL = "http://localhost:11434/v1/systemone"

# Plan §2 v1 menus (all ⊆ V). Overridden by configs/track_b.toml [menus].
# US10 freeze: defense-first categories; AA/defense trimmed; block only on AA/defense.
DEFAULT_MENUS: dict[str, tuple[str, ...]] = {
    "anti_air": ("shoryu", "block"),
    "defense": ("block", "retreat"),
    "far": ("walk_in", "hadouken", "jump_in_jmk"),
    "mid": ("st_mk", "cr_lk", "hadouken", "walk_in"),
    "close": ("cr_lk", "tick_throw", "st_mp", "shoryu"),
}

CATEGORY_ORDER: tuple[str, ...] = (
    "anti_air",
    "defense",
    "far",
    "mid",
    "close",
)


def derive_category(
    obs: Mapping[str, Any],
    *,
    throw: int = 55,
    near: int = 80,
    far: int = 140,
    health: HealthScale | None = None,
) -> str:
    """Code-derived category from state (no opponent classifier; plan §2 v1).

    Priority (US10 freeze): opp_air → defense (LOW HP) → FAR → MID → close.

    AA above defense so jump responses are not hard-locked out when low HP.
    """
    h = health or DEFAULT_HEALTH
    if bool(obs.get("opp_air", False)):
        return "anti_air"
    if int(obs["own_health"]) < h.low:
        return "defense"
    distance = int(obs["distance"])
    if distance > far:
        return "far"
    if distance > near:
        return "mid"
    return "close"


def menu_for_category(
    category: str,
    menus: Mapping[str, tuple[str, ...]],
    *,
    skills: tuple[str, ...] = DEFAULT_SKILLS,
) -> tuple[str, ...]:
    """Return menu ⊆ V for ``category`` (drop any skill outside shared V)."""
    v_set = set(skills)
    raw = menus.get(category) or menus.get("close") or DEFAULT_MENUS["close"]
    return tuple(s for s in raw if s in v_set)


def validate_menus(
    menus: Mapping[str, tuple[str, ...]],
    skills: tuple[str, ...] = DEFAULT_SKILLS,
) -> None:
    """Raise if any menu skill escapes shared ``V`` or a menu exceeds 6."""
    v_set = set(skills)
    for cat, menu in menus.items():
        if len(menu) > 6:
            raise ValueError(f"Track B menu {cat!r} has {len(menu)} skills (>6)")
        for skill in menu:
            if skill not in v_set:
                raise ValueError(
                    f"Track B menu {cat!r} has skill {skill!r} outside V"
                )


class StagedSkillsAgent:
    """P1 Track B: obs → category → menu ⊆ V → Ollama ``/v1/systemone`` → skill.

    Reuses Track A frozen skill criteria/instructions (H43) on the smaller menu
    so the ablation is choice structure only — do not retune Track A soft text.
    """

    def __init__(
        self,
        model: str | None = None,
        url: str | None = None,
        timeout_s: float = 30.0,
        fallback: str = "walk_in",
        skills: tuple[str, ...] = DEFAULT_SKILLS,
        menus: Mapping[str, tuple[str, ...]] | None = None,
        throw: int = 55,
        near: int = 80,
        far: int = 140,
        health: HealthScale | None = None,
    ) -> None:
        self.model = model or os.environ.get("SFIII_MODEL", DEFAULT_MODEL)
        if url:
            self.url = url
        elif os.environ.get("SFIII_SYSTEMONE_URL"):
            self.url = os.environ["SFIII_SYSTEMONE_URL"]
        elif os.environ.get("OLLAMA_HOST"):
            host = os.environ["OLLAMA_HOST"].rstrip("/")
            self.url = f"{host}/v1/systemone"
        else:
            self.url = DEFAULT_URL
        self.timeout_s = timeout_s
        self.fallback = fallback
        self.skills = skills
        self.menus: dict[str, tuple[str, ...]] = {
            k: tuple(v) for k, v in (menus or DEFAULT_MENUS).items()
        }
        validate_menus(self.menus, skills=self.skills)
        self.throw = throw
        self.near = near
        self.far = far
        self.health = health or DEFAULT_HEALTH
        self.last_raw: dict[str, Any] | None = None
        self.last_confidence: float | None = None
        self.last_error: str | None = None
        self.last_state: str | None = None
        self.last_legal: tuple[str, ...] | None = None
        self.last_category: str | None = None
        self.last_menu: tuple[str, ...] | None = None
        self._client = httpx.Client(timeout=timeout_s)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> StagedSkillsAgent:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def act(self, obs: dict[str, Any]) -> str:
        category = derive_category(
            obs,
            throw=self.throw,
            near=self.near,
            far=self.far,
            health=self.health,
        )
        menu = menu_for_category(category, self.menus, skills=self.skills)
        if not menu:
            menu = tuple(s for s in self.skills[:1]) or ("walk_in",)
        self.last_category = category
        self.last_menu = menu
        self.last_legal = menu
        fallback = (
            self.fallback if self.fallback in menu else (menu[0] if menu else "walk_in")
        )

        state = format_compact_state(
            obs,
            throw=self.throw,
            near=self.near,
            far=self.far,
            health=self.health,
        )
        self.last_state = state
        # Same soft criteria/instructions as Track A — only the criteria keys shrink.
        payload = {
            "model": self.model,
            "state": state,
            "questions": system_one_questions(menu),
        }
        try:
            resp = self._client.post(self.url, json=payload)
            resp.raise_for_status()
            data = resp.json()
        except (httpx.HTTPError, ValueError, KeyError) as exc:
            self.last_error = str(exc)
            self.last_confidence = None
            return fallback

        self.last_error = None
        self.last_raw = data
        try:
            answer = data["answers"]["skill"]
            choice = str(answer.get("choice", fallback))
            self.last_confidence = float(answer.get("confidence", 0.0))
        except (KeyError, TypeError, ValueError) as exc:
            self.last_error = str(exc)
            self.last_confidence = None
            return fallback

        if choice not in menu:
            return fallback
        return choice

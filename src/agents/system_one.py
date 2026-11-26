"""Track A System One — flat choice over shared ``V`` via Ollama."""

from __future__ import annotations

import os
from typing import Any

import httpx

from contracts.compact_state import DEFAULT_HEALTH, HealthScale, format_compact_state
from contracts.vocabulary import DEFAULT_SKILLS, legal_skills

DEFAULT_MODEL = "tev1:0.8b"
DEFAULT_URL = "http://localhost:11434/v1/systemone"

# Soft criteria seeded from the heuristic decision surface (plan §4).
# Track A always exposes the full V (no agent-side filters).
# Declaration order is the presentation order for ``system_one_questions``
# (criteria-order lever). Working baseline = H12 role+good-for map (H6 order)
# + H13 measured-pressure instructions + H14 ``tick_throw`` sparse "bad for".
# H15 POINTBLANK label reverted (promote n). H16 ``block`` invite reverted (n).
# H17 ``hadouken`` attack-literacy reverted (n — skill stayed 0).
SKILL_CRITERIA: dict[str, str] = {
    "walk_in": (
        "Walk forward to close distance. Good at FAR when you need to get closer."
    ),
    "retreat": (
        "Step back to make space. Good when you need distance or are unsafe "
        "at longer range."
    ),
    "st_mp": (
        "Short standing punch for close pressure. Good as active offense at NEAR."
    ),
    "st_mk": "Longer standing kick. Good for poking at MID.",
    "cr_lk": (
        "Low kick. Good at THROW or NEAR against a grounded opponent when you "
        "are safe."
    ),
    "block": (
        "Defensive guard. Good at THROW or NEAR when you expect a hit or are "
        "in danger."
    ),
    "jump_in_jmk": (
        "Jumping overhead kick. Good from MID or FAR for overhead pressure."
    ),
    "hadouken": "Projectile for space control. Good at MID or FAR.",
    "shoryu": (
        "Rising special that hits airborne foes. Good as anti-air at NEAR or "
        "THROW when the opponent is jumping."
    ),
    "tick_throw": (
        "Grab at THROW range. Good against a grounded opponent when ahead or even. "
        "Bad when you are hurt, behind, or the opponent is jumping."
    ),
}


def system_one_questions(skills: tuple[str, ...]) -> dict[str, Any]:
    """One flat choice question over all skills in ``V`` (Track A — no menus/gates)."""
    # Emit in SKILL_CRITERIA declaration order (not V order) so criteria-order
    # edits actually reach the model; append any skills missing from the map.
    skill_set = set(skills)
    criteria: dict[str, str] = {
        s: SKILL_CRITERIA[s] for s in SKILL_CRITERIA if s in skill_set
    }
    for s in skills:
        if s not in criteria:
            criteria[s] = s
    return {
        "skill": {
            "type": "choice",
            "instructions": (
                "You are a patient but forward fighter in a 1v1 2D game. You "
                "close space when far, contest when close, and guard when "
                "truly threatened — you do not give ground as a habit. Range "
                "bands: THROW (grab distance), NEAR, MID, FAR. Pick exactly "
                "one skill that fits the situation."
            ),
            "criteria": criteria,
        }
    }


class SystemOneAgent:
    """P1 challenger: obs → compact_state → Ollama ``/v1/systemone`` → skill ∈ V.

    Call only while ``round_active``; dead time is the env/loop's job.
    """

    def __init__(
        self,
        model: str | None = None,
        url: str | None = None,
        timeout_s: float = 30.0,
        fallback: str = "walk_in",
        skills: tuple[str, ...] = DEFAULT_SKILLS,
        throw: int = 55,
        near: int = 80,
        far: int = 140,
        health: HealthScale | None = None,
    ) -> None:
        self.model = model or os.environ.get("SFIII_MODEL", DEFAULT_MODEL)
        self.url = url or os.environ.get("SFIII_SYSTEMONE_URL", DEFAULT_URL)
        self.timeout_s = timeout_s
        self.fallback = fallback
        self.skills = skills
        self.throw = throw
        self.near = near
        self.far = far
        self.health = health or DEFAULT_HEALTH
        self.last_raw: dict[str, Any] | None = None
        self.last_confidence: float | None = None
        self.last_error: str | None = None
        self.last_state: str | None = None
        self.last_legal: tuple[str, ...] | None = None
        self._client = httpx.Client(timeout=timeout_s)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> SystemOneAgent:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def act(self, obs: dict[str, Any]) -> str:
        menu = legal_skills(obs, self.skills)  # full V in v1
        self.last_legal = menu
        fallback = self.fallback if self.fallback in menu else (menu[0] if menu else "walk_in")

        state = format_compact_state(
            obs,
            throw=self.throw,
            near=self.near,
            far=self.far,
            health=self.health,
        )
        self.last_state = state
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

        # Only reject strings outside V (bad model output). No skill rewrites.
        if choice not in menu:
            return fallback
        return choice

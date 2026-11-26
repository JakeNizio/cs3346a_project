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
# (criteria-order lever). Working baseline = H6 scaffold order + H1 prose
# except H9 ``cr_lk`` (outcome promote). Prefer H9-length soft criteria
# for later Track A wording hyps (not if-then flags / FG slang).
SKILL_CRITERIA: dict[str, str] = {
    "walk_in": "ONLY when range is FAR. Walk forward to close distance.",
    "retreat": "Rare. Only hp_danger at MID — never at FAR.",
    "st_mp": "NEAR poke / default standing confirm. Avoid as the only tool at THROW.",
    "st_mk": "Longer standing kick into MID poke range.",
    "cr_lk": (
        "Low attack at THROW or NEAR only when the opponent is on the ground "
        "and you are safe. Not for jumping opponents or when you need to defend."
    ),
    "block": "range is NEAR or THROW when hp_danger/BEHIND or you expect a hit.",
    "jump_in_jmk": "Jump-in from MID/FAR when you want overhead pressure.",
    "hadouken": (
        "Fireball for MID space control (or FAR). Prefer when you need a safe poke; "
        "do not mash every beat."
    ),
    "shoryu": "Anti-air when opp_air=YES at NEAR/THROW; close DP otherwise.",
    "tick_throw": (
        "range=THROW, grounded opponent, score AHEAD/EVEN — situational grab, "
        "not every THROW beat. Whiffs vs air."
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
                "You are a fighter in a 1v1 2D fighting game. You choose the "
                "next high-level fighting action. The state uses range bands "
                "THROW (grab distance), NEAR, MID, FAR (farther = more space). "
                "Pick exactly one skill from the options. Match the skill to "
                "the situation. Prefer quick safe attacks, grabs, or specials "
                "when the opponent is near; use walk_in mainly to close space "
                "when the opponent is far. Do not ignore air or low-health danger."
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

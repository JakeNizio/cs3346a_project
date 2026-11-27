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
# H18 dmg/chip append + instructions legend reverted (n — turtle/retreat collapse).
# H19 early-``block`` order reverted (n — NEAR turtle, THROW still grab mono).
# H20 ``st_mp`` sparse bad-for reverted (n — WR/HP drop; NEAR still jab-led).
# H21 stronger ``tick_throw`` brake + descriptive open reverted (n — grab erase).
# H22 descriptive + ``Good at THROW`` (H14 good/bad) reverted (n — still mono-grab).
# H23 NL+POINTBLANK schema v3. H24 demanding instructions (scaffold).
# H25 full-map NL-sync criteria reverted (n — short games; grab back; hadouken 0).
# H26–H28 ``hadouken`` order bumps reverted (n — skill stayed 0 on H24 scaffold).
# H29 MID long-range instructions clause reverted (n — hadouken still 0; st_mp/jump spillover).
# H30 ``hadouken`` MID-only attack literacy reverted (n — skill stayed 0).
# H31: instructions MID longer-range style (no skill names) + ``hadouken``
# criteria distance-attack / MID-only (B2).
# H32 Block D anti-wipeout reverted (n — FAR retreat overshoot / HP crash).
# H33 Block E promote y: hadouken room cue + retreat anti-default-at-MID
# + instructions prefer contesting at MID (FAR / walk_in untouched).
# H34 retreat safe-MID bad-for reverted (n — WR crash; POINTBLANK block surge).
# H35 promote y (≤3): H34 retreat safe-MID brake + ``block`` anti-spam (H25-style)
# + drop hadouken ``when you have room`` so MID has a destination (H34 follow-up).
# H36 tick_throw+st_mp POINTBLANK package reverted (n — WR 0; jab mono; hadouken die).
# H37 tick_throw ``not in danger`` good-for alone reverted (n — WR 0; hadouken crash).
# H38 ≤2: instructions POINTBLANK lows amplify + ``cr_lk`` (cr_lk) menu bind (H31-style).
# H39 ≤2: instructions POINTBLANK offense-when-safe + ``block`` anti-spam tighten (anti-turtle).
# H40–H42 AA/leave-room probes reverted (n). H43 instructions-only: jump→AA demand
# (isolate H41 instructions half; ``shoryu`` stays H39 Good).
# *** Track A FREEZE (US8b→US9): H43 — 2026-11-26. No further criteria/instructions
# edits on this Track A path. Size ladder uses this same soft text. ***
SKILL_CRITERIA: dict[str, str] = {
    "walk_in": (
        "Walk forward to close distance. Good at FAR when you need to get closer."
    ),
    "retreat": (
        "Step back to make space. Good when unsafe. Bad at MID when you are "
        "not in danger."
    ),
    "st_mp": (
        "Short standing punch for close pressure. Good as active offense at NEAR."
    ),
    "st_mk": "Longer standing kick. Good for poking at MID.",
    "cr_lk": (
        "Low kick (cr_lk). Good as a low option at POINTBLANK or NEAR against a "
        "grounded opponent when you are safe. Not when they are jumping or you "
        "need to defend."
    ),
    "block": (
        "Defensive guard. Good at POINTBLANK or NEAR when you expect a hit or "
        "are in danger. Not your only answer every close beat, especially when "
        "you are safe and ahead."
    ),
    "jump_in_jmk": (
        "Jumping overhead kick. Good from MID or FAR for overhead pressure."
    ),
    "hadouken": "A distance attack (hadouken). Good as offense at MID.",
    "shoryu": (
        "Rising special that hits airborne foes. Good as anti-air at NEAR or "
        "POINTBLANK when the opponent is jumping."
    ),
    "tick_throw": (
        "Grab at POINTBLANK range. Good against a grounded opponent when ahead "
        "or even. Bad when you are hurt, behind, or the opponent is jumping."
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
                "Your Job: You are a fighter in a 1 versus 1 fighting game. "
                "Given the situation text and the action list, output exactly "
                "one action. Obey the fighting style rules below; do not invent "
                "a different fighting style. "
                "Fighting Style: forward pressure — close from FAR, fight at "
                "NEAR, at MID longer-range attacks can work. Prefer contesting "
                "at MID over repeated backdashes. Treat POINTBLANK as a mix of "
                "grab / low / defense / anti-air as the situation warrants — "
                "when the opponent is grounded and you are safe, lows are part "
                "of that mix; prefer offense over holding every beat. "
                "Do not spam retreat when behind. "
                "Distance Bands: POINTBLANK (closest), NEAR, MID, FAR. "
                "Game notes: damage on hit; jumping opponents can only be hit "
                "by an anti-air. When the opponent is jumping, prefer anti-air "
                "over grounded punches."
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
        if url:
            self.url = url
        elif os.environ.get("SFIII_SYSTEMONE_URL"):
            self.url = os.environ["SFIII_SYSTEMONE_URL"]
        elif os.environ.get("OLLAMA_HOST"):
            # Compose sets OLLAMA_HOST=http://ollama:11434 — map to System One API.
            host = os.environ["OLLAMA_HOST"].rstrip("/")
            self.url = f"{host}/v1/systemone"
        else:
            self.url = DEFAULT_URL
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

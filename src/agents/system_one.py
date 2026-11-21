from __future__ import annotations

from typing import Any

import httpx

from contracts.compact_state import LOW_HEALTH, MID_HEALTH
from executor.intents import INTENTS, Intent

DEFAULT_MODEL = "tev1:0.8b"
DEFAULT_URL = "http://localhost:11434/v1/systemone"

# Match heuristic range bands (raw world-x units).
# HP bands come from contracts.HealthScale (canonical max_hp=160).
THROW_DISTANCE = 55
NEAR_DISTANCE = 80
FAR_DISTANCE = 140

# Criteria order matters a bit for tiny models: put situation-specific
# intents first; keep approach last so it is not the default prior.
INTENT_CRITERIA = {
    "attack": (
        "MID poke after recent_special=2+ (or 1+); do not mash every beat. "
        "Avoid as the only tool at THROW."
    ),
    "throw": (
        "range=THROW, score AHEAD/EVEN, and (if present) recent_special=2+ "
        "with recent_throw=0 — situational LP+LK, not every THROW beat."
    ),
    "special": (
        "Hadouken when you need a safe poke and recent_special is 0 or 1. "
        "After recent_special=2+, prefer attack or throw over another fireball."
    ),
    "block": "range is NEAR or THROW when hp_danger/BEHIND or you expect a hit.",
    "retreat": "Rare. Only hp_danger at MID — never at FAR.",
    "approach": "ONLY when range is FAR. Walk forward to close distance.",
}


def _hp_band(hp: int) -> str:
    if hp < LOW_HEALTH:
        return "LOW"
    if hp < MID_HEALTH:
        return "MID"
    return "HIGH"


def _range_band(distance: int) -> str:
    if distance <= THROW_DISTANCE:
        return "THROW"
    if distance <= NEAR_DISTANCE:
        return "NEAR"
    if distance <= FAR_DISTANCE:
        return "MID"
    return "FAR"


# Raw pos_y rises when airborne (cps3-hitboxes.lua). Lift above the lower
# fighter's Y counts as AIR. Threshold may need a live-jump calibration pass.
_AIR_Y_DELTA = 16


def _air_band(own_y: int, opp_y: int, which: str) -> str:
    ground = min(own_y, opp_y)
    y = own_y if which == "own" else opp_y
    return "YES" if y >= ground + _AIR_Y_DELTA else "NO"


def compact_state(obs: dict[str, Any]) -> str:
    """Readable bucketed state. Raw ints made tev1:0.8b collapse to approach."""
    own_h = int(obs["own_health"])
    opp_h = int(obs["opp_health"])
    distance = int(obs["distance"])
    own_super = int(obs.get("own_super", 0))
    own_count = int(obs.get("own_super_count", 0))
    own_max = int(obs.get("own_super_max", 1)) or 1
    # own_super is normalized ~0-128 in SFIIIEnv; a stock means SA ready.
    # Hadouken "special" does not need meter — meter_ready is informational.
    meter_ready = "YES" if (own_count > 0 or own_super >= 96) else "NO"
    hp_danger = "YES" if own_h < LOW_HEALTH else "NO"
    if own_h > opp_h + 20:
        score = "AHEAD"
    elif opp_h > own_h + 20:
        score = "BEHIND"
    else:
        score = "EVEN"
    own_y = int(obs.get("own_y", 0))
    opp_y = int(obs.get("opp_y", 0))
    return (
        f"range={_range_band(distance)}; "
        f"own_hp={_hp_band(own_h)}; "
        f"opp_hp={_hp_band(opp_h)}; "
        f"meter_ready={meter_ready}; "
        f"hp_danger={hp_danger}; "
        f"score={score}; "
        f"own_air={_air_band(own_y, opp_y, 'own')}; "
        f"opp_air={_air_band(own_y, opp_y, 'opp')}; "
        f"timer={int(obs.get('timer', 0))}; "
        f"wins={int(obs.get('own_wins', 0))}-{int(obs.get('opp_wins', 0))}"
    )


def system_one_questions() -> dict[str, Any]:
    return {
        "intent": {
            "type": "choice",
            "instructions": (
                "You are Ken in Street Fighter III. Choose exactly one next "
                "intent that best matches the fight state. Prefer attack, throw, "
                "or special when close. Choose approach only when range is FAR."
            ),
            "criteria": INTENT_CRITERIA,
        }
    }


class SystemOneAgent:
    """P1 challenger: obs → Ollama System One → Intent."""

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        url: str = DEFAULT_URL,
        timeout_s: float = 30.0,
        fallback: Intent = "approach",
    ) -> None:
        self.model = model
        self.url = url
        self.timeout_s = timeout_s
        self.fallback = fallback
        self.last_raw: dict[str, Any] | None = None
        self.last_confidence: float | None = None
        self.last_error: str | None = None
        self.last_state: str | None = None
        self._client = httpx.Client(timeout=timeout_s)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> SystemOneAgent:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def act(self, obs: dict[str, Any]) -> Intent:
        own_h = int(obs["own_health"])
        opp_h = int(obs["opp_health"])
        if own_h < 0 or opp_h < 0:
            return self.fallback

        state = compact_state(obs)
        self.last_state = state
        payload = {
            "model": self.model,
            "state": state,
            "questions": system_one_questions(),
        }
        try:
            resp = self._client.post(self.url, json=payload)
            resp.raise_for_status()
            data = resp.json()
        except (httpx.HTTPError, ValueError, KeyError) as exc:
            self.last_error = str(exc)
            self.last_confidence = None
            return self.fallback

        self.last_error = None
        self.last_raw = data
        try:
            answer = data["answers"]["intent"]
            choice = str(answer.get("choice", self.fallback))
            self.last_confidence = float(answer.get("confidence", 0.0))
        except (KeyError, TypeError, ValueError) as exc:
            self.last_error = str(exc)
            self.last_confidence = None
            return self.fallback

        if choice not in INTENTS:
            return self.fallback
        return choice  # type: ignore[return-value]

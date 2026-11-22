"""Trajectory hashing for deterministic proxy episodes (US4 AC)."""

from __future__ import annotations

import hashlib
import json
from typing import Any, Iterable, Mapping, Sequence


def trajectory_hash(
    records: Sequence[Mapping[str, Any]] | Iterable[Mapping[str, Any]],
) -> str:
    """SHA256 over a canonical JSON list of per-step records."""
    payload = json.dumps(list(records), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


def step_record(
    *,
    step: int,
    obs: Mapping[str, Any],
    p1_intent: str,
    p2_intent: str,
    reward: float,
    terminated: bool,
    truncated: bool,
) -> dict[str, Any]:
    """Compact determinism fingerprint (policy-relevant fields only)."""
    return {
        "step": step,
        "p1_intent": p1_intent,
        "p2_intent": p2_intent,
        "own_health": int(obs["own_health"]),
        "opp_health": int(obs["opp_health"]),
        "distance": int(obs["distance"]),
        "own_x": int(obs["own_x"]),
        "opp_x": int(obs["opp_x"]),
        "own_wins": int(obs["own_wins"]),
        "opp_wins": int(obs["opp_wins"]),
        "timer": int(obs["timer"]),
        "own_super": int(obs["own_super"]),
        "reward": float(reward),
        "terminated": bool(terminated),
        "truncated": bool(truncated),
    }

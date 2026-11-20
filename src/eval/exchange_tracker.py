"""Infer hit/block outcomes from HP (and stun) deltas over an intent window.

SFIIIEnv has no hitbox / block-flag RAM yet, so these are proxies:

- offensive intent + opp HP drop  → successful hit
- offensive intent + no opp HP drop → failed hit (whiff / blocked / missed)
- block intent + no own HP drop   → successful block
- block intent + own HP drop      → failed block (guard broken / wrong timing /
  not actually blocking)

Also records damage dealt/taken and whether we got punished on a whiff.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


OFFENSIVE = frozenset({"attack", "throw", "special"})

# Default canned move per intent. `special` may be hadouken or shoryuken —
# pass `move=` into begin_intent when the agent picks a variant.
INTENT_MOVE: dict[str, str] = {
    "attack": "standing_MP",
    "special": "hadouken",
    "throw": "throw",
}


@dataclass
class ExchangeEvent:
    step: int
    intent: str
    own_hp_start: int
    opp_hp_start: int
    own_hp_end: int
    opp_hp_end: int
    damage_dealt: int
    damage_taken: int
    kind: str  # hit_success | hit_fail | block_success | block_fail | other
    punished: bool = False
    opp_stun_delta: int = 0
    distance_start: int = 0
    override: str | None = None
    stance: str | None = None
    move: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ExchangeTotals:
    hit_success: int = 0
    hit_fail: int = 0
    block_success: int = 0
    block_fail: int = 0
    other: int = 0
    punished_whiffs: int = 0
    damage_dealt: int = 0
    damage_taken: int = 0
    hit_success_by_intent: dict[str, int] = field(default_factory=dict)
    hit_fail_by_intent: dict[str, int] = field(default_factory=dict)
    punished_by_intent: dict[str, int] = field(default_factory=dict)
    damage_dealt_by_intent: dict[str, int] = field(default_factory=dict)
    events: list[ExchangeEvent] = field(default_factory=list)

    @property
    def hit_attempts(self) -> int:
        return self.hit_success + self.hit_fail

    @property
    def block_attempts(self) -> int:
        return self.block_success + self.block_fail

    @property
    def hit_rate(self) -> float | None:
        return (
            self.hit_success / self.hit_attempts if self.hit_attempts else None
        )

    @property
    def block_rate(self) -> float | None:
        return (
            self.block_success / self.block_attempts
            if self.block_attempts
            else None
        )

    def summary(self) -> dict[str, Any]:
        by_intent: dict[str, dict[str, Any]] = {}
        for intent in sorted(
            set(self.hit_success_by_intent) | set(self.hit_fail_by_intent)
        ):
            hs = int(self.hit_success_by_intent.get(intent, 0))
            hf = int(self.hit_fail_by_intent.get(intent, 0))
            attempts = hs + hf
            by_intent[intent] = {
                "move": INTENT_MOVE.get(intent, intent),
                "hit_success": hs,
                "hit_fail": hf,
                "hit_attempts": attempts,
                "hit_rate": (hs / attempts) if attempts else None,
                "punished_whiffs": int(self.punished_by_intent.get(intent, 0)),
                "damage_dealt": int(self.damage_dealt_by_intent.get(intent, 0)),
            }
        return {
            "hit_success": self.hit_success,
            "hit_fail": self.hit_fail,
            "hit_attempts": self.hit_attempts,
            "hit_rate": self.hit_rate,
            "block_success": self.block_success,
            "block_fail": self.block_fail,
            "block_attempts": self.block_attempts,
            "block_rate": self.block_rate,
            "other": self.other,
            "punished_whiffs": self.punished_whiffs,
            "damage_dealt": self.damage_dealt,
            "damage_taken": self.damage_taken,
            "net_damage": self.damage_dealt - self.damage_taken,
            "n_events": len(self.events),
            "by_intent": by_intent,
        }


class ExchangeTracker:
    """Close one exchange each time a new intent is committed (or round ends)."""

    def __init__(self) -> None:
        self.totals = ExchangeTotals()
        self._open: dict[str, Any] | None = None

    def reset_round(self) -> None:
        """Flush any open window without counting (between-round banners)."""
        self._open = None

    def begin_intent(
        self,
        *,
        step: int,
        intent: str,
        obs: dict[str, Any],
        override: str | None = None,
        stance: str | None = None,
        move: str | None = None,
    ) -> ExchangeEvent | None:
        closed = self.close(obs)
        own_h = int(obs["own_health"])
        opp_h = int(obs["opp_health"])
        if own_h < 0 or opp_h < 0:
            self._open = None
            return closed
        self._open = {
            "step": step,
            "intent": intent,
            "own_hp": own_h,
            "opp_hp": opp_h,
            "own_stun": int(obs.get("own_stun", 0)),
            "opp_stun": int(obs.get("opp_stun", 0)),
            "distance": int(obs.get("distance", 0)),
            "override": override,
            "stance": stance,
            "move": move or INTENT_MOVE.get(intent),
        }
        return closed

    def close(self, obs: dict[str, Any]) -> ExchangeEvent | None:
        if self._open is None:
            return None
        own_h = int(obs["own_health"])
        opp_h = int(obs["opp_health"])
        # Banner / KO frames: use last live values if negative.
        if own_h < 0:
            own_h = self._open["own_hp"]
        if opp_h < 0:
            opp_h = self._open["opp_hp"]

        dealt = max(0, self._open["opp_hp"] - opp_h)
        taken = max(0, self._open["own_hp"] - own_h)
        stun_delta = int(obs.get("opp_stun", 0)) - int(self._open["opp_stun"])
        intent = self._open["intent"]

        if intent in OFFENSIVE:
            if dealt > 0 or stun_delta > 0:
                kind = "hit_success"
            else:
                kind = "hit_fail"
            punished = kind == "hit_fail" and taken > 0
        elif intent == "block":
            kind = "block_fail" if taken > 0 else "block_success"
            punished = False
        else:
            kind = "other"
            punished = False

        event = ExchangeEvent(
            step=int(self._open["step"]),
            intent=intent,
            own_hp_start=int(self._open["own_hp"]),
            opp_hp_start=int(self._open["opp_hp"]),
            own_hp_end=own_h,
            opp_hp_end=opp_h,
            damage_dealt=dealt,
            damage_taken=taken,
            kind=kind,
            punished=punished,
            opp_stun_delta=stun_delta,
            distance_start=int(self._open["distance"]),
            override=self._open.get("override"),
            stance=self._open.get("stance"),
            move=self._open.get("move") or INTENT_MOVE.get(intent),
        )
        self._open = None
        self._record(event)
        return event

    def _record(self, event: ExchangeEvent) -> None:
        t = self.totals
        t.events.append(event)
        t.damage_dealt += event.damage_dealt
        t.damage_taken += event.damage_taken
        if event.kind == "hit_success":
            t.hit_success += 1
            t.hit_success_by_intent[event.intent] = (
                t.hit_success_by_intent.get(event.intent, 0) + 1
            )
            t.damage_dealt_by_intent[event.intent] = (
                t.damage_dealt_by_intent.get(event.intent, 0) + event.damage_dealt
            )
        elif event.kind == "hit_fail":
            t.hit_fail += 1
            t.hit_fail_by_intent[event.intent] = (
                t.hit_fail_by_intent.get(event.intent, 0) + 1
            )
            if event.punished:
                t.punished_whiffs += 1
                t.punished_by_intent[event.intent] = (
                    t.punished_by_intent.get(event.intent, 0) + 1
                )
        elif event.kind == "block_success":
            t.block_success += 1
        elif event.kind == "block_fail":
            t.block_fail += 1
        else:
            t.other += 1

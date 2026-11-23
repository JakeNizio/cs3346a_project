from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class DecisionLog:
    """JSONL of agent decisions (default under results/runs/, gitignored).

    Default path is timestamped. Pass ``filename`` for a stable path that is
    overwritten each run.
    """

    def __init__(
        self,
        agent: str,
        model: str | None = None,
        config_hash: str | None = None,
        runs_dir: str | Path = "results/runs",
        filename: str | None = None,
        extra: dict[str, Any] | None = None,
    ) -> None:
        root = Path(runs_dir)
        root.mkdir(parents=True, exist_ok=True)
        if filename:
            self.path = root / filename
        else:
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            safe_agent = agent.replace("/", "_")
            self.path = root / f"{stamp}_{safe_agent}.jsonl"
        self._fp = self.path.open("w", encoding="utf-8")
        self._t0 = time.perf_counter()
        start: dict[str, Any] = {
            "event": "run_start",
            "agent": agent,
            "model": model,
            "config_hash": config_hash,
            "path": str(self.path),
        }
        if extra:
            start.update(extra)
        self.write(start)

    def write(self, record: dict[str, Any]) -> None:
        row = {
            "t_s": round(time.perf_counter() - self._t0, 4),
            **record,
        }
        self._fp.write(json.dumps(row, default=str) + "\n")
        self._fp.flush()

    def decision(
        self,
        *,
        step: int,
        intent: str | None = None,
        skill: str | None = None,
        obs: dict[str, Any],
        confidence: float | None = None,
        state_text: str | None = None,
        error: str | None = None,
        extra: dict[str, Any] | None = None,
    ) -> None:
        """Log one agent decision. Prefer ``skill`` (shared ``V``); ``intent`` kept for legacy."""
        chosen = skill if skill is not None else intent
        if chosen is None:
            raise ValueError("decision() requires skill= or intent=")
        snap = {
            k: obs.get(k)
            for k in (
                "own_health",
                "opp_health",
                "distance",
                "own_side",
                "own_super",
                "own_super_count",
                "own_wins",
                "opp_wins",
                "timer",
            )
            if k in obs
        }
        rec: dict[str, Any] = {
            "event": "decision",
            "step": step,
            "skill": skill if skill is not None else chosen,
            "intent": intent if intent is not None else chosen,
            "confidence": confidence,
            "state_text": state_text,
            "obs": snap,
        }
        if error:
            rec["error"] = error
        if extra:
            rec.update(extra)
        self.write(rec)

    def macro_decision(
        self,
        *,
        step: int,
        macro_index: int,
        micro_count: int,
        memory_len: int,
        summary: str,
        opponent: str,
        stance: str,
        reason: str,
        disable_intents: tuple[str, ...] | list[str] = (),
        prefer: tuple[str, ...] | list[str] = (),
        source: str = "system_one",
        error: str | None = None,
        raw_opponent: str | None = None,
        raw_stance: str | None = None,
        opp_confidence: float | None = None,
        stance_confidence: float | None = None,
    ) -> None:
        rec: dict[str, Any] = {
            "event": "macro_decision",
            "step": step,
            "macro_index": macro_index,
            "micro_count": micro_count,
            "memory_len": memory_len,
            "summary": summary,
            "opponent": opponent,
            "stance": stance,
            "reason": reason,
            "disable_intents": list(disable_intents),
            "prefer": list(prefer),
            "source": source,
        }
        if error:
            rec["error"] = error
        if raw_opponent is not None:
            rec["raw_opponent"] = raw_opponent
        if raw_stance is not None:
            rec["raw_stance"] = raw_stance
        if opp_confidence is not None:
            rec["opp_confidence"] = opp_confidence
        if stance_confidence is not None:
            rec["stance_confidence"] = stance_confidence
        self.write(rec)

    def round_done(self, step: int, info: dict[str, Any]) -> None:
        self.write(
            {
                "event": "round_done",
                "step": step,
                "round_winners": info.get("round_winners"),
                "round_margins": info.get("round_margins"),
            }
        )

    def finish(self, step: int, decisions: int, info: dict[str, Any]) -> None:
        self.write(
            {
                "event": "run_end",
                "step": step,
                "decisions": decisions,
                "round_winners": info.get("round_winners"),
                "round_margins": info.get("round_margins"),
                "special_attempts": info.get("special_attempts"),
                "special_successes": info.get("special_successes"),
                "opp_character": info.get("opp_character"),
            }
        )
        self.close()

    def close(self) -> None:
        if not self._fp.closed:
            self._fp.close()

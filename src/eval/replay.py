"""Decision-log replay for TA fixtures (US7) — no live Ollama."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

# Outcome keys that must match the frozen summary (proxy is deterministic).
OUTCOME_SUMMARY_KEYS = (
    "n_trials",
    "n_stages",
    "wins",
    "losses",
    "incomplete",
    "win_rate",
    "intent_counts",
    "mean_final_health_margin",
    "mean_round_margin",
)

OUTCOME_TRIAL_KEYS = (
    "seed",
    "stage_result",
    "own_wins",
    "opp_wins",
    "round_winners",
    "round_margins",
    "final_health_margin",
    "final_own_health",
    "final_opp_health",
    "steps",
    "decisions",
    "intent_counts",
)

class ReplayAgent:
    """Emit skills from a frozen decision sequence (no heuristic / Ollama)."""

    last_confidence = None
    last_state = None
    last_error = None

    def __init__(self, skills: list[str]) -> None:
        self._skills = list(skills)
        self._i = 0

    def act(self, obs: dict[str, Any], step: int = 0) -> str:
        _ = obs, step
        if self._i >= len(self._skills):
            raise RuntimeError(
                f"replay exhausted after {len(self._skills)} skills "
                "(fixture shorter than env decisions)"
            )
        skill = self._skills[self._i]
        self._i += 1
        return skill

    def close(self) -> None:
        return None

    @property
    def remaining(self) -> int:
        return len(self._skills) - self._i


def load_fixture_jsonl(path: Path) -> list[dict[str, Any]]:
    """Load a fixture JSONL (one JSON object per line)."""
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as fp:
        for line_no, line in enumerate(fp, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"{path}:{line_no}: invalid JSON") from e
    return rows


def skills_by_seed(rows: list[dict[str, Any]]) -> dict[int, list[str]]:
    """Group decision skills by seed from fixture events.

    Expects ``run_start`` (with ``seed``) then ``decision`` events with ``skill``.
    """
    by_seed: dict[int, list[str]] = {}
    current_seed: int | None = None
    for row in rows:
        event = row.get("event")
        if event == "run_start":
            if "seed" not in row:
                raise ValueError("run_start missing seed")
            current_seed = int(row["seed"])
            by_seed.setdefault(current_seed, [])
        elif event == "decision":
            if current_seed is None:
                raise ValueError("decision before run_start")
            skill = row.get("skill") or row.get("intent")
            if skill is None:
                raise ValueError("decision missing skill")
            by_seed[current_seed].append(str(skill))
    if not by_seed:
        raise ValueError("fixture has no run_start/decision events")
    return by_seed


def load_frozen_summary(path: Path) -> dict[str, Any]:
    """Load frozen summary.json (``{meta, summary, trials}`` or bare summary)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "summary" in data:
        return data
    return {"meta": {}, "summary": data, "trials": []}


def compare_aggregates(
    *,
    replay_summary: dict[str, Any],
    frozen_summary: dict[str, Any],
    replay_trials: list[dict[str, Any]] | None = None,
    frozen_trials: list[dict[str, Any]] | None = None,
) -> list[str]:
    """Return mismatch descriptions; empty list means within tolerance.

    Tolerance (documented in REPRODUCIBILITY.md):
    - Exact match on outcome metrics (wins, margins, intent_counts, …).
    - Latency / wall-time fields ignored.
    """
    mismatches: list[str] = []
    for key in OUTCOME_SUMMARY_KEYS:
        if key not in frozen_summary:
            continue
        got = replay_summary.get(key)
        want = frozen_summary.get(key)
        if got != want:
            mismatches.append(f"summary.{key}: got {got!r} want {want!r}")

    if replay_trials is not None and frozen_trials is not None:
        if len(replay_trials) != len(frozen_trials):
            mismatches.append(
                f"trial count: got {len(replay_trials)} want {len(frozen_trials)}"
            )
        else:
            for rt, ft in zip(replay_trials, frozen_trials, strict=True):
                idx = rt.get("trial", ft.get("trial"))
                for key in OUTCOME_TRIAL_KEYS:
                    if key not in ft:
                        continue
                    if rt.get(key) != ft.get(key):
                        mismatches.append(
                            f"trial[{idx}].{key}: got {rt.get(key)!r} "
                            f"want {ft.get(key)!r}"
                        )
    return mismatches


def resolve_fixture_paths(
    fixture: Path,
) -> tuple[Path, Path | None]:
    """Resolve ``--fixture`` to (decisions.jsonl, optional summary.json).

    Accepts:
    - a classic fixture dir with ``decisions.jsonl`` (+ optional ``summary.json``)
    - a live eval run dir with ``trial_*/decisions.jsonl`` (+ ``summary.json``)
      — for run dirs, returns ``(run_dir, summary.json)``; callers must use
      ``load_decisions_for_replay`` to materialize concatenated rows
    - a bare ``decisions.jsonl`` file path
    """
    from eval.fixture_pack import is_eval_run_dir, is_fixture_dir

    fixture = fixture.resolve()
    if fixture.is_dir():
        if is_fixture_dir(fixture):
            decisions = fixture / "decisions.jsonl"
            summary = fixture / "summary.json"
            return decisions, summary if summary.is_file() else None
        if is_eval_run_dir(fixture):
            summary = fixture / "summary.json"
            return fixture, summary if summary.is_file() else None
        raise FileNotFoundError(
            f"not a fixture or eval run dir (need decisions.jsonl or "
            f"trial_*/decisions.jsonl): {fixture}"
        )
    if fixture.is_file():
        summary = fixture.with_name("summary.json")
        if not summary.is_file():
            # sibling summary.json next to a nested path
            summary = fixture.parent / "summary.json"
        return fixture, summary if summary.is_file() else None
    raise FileNotFoundError(f"fixture not found: {fixture}")


def load_decisions_for_replay(
    resolved_decisions: Path,
) -> list[dict[str, Any]]:
    """Load decision rows from a JSONL file or a live multi-trial run dir."""
    from eval.fixture_pack import (
        concat_decision_rows,
        is_eval_run_dir,
        list_trial_decision_logs,
        select_trial_logs,
    )

    path = resolved_decisions.resolve()
    if path.is_file():
        return load_fixture_jsonl(path)
    if is_eval_run_dir(path):
        selected = select_trial_logs(list_trial_decision_logs(path))
        return concat_decision_rows(selected)
    raise FileNotFoundError(
        f"cannot load decisions from {path} "
        "(expected decisions.jsonl or eval run dir)"
    )

"""US7: decision-log replay matches frozen fixture within tolerance."""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

from eval.replay import (
    compare_aggregates,
    load_fixture_jsonl,
    load_frozen_summary,
    resolve_fixture_paths,
    skills_by_seed,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
REPLAY = REPO_ROOT / "scripts" / "replay_decisions.py"
FIXTURE = REPO_ROOT / "experiments" / "fixtures" / "proxy_heuristic_seeds_0_1"
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"


def _run(args: list[str]) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    return subprocess.run(
        [sys.executable, str(REPLAY), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        env=env,
    )


class TestFixtureLayout(unittest.TestCase):
    def test_committed_fixture_exists(self) -> None:
        decisions, summary = resolve_fixture_paths(FIXTURE)
        self.assertTrue(decisions.is_file())
        self.assertTrue(summary is not None and summary.is_file())

    def test_skills_by_seed(self) -> None:
        rows = load_fixture_jsonl(FIXTURE / "decisions.jsonl")
        by_seed = skills_by_seed(rows)
        frozen = load_frozen_summary(FIXTURE / "summary.json")
        seeds = frozen["meta"]["seeds"]
        self.assertEqual(list(by_seed.keys()), seeds)
        for seed, trial in zip(seeds, frozen["trials"], strict=True):
            self.assertEqual(len(by_seed[seed]), trial["decisions"])


class TestCompareTolerance(unittest.TestCase):
    def test_exact_outcomes_match(self) -> None:
        frozen = load_frozen_summary(FIXTURE / "summary.json")
        mismatches = compare_aggregates(
            replay_summary=frozen["summary"],
            frozen_summary=frozen["summary"],
            replay_trials=frozen["trials"],
            frozen_trials=frozen["trials"],
        )
        self.assertEqual(mismatches, [])

    def test_detects_win_rate_drift(self) -> None:
        frozen = load_frozen_summary(FIXTURE / "summary.json")
        drifted = dict(frozen["summary"])
        drifted["win_rate"] = 1.0
        drifted["wins"] = 99
        mismatches = compare_aggregates(
            replay_summary=drifted,
            frozen_summary=frozen["summary"],
        )
        self.assertTrue(any("win_rate" in m or "wins" in m for m in mismatches))


class TestReplayCLI(unittest.TestCase):
    def test_replay_matches_frozen_summary(self) -> None:
        r = _run(
            [
                "--fixture",
                str(FIXTURE),
                "--config",
                str(TRACK_A),
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        self.assertIn("tolerance check OK", r.stdout)
        self.assertIn("REPLAY SUMMARY", r.stdout)


if __name__ == "__main__":
    unittest.main()

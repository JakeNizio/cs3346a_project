"""US6: eval CLI dry-run, ambiguity refusal, §5 aggregate schema."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from eval.aggregate import aggregate_trials
from eval.metrics import median_iqr, wilson_ci

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_EVAL = REPO_ROOT / "scripts" / "run_eval.py"
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"
TRACK_B = REPO_ROOT / "configs" / "track_b.toml"


def _run(args: list[str]) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    return subprocess.run(
        [sys.executable, str(RUN_EVAL), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        env=env,
    )


class TestWilsonAndLatency(unittest.TestCase):
    def test_wilson_bounds(self) -> None:
        w = wilson_ci(5, 10)
        self.assertEqual(w["point"], 0.5)
        assert w["low"] is not None and w["high"] is not None
        self.assertLess(w["low"], 0.5)
        self.assertGreater(w["high"], 0.5)

    def test_median_iqr(self) -> None:
        m = median_iqr([1.0, 2.0, 3.0, 4.0, 5.0])
        self.assertEqual(m["median"], 3.0)
        self.assertEqual(m["q1"], 2.0)
        self.assertEqual(m["q3"], 4.0)


class TestDryRunAndRefuse(unittest.TestCase):
    def test_dry_run_prints_plan(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_A),
                "--agent",
                "heuristic",
                "--n",
                "3",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("EVAL PLAN", r.stdout)
        self.assertIn('"n": 3', r.stdout)
        self.assertIn("heuristic", r.stdout)
        self.assertIn("dry-run: not executing", r.stdout)
        self.assertNotIn("EVAL SUMMARY", r.stdout)

    def test_refuse_missing_n_and_seeds(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_A),
                "--agent",
                "heuristic",
            ]
        )
        self.assertEqual(r.returncode, 2)
        self.assertIn("ambiguous", r.stderr.lower())

    def test_refuse_track_config_mismatch(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_B),
                "--agent",
                "heuristic",
                "--n",
                "1",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 2)
        self.assertIn("ambiguous track", r.stderr.lower())

    def test_track_b_execute_plan_allowed(self) -> None:
        """US10: Track B execute is wired; dry-run still prints a plan."""
        r = _run(
            [
                "--track",
                "B",
                "--env",
                "proxy",
                "--config",
                str(TRACK_B),
                "--agent",
                "staged_skills",
                "--n",
                "1",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("staged_skills", r.stdout)
        self.assertNotIn("not implemented until US10", r.stderr)

    def test_track_b_dry_run_ok(self) -> None:
        r = _run(
            [
                "--track",
                "B",
                "--env",
                "proxy",
                "--config",
                str(TRACK_B),
                "--agent",
                "staged_skills",
                "--n",
                "2",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('"n": 2', r.stdout)

    def test_refuse_hold_out_seeds_in_dev_mode(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_A),
                "--agent",
                "heuristic",
                "--seeds",
                "1000,1001",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 2)
        self.assertIn("hold-out", r.stderr.lower())
        self.assertIn("--hold-out", r.stderr)

    def test_hold_out_flag_allows_hold_out_seeds(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_A),
                "--agent",
                "heuristic",
                "--seeds",
                "1000-1001",
                "--hold-out",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('"hold_out": true', r.stdout)
        self.assertIn("1000", r.stdout)

    def test_dev_seeds_ok_without_hold_out_flag(self) -> None:
        r = _run(
            [
                "--track",
                "A",
                "--env",
                "proxy",
                "--config",
                str(TRACK_A),
                "--agent",
                "heuristic",
                "--seeds",
                "0-2",
                "--dry-run",
            ]
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('"hold_out": false', r.stdout)


class TestProxyEvalPlumbing(unittest.TestCase):
    def test_n2_heuristic_writes_schema(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "eval_out"
            r = _run(
                [
                    "--track",
                    "A",
                    "--env",
                    "proxy",
                    "--config",
                    str(TRACK_A),
                    "--agent",
                    "heuristic",
                    "--seeds",
                    "0,1",
                    "--n",
                    "2",
                    "--out",
                    str(out),
                ]
            )
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            summary_path = out / "summary.json"
            trials_path = out / "trials.jsonl"
            self.assertTrue(summary_path.is_file())
            self.assertTrue(trials_path.is_file())
            payload = json.loads(summary_path.read_text(encoding="utf-8"))
            meta = payload["meta"]
            summary = payload["summary"]
            for key in (
                "config_hash",
                "git_commit",
                "env",
                "model",
                "range_threshold_id",
                "n_stages",
            ):
                self.assertIn(key, meta)
            self.assertEqual(meta["n_stages"], 2)
            self.assertIsNotNone(meta["config_hash"])
            for key in (
                "win_rate",
                "win_rate_wilson_95",
                "hp_margin_95",
                "latency_median_iqr_ms",
                "specials",
                "intent_counts",
            ):
                self.assertIn(key, summary)
            self.assertEqual(len(payload["trials"]), 2)
            lines = trials_path.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 2)


class TestAggregateProxyTrials(unittest.TestCase):
    def test_aggregate_without_exchanges(self) -> None:
        trials = [
            {
                "stage_result": "win",
                "mean_round_margin": 10.0,
                "final_health_margin": 40,
                "final_own_health": 100,
                "final_opp_health": 60,
                "intent_counts": {"hadouken": 2, "st_mp": 3},
                "special_macro_counts": {"hadouken": 2},
                "special_attempts": 2,
                "decision_latencies_ms": [1.0, 2.0, 3.0],
                "mean_decision_latency_ms": 2.0,
            },
            {
                "stage_result": "loss",
                "mean_round_margin": -5.0,
                "final_health_margin": -20,
                "final_own_health": 40,
                "final_opp_health": 60,
                "intent_counts": {"shoryu": 1, "block": 4},
                "special_macro_counts": {"shoryu": 1},
                "special_attempts": 1,
                "decision_latencies_ms": [4.0],
                "mean_decision_latency_ms": 4.0,
            },
        ]
        s = aggregate_trials(trials)
        self.assertEqual(s["wins"], 1)
        self.assertEqual(s["win_rate"], 0.5)
        self.assertIn("point", s["win_rate_wilson_95"])
        self.assertEqual(s["specials"]["total"], 3)
        self.assertEqual(s["intent_counts"]["hadouken"], 2)
        self.assertIsNotNone(s["latency_median_iqr_ms"]["median"])


if __name__ == "__main__":
    unittest.main()

"""Pack live eval dumps into Path B fixtures; replay accepts run dirs."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from eval.fixture_pack import (
    is_eval_run_dir,
    is_fixture_dir,
    pack_eval_run,
)
from eval.replay import (
    load_decisions_for_replay,
    resolve_fixture_paths,
    skills_by_seed,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE = REPO_ROOT / "experiments" / "fixtures" / "proxy_heuristic_seeds_0_1"
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"
PACK = REPO_ROOT / "scripts" / "pack_replay_fixture.py"
REPLAY = REPO_ROOT / "scripts" / "replay_decisions.py"
RUN_EVAL = REPO_ROOT / "scripts" / "run_eval.py"


def _env() -> dict[str, str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    return env


def _run(script: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        env=_env(),
    )


def _split_fixture_into_fake_run(dest: Path) -> Path:
    """Turn the committed single-file fixture into a multi-trial run layout."""
    rows = []
    with (FIXTURE / "decisions.jsonl").open(encoding="utf-8") as fp:
        for line in fp:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    by_trial: dict[int, list[dict]] = {}
    current: int | None = None
    for row in rows:
        if row.get("event") == "run_start":
            current = int(row["trial"])
            by_trial.setdefault(current, [])
        if current is None:
            raise AssertionError("decision before run_start in fixture")
        by_trial[current].append(row)

    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FIXTURE / "summary.json", dest / "summary.json")
    for trial_index, trial_rows in sorted(by_trial.items()):
        trial_dir = dest / f"trial_{trial_index:03d}"
        trial_dir.mkdir(parents=True, exist_ok=True)
        with (trial_dir / "decisions.jsonl").open("w", encoding="utf-8") as fp:
            for row in trial_rows:
                fp.write(json.dumps(row) + "\n")
    return dest


class TestFixturePackUnit(unittest.TestCase):
    def test_detect_layouts(self) -> None:
        self.assertTrue(is_fixture_dir(FIXTURE))
        self.assertFalse(is_eval_run_dir(FIXTURE))
        with tempfile.TemporaryDirectory(prefix="fake_run_") as tmp:
            run_dir = _split_fixture_into_fake_run(Path(tmp) / "run")
            self.assertTrue(is_eval_run_dir(run_dir))
            self.assertFalse(is_fixture_dir(run_dir))

    def test_pack_roundtrip_and_seed_subset(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pack_") as tmp:
            root = Path(tmp)
            run_dir = _split_fixture_into_fake_run(root / "run")
            out = root / "fixture"
            report = pack_eval_run(run_dir, out, seeds=[0], overwrite=True)
            self.assertEqual(report["seeds"], [0])
            self.assertTrue((out / "decisions.jsonl").is_file())
            self.assertTrue((out / "summary.json").is_file())
            packed = json.loads((out / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(packed["meta"]["seeds"], [0])
            self.assertEqual(packed["summary"]["n_trials"], 1)
            by_seed = skills_by_seed(
                load_decisions_for_replay(out / "decisions.jsonl")
            )
            self.assertEqual(list(by_seed.keys()), [0])

    def test_resolve_and_load_run_dir(self) -> None:
        with tempfile.TemporaryDirectory(prefix="resolve_") as tmp:
            run_dir = _split_fixture_into_fake_run(Path(tmp) / "run")
            decisions, summary = resolve_fixture_paths(run_dir)
            self.assertEqual(decisions, run_dir.resolve())
            self.assertIsNotNone(summary)
            rows = load_decisions_for_replay(decisions)
            by_seed = skills_by_seed(rows)
            frozen = json.loads((run_dir / "summary.json").read_text())
            self.assertEqual(list(by_seed.keys()), frozen["meta"]["seeds"])


class TestPackAndReplayCLI(unittest.TestCase):
    def test_pack_cli_verify_against_fake_run(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pack_cli_") as tmp:
            root = Path(tmp)
            run_dir = _split_fixture_into_fake_run(root / "run")
            # Refresh summary meta hash so verify uses current track_a.toml.
            summary_path = run_dir / "summary.json"
            data = json.loads(summary_path.read_text(encoding="utf-8"))
            from contracts.config import load_match_config

            data["meta"]["config_hash"] = load_match_config(TRACK_A).config_hash()
            # Re-pack will re-aggregate; for verify on packed fixture we need
            # the frozen hash to match current config.
            summary_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

            out = root / "fixture"
            r = _run(
                PACK,
                [
                    "--run",
                    str(run_dir),
                    "--out",
                    str(out),
                    "--overwrite",
                    "--verify",
                    "--config",
                    str(TRACK_A),
                ],
            )
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            self.assertIn("PACKED FIXTURE", r.stdout)
            self.assertIn("tolerance check OK", r.stdout)

    def test_replay_accepts_run_dir_directly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="replay_run_") as tmp:
            run_dir = _split_fixture_into_fake_run(Path(tmp) / "run")
            data = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
            from contracts.config import load_match_config

            data["meta"]["config_hash"] = load_match_config(TRACK_A).config_hash()
            (run_dir / "summary.json").write_text(
                json.dumps(data, indent=2), encoding="utf-8"
            )
            r = _run(
                REPLAY,
                ["--fixture", str(run_dir), "--config", str(TRACK_A)],
            )
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            self.assertIn("tolerance check OK", r.stdout)


if __name__ == "__main__":
    unittest.main()

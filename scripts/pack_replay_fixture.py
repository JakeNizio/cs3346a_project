#!/usr/bin/env python3
"""Pack a live ``run_eval`` dump into a TA Path B fixture (US7/US9).

Live runs store per-trial ``trial_XXX/decisions.jsonl``. Path B needs one
concatenated ``decisions.jsonl`` + ``summary.json`` under
``experiments/fixtures/<name>/``.

Examples:
  # Full hold-out run → audit fixture (large; usually gitignored if under runs)
  uv run python scripts/pack_replay_fixture.py \\
      --run results/runs/us9_heuristic_1000_1049 \\
      --out experiments/fixtures/us9_heuristic_1000_1049

  # Small TA demo from the same run (first 2 seeds)
  uv run python scripts/pack_replay_fixture.py \\
      --run results/runs/us9_heuristic_1000_1049 \\
      --out experiments/fixtures/us9_heuristic_1000_1001 \\
      --seeds 1000-1001 --overwrite --verify
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "track_a.toml"
REPLAY_SCRIPT = REPO_ROOT / "scripts" / "replay_decisions.py"


def _parse_seeds(raw: str | None) -> list[int] | None:
    """Parse ``0,1`` / ``1000-1001`` / mixed into an ordered seed list."""
    if raw is None or not raw.strip():
        return None
    out: list[int] = []
    for part in raw.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
            if end < start:
                raise ValueError(f"bad seed range {part!r}")
            out.extend(range(start, end + 1))
        else:
            out.append(int(part))
    return out


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--run",
        type=Path,
        required=True,
        help="Live eval dir (summary.json + trial_*/decisions.jsonl)",
    )
    p.add_argument(
        "--out",
        type=Path,
        required=True,
        help="Fixture output dir (writes decisions.jsonl + summary.json)",
    )
    p.add_argument(
        "--seeds",
        default=None,
        help="Optional subset, e.g. 1000-1001 or 0,1 (order preserved)",
    )
    p.add_argument(
        "--max-trials",
        type=int,
        default=None,
        help="Optional cap after seed filter (ascending trial index)",
    )
    p.add_argument(
        "--overwrite",
        action="store_true",
        help="Replace --out if it already exists",
    )
    p.add_argument(
        "--verify",
        action="store_true",
        help="After packing, run replay_decisions.py tolerance check",
    )
    p.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG,
        help="MatchConfig for --verify (default: configs/track_a.toml)",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)

    from eval.fixture_pack import pack_eval_run

    try:
        seeds = _parse_seeds(args.seeds)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    try:
        report = pack_eval_run(
            Path(args.run),
            Path(args.out),
            seeds=seeds,
            max_trials=args.max_trials,
            overwrite=bool(args.overwrite),
        )
    except (FileNotFoundError, FileExistsError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    print("======== PACKED FIXTURE ========", flush=True)
    print(json.dumps(report, indent=2), flush=True)

    if not args.verify:
        return 0

    cmd = [
        sys.executable,
        str(REPLAY_SCRIPT),
        "--fixture",
        str(Path(args.out).resolve()),
        "--config",
        str(Path(args.config).resolve()),
    ]
    print("\n======== VERIFY REPLAY ========", flush=True)
    print(" ".join(cmd), flush=True)
    proc = subprocess.run(cmd, cwd=REPO_ROOT)
    return int(proc.returncode)


if __name__ == "__main__":
    sys.exit(main())

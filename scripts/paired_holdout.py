#!/usr/bin/env python3
"""Paired Δ (treatment − control) from two hold-out trial dumps (plan §5).

Example:
  uv run python scripts/paired_holdout.py \\
    --treatment results/runs/us9_tev1_0.8b_1000_1049 \\
    --control results/runs/us9_heuristic_1000_1049 \\
    --label 'tev1:0.8b − heuristic'
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from eval.metrics import paired_delta_bootstrap, paired_mean_delta_ci  # noqa: E402


def _load_trials(run_dir: Path) -> list[dict]:
    path = run_dir / "trials.jsonl"
    if not path.is_file():
        raise SystemExit(f"error: missing {path}")
    rows: list[dict] = []
    with path.open(encoding="utf-8") as fp:
        for line in fp:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _by_seed(trials: list[dict]) -> dict[int, dict]:
    out: dict[int, dict] = {}
    for t in trials:
        seed = int(t["seed"])
        if seed in out:
            raise SystemExit(f"error: duplicate seed {seed} in trials")
        out[seed] = t
    return out


def _is_win(trial: dict) -> bool:
    return str(trial.get("stage_result")) == "win"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--treatment", type=Path, required=True)
    p.add_argument("--control", type=Path, required=True)
    p.add_argument("--label", default="treatment − control")
    p.add_argument("--n-boot", type=int, default=10_000)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument(
        "--threshold-pp",
        type=float,
        default=10.0,
        help="Pass/fail threshold in percentage points (default +10)",
    )
    args = p.parse_args(argv)

    t_map = _by_seed(_load_trials(args.treatment))
    c_map = _by_seed(_load_trials(args.control))
    seeds = sorted(set(t_map) & set(c_map))
    if not seeds:
        raise SystemExit("error: no overlapping seeds")
    missing_t = sorted(set(c_map) - set(t_map))
    missing_c = sorted(set(t_map) - set(c_map))
    if missing_t or missing_c:
        print(
            f"warn: dropping non-overlap "
            f"(treatment-only={missing_c[:5]}… control-only={missing_t[:5]}…)",
            file=sys.stderr,
        )

    t_wins = [_is_win(t_map[s]) for s in seeds]
    c_wins = [_is_win(c_map[s]) for s in seeds]
    t_hp = [float(t_map[s]["final_health_margin"]) for s in seeds]
    c_hp = [float(c_map[s]["final_health_margin"]) for s in seeds]

    wr = paired_delta_bootstrap(
        t_wins, c_wins, n_boot=args.n_boot, seed=args.seed
    )
    hp = paired_mean_delta_ci(t_hp, c_hp)
    delta = wr["delta_pp"]
    passed = delta is not None and delta >= args.threshold_pp

    out = {
        "label": args.label,
        "n_paired_seeds": len(seeds),
        "seeds_first_last": [seeds[0], seeds[-1]] if seeds else [],
        "treatment_wins": sum(t_wins),
        "control_wins": sum(c_wins),
        "treatment_win_rate": sum(t_wins) / len(seeds),
        "control_win_rate": sum(c_wins) / len(seeds),
        "delta_win_rate_pp": wr,
        "delta_hp_margin": hp,
        "threshold_pp": args.threshold_pp,
        "pass_plus10pp": bool(passed),
        "treatment_dir": str(args.treatment),
        "control_dir": str(args.control),
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

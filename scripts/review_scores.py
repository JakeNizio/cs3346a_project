#!/usr/bin/env python3
"""Replay the scored proxy fixtures and print the paper's score table.

No Ollama and no ROM. Win rate and HP margin are recomputed by replaying the
logged skills. Wilson intervals, HP intervals, and latency are read from the
saved summaries. ``--recompute`` derives those from the saved per-stage lists
and checks them against the summary.

  python scripts/review_scores.py
  python scripts/review_scores.py --recompute
"""

from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from eval.aggregate import aggregate_trials  # noqa: E402
from eval.metrics import (  # noqa: E402
    mean_ci,
    median_iqr,
    paired_delta_bootstrap,
    paired_mean_delta_ci,
    wilson_ci,
)
from eval.proxy_trial import run_proxy_stage_trial  # noqa: E402
from eval.replay import (  # noqa: E402
    ReplayAgent,
    compare_aggregates,
    load_decisions_for_replay,
    load_frozen_summary,
    resolve_fixture_paths,
    skills_by_seed,
)
from contracts.config import load_match_config  # noqa: E402
from proxy_env import ProxyEnv  # noqa: E402

CONFIG = REPO_ROOT / "configs" / "track_a.toml"
FIXTURES: tuple[tuple[str, str, str | None], ...] = (
    ("heuristic", "us9_heuristic_1000_1049", None),
    ("tev1:0.8b", "us9_tev1_0.8b_1000_1049", "heuristic"),
    ("tev1 mid", "us9_tev1_1000_1049", "heuristic"),
    ("nimble", "us9_nimble_1000_1049", "heuristic"),
    ("staged", "us10_staged_tev1_0.8b_1000_1049", "tev1:0.8b"),
)


def _lat(value: float) -> str:
    return f"{value:.3f}" if abs(value) < 1 else f"{value:.1f}"


def _fmt_pm(value: float, digits: int) -> str:
    return f"{value:+.{digits}f}"


def _ci(low: float, high: float, digits: int) -> str:
    return f"[{low:+.{digits}f}, {high:+.{digits}f}]"


def _replay(fixture_dir: Path, cfg) -> tuple[dict[str, Any], list[dict[str, Any]], list[str]]:
    decisions_path, summary_path = resolve_fixture_paths(fixture_dir)
    if summary_path is None:
        raise FileNotFoundError(f"missing summary.json in {fixture_dir}")
    frozen = load_frozen_summary(summary_path)
    rows = load_decisions_for_replay(decisions_path)
    by_seed = skills_by_seed(rows)
    seeds = [int(s) for s in (frozen.get("meta") or {}).get("seeds") or by_seed]
    missing = [s for s in seeds if s not in by_seed]
    if missing:
        raise RuntimeError(f"{fixture_dir.name} missing seeds {missing[:5]}")

    trials: list[dict[str, Any]] = []
    env = ProxyEnv(cfg)
    try:
        with tempfile.TemporaryDirectory(prefix="review_") as tmp:
            runs_dir = Path(tmp)
            for i, seed in enumerate(seeds):
                skills = by_seed[seed]

                def factory(_log: Any, _skills: list[str] = skills) -> ReplayAgent:
                    return ReplayAgent(_skills)

                trials.append(
                    run_proxy_stage_trial(
                        env=env,
                        cfg=cfg,
                        agent_name="replay",
                        agent_factory=factory,
                        model=None,
                        trial_index=i,
                        seed=seed,
                        runs_dir=runs_dir,
                    )
                )
    finally:
        env.close()

    summary = aggregate_trials(trials)
    mismatches = compare_aggregates(
        replay_summary=summary,
        frozen_summary=frozen.get("summary") or {},
        replay_trials=trials,
        frozen_trials=frozen.get("trials") or [],
    )
    return frozen, trials, mismatches


def _by_seed(trials: list[dict[str, Any]]) -> dict[int, dict[str, Any]]:
    return {int(t["seed"]): t for t in trials}


def _paired_line(label: str, treatment: list[dict], control: list[dict]) -> str:
    t_map = _by_seed(treatment)
    c_map = _by_seed(control)
    seeds = sorted(set(t_map) & set(c_map))
    t_wins = [t_map[s]["stage_result"] == "win" for s in seeds]
    c_wins = [c_map[s]["stage_result"] == "win" for s in seeds]
    t_hp = [float(t_map[s]["final_health_margin"]) for s in seeds]
    c_hp = [float(c_map[s]["final_health_margin"]) for s in seeds]
    wr = paired_delta_bootstrap(t_wins, c_wins)
    hp = paired_mean_delta_ci(t_hp, c_hp)
    return (
        f"  {label:<28} "
        f"win rate {_fmt_pm(float(wr['delta_pp']), 1)} pp "
        f"{_ci(float(wr['low_pp']), float(wr['high_pp']), 1)}   "
        f"HP {_fmt_pm(float(hp['mean']), 1)} "
        f"{_ci(float(hp['low']), float(hp['high']), 1)}"
    )


def _saved_line(label: str, frozen: dict[str, Any]) -> str:
    summary = frozen["summary"]
    wilson = summary["win_rate_wilson_95"]
    hp = summary["hp_margin_95"]
    lat = summary["latency_median_iqr_ms"]
    return (
        f"  {label:<18} "
        f"WR {summary['win_rate']:.2f} "
        f"[{wilson['low']:.3f}, {wilson['high']:.3f}]   "
        f"HP {hp['mean']:+.2f} [{hp['low']:+.2f}, {hp['high']:+.2f}]   "
        f"latency {_lat(float(lat['median']))} ms "
        f"[{_lat(float(lat['q1']))}, {_lat(float(lat['q3']))}]"
    )


def _recompute_report(label: str, frozen: dict[str, Any]) -> tuple[str, bool]:
    trials = list(frozen.get("trials") or [])
    wins = sum(1 for t in trials if t.get("stage_result") == "win")
    margins = [float(t["final_health_margin"]) for t in trials]
    latencies = [
        float(x)
        for t in trials
        for x in (t.get("decision_latencies_ms") or [])
    ]
    wilson = wilson_ci(wins, len(trials))
    hp = mean_ci(margins)
    lat = median_iqr(latencies)
    saved = frozen["summary"]
    ok = (
        abs(float(wilson["low"]) - float(saved["win_rate_wilson_95"]["low"])) < 1e-9
        and abs(float(wilson["high"]) - float(saved["win_rate_wilson_95"]["high"])) < 1e-9
        and abs(float(hp["mean"]) - float(saved["hp_margin_95"]["mean"])) < 1e-6
        and abs(float(hp["low"]) - float(saved["hp_margin_95"]["low"])) < 1e-6
        and abs(float(hp["high"]) - float(saved["hp_margin_95"]["high"])) < 1e-6
        and abs(float(lat["median"]) - float(saved["latency_median_iqr_ms"]["median"])) < 1e-6
        and abs(float(lat["q1"]) - float(saved["latency_median_iqr_ms"]["q1"])) < 1e-6
        and abs(float(lat["q3"]) - float(saved["latency_median_iqr_ms"]["q3"])) < 1e-6
    )
    status = "match" if ok else "MISMATCH"
    line = (
        f"  {label:<18} {status:<9} "
        f"WR [{float(wilson['low']):.3f}, {float(wilson['high']):.3f}]   "
        f"HP {float(hp['mean']):+.2f} "
        f"[{float(hp['low']):+.2f}, {float(hp['high']):+.2f}]   "
        f"latency {_lat(float(lat['median']))} ms "
        f"[{_lat(float(lat['q1']))}, {_lat(float(lat['q3']))}]"
    )
    return line, ok


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--recompute",
        action="store_true",
        help="Also recompute Wilson, HP, and latency intervals from saved trials",
    )
    args = p.parse_args(argv)

    cfg = load_match_config(CONFIG)
    replayed: dict[str, list[dict[str, Any]]] = {}
    frozen_by_label: dict[str, dict[str, Any]] = {}
    failed = False

    print("Replay (logged skills through the proxy)", flush=True)
    for label, name, _control in FIXTURES:
        fixture_dir = REPO_ROOT / "experiments" / "fixtures" / name
        print(f"  {label} …", flush=True)
        frozen, trials, mismatches = _replay(fixture_dir, cfg)
        replayed[label] = trials
        frozen_by_label[label] = frozen
        if mismatches:
            failed = True
            print(f"    FAILED {name}", flush=True)
            for row in mismatches[:8]:
                print(f"    {row}", flush=True)
        else:
            summary = aggregate_trials(trials)
            print(
                f"    OK  win rate {summary['win_rate']:.2f}   "
                f"HP margin {summary['mean_final_health_margin']:+.2f}",
                flush=True,
            )

    print("\nSaved intervals from the original runs", flush=True)
    print("  Latency is the original model time. A replay does not reproduce it.", flush=True)
    for label, _name, _control in FIXTURES:
        print(_saved_line(label, frozen_by_label[label]), flush=True)

    if args.recompute:
        print("\nRecomputed from the saved per-stage lists", flush=True)
        for label, _name, _control in FIXTURES:
            line, ok = _recompute_report(label, frozen_by_label[label])
            print(line, flush=True)
            failed = failed or not ok

    print("\nPaired differences (recomputed from the replays)", flush=True)
    for label, _name, control in FIXTURES:
        if control is None:
            continue
        contrast = (
            "staged − tev1:0.8b"
            if control == "tev1:0.8b"
            else f"{label} − heuristic"
        )
        print(_paired_line(contrast, replayed[label], replayed[control]), flush=True)

    if failed:
        print("\nReview failed.", flush=True)
        return 1
    print("\nReview OK. Replay matched the saved fights.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

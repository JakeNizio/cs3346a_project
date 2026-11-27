#!/usr/bin/env python3
"""Replay frozen decision JSONL through ProxyEnv (US7 Path B — no Ollama).

Consumes a committed fixture under ``experiments/fixtures/`` **or** a live
``run_eval`` dump (``trial_*/decisions.jsonl``) plus a MatchConfig toml.
Replays logged skills into the deterministic proxy and compares the
aggregate to the frozen ``summary.json`` within documented tolerance.

Pack a live run into a commit-ready fixture with ``scripts/pack_replay_fixture.py``.

Examples:
  uv run python scripts/replay_decisions.py \\
      --fixture experiments/fixtures/proxy_heuristic_seeds_0_1 \\
      --config configs/track_a.toml

  uv run python scripts/replay_decisions.py \\
      --fixture results/runs/us9_heuristic_1000_1049 \\
      --config configs/track_a.toml
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "track_a.toml"
DEFAULT_FIXTURE = (
    REPO_ROOT / "experiments" / "fixtures" / "proxy_heuristic_seeds_0_1"
)


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--fixture",
        type=Path,
        default=DEFAULT_FIXTURE,
        help="Fixture dir (decisions.jsonl + summary.json) or decisions JSONL path",
    )
    p.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    p.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional dir to write replay trials/summary (default: temp)",
    )
    p.add_argument("--max-steps", type=int, default=5000)
    p.add_argument(
        "--no-check",
        action="store_true",
        help="Skip frozen-summary comparison (still runs replay)",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    config_path = Path(args.config)
    if not config_path.is_file():
        print(f"error: config not found: {config_path}", file=sys.stderr)
        return 2

    from contracts.config import load_match_config
    from eval.aggregate import aggregate_trials, write_outputs
    from eval.proxy_trial import run_proxy_stage_trial
    from eval.replay import (
        ReplayAgent,
        compare_aggregates,
        load_decisions_for_replay,
        load_frozen_summary,
        resolve_fixture_paths,
        skills_by_seed,
    )
    from proxy_env import ProxyEnv

    try:
        decisions_path, summary_path = resolve_fixture_paths(Path(args.fixture))
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    cfg = load_match_config(config_path)
    try:
        rows = load_decisions_for_replay(decisions_path)
    except (FileNotFoundError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    by_seed = skills_by_seed(rows)
    seeds = list(by_seed.keys())

    # Prefer seed order from frozen summary meta when present.
    frozen: dict[str, Any] | None = None
    if summary_path is not None:
        frozen = load_frozen_summary(summary_path)
        meta_seeds = (frozen.get("meta") or {}).get("seeds")
        if isinstance(meta_seeds, list) and meta_seeds:
            seeds = [int(s) for s in meta_seeds]
            missing = [s for s in seeds if s not in by_seed]
            if missing:
                print(
                    f"error: fixture missing decisions for seeds {missing}",
                    file=sys.stderr,
                )
                return 2

    print("======== REPLAY PLAN ========", flush=True)
    print(
        json.dumps(
            {
                "fixture": str(decisions_path),
                "summary": str(summary_path) if summary_path else None,
                "config": str(config_path),
                "config_hash": cfg.config_hash(),
                "n": len(seeds),
                "seeds": seeds,
                "agent": "replay",
                "env": "proxy",
            },
            indent=2,
        ),
        flush=True,
    )

    keep_out = args.out is not None
    with tempfile.TemporaryDirectory(prefix="replay_") as tmp:
        out_dir = Path(args.out) if keep_out else Path(tmp)
        out_dir.mkdir(parents=True, exist_ok=True)

        env = ProxyEnv(cfg)
        trials: list[dict[str, Any]] = []
        try:
            for i, seed in enumerate(seeds):
                skills = by_seed[seed]
                print(
                    f"\n=== replay trial {i + 1}/{len(seeds)} seed={seed} "
                    f"skills={len(skills)} ===",
                    flush=True,
                )

                def factory(_log: Any, _skills: list[str] = skills) -> ReplayAgent:
                    return ReplayAgent(_skills)

                result = run_proxy_stage_trial(
                    env=env,
                    cfg=cfg,
                    agent_name="replay",
                    agent_factory=factory,
                    model=None,
                    trial_index=i,
                    seed=seed,
                    runs_dir=out_dir,
                    max_steps=args.max_steps,
                )
                if result["decisions"] != len(skills):
                    print(
                        f"warning: seed={seed} used {result['decisions']} "
                        f"decisions but fixture had {len(skills)} skills",
                        file=sys.stderr,
                    )
                trials.append(result)
                print(
                    f"trial {i} done result={result['stage_result']} "
                    f"wins={result['own_wins']}-{result['opp_wins']} "
                    f"margin={result['final_health_margin']} "
                    f"decisions={result['decisions']}",
                    flush=True,
                )
        finally:
            env.close()

        summary = aggregate_trials(trials)
        summary.setdefault("intent_counts", summary.get("intent_counts_total", {}))
        meta = {
            "mode": "replay",
            "fixture": str(decisions_path),
            "config": str(config_path),
            "config_hash": cfg.config_hash(),
            "n_stages": len(seeds),
            "seeds": seeds,
            "agent": "replay",
            "env": "proxy",
            "out_dir": str(out_dir),
        }
        paths = write_outputs(
            out_dir=out_dir, trials=trials, summary=summary, meta=meta
        )

        print("\n======== REPLAY SUMMARY ========", flush=True)
        print(
            json.dumps(
                {
                    "win_rate": summary.get("win_rate"),
                    "wins": summary.get("wins"),
                    "losses": summary.get("losses"),
                    "intent_counts": summary.get("intent_counts"),
                    "mean_final_health_margin": summary.get(
                        "mean_final_health_margin"
                    ),
                    "config_hash": meta["config_hash"],
                },
                indent=2,
                default=str,
            ),
            flush=True,
        )
        if keep_out:
            print(f"\nwrote {paths['summary_json']}", flush=True)

        if args.no_check:
            return 0
        if frozen is None or summary_path is None:
            print(
                "error: no frozen summary.json next to fixture; "
                "pass a fixture dir with summary.json or use --no-check",
                file=sys.stderr,
            )
            return 2

        frozen_sum = frozen.get("summary") or {}
        frozen_trials = frozen.get("trials") or []
        mismatches = compare_aggregates(
            replay_summary=summary,
            frozen_summary=frozen_sum,
            replay_trials=trials,
            frozen_trials=frozen_trials,
        )
        frozen_hash = (frozen.get("meta") or {}).get("config_hash")
        if frozen_hash and frozen_hash != cfg.config_hash():
            mismatches.append(
                f"config_hash: got {cfg.config_hash()!r} want {frozen_hash!r}"
            )
        if mismatches:
            print("\n======== TOLERANCE CHECK FAILED ========", flush=True)
            for m in mismatches:
                print(f"  - {m}", flush=True)
            return 1

        print(
            "\ntolerance check OK "
            "(outcome metrics match frozen summary; latency ignored)",
            flush=True,
        )
        return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Run N SFIII stage trials and write per-trial logs + aggregate stats.

Hit/block success is inferred from HP (and stun) deltas over each intent
commit window — there is no hitbox RAM yet.

Lean graded agents only: heuristic | system_one.
(Craft macro/atomic removed from runtime — see docs/PRIOR_LEARNINGS.md.)

Examples:
  uv run python scripts/sfiii_eval_trials.py -n 5 --agent system_one --seed 0
  uv run python scripts/sfiii_eval_trials.py -n 3 --agent heuristic --difficulty 3
  uv run python scripts/sfiii_eval_trials.py -n 1 --agent heuristic --seed 1000 --p2 wall --throttle

Do not resize or click the MAME window.
Default is uncapped emu speed; pass --throttle to watch at ~real-time.
Default P2 is arcade CPU; --p2 wall = 2P versus + frozen proxy wall on P2 ports.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agents.heuristic import heuristic
from agents.system_one import SystemOneAgent
from eval.aggregate import aggregate_trials, write_outputs
from eval.paths import EVAL_RUNS
from eval.trial_runner import run_stage_trial
from logging_util import DecisionLog
from sfiii_agent_env import MatchConfig, SFIIIEnv


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "-n",
        "--trials",
        type=int,
        default=int(os.environ.get("SFIII_EVAL_N", "3")),
        help="Number of stage trials (default: 3 or $SFIII_EVAL_N)",
    )
    p.add_argument(
        "--agent",
        choices=("system_one", "heuristic"),
        default=os.environ.get("SFIII_EVAL_AGENT", "heuristic"),
        help="P1 policy (default: heuristic)",
    )
    p.add_argument(
        "--model",
        default=os.environ.get("SFIII_MODEL", "tev1:0.8b"),
        help="Ollama System One model tag",
    )
    p.add_argument("--seed", type=int, default=0, help="Base seed (trial i uses seed+i)")
    p.add_argument("--difficulty", type=int, default=3)
    p.add_argument(
        "--p2",
        choices=("cpu", "wall"),
        default=os.environ.get("SFIII_P2_MODE", "cpu"),
        help=(
            "P2 opponent: arcade CPU (default) or frozen proxy wall in 2P versus "
            "(same p2_decide / V; real SFIII physics)"
        ),
    )
    p.add_argument(
        "--roms",
        default=os.environ.get("SFIII_ROMS", os.path.expanduser("~/roms")),
    )
    p.add_argument(
        "--out",
        default=None,
        help="Output directory (default: results/runs/eval_<stamp>_<agent>/)",
    )
    p.add_argument(
        "--throttle",
        action="store_true",
        help="Watch at real-time speed (default: uncapped for eval)",
    )
    p.add_argument(
        "--post-hold-s",
        type=float,
        default=float(os.environ.get("SFIII_POST_HOLD_S", "0")),
        help=(
            "After the last trial, keep stepping neutral for N seconds before "
            "env.close() so KO / win-pose frames stay on screen for recordings "
            "(default 0; docker record wrapper uses ~5)"
        ),
    )
    p.add_argument(
        "--no-exchange-dump",
        action="store_true",
        help="Omit full exchange event lists from trials.jsonl payloads",
    )
    return p.parse_args(argv)


def _agent_factory(
    args: argparse.Namespace,
) -> tuple[str, Any]:
    name = args.agent

    def make_system_one(log: DecisionLog) -> SystemOneAgent:
        return SystemOneAgent(model=args.model)

    class _HeuristicAgent:
        """Thin wrapper so trial_runner can call .act / optional attrs."""

        def act(self, obs: dict[str, Any], step: int = 0) -> str:
            return heuristic(obs)

        def close(self) -> None:
            return None

    def make_heuristic(log: DecisionLog) -> _HeuristicAgent:
        return _HeuristicAgent()

    factories = {
        "system_one": (f"system_one_{args.model}", make_system_one),
        "heuristic": ("heuristic", make_heuristic),
    }
    return factories[name]


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    if args.trials < 1:
        print("error: -n/--trials must be >= 1", flush=True)
        return 2

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = (
        Path(args.out)
        if args.out
        else EVAL_RUNS / f"eval_{stamp}_{args.agent}"
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    agent_name, factory = _agent_factory(args)
    model = None if args.agent == "heuristic" else args.model

    cfg = MatchConfig(
        roms_path=args.roms,
        character="Ken",
        difficulty=args.difficulty,
        frame_ratio=3,
        intent_hold_k=6,
        render_mode="human",
        throttle=args.throttle,
        seed=args.seed,
        env_id=f"eval_{args.agent}",
        p2_mode=args.p2,
    )

    meta = {
        "stamp": stamp,
        "agent": args.agent,
        "agent_name": agent_name,
        "model": model,
        "n_trials": args.trials,
        "seed0": args.seed,
        "difficulty": args.difficulty,
        "p2_mode": args.p2,
        "throttle": args.throttle,
        "config_hash": cfg.config_hash(),
        "out_dir": str(out_dir),
        "note": (
            "hit/block success inferred from HP/stun deltas over intent windows"
        ),
    }
    print(
        f"eval start agent={args.agent} model={model} n={args.trials} "
        f"seed0={args.seed} difficulty={args.difficulty} p2={args.p2} "
        f"throttle={args.throttle} out={out_dir}",
        flush=True,
    )
    print(
        "NOTE: do not resize or click the MAME window — that kills the FIFO pipes.",
        flush=True,
    )
    print(
        "NOTE: hit/block stats are HP-delta proxies (no hitbox RAM yet).",
        flush=True,
    )

    env = SFIIIEnv(cfg)
    trials: list[dict[str, Any]] = []
    try:
        for i in range(args.trials):
            seed = args.seed + i
            print(f"\n=== trial {i + 1}/{args.trials} seed={seed} ===", flush=True)
            result = run_stage_trial(
                env=env,
                cfg=cfg,
                agent_name=agent_name,
                agent_factory=factory,
                model=model,
                trial_index=i,
                seed=seed,
                runs_dir=out_dir,
                save_exchanges=not args.no_exchange_dump,
            )
            trials.append(result)
            ex = result["exchanges"]
            print(
                f"trial {i} done result={result['stage_result']} "
                f"wins={result['own_wins']}-{result['opp_wins']} "
                f"margin={result['mean_round_margin']} "
                f"hits={ex['hit_success']}/{ex['hit_attempts']} "
                f"blocks={ex['block_success']}/{ex['block_attempts']} "
                f"dmg={ex['damage_dealt']}/{ex['damage_taken']} "
                f"override_rate={result['override_rate']}",
                flush=True,
            )
        hold_s = float(args.post_hold_s or 0.0)
        if hold_s > 0:
            # Stage ends as soon as wins hit 2 (often the KO flash frame).
            # Do NOT step further — that races into continue/VS. Sleep with the
            # window still open so ffmpeg keeps capturing the frozen KO/win pose.
            import time

            print(
                f"post-hold {hold_s:.1f}s (freeze last frame for recording tail)",
                flush=True,
            )
            time.sleep(hold_s)
    finally:
        env.close()

    summary = aggregate_trials(trials)
    paths = write_outputs(
        out_dir=out_dir, trials=trials, summary=summary, meta=meta
    )
    print("\n======== EVAL SUMMARY ========", flush=True)
    print(json.dumps(summary, indent=2, default=str), flush=True)
    print(f"\nwrote {paths['summary_json']}", flush=True)
    print(f"wrote {paths['trials_jsonl']}", flush=True)
    print(f"per-trial logs under {out_dir}/trial_XXX/decisions.jsonl", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

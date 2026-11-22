#!/usr/bin/env python3
"""Run one stage episode on proxy (or refuse unimplemented envs).

US4 AC: ``--env proxy --agent heuristic`` completes one stage.
Heuristic still emits intents; proxy maps them to default ``V`` skills until US5.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "track_a.toml"


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--env", choices=("proxy", "mame"), default="proxy")
    p.add_argument("--agent", choices=("heuristic", "system_one"), default="heuristic")
    p.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument(
        "--max-steps",
        type=int,
        default=5000,
        help="Safety cap; stage usually ends earlier (first to 2 wins).",
    )
    p.add_argument(
        "--print-hash",
        action="store_true",
        help="Print trajectory hash at end (determinism check).",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)

    if args.env != "proxy":
        print(
            "run_episode: --env mame not wired in US4 (use sfiii_* scripts). "
            "Proxy is the graded path.",
            file=sys.stderr,
        )
        return 2

    if args.agent != "heuristic":
        print(
            "run_episode: --agent system_one lands in US5. Use --agent heuristic.",
            file=sys.stderr,
        )
        return 2

    from agents.heuristic import heuristic
    from contracts.config import load_match_config
    from executor.intents import INTENTS
    from proxy_env import ProxyEnv, step_record, trajectory_hash
    from proxy_env.physics import intent_to_default_skill, skill_to_action

    cfg = load_match_config(args.config)
    env = ProxyEnv(cfg)
    obs, info = env.reset(seed=args.seed)
    records: list[dict] = []
    step = 0
    terminated = False
    truncated = False

    print(
        f"run_episode: env=proxy agent=heuristic seed={args.seed} "
        f"intent_hold_k={cfg.intent_hold_k} k_p2={info.get('k_p2')} "
        f"V={len(cfg.skills)} skills",
        flush=True,
    )

    while step < args.max_steps:
        intent = heuristic(obs)
        if intent not in INTENTS:
            print(f"error: heuristic returned non-intent {intent!r}", file=sys.stderr)
            return 1
        bands = cfg.ranges_proxy
        skill = intent_to_default_skill(
            intent,
            distance=int(obs["distance"]),
            opp_air=bool(obs.get("opp_air", False)),
            near=bands.near,
            far=bands.far,
        )
        action = skill_to_action(skill, cfg.skills)
        obs, reward, terminated, truncated, info = env.step(action)
        records.append(
            step_record(
                step=step,
                obs=obs,
                p1_intent=str(info.get("p1_skill", skill)),
                p2_intent=str(info.get("p2_skill", "")),
                reward=float(reward),
                terminated=terminated,
                truncated=truncated,
            )
        )
        step += 1
        if terminated or truncated:
            break

    own_w = int(obs["own_wins"])
    opp_w = int(obs["opp_wins"])
    winner = "P1" if own_w >= 2 else ("P2" if opp_w >= 2 else "none")
    print(
        f"done: steps={step} wins={own_w}-{opp_w} winner={winner} "
        f"terminated={terminated} truncated={truncated}",
        flush=True,
    )
    if args.print_hash:
        print(f"trajectory_hash={trajectory_hash(records)}", flush=True)

    env.close()
    if not terminated and not truncated:
        print("error: episode did not finish a stage", file=sys.stderr)
        return 1
    if truncated and own_w < 2 and opp_w < 2:
        print("error: truncated before stage complete", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Run one stage episode on proxy (or refuse unimplemented envs).

US5: ``--agent heuristic|system_one`` — both emit skills ∈ locked ``V``.
Decision JSONL is written under ``results/runs/`` each episode.
"""

from __future__ import annotations

import argparse
import os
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
        "--model",
        default=None,
        help="Ollama model tag (default: config [model].name or $SFIII_MODEL).",
    )
    p.add_argument(
        "--systemone-url",
        default=None,
        help="Ollama System One URL (default: $SFIII_SYSTEMONE_URL or localhost).",
    )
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
    p.add_argument(
        "--no-log",
        action="store_true",
        help="Skip decision JSONL (default: write per episode).",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)

    if args.env != "proxy":
        print(
            "run_episode: --env mame not wired here (use sfiii_* scripts). "
            "Proxy is the graded path.",
            file=sys.stderr,
        )
        return 2

    from agents.heuristic import heuristic
    from agents.system_one import SystemOneAgent
    from contracts.config import load_match_config
    from logging_util import DecisionLog
    from proxy_env import ProxyEnv, step_record, trajectory_hash
    from proxy_env.physics import skill_to_action

    cfg = load_match_config(args.config)
    bands = cfg.ranges_proxy
    model = args.model or os.environ.get("SFIII_MODEL") or cfg.model

    env = ProxyEnv(cfg)
    obs, info = env.reset(seed=args.seed)
    records: list[dict] = []
    step = 0
    decisions = 0
    terminated = False
    truncated = False
    # Replayed on hold frames; env only commits a new skill when p1_needs_decision.
    skill = "walk_in"

    agent: SystemOneAgent | None = None
    if args.agent == "system_one":
        agent = SystemOneAgent(
            model=model,
            url=args.systemone_url,
            skills=cfg.skills,
            throw=bands.throw,
            near=bands.near,
            far=bands.far,
            health=cfg.health,
        )

    log: DecisionLog | None = None
    if not args.no_log:
        log = DecisionLog(
            agent=args.agent,
            model=model if args.agent == "system_one" else None,
            config_hash=cfg.config_hash(),
            extra={
                "env": "proxy",
                "seed": args.seed,
                "track_a_choice": cfg.track_a_choice,
                "skills": list(cfg.skills),
                "intent_hold_k": cfg.intent_hold_k,
            },
        )

    print(
        f"run_episode: env=proxy agent={args.agent} seed={args.seed} "
        f"intent_hold_k={cfg.intent_hold_k} k_p2={info.get('k_p2')} "
        f"V={len(cfg.skills)} skills"
        + (f" model={model}" if args.agent == "system_one" else ""),
        flush=True,
    )
    if log is not None:
        print(f"decision_log={log.path}", flush=True)

    try:
        while step < args.max_steps:
            # Between-round / stage-over dead time: env flag, not agent menu filter.
            round_live = bool(obs.get("round_active", True))
            needs_decision = bool(info.get("p1_needs_decision", True))
            conf = None
            state_text = None
            err = None

            if not round_live:
                skill = "walk_in"
            elif needs_decision:
                if args.agent == "heuristic":
                    skill = heuristic(
                        obs,
                        throw=bands.throw,
                        near=bands.near,
                        far=bands.far,
                        low_health=cfg.health.low,
                        skills=cfg.skills,
                    )
                else:
                    assert agent is not None
                    skill = agent.act(obs)
                    conf = agent.last_confidence
                    state_text = agent.last_state
                    err = agent.last_error

                if skill not in cfg.skills:
                    print(
                        f"error: agent returned skill {skill!r} outside V={cfg.skills}",
                        file=sys.stderr,
                    )
                    return 1

                decisions += 1
                if log is not None:
                    log.decision(
                        step=step,
                        skill=skill,
                        obs=obs,
                        confidence=conf,
                        state_text=state_text,
                        error=err,
                    )
            # else: keep ``skill``; ProxyEnv ignores the action until hold expires.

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
            f"decisions={decisions} terminated={terminated} truncated={truncated}",
            flush=True,
        )
        if args.print_hash:
            print(f"trajectory_hash={trajectory_hash(records)}", flush=True)

        if log is not None:
            log.finish(
                step,
                decisions,
                {
                    "round_winners": ["own"] * own_w + ["opp"] * opp_w,
                    "own_wins": own_w,
                    "opp_wins": opp_w,
                    "winner": winner,
                },
            )
    finally:
        if log is not None:
            log.close()
        if agent is not None:
            agent.close()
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

#!/usr/bin/env python3
"""Dev-only: heuristic stage win rate vs frozen P2 (proxy).

US4 / post-US6 recal gate: WR must not be trivially ≈0% or ≈100%.
Also prints mean decisions / stage and / round for fight-shaped checks.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--end", type=int, default=49, help="Inclusive end seed.")
    p.add_argument("--config", type=Path, default=TRACK_A)
    args = p.parse_args()

    from agents.heuristic import heuristic
    from contracts.config import load_match_config
    from proxy_env import ProxyEnv
    from proxy_env.physics import ROUNDS_TO_WIN, skill_to_action

    cfg = load_match_config(args.config)
    bands = cfg.ranges_proxy
    wins = 0
    losses = 0
    other = 0
    n = 0
    decisions_total = 0
    rounds_total = 0
    for seed in range(args.start, args.end + 1):
        env = ProxyEnv(cfg)
        obs, info = env.reset(seed=seed)
        skill = "walk_in"
        decisions = 0
        for _ in range(8000):
            if not bool(obs.get("round_active", True)):
                skill = "walk_in"
            elif bool(info.get("p1_needs_decision", True)):
                skill = heuristic(
                    obs,
                    throw=bands.throw,
                    near=bands.near,
                    far=bands.far,
                    low_health=cfg.health.low,
                    skills=cfg.skills,
                )
                decisions += 1
            obs, _, terminated, truncated, info = env.step(
                skill_to_action(skill, cfg.skills)
            )
            if terminated or truncated:
                break
        n += 1
        decisions_total += decisions
        rounds = int(obs["own_wins"]) + int(obs["opp_wins"])
        rounds_total += rounds
        if int(obs["own_wins"]) >= ROUNDS_TO_WIN:
            wins += 1
        elif int(obs["opp_wins"]) >= ROUNDS_TO_WIN:
            losses += 1
        else:
            other += 1
        env.close()

    rate = wins / n if n else 0.0
    mean_dec = decisions_total / n if n else 0.0
    mean_rounds = rounds_total / n if n else 0.0
    mean_dec_round = (
        decisions_total / rounds_total if rounds_total else 0.0
    )
    print(f"seeds={args.start}..{args.end} N={n}")
    print(f"heuristic_wins={wins} p2_wins={losses} incomplete={other}")
    print(f"heuristic_win_rate={rate:.3f}")
    print(f"mean_decisions_per_stage={mean_dec:.2f}")
    print(f"mean_rounds_per_stage={mean_rounds:.2f}")
    print(f"mean_decisions_per_round={mean_dec_round:.2f}")
    if rate >= 0.95:
        print("WARN: win rate trivially high (≥0.95) — retune P2/physics on dev only")
        return 1
    if rate <= 0.05:
        print("WARN: win rate trivially low (≤0.05) — P2 may be over-tuned")
        return 1
    print("ok: win rate not trivially ≈0% or ≈100%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Dev-only: heuristic stage win rate vs frozen P2 on seeds 0–49.

US4 AC: win rate must not be trivially ≈100%. Record result under notes/.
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
    args = p.parse_args()

    from agents.heuristic import heuristic
    from contracts.config import load_match_config
    from proxy_env import ProxyEnv
    from proxy_env.physics import (
        ROUNDS_TO_WIN,
        intent_to_default_skill,
        skill_to_action,
    )

    cfg = load_match_config(TRACK_A)
    wins = 0
    losses = 0
    other = 0
    n = 0
    for seed in range(args.start, args.end + 1):
        env = ProxyEnv(cfg)
        obs, _ = env.reset(seed=seed)
        for _ in range(5000):
            bands = cfg.ranges_proxy
            skill = intent_to_default_skill(
                heuristic(obs),
                distance=int(obs["distance"]),
                opp_air=bool(obs.get("opp_air", False)),
                near=bands.near,
                far=bands.far,
            )
            obs, _, terminated, truncated, _ = env.step(
                skill_to_action(skill, cfg.skills)
            )
            if terminated or truncated:
                break
        n += 1
        if int(obs["own_wins"]) >= ROUNDS_TO_WIN:
            wins += 1
        elif int(obs["opp_wins"]) >= ROUNDS_TO_WIN:
            losses += 1
        else:
            other += 1
        env.close()

    rate = wins / n if n else 0.0
    print(f"seeds={args.start}..{args.end} N={n}")
    print(f"heuristic_wins={wins} p2_wins={losses} incomplete={other}")
    print(f"heuristic_win_rate={rate:.3f}")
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

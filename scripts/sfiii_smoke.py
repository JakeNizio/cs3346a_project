#!/usr/bin/env python3
"""Minimal visible smoke via SFIIIEnv. Do not resize the MAME window."""

from __future__ import annotations

import os
import sys

from sfiii_agent_env import MatchConfig, SFIIIEnv


def main() -> int:
    roms_path = os.environ.get("SFIII_ROMS", os.path.expanduser("~/roms"))
    cfg = MatchConfig(
        roms_path=roms_path,
        character="Ken",
        difficulty=3,
        frame_ratio=3,
        render_mode="human",
        throttle=False,
        seed=0,
        env_id="smoke1",
    )
    print(f"config_hash={cfg.config_hash()} roms={roms_path}", flush=True)
    print("NOTE: do not resize or click the MAME window — that kills the FIFO pipes.", flush=True)

    env = SFIIIEnv(cfg)
    obs, info = env.reset(seed=0)
    print(
        f"P1={obs['own_character']} P2={obs['opp_character']} "
        f"hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
        f"dist={int(obs['distance'])} timer={int(obs['timer'])}",
        flush=True,
    )

    steps = 0
    while True:
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        steps += 1
        if steps % 30 == 0 or info.get("round_done"):
            print(
                f"step={steps} hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
                f"dist={int(obs['distance'])} wins={int(obs['own_wins'])}-{int(obs['opp_wins'])} "
                f"reward={reward}",
                flush=True,
            )
        if info.get("round_done"):
            print(
                f"round winners={info['round_winners']} margins={info['round_margins']}",
                flush=True,
            )
        if terminated or truncated:
            break

    print(
        f"smoke finished steps={steps} winners={info['round_winners']} "
        f"margins={info['round_margins']} opp={info['opp_character']}",
        flush=True,
    )
    hold_s = float(os.environ.get("SFIII_POST_HOLD_S", "0") or 0.0)
    if hold_s > 0:
        import time

        # Freeze on the last drawn frame (KO / win) — further steps leave it.
        print(f"post-hold {hold_s:.1f}s (freeze last frame)", flush=True)
        time.sleep(hold_s)
    env.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

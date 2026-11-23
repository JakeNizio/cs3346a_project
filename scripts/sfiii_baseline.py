#!/usr/bin/env python3
"""One visible stage: Ken + heuristic intents vs CPU. Do not resize the MAME window."""

from __future__ import annotations

import os
import sys

import numpy as np

from agents.heuristic import heuristic
from executor.skills import SkillExecutor
from sfiii_agent_env import MatchConfig, SFIIIEnv


def main() -> int:
    roms_path = os.environ.get("SFIII_ROMS", os.path.expanduser("~/roms"))
    cfg = MatchConfig(
        roms_path=roms_path,
        character="Ken",
        difficulty=3,
        frame_ratio=3,
        intent_hold_k=6,
        render_mode="human",
        throttle=False,
        seed=0,
        env_id="baseline1",
    )
    print(f"config_hash={cfg.config_hash()} roms={roms_path}", flush=True)
    print(
        "NOTE: do not resize or click the MAME window — that kills the FIFO pipes.",
        flush=True,
    )

    env = SFIIIEnv(cfg)
    executor = SkillExecutor(hold_k=cfg.intent_hold_k)
    obs, info = env.reset(seed=cfg.seed)
    print(
        f"P1={obs['own_character']} P2={obs['opp_character']} "
        f"hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
        f"dist={int(obs['distance'])}",
        flush=True,
    )

    steps = 0
    while True:
        live = int(obs["own_health"]) >= 0 and int(obs["opp_health"]) >= 0
        if not live:
            action = np.array([0, 0], dtype=np.int64)
        else:
            if executor.empty():
                skill = heuristic(obs)
                if skill in ("hadouken", "shoryu"):
                    env.note_special_attempt()
                executor.enqueue(skill, int(obs["own_side"]))
                if steps % 12 == 0:
                    print(
                        f"skill={skill} dist={int(obs['distance'])} "
                        f"hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
                        f"wins={int(obs['own_wins'])}-{int(obs['opp_wins'])}",
                        flush=True,
                    )
            action = executor.pop()

        obs, reward, terminated, truncated, info = env.step(action)
        steps += 1

        if info.get("round_done"):
            print(
                f"round done winners={info['round_winners']} margins={info['round_margins']}",
                flush=True,
            )
            executor.clear()

        if terminated or truncated:
            break

    print(
        f"stage finished steps={steps} winners={info['round_winners']} "
        f"margins={info['round_margins']} "
        f"specials={info['special_attempts']}/{info['special_successes']} "
        f"opp={info['opp_character']}",
        flush=True,
    )
    env.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

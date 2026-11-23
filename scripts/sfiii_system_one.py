#!/usr/bin/env python3
"""One visible stage: Ken + Ollama System One intents vs CPU. Do not resize the MAME window."""

from __future__ import annotations

import os
import sys

import numpy as np

from agents.system_one import SystemOneAgent
from executor.skills import SkillExecutor
from logging_util import DecisionLog
from sfiii_agent_env import MatchConfig, SFIIIEnv


def main() -> int:
    roms_path = os.environ.get("SFIII_ROMS", os.path.expanduser("~/roms"))
    model = os.environ.get("SFIII_MODEL", "tev1:0.8b")
    cfg = MatchConfig(
        roms_path=roms_path,
        character="Ken",
        difficulty=3,
        frame_ratio=3,
        intent_hold_k=6,
        render_mode="human",
        throttle=True,
        seed=0,
        env_id="systemone1",
    )
    print(f"config_hash={cfg.config_hash()} roms={roms_path} model={model}", flush=True)
    print(
        "NOTE: do not resize or click the MAME window — that kills the FIFO pipes.",
        flush=True,
    )

    env = SFIIIEnv(cfg)
    executor = SkillExecutor(hold_k=cfg.intent_hold_k)
    agent = SystemOneAgent(model=model)
    log = DecisionLog(
        agent="system_one",
        model=model,
        config_hash=cfg.config_hash(),
    )
    print(f"decision_log={log.path}", flush=True)

    obs, info = env.reset(seed=cfg.seed)
    print(
        f"P1={obs['own_character']} P2={obs['opp_character']} "
        f"hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
        f"dist={int(obs['distance'])}",
        flush=True,
    )

    steps = 0
    decisions = 0
    try:
        while True:
            live = int(obs["own_health"]) >= 0 and int(obs["opp_health"]) >= 0
            if not live:
                action = np.array([0, 0], dtype=np.int64)
            else:
                if executor.empty():
                    skill = agent.act(obs)
                    decisions += 1
                    if skill in ("hadouken", "shoryu"):
                        env.note_special_attempt()
                    executor.enqueue(skill, int(obs["own_side"]))
                    conf = agent.last_confidence
                    conf_s = f"{conf:.3f}" if conf is not None else "n/a"
                    err = f" err={agent.last_error}" if agent.last_error else ""
                    print(
                        f"skill={skill} conf={conf_s} dist={int(obs['distance'])} "
                        f"hp={int(obs['own_health'])}/{int(obs['opp_health'])} "
                        f"wins={int(obs['own_wins'])}-{int(obs['opp_wins'])} "
                        f"state={agent.last_state}{err}",
                        flush=True,
                    )
                    log.decision(
                        step=steps,
                        skill=skill,
                        obs=obs,
                        confidence=conf,
                        state_text=agent.last_state,
                        error=agent.last_error,
                    )
                action = executor.pop()

            obs, reward, terminated, truncated, info = env.step(action)
            steps += 1

            if info.get("round_done"):
                print(
                    f"round done winners={info['round_winners']} margins={info['round_margins']}",
                    flush=True,
                )
                log.round_done(steps, info)
                executor.clear()

            if terminated or truncated:
                break

        print(
            f"stage finished steps={steps} decisions={decisions} "
            f"winners={info['round_winners']} "
            f"margins={info['round_margins']} "
            f"specials={info['special_attempts']}/{info['special_successes']} "
            f"opp={info['opp_character']}",
            flush=True,
        )
        log.finish(steps, decisions, info)
    finally:
        log.close()
        agent.close()
        env.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

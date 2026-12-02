"""Run one proxy stage trial for eval (US6 graded path)."""

from __future__ import annotations

import time
from collections import Counter
from pathlib import Path
from typing import Any, Callable, Mapping

from agents.heuristic import heuristic
from agents.staged_skills import DEFAULT_MENUS, StagedSkillsAgent
from agents.system_one import SystemOneAgent
from contracts.config import MatchConfig
from eval.metrics import SPECIAL_SKILLS
from logging_util import DecisionLog
from proxy_env import ProxyEnv
from proxy_env.physics import skill_to_action

AgentFactory = Callable[[DecisionLog], Any]


def make_proxy_agent_factory(
    *,
    agent_name: str,
    cfg: MatchConfig,
    model: str | None,
    systemone_url: str | None = None,
    menus: Mapping[str, tuple[str, ...]] | None = None,
) -> AgentFactory:
    """Build a DecisionLog → agent factory for graded Track A / Track B agents."""
    bands = cfg.ranges_proxy

    if agent_name == "heuristic":

        class _Heuristic:
            last_confidence = None
            last_state = None
            last_error = None
            last_category = None

            def act(self, obs: dict[str, Any], step: int = 0) -> str:
                _ = step
                return heuristic(
                    obs,
                    throw=bands.throw,
                    near=bands.near,
                    far=bands.far,
                    low_health=cfg.health.low,
                    skills=cfg.skills,
                )

            def close(self) -> None:
                return None

        def factory(_log: DecisionLog) -> _Heuristic:
            return _Heuristic()

        return factory

    if agent_name == "system_one":

        def factory(log: DecisionLog) -> SystemOneAgent:
            _ = log
            return SystemOneAgent(
                model=model,
                url=systemone_url,
                skills=cfg.skills,
                throw=bands.throw,
                near=bands.near,
                far=bands.far,
                health=cfg.health,
            )

        return factory

    if agent_name == "staged_skills":
        track_b_menus = dict(menus) if menus is not None else dict(DEFAULT_MENUS)

        def factory(log: DecisionLog) -> StagedSkillsAgent:
            _ = log
            return StagedSkillsAgent(
                model=model,
                url=systemone_url,
                skills=cfg.skills,
                menus=track_b_menus,
                throw=bands.throw,
                near=bands.near,
                far=bands.far,
                health=cfg.health,
            )

        return factory

    raise ValueError(f"unsupported proxy agent {agent_name!r}")


def run_proxy_stage_trial(
    *,
    env: ProxyEnv,
    cfg: MatchConfig,
    agent_name: str,
    agent_factory: AgentFactory,
    model: str | None,
    trial_index: int,
    seed: int,
    runs_dir: Path,
    max_steps: int = 5000,
) -> dict[str, Any]:
    """Play one proxy stage; return a JSON-serializable trial result (§5)."""
    trial_dir = runs_dir / f"trial_{trial_index:03d}"
    trial_dir.mkdir(parents=True, exist_ok=True)
    log = DecisionLog(
        agent=agent_name,
        model=model,
        config_hash=cfg.config_hash(),
        runs_dir=trial_dir,
        filename="decisions.jsonl",
        extra={"trial": trial_index, "seed": seed, "env": "proxy"},
    )
    agent = agent_factory(log)

    intent_counts: Counter[str] = Counter()
    category_counts: Counter[str] = Counter()
    special_macro_counts: Counter[str] = Counter()
    decision_latencies_ms: list[float] = []
    decisions = 0
    steps = 0
    skill = "walk_in"

    t0 = time.perf_counter()
    obs, info = env.reset(seed=seed)

    try:
        while steps < max_steps:
            round_live = bool(obs.get("round_active", True))
            needs_decision = bool(info.get("p1_needs_decision", True))
            conf = None
            state_text = None
            err = None

            if not round_live:
                skill = "walk_in"
            elif needs_decision:
                t_dec = time.perf_counter()
                if hasattr(agent, "act"):
                    try:
                        skill = agent.act(obs, step=steps)
                    except TypeError:
                        skill = agent.act(obs)
                else:
                    skill = agent(obs)
                decision_latencies_ms.append(
                    (time.perf_counter() - t_dec) * 1000.0
                )
                decisions += 1
                intent_counts[str(skill)] += 1
                if str(skill) in SPECIAL_SKILLS:
                    special_macro_counts[str(skill)] += 1
                conf = getattr(agent, "last_confidence", None)
                state_text = getattr(agent, "last_state", None)
                err = getattr(agent, "last_error", None)
                category = getattr(agent, "last_category", None)
                menu = getattr(agent, "last_menu", None)
                if category is not None:
                    category_counts[str(category)] += 1
                if skill not in cfg.skills:
                    raise RuntimeError(
                        f"agent returned skill {skill!r} outside V={cfg.skills}"
                    )
                extra: dict[str, Any] = {"trial": trial_index}
                if category is not None:
                    extra["category"] = category
                if menu is not None:
                    extra["menu"] = list(menu)
                log.decision(
                    step=steps,
                    skill=str(skill),
                    obs=obs,
                    confidence=conf,
                    state_text=state_text,
                    error=err,
                    extra=extra,
                )

            action = skill_to_action(skill, cfg.skills)
            obs, _reward, terminated, truncated, info = env.step(action)
            steps += 1
            if terminated or truncated:
                break

        elapsed_s = time.perf_counter() - t0
        winners = list(info.get("round_winners") or [])
        margins = list(info.get("round_margins") or [])
        own_wins = int(obs["own_wins"])
        opp_wins = int(obs["opp_wins"])
        stage_result = (
            "win"
            if own_wins >= 2
            else "loss"
            if opp_wins >= 2
            else "incomplete"
        )
        final_own, final_opp = env.last_live_health
        special_attempts = int(sum(special_macro_counts.values()))

        result: dict[str, Any] = {
            "trial": trial_index,
            "seed": seed,
            "agent": agent_name,
            "model": model,
            "env": "proxy",
            "stage_result": stage_result,
            "own_wins": own_wins,
            "opp_wins": opp_wins,
            "round_winners": winners,
            "round_margins": margins,
            "mean_round_margin": (
                float(sum(margins) / len(margins)) if margins else None
            ),
            "final_own_health": int(final_own),
            "final_opp_health": int(final_opp),
            "final_health_margin": int(final_own) - int(final_opp),
            "steps": steps,
            "decisions": decisions,
            "elapsed_s": round(elapsed_s, 3),
            "intent_counts": dict(intent_counts),
            "category_counts": dict(category_counts),
            "special_macro_counts": dict(special_macro_counts),
            "special_attempts": special_attempts,
            "special_successes": None,  # proxy has no hitbox success RAM
            "decision_latencies_ms": [round(x, 3) for x in decision_latencies_ms],
            "mean_decision_latency_ms": (
                float(sum(decision_latencies_ms) / len(decision_latencies_ms))
                if decision_latencies_ms
                else None
            ),
            "decision_log": str(log.path),
            "terminated": bool(terminated),
            "truncated": bool(truncated),
        }
        log.write({"event": "trial_summary", **result})
        log.finish(
            steps,
            decisions,
            {
                "round_winners": winners,
                "round_margins": margins,
                "own_wins": own_wins,
                "opp_wins": opp_wins,
                "special_attempts": special_attempts,
            },
        )
        return result
    finally:
        if hasattr(agent, "close"):
            agent.close()
        log.close()

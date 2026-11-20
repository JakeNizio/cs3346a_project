"""Run one SFIII stage episode for eval and collect stats + decision log."""

from __future__ import annotations

import time
from collections import Counter
from pathlib import Path
from typing import Any, Callable

import numpy as np

from eval.exchange_tracker import ExchangeTracker
from executor.executor import IntentExecutor
from logging_util import DecisionLog
from sfiii_agent_env import MatchConfig, SFIIIEnv


AgentFactory = Callable[[DecisionLog], Any]


def _band(state_text: str | None, key: str) -> str:
    if not state_text:
        return "?"
    prefix = f"{key}="
    for part in state_text.split("; "):
        if part.startswith(prefix):
            return part[len(prefix) :] or "?"
    return "?"


def run_stage_trial(
    *,
    env: SFIIIEnv,
    cfg: MatchConfig,
    agent_name: str,
    agent_factory: AgentFactory,
    model: str | None,
    trial_index: int,
    seed: int,
    runs_dir: Path,
    save_exchanges: bool = True,
) -> dict[str, Any]:
    """Play one stage; return a JSON-serializable trial result dict."""
    trial_dir = runs_dir / f"trial_{trial_index:03d}"
    trial_dir.mkdir(parents=True, exist_ok=True)
    log = DecisionLog(
        agent=agent_name,
        model=model,
        config_hash=cfg.config_hash(),
        runs_dir=trial_dir,
        filename="decisions.jsonl",
        extra={"trial": trial_index, "seed": seed},
    )
    agent = agent_factory(log)
    executor = IntentExecutor(hold_k=cfg.intent_hold_k)
    tracker = ExchangeTracker()

    intent_counts: Counter[str] = Counter()
    intent_by_range: Counter[str] = Counter()
    stance_counts: Counter[str] = Counter()
    override_counts: Counter[str] = Counter()
    special_macro_counts: Counter[str] = Counter()
    attack_macro_counts: Counter[str] = Counter()
    confidences: list[float] = []
    decision_latencies_ms: list[float] = []
    decisions = 0
    steps = 0
    macros = 0

    t0 = time.perf_counter()
    obs, info = env.reset(seed=seed)
    opp_character = str(obs.get("opp_character", info.get("opp_character", "?")))

    try:
        while True:
            live = int(obs["own_health"]) >= 0 and int(obs["opp_health"]) >= 0
            if not live:
                action = np.array([0, 0], dtype=np.int64)
            else:
                if executor.empty():
                    t_dec = time.perf_counter()
                    if hasattr(agent, "act"):
                        # Macro agent takes step=; heuristic is a function.
                        try:
                            intent = agent.act(obs, step=steps)
                        except TypeError:
                            intent = agent.act(obs)
                    else:
                        intent = agent(obs)
                    decision_latencies_ms.append(
                        (time.perf_counter() - t_dec) * 1000.0
                    )
                    decisions += 1
                    intent_counts[str(intent)] += 1
                    rng = _band(getattr(agent, "last_state", None), "range")
                    intent_by_range[f"{rng}|{intent}"] += 1

                    override = getattr(agent, "last_override", None)
                    stance = None
                    patch = getattr(agent, "patch", None)
                    if patch is not None:
                        stance = getattr(patch, "stance", None)
                        if stance:
                            stance_counts[str(stance)] += 1
                    if override:
                        override_counts[str(override)] += 1
                    conf = getattr(agent, "last_confidence", None)
                    if conf is not None:
                        confidences.append(float(conf))
                    macros = int(getattr(agent, "macro_count", macros))

                    if intent == "special" and hasattr(env, "note_special_attempt"):
                        env.note_special_attempt()

                    special_macro = getattr(agent, "last_special_macro", None)
                    attack_macro = getattr(agent, "last_attack_macro", None)
                    if intent == "special" and special_macro:
                        special_macro_counts[str(special_macro)] += 1
                    if intent == "attack" and attack_macro:
                        attack_macro_counts[str(attack_macro)] += 1
                    move_label = None
                    if intent == "special" and special_macro:
                        move_label = str(special_macro)
                    elif intent == "attack" and attack_macro:
                        move_label = str(attack_macro)
                    closed = tracker.begin_intent(
                        step=steps,
                        intent=str(intent),
                        obs=obs,
                        override=override,
                        stance=stance,
                        move=move_label,
                    )
                    if closed is not None and log is not None:
                        log.write(
                            {"event": "exchange", **closed.to_dict()}
                        )

                    executor.enqueue(
                        intent,
                        int(obs["own_side"]),
                        special_macro=special_macro,
                        attack_macro=attack_macro,
                    )
                    log.decision(
                        step=steps,
                        intent=str(intent),
                        obs=obs,
                        confidence=conf,
                        state_text=getattr(agent, "last_state", None),
                        error=getattr(agent, "last_error", None),
                        extra={
                            "stance": stance,
                            "opponent_label": getattr(patch, "opponent", None)
                            if patch is not None
                            else None,
                            "macro_count": macros,
                            "macro_reason": getattr(patch, "reason_short", None)
                            if patch is not None
                            else None,
                            "override": override,
                            "special_macro": special_macro
                            if intent == "special"
                            else None,
                            "attack_macro": attack_macro
                            if intent == "attack"
                            else None,
                            "trial": trial_index,
                        },
                    )
                action = executor.pop()

            obs, reward, terminated, truncated, info = env.step(action)
            steps += 1

            if info.get("round_done"):
                closed = tracker.close(obs)
                if closed is not None:
                    log.write({"event": "exchange", **closed.to_dict()})
                tracker.reset_round()
                log.round_done(steps, info)
                executor.clear()
                if hasattr(agent, "reset_round"):
                    agent.reset_round()

            if terminated or truncated:
                closed = tracker.close(obs)
                if closed is not None:
                    log.write({"event": "exchange", **closed.to_dict()})
                break

        elapsed_s = time.perf_counter() - t0
        winners = list(info.get("round_winners") or [])
        margins = list(info.get("round_margins") or [])
        own_wins = sum(1 for w in winners if w == "own")
        opp_wins = sum(1 for w in winners if w == "opp")
        stage_result = (
            "win"
            if own_wins >= 2
            else "loss"
            if opp_wins >= 2
            else "incomplete"
        )
        final_own, final_opp = env.last_live_health
        exch = tracker.totals.summary()
        override_total = sum(override_counts.values())
        override_rate = (
            override_total / decisions if decisions else None
        )

        result: dict[str, Any] = {
            "trial": trial_index,
            "seed": seed,
            "agent": agent_name,
            "model": model,
            "opp_character": opp_character,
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
            "macros": macros,
            "elapsed_s": round(elapsed_s, 3),
            "intent_counts": dict(intent_counts),
            "intent_counts_by_range": dict(intent_by_range),
            "stance_counts": dict(stance_counts),
            "override_counts": dict(override_counts),
            "special_macro_counts": dict(special_macro_counts),
            "attack_macro_counts": dict(attack_macro_counts),
            "override_total": override_total,
            "override_rate": override_rate,
            "mean_confidence": (
                float(sum(confidences) / len(confidences))
                if confidences
                else None
            ),
            "mean_decision_latency_ms": (
                float(sum(decision_latencies_ms) / len(decision_latencies_ms))
                if decision_latencies_ms
                else None
            ),
            "special_attempts": info.get("special_attempts"),
            "special_successes": info.get("special_successes"),
            "exchanges": exch,
            "decision_log": str(log.path),
        }
        if save_exchanges:
            result["exchange_events"] = [
                e.to_dict() for e in tracker.totals.events
            ]

        log.write(
            {
                "event": "trial_summary",
                **{k: v for k, v in result.items() if k != "exchange_events"},
            }
        )
        log.finish(steps, decisions, info)
        return result
    finally:
        if hasattr(agent, "close"):
            agent.close()
        log.close()

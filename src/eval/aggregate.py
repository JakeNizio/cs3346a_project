"""Aggregate per-trial eval results into JSON (plan §5 metric schema)."""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

from eval.metrics import (
    mean_ci,
    median_iqr,
    specials_from_intent_counts,
    wilson_ci,
)


def _mean(xs: list[float]) -> float | None:
    return float(sum(xs) / len(xs)) if xs else None


def _std(xs: list[float]) -> float | None:
    if len(xs) < 2:
        return 0.0 if xs else None
    m = sum(xs) / len(xs)
    return float(math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)))


def _exchanges(t: dict[str, Any]) -> dict[str, Any]:
    return t.get("exchanges") or {}


def aggregate_trials(trials: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(trials)
    wins = sum(1 for t in trials if t.get("stage_result") == "win")
    losses = sum(1 for t in trials if t.get("stage_result") == "loss")
    incomplete = n - wins - losses

    margins = [
        float(t["mean_round_margin"])
        for t in trials
        if t.get("mean_round_margin") is not None
    ]
    final_margins = [
        float(t["final_health_margin"])
        for t in trials
        if t.get("final_health_margin") is not None
    ]
    final_own = [
        float(t["final_own_health"])
        for t in trials
        if t.get("final_own_health") is not None
    ]
    final_opp = [
        float(t["final_opp_health"])
        for t in trials
        if t.get("final_opp_health") is not None
    ]

    dmg_dealt = [
        float(_exchanges(t).get("damage_dealt", 0))
        for t in trials
        if t.get("exchanges") is not None
    ]
    dmg_taken = [
        float(_exchanges(t).get("damage_taken", 0))
        for t in trials
        if t.get("exchanges") is not None
    ]
    hit_s = [int(_exchanges(t).get("hit_success", 0)) for t in trials if t.get("exchanges")]
    hit_f = [int(_exchanges(t).get("hit_fail", 0)) for t in trials if t.get("exchanges")]
    blk_s = [int(_exchanges(t).get("block_success", 0)) for t in trials if t.get("exchanges")]
    blk_f = [int(_exchanges(t).get("block_fail", 0)) for t in trials if t.get("exchanges")]
    punished = [
        int(_exchanges(t).get("punished_whiffs", 0)) for t in trials if t.get("exchanges")
    ]
    override_rates = [
        float(t["override_rate"] or 0.0)
        for t in trials
        if "override_rate" in t
    ]

    # Prefer per-decision latency lists when present (proxy); else trial means.
    all_latencies: list[float] = []
    for t in trials:
        raw = t.get("decision_latencies_ms")
        if isinstance(raw, list) and raw:
            all_latencies.extend(float(x) for x in raw)
        elif t.get("mean_decision_latency_ms") is not None:
            all_latencies.append(float(t["mean_decision_latency_ms"]))

    confs = [
        float(t["mean_confidence"])
        for t in trials
        if t.get("mean_confidence") is not None
    ]

    intent_tot: Counter[str] = Counter()
    category_tot: Counter[str] = Counter()
    intent_by_range_tot: Counter[str] = Counter()
    stance_tot: Counter[str] = Counter()
    override_tot: Counter[str] = Counter()
    special_macro_tot: Counter[str] = Counter()
    attack_macro_tot: Counter[str] = Counter()
    by_opp: dict[str, dict[str, Any]] = {}
    for t in trials:
        intent_tot.update(t.get("intent_counts") or {})
        category_tot.update(t.get("category_counts") or {})
        intent_by_range_tot.update(t.get("intent_counts_by_range") or {})
        stance_tot.update(t.get("stance_counts") or {})
        override_tot.update(t.get("override_counts") or {})
        special_macro_tot.update(t.get("special_macro_counts") or {})
        attack_macro_tot.update(t.get("attack_macro_counts") or {})
        opp = str(t.get("opp_character") or "?")
        bucket = by_opp.setdefault(
            opp,
            {
                "n": 0,
                "wins": 0,
                "losses": 0,
                "net_damage_sum": 0.0,
                "trials": [],
            },
        )
        bucket["n"] += 1
        result = t.get("stage_result")
        if result == "win":
            bucket["wins"] += 1
        elif result == "loss":
            bucket["losses"] += 1
        net = float(_exchanges(t).get("net_damage") or 0.0)
        bucket["net_damage_sum"] += net
        bucket["trials"].append(
            {
                "trial": t.get("trial"),
                "stage_result": result,
                "net_damage": net,
                "final_health_margin": t.get("final_health_margin"),
            }
        )
    for bucket in by_opp.values():
        bn = bucket["n"]
        bucket["mean_net_damage"] = (
            bucket["net_damage_sum"] / bn if bn else None
        )
        del bucket["net_damage_sum"]

    hit_attempts = sum(hit_s) + sum(hit_f)
    block_attempts = sum(blk_s) + sum(blk_f)

    by_intent_tot: dict[str, dict[str, Any]] = {}
    for t in trials:
        for intent, row in _exchanges(t).get("by_intent", {}).items():
            bucket = by_intent_tot.setdefault(
                intent,
                {
                    "move": row.get("move", intent),
                    "hit_success": 0,
                    "hit_fail": 0,
                    "punished_whiffs": 0,
                    "damage_dealt": 0,
                },
            )
            bucket["hit_success"] += int(row.get("hit_success", 0))
            bucket["hit_fail"] += int(row.get("hit_fail", 0))
            bucket["punished_whiffs"] += int(row.get("punished_whiffs", 0))
            bucket["damage_dealt"] += int(row.get("damage_dealt", 0))
    for intent, bucket in by_intent_tot.items():
        attempts = bucket["hit_success"] + bucket["hit_fail"]
        bucket["hit_attempts"] = attempts
        bucket["hit_rate"] = (
            bucket["hit_success"] / attempts if attempts else None
        )

    specials = specials_from_intent_counts(dict(intent_tot))
    specials["attempts_total"] = sum(
        int(t.get("special_attempts") or 0) for t in trials
    )
    specials["successes_total"] = sum(
        int(t.get("special_successes") or 0)
        for t in trials
        if t.get("special_successes") is not None
    )

    win_wilson = wilson_ci(wins, n)
    hp_margin_ci = mean_ci(final_margins)
    latency = median_iqr(all_latencies)

    return {
        "n_trials": n,
        "n_stages": n,
        "wins": wins,
        "losses": losses,
        "incomplete": incomplete,
        "win_rate": wins / n if n else None,
        "win_rate_wilson_95": win_wilson,
        "mean_round_margin": _mean(margins),
        "std_round_margin": _std(margins),
        "mean_final_health_margin": _mean(final_margins),
        "std_final_health_margin": _std(final_margins),
        "hp_margin_95": hp_margin_ci,
        "mean_final_own_health": _mean(final_own),
        "mean_final_opp_health": _mean(final_opp),
        "mean_damage_dealt": _mean(dmg_dealt) if dmg_dealt else None,
        "mean_damage_taken": _mean(dmg_taken) if dmg_taken else None,
        "mean_net_damage": (
            _mean([d - t for d, t in zip(dmg_dealt, dmg_taken, strict=True)])
            if dmg_dealt
            else None
        ),
        "hit_success_total": sum(hit_s),
        "hit_fail_total": sum(hit_f),
        "hit_attempts_total": hit_attempts,
        "hit_rate": (sum(hit_s) / hit_attempts) if hit_attempts else None,
        "hit_by_intent": by_intent_tot,
        "block_success_total": sum(blk_s),
        "block_fail_total": sum(blk_f),
        "block_attempts_total": block_attempts,
        "block_rate": (sum(blk_s) / block_attempts) if block_attempts else None,
        "punished_whiffs_total": sum(punished),
        "mean_override_rate": _mean(override_rates) if override_rates else None,
        "std_override_rate": _std(override_rates) if override_rates else None,
        "mean_decision_latency_ms": _mean(all_latencies),
        "latency_median_iqr_ms": latency,
        "mean_confidence": _mean(confs),
        "intent_counts": dict(intent_tot),
        "intent_counts_total": dict(intent_tot),
        "category_counts": dict(category_tot),
        "category_counts_total": dict(category_tot),
        "intent_counts_by_range_total": dict(intent_by_range_tot),
        "stance_counts_total": dict(stance_tot),
        "override_counts_total": dict(override_tot),
        "specials": specials,
        "special_macro_counts_total": dict(special_macro_tot),
        "attack_macro_counts_total": dict(attack_macro_tot),
        "opp_characters": dict(
            Counter(str(t.get("opp_character") or "?") for t in trials)
        ),
        "by_opp": by_opp,
    }


def write_outputs(
    *,
    out_dir: Path,
    trials: list[dict[str, Any]],
    summary: dict[str, Any],
    meta: dict[str, Any],
) -> dict[str, Path]:
    """Write JSON only: trials.jsonl + summary.json (meta + summary + trials)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}

    slim_trials = [
        {k: v for k, v in t.items() if k != "exchange_events"} for t in trials
    ]

    trials_path = out_dir / "trials.jsonl"
    with trials_path.open("w", encoding="utf-8") as fp:
        for t in slim_trials:
            fp.write(json.dumps(t, default=str) + "\n")
    paths["trials_jsonl"] = trials_path

    summary_path = out_dir / "summary.json"
    summary_path.write_text(
        json.dumps(
            {"meta": meta, "summary": summary, "trials": slim_trials},
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )
    paths["summary_json"] = summary_path
    return paths

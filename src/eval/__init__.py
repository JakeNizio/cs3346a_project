"""Eval helpers. Heavy imports (trial_runner → MAME macros) stay lazy."""

from __future__ import annotations

from typing import Any

from eval.paths import (
    EVAL_RUNS,
    RESULTS_ROOT,
    TUNING_LOGS,
    TUNING_ROOT,
    TUNING_RUNS,
)

__all__ = [
    "EVAL_RUNS",
    "ExchangeTracker",
    "ExchangeTotals",
    "RESULTS_ROOT",
    "TUNING_LOGS",
    "TUNING_ROOT",
    "TUNING_RUNS",
    "aggregate_trials",
    "run_proxy_stage_trial",
    "run_stage_trial",
    "write_outputs",
]


def __getattr__(name: str) -> Any:
    if name in ("aggregate_trials", "write_outputs"):
        from eval.aggregate import aggregate_trials, write_outputs

        return {
            "aggregate_trials": aggregate_trials,
            "write_outputs": write_outputs,
        }[name]
    if name in ("ExchangeTracker", "ExchangeTotals"):
        from eval.exchange_tracker import ExchangeTracker, ExchangeTotals

        return {
            "ExchangeTracker": ExchangeTracker,
            "ExchangeTotals": ExchangeTotals,
        }[name]
    if name == "run_stage_trial":
        from eval.trial_runner import run_stage_trial

        return run_stage_trial
    if name == "run_proxy_stage_trial":
        from eval.proxy_trial import run_proxy_stage_trial

        return run_proxy_stage_trial
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

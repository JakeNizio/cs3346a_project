"""Canonical paths for eval artifacts (trial JSON + decision logs)."""

from __future__ import annotations

from pathlib import Path

# Repo-relative defaults. Eval harness and DecisionLog should use these.
RESULTS_ROOT = Path("results")
EVAL_RUNS = RESULTS_ROOT / "runs"
EXPERIMENT_FIXTURES = Path("experiments") / "fixtures"

# Back-compat aliases for transitional imports (craft Tuning/ removed).
TUNING_ROOT = RESULTS_ROOT
TUNING_RUNS = EVAL_RUNS
TUNING_LOGS = RESULTS_ROOT / "logs"

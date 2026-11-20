"""Intent types always importable; IntentExecutor pulls button macros."""

from __future__ import annotations

from typing import Any

from executor.intents import INTENTS, Intent

__all__ = ["IntentExecutor", "Intent", "INTENTS"]


def __getattr__(name: str) -> Any:
    if name == "IntentExecutor":
        from executor.executor import IntentExecutor

        return IntentExecutor
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

"""Skill/intent types always importable; executors pull button macros lazily."""

from __future__ import annotations

from typing import Any

from executor.intents import INTENTS, Intent

__all__ = ["IntentExecutor", "SkillExecutor", "Intent", "INTENTS", "skill_plan"]


def __getattr__(name: str) -> Any:
    if name == "IntentExecutor":
        from executor.executor import IntentExecutor

        return IntentExecutor
    if name == "SkillExecutor":
        from executor.skills import SkillExecutor

        return SkillExecutor
    if name == "skill_plan":
        from executor.skills import skill_plan

        return skill_plan
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

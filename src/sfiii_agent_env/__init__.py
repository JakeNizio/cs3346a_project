"""SFIII env package. MatchConfig is always importable; SFIIIEnv needs mametoolkit."""

from __future__ import annotations

from typing import Any

from sfiii_agent_env.config import MatchConfig

__all__ = ["MatchConfig", "SFIIIEnv"]


def __getattr__(name: str) -> Any:
    if name == "SFIIIEnv":
        from sfiii_agent_env.env import SFIIIEnv

        return SFIIIEnv
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

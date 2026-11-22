#!/usr/bin/env python3
"""Headless proxy-profile smoke (no ROM).

Imports graded packages and constructs ProxyEnv (US4). Full stage:
``uv run python scripts/run_episode.py --env proxy --agent heuristic``.
"""

from __future__ import annotations

import importlib
import sys


def main() -> int:
    required = [
        "gymnasium",
        "numpy",
        "httpx",
        "agents.heuristic",
        "agents.system_one",
        "contracts",
        "executor.intents",
        "eval.paths",
        "logging_util.decision_log",
        "proxy_env",
        "sfiii_agent_env.config",
    ]
    for name in required:
        importlib.import_module(name)
        print(f"ok import {name}", flush=True)

    from proxy_env import ProxyEnv

    env = ProxyEnv()
    obs, info = env.reset(seed=0)
    assert "own_health" in obs and obs["own_health"] == 160
    assert "k_p2" in info
    env.close()
    print("ok ProxyEnv reset seed=0", flush=True)

    # Graded proxy path must not require mametoolkit
    try:
        importlib.import_module("MAMEToolkit")
        print("note: MAMEToolkit present (optional)", flush=True)
    except ImportError:
        print("ok: MAMEToolkit absent (proxy-only install)", flush=True)

    print("proxy_smoke: headless ProxyEnv OK (no ROM).", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

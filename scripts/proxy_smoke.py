#!/usr/bin/env python3
"""Headless proxy-profile smoke (no ROM).

Until US4 lands ProxyEnv, this verifies the slim image can import graded
packages and that SFIII_ROMS is not required.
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

    # Graded proxy path must not require mametoolkit
    try:
        importlib.import_module("MAMEToolkit")
        print("note: MAMEToolkit present (optional)", flush=True)
    except ImportError:
        print("ok: MAMEToolkit absent (proxy-only install)", flush=True)

    print(
        "proxy_smoke: headless imports OK (no ROM). "
        "Full ProxyEnv episode lands in US4.",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

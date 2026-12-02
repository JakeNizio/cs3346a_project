#!/usr/bin/env python3
"""Eval harness CLI — protocol metrics, refuses ambiguous runs (US6).

Writes trial JSONL + aggregate summary JSON (plan §5 schema).

Examples:
  uv run python scripts/run_eval.py --track A --env proxy \\
      --config configs/track_a.toml --agent heuristic --n 2 --dry-run
  uv run python scripts/run_eval.py --track A --env proxy \\
      --config configs/track_a.toml --agent heuristic --seeds 0,1 --n 2
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "track_a.toml"

CRAFT_AGENTS = frozenset({"atomic_macro", "macro_micro", "memory"})
TRACK_A_AGENTS = frozenset({"heuristic", "system_one"})
TRACK_B_AGENTS = frozenset({"staged_skills"})

# Hold-out band locked in plan §4 / track_a.toml — refuse in improve/dev unless --hold-out.
HOLD_OUT_START = 1000
HOLD_OUT_END = 1049  # inclusive; hold_out_n=50


def _parse_seeds(spec: str | None) -> list[int] | None:
    """Parse ``0,1,2`` or ``0-4`` or ``0-2,10,20-21`` into an ordered seed list."""
    if spec is None or not str(spec).strip():
        return None
    out: list[int] = []
    for part in str(spec).split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
            if end < start:
                raise ValueError(f"seed range {part!r} has end < start")
            out.extend(range(start, end + 1))
        else:
            out.append(int(part))
    # preserve order, drop dupes
    seen: set[int] = set()
    uniq: list[int] = []
    for s in out:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    return uniq


def _git_commit(repo: Path) -> str | None:
    try:
        return (
            subprocess.check_output(
                ["git", "rev-parse", "HEAD"],
                cwd=repo,
                stderr=subprocess.DEVNULL,
                text=True,
            ).strip()
            or None
        )
    except (OSError, subprocess.CalledProcessError):
        return None


def _range_threshold_id(cfg: Any, env: str) -> str:
    bands = cfg.ranges_proxy if env == "proxy" else cfg.ranges_mame
    return f"{env}:throw={bands.throw},near={bands.near},far={bands.far}"


def _infer_track_from_config(path: Path) -> str | None:
    name = path.name.lower()
    if "track_a" in name or name == "track_a.toml":
        return "A"
    if "track_b" in name or name == "track_b.toml":
        return "B"
    return None


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--track", choices=("A", "B"), required=True)
    p.add_argument("--env", choices=("proxy", "mame"), required=True)
    p.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    p.add_argument(
        "--seeds",
        default=None,
        help="Comma list and/or inclusive ranges, e.g. 0-4 or 1000-1049",
    )
    p.add_argument(
        "-n",
        "--n",
        type=int,
        default=None,
        help="Number of stages (default: len(seeds) or 1)",
    )
    p.add_argument(
        "--agent",
        choices=("heuristic", "system_one", "staged_skills"),
        required=True,
    )
    p.add_argument(
        "--model",
        default=None,
        help="Ollama model tag (default: config [model].name or $SFIII_MODEL)",
    )
    p.add_argument(
        "--systemone-url",
        default=None,
        help="Ollama System One URL (default: $SFIII_SYSTEMONE_URL)",
    )
    p.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output dir (default: results/runs/eval_<stamp>_...)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Print plan (N, seeds, agent) without executing",
    )
    p.add_argument(
        "--hold-out",
        action="store_true",
        help=(
            "Allow hold-out seeds 1000–1049 (US9). Default improve/dev mode "
            "refuses that band so US8b cannot contaminate scored eval."
        ),
    )
    p.add_argument("--max-steps", type=int, default=5000)
    return p.parse_args(argv)


def _hold_out_seeds_in(seeds: list[int]) -> list[int]:
    """Return seeds that fall in the locked hold-out band 1000–1049."""
    return [s for s in seeds if HOLD_OUT_START <= s <= HOLD_OUT_END]


def _resolve_plan(args: argparse.Namespace, cfg: Any) -> dict[str, Any]:
    """Resolve seeds/N and refuse ambiguous / illegal combinations."""
    if args.agent in CRAFT_AGENTS:
        raise SystemExit(
            f"error: craft agent {args.agent!r} is not allowed in graded runtime"
        )

    cfg_track = _infer_track_from_config(Path(args.config))
    if cfg_track is not None and cfg_track != args.track:
        raise SystemExit(
            f"error: ambiguous track — --track {args.track} but config "
            f"{args.config} looks like Track {cfg_track}"
        )

    if args.track == "A" and args.agent not in TRACK_A_AGENTS:
        raise SystemExit(
            f"error: Track A agents are {sorted(TRACK_A_AGENTS)}; got {args.agent!r}"
        )
    if args.track == "B":
        if args.agent not in TRACK_B_AGENTS:
            raise SystemExit(
                f"error: Track B agent must be one of {sorted(TRACK_B_AGENTS)}; "
                f"got {args.agent!r}"
            )

    if args.env == "mame" and not args.dry_run:
        raise SystemExit(
            "error: --env mame not wired in run_eval yet "
            "(use scripts/sfiii_eval_trials.py); proxy is the graded path"
        )

    if cfg.env != args.env and not args.dry_run:
        # Config documents a default env; CLI --env is authoritative when they differ
        # only if we allow override. Refuse silent mismatch.
        raise SystemExit(
            f"error: ambiguous env — --env {args.env} but config match.env="
            f"{cfg.env!r} (align them or pass a matching config)"
        )

    seeds = _parse_seeds(args.seeds)
    if seeds is None:
        if args.n is None:
            raise SystemExit(
                "error: ambiguous run — pass --seeds and/or --n "
                "(no silent default N for scored eval)"
            )
        if args.n < 1:
            raise SystemExit("error: --n must be >= 1")
        start = int(cfg.seed_dev_start)
        seeds = list(range(start, start + args.n))
    else:
        if args.n is not None:
            if args.n < 1:
                raise SystemExit("error: --n must be >= 1")
            if args.n > len(seeds):
                raise SystemExit(
                    f"error: ambiguous — --n {args.n} > len(seeds)={len(seeds)}"
                )
            seeds = seeds[: args.n]
        # else: use full seed list

    # US8a: improve/dev mode must not use hold-out seeds unless --hold-out.
    contaminated = _hold_out_seeds_in(seeds)
    if contaminated and not args.hold_out:
        preview = contaminated[:5]
        more = "" if len(contaminated) <= 5 else f" (+{len(contaminated) - 5} more)"
        raise SystemExit(
            "error: hold-out seeds "
            f"{HOLD_OUT_START}–{HOLD_OUT_END} are reserved for US9 scored eval; "
            f"got {preview}{more}. Use --hold-out explicitly, or stay on "
            f"dev seeds {cfg.seed_dev_start}–{cfg.seed_dev_end} "
            "(see experiments/hypotheses.md)."
        )

    model = args.model or os.environ.get("SFIII_MODEL") or cfg.model
    if args.agent == "heuristic":
        model_out = None
    else:
        model_out = model

    return {
        "track": args.track,
        "env": args.env,
        "config": str(args.config),
        "agent": args.agent,
        "model": model_out,
        "n": len(seeds),
        "seeds": seeds,
        "hold_out": bool(args.hold_out),
        "config_hash": cfg.config_hash(),
        "range_threshold_id": _range_threshold_id(cfg, args.env),
        "intent_hold_k": cfg.intent_hold_k,
        "skills": list(cfg.skills),
    }


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    config_path = Path(args.config)
    if not config_path.is_file():
        print(f"error: config not found: {config_path}", file=sys.stderr)
        return 2

    from contracts.config import load_match_config

    cfg = load_match_config(config_path)
    try:
        plan = _resolve_plan(args, cfg)
    except SystemExit as e:
        print(str(e), file=sys.stderr)
        return 2

    git_commit = _git_commit(REPO_ROOT)
    plan["git_commit"] = git_commit

    print("======== EVAL PLAN ========", flush=True)
    print(json.dumps(plan, indent=2), flush=True)

    if args.dry_run:
        print("dry-run: not executing", flush=True)
        return 0

    from contracts.config import load_track_b_menus
    from eval.aggregate import aggregate_trials, write_outputs
    from eval.paths import EVAL_RUNS
    from eval.proxy_trial import make_proxy_agent_factory, run_proxy_stage_trial
    from proxy_env import ProxyEnv

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = (
        Path(args.out)
        if args.out
        else EVAL_RUNS / f"eval_{stamp}_{args.track}_{args.agent}"
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    menus = None
    if args.agent == "staged_skills":
        menus = load_track_b_menus(config_path, skills=cfg.skills)

    meta = {
        "stamp": stamp,
        "track": plan["track"],
        "env": plan["env"],
        "agent": plan["agent"],
        "model": plan["model"],
        "n_stages": plan["n"],
        "seeds": plan["seeds"],
        "config": plan["config"],
        "config_hash": plan["config_hash"],
        "git_commit": git_commit,
        "range_threshold_id": plan["range_threshold_id"],
        "intent_hold_k": plan["intent_hold_k"],
        "skills": plan["skills"],
        "out_dir": str(out_dir),
    }
    if menus is not None:
        meta["menus"] = {k: list(v) for k, v in menus.items()}

    factory = make_proxy_agent_factory(
        agent_name=args.agent,
        cfg=cfg,
        model=plan["model"],
        systemone_url=args.systemone_url,
        menus=menus,
    )
    env = ProxyEnv(cfg)
    trials: list[dict[str, Any]] = []
    try:
        for i, seed in enumerate(plan["seeds"]):
            print(
                f"\n=== trial {i + 1}/{plan['n']} seed={seed} ===",
                flush=True,
            )
            result = run_proxy_stage_trial(
                env=env,
                cfg=cfg,
                agent_name=args.agent,
                agent_factory=factory,
                model=plan["model"],
                trial_index=i,
                seed=seed,
                runs_dir=out_dir,
                max_steps=args.max_steps,
            )
            trials.append(result)
            print(
                f"trial {i} done result={result['stage_result']} "
                f"wins={result['own_wins']}-{result['opp_wins']} "
                f"margin={result['final_health_margin']} "
                f"decisions={result['decisions']}",
                flush=True,
            )
    finally:
        env.close()

    summary = aggregate_trials(trials)
    # Ensure AC fields sit at a stable place in the written aggregate.
    summary.setdefault("intent_counts", summary.get("intent_counts_total", {}))
    paths = write_outputs(
        out_dir=out_dir, trials=trials, summary=summary, meta=meta
    )

    print("\n======== EVAL SUMMARY ========", flush=True)
    print(
        json.dumps(
            {
                "win_rate": summary.get("win_rate"),
                "win_rate_wilson_95": summary.get("win_rate_wilson_95"),
                "hp_margin_95": summary.get("hp_margin_95"),
                "latency_median_iqr_ms": summary.get("latency_median_iqr_ms"),
                "specials": summary.get("specials"),
                "intent_counts": summary.get("intent_counts"),
                "category_counts": summary.get("category_counts"),
                "config_hash": meta["config_hash"],
                "git_commit": meta["git_commit"],
            },
            indent=2,
            default=str,
        ),
        flush=True,
    )
    print(f"\nwrote {paths['summary_json']}", flush=True)
    print(f"wrote {paths['trials_jsonl']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

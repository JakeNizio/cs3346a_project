#!/usr/bin/env python3
"""Summarize a proxy eval run for US8b Phase 1 diagnose.

Reads gitignored ``results/runs/<dir>/`` (needs Shell ``required_permissions: ["all"]``
when invoked from the agent). Rebuilds skill×range from trial decisions — summary
``intent_counts_by_range_*`` is often empty.

Usage (repo root):
  uv run python .cursor/skills/us8b-improve/scripts/diagnose_run.py \\
    results/runs/h1_system_one_0_14
  uv run python .cursor/skills/us8b-improve/scripts/diagnose_run.py \\
    results/runs/h2_system_one_0_14 --compare results/runs/h0_heuristic_0_14
  uv run python .cursor/skills/us8b-improve/scripts/diagnose_run.py \\
    results/runs/h1_system_one_0_14 --focus block --trials
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

# v1 key=value and v3 NL ("You are at POINTBLANK range …").
RANGE_RE = re.compile(
    r"(?:range=(\w+)|You are at (POINTBLANK|THROW|NEAR|MID|FAR) range)"
)
FLAG_RE = re.compile(r"(hp_danger|score|opp_air)=(\w+)")
# Include legacy THROW so pre-H15 dumps still group; POINTBLANK is v2/v3.
BANDS = ("POINTBLANK", "THROW", "NEAR", "MID", "FAR")
WATCH_ZEROS = ("st_mp", "hadouken", "jump_in_jmk")


def _range_from_state(state_text: str) -> str:
    m = RANGE_RE.search(state_text or "")
    if not m:
        return "?"
    return m.group(1) or m.group(2) or "?"


def _flags_from_state(state_text: str) -> tuple[tuple[str, str], ...]:
    """Return (hp_danger, score, opp_air) pairs for focus contexts (v1 or v3)."""
    st = state_text or ""
    v1 = FLAG_RE.findall(st)
    if v1:
        return tuple(v1)
    # v3 NL → synthetic flags matching v1 names for compare readability
    if "low enough to be in danger" in st:
        danger = "YES"
    elif "not in the danger zone" in st:
        danger = "NO"
    else:
        danger = "?"
    if "behind on health" in st:
        score = "BEHIND"
    elif "ahead on health" in st:
        score = "AHEAD"
    elif "even on health" in st:
        score = "EVEN"
    else:
        score = "?"
    if "opponent is jumping" in st:
        air = "YES"
    elif "opponent is on the ground" in st:
        air = "NO"
    else:
        air = "?"
    return (
        ("hp_danger", danger),
        ("score", score),
        ("opp_air", air),
    )


def _load_summary(run_dir: Path) -> dict:
    path = run_dir / "summary.json"
    if not path.is_file():
        raise FileNotFoundError(f"missing summary.json under {run_dir}")
    data = json.loads(path.read_text())
    return data.get("summary") or data


def _iter_decisions(run_dir: Path):
    for trial in sorted(run_dir.glob("trial_*")):
        dec = trial / "decisions.jsonl"
        if not dec.is_file():
            continue
        for line in dec.open():
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("event") != "decision":
                continue
            yield row


def _skill_by_range(run_dir: Path) -> dict[str, Counter[str]]:
    by: dict[str, Counter[str]] = defaultdict(Counter)
    for row in _iter_decisions(run_dir):
        skill = row.get("skill") or row.get("intent")
        if not skill:
            continue
        band = _range_from_state(row.get("state_text") or "")
        by[band][skill] += 1
    return by


def _fmt_counts(counts: Counter[str] | dict[str, int], *, limit: int | None = None) -> str:
    items = Counter(counts).most_common(limit)
    if not items:
        return "(empty)"
    return ", ".join(f"{k} {v}" for k, v in items)


def _collapse_notes(by_range: dict[str, Counter[str]], *, share: float = 0.85) -> list[str]:
    notes: list[str] = []
    for band in BANDS:
        c = by_range.get(band) or Counter()
        total = sum(c.values())
        if total < 5:
            continue
        skill, n = c.most_common(1)[0]
        frac = n / total
        if frac >= share:
            notes.append(f"{band}: {skill} {n}/{total} ({frac:.0%})")
    return notes


def _resolve_focus(focus: str | None, intents: dict[str, int]) -> str | None:
    """``none`` disables; bare/auto picks mix leader (prefer block if tied/lead)."""
    if focus is not None and focus.lower() in ("none", "-", "off"):
        return None
    if focus and focus.lower() not in ("auto",):
        return focus
    if not intents:
        return None
    ranked = Counter(intents).most_common()
    top_skill, top_n = ranked[0]
    total = sum(intents.values()) or 1
    # Auto: show focus when one skill dominates the mix (≥25%), or always if block leads.
    if top_skill == "block" or top_n / total >= 0.25:
        return top_skill
    return None


def _focus_section(run_dir: Path, skill: str) -> list[str]:
    by_band: Counter[str] = Counter()
    ctx: Counter[tuple] = Counter()
    n = 0
    for row in _iter_decisions(run_dir):
        if (row.get("skill") or row.get("intent")) != skill:
            continue
        n += 1
        st = row.get("state_text") or ""
        band = _range_from_state(st)
        by_band[band] += 1
        ctx[_flags_from_state(st)] += 1
    lines = [f"focus `{skill}` n={n}:"]
    if n == 0:
        lines.append("  (never chosen)")
        return lines
    lines.append(f"  by range: {_fmt_counts(by_band)}")
    lines.append("  top contexts (hp_danger, score, opp_air):")
    for flags, count in ctx.most_common(8):
        if flags:
            label = " ".join(f"{k}={v}" for k, v in flags)
        else:
            label = "(no flags parsed)"
        lines.append(f"    {count}: {label}")
    return lines


def _trials_section(run_dir: Path) -> list[str]:
    path = run_dir / "trials.jsonl"
    if not path.is_file():
        return ["trials: (no trials.jsonl)"]
    lines = ["trials: seed  result  HP_margin  top_intents"]
    for line in path.open():
        if not line.strip():
            continue
        row = json.loads(line)
        seed = row.get("seed", row.get("trial"))
        result = row.get("stage_result", "?")
        margin = row.get("final_health_margin", "?")
        top = _fmt_counts(Counter(row.get("intent_counts") or {}), limit=2)
        lines.append(f"  {seed:>4}  {result:<5}  {margin:>9}  {top}")
    return lines


def diagnose(
    run_dir: Path,
    *,
    focus: str | None = "auto",
    trials: bool = False,
) -> str:
    summary = _load_summary(run_dir)
    by_range = _skill_by_range(run_dir)
    wins = summary.get("wins")
    n = summary.get("n_trials") or summary.get("n_stages")
    wr = summary.get("win_rate")
    hp = summary.get("mean_final_health_margin")
    if hp is None:
        hp_block = summary.get("hp_margin_95") or {}
        hp = hp_block.get("mean")
    intents = summary.get("intent_counts") or summary.get("intent_counts_total") or {}
    specials = summary.get("specials") or {}
    by_skill = (specials.get("by_skill") if isinstance(specials, dict) else None) or {}
    lat = summary.get("latency_median_iqr_ms") or {}

    lines = [
        f"run: {run_dir}",
        f"WR: {wr} ({wins}/{n})" if wins is not None else f"WR: {wr}",
        f"HP mean: {hp}",
        f"latency median_ms: {lat.get('median')}",
        f"intent mix: {_fmt_counts(Counter(intents))}",
        f"specials: {_fmt_counts(Counter(by_skill))}",
        "skill × range:",
    ]
    for band in BANDS + ("?",):
        c = by_range.get(band) or Counter()
        if not c:
            continue
        lines.append(f"  {band} n={sum(c.values())}: {_fmt_counts(c)}")
    collapses = _collapse_notes(by_range)
    if collapses:
        lines.append("collapse (≥85% one skill): " + "; ".join(collapses))
    else:
        lines.append("collapse (≥85% one skill): none")
    zero_hint = [s for s in WATCH_ZEROS if intents.get(s, 0) == 0]
    if zero_hint:
        lines.append("zero counts (watched): " + ", ".join(zero_hint))

    resolved = _resolve_focus(focus, dict(intents))
    if resolved:
        lines.extend(_focus_section(run_dir, resolved))

    if trials:
        lines.extend(_trials_section(run_dir))

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="Eval out dir with summary.json + trial_*")
    parser.add_argument(
        "--compare",
        type=Path,
        default=None,
        help="Optional second run (e.g. h0_heuristic_0_14) printed after",
    )
    parser.add_argument(
        "--focus",
        default="auto",
        help="Skill for context dump (default: auto = mix leader / block if leads). "
        "Use a skill name, or none/- to skip.",
    )
    parser.add_argument(
        "--trials",
        action="store_true",
        help="Print per-trial seed / result / HP margin / top intents",
    )
    args = parser.parse_args()
    kwargs = {"focus": args.focus, "trials": args.trials}
    try:
        print(diagnose(args.run_dir.resolve(), **kwargs))
        if args.compare:
            print()
            print("--- compare ---")
            # Compare run: same flags, but skip trials by default noise — keep if requested
            print(diagnose(args.compare.resolve(), **kwargs))
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

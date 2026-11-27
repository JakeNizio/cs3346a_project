"""Pack a live eval run dir into a TA Path B fixture layout (US7/US9).

Live ``run_eval`` dumps look like::

    results/runs/<run>/
      summary.json
      trials.jsonl
      trial_000/decisions.jsonl
      trial_001/decisions.jsonl
      ...

Path B fixtures need::

    experiments/fixtures/<name>/
      decisions.jsonl   # all trials concatenated (run_start/decision/…)
      summary.json      # frozen {meta, summary, trials}

``pack_eval_run`` performs that reshape. Optional seed / trial caps keep the
committed TA fixture small while still allowing full-run packaging for audit.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

_TRIAL_DIR_RE = re.compile(r"^trial_(\d+)$")


def list_trial_decision_logs(run_dir: Path) -> list[tuple[int, Path]]:
    """Return ``(trial_index, decisions.jsonl)`` sorted by trial index."""
    run_dir = run_dir.resolve()
    if not run_dir.is_dir():
        raise FileNotFoundError(f"run dir not found: {run_dir}")
    found: list[tuple[int, Path]] = []
    for child in run_dir.iterdir():
        if not child.is_dir():
            continue
        m = _TRIAL_DIR_RE.match(child.name)
        if not m:
            continue
        decisions = child / "decisions.jsonl"
        if decisions.is_file():
            found.append((int(m.group(1)), decisions))
    if not found:
        raise FileNotFoundError(
            f"no trial_*/decisions.jsonl under {run_dir}"
        )
    found.sort(key=lambda t: t[0])
    return found


def is_eval_run_dir(path: Path) -> bool:
    """True if ``path`` looks like a live multi-trial eval dump."""
    path = path.resolve()
    if not path.is_dir():
        return False
    if not (path / "summary.json").is_file():
        return False
    try:
        list_trial_decision_logs(path)
    except FileNotFoundError:
        return False
    return True


def is_fixture_dir(path: Path) -> bool:
    """True if ``path`` is a classic Path B fixture (single decisions.jsonl)."""
    path = path.resolve()
    return path.is_dir() and (path / "decisions.jsonl").is_file()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as fp:
        for line_no, line in enumerate(fp, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                raise ValueError(f"{path}:{line_no}: invalid JSON") from e
            if not isinstance(row, dict):
                raise ValueError(f"{path}:{line_no}: expected JSON object")
            rows.append(row)
    return rows


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fp:
        for row in rows:
            fp.write(json.dumps(row, default=str) + "\n")


def _seed_from_trial_rows(rows: list[dict[str, Any]]) -> int | None:
    for row in rows:
        if row.get("event") == "run_start" and "seed" in row:
            return int(row["seed"])
    for row in rows:
        if row.get("event") == "trial_summary" and "seed" in row:
            return int(row["seed"])
    return None


def select_trial_logs(
    trial_logs: list[tuple[int, Path]],
    *,
    seeds: list[int] | None = None,
    max_trials: int | None = None,
) -> list[tuple[int, Path, int]]:
    """Filter trial logs; return ``(trial_index, path, seed)``.

    ``seeds`` keeps only those episode seeds (order follows ``seeds`` list).
    ``max_trials`` caps after seed filter (by ascending trial index).
    """
    enriched: list[tuple[int, Path, int]] = []
    for trial_index, path in trial_logs:
        rows = load_jsonl(path)
        seed = _seed_from_trial_rows(rows)
        if seed is None:
            raise ValueError(f"{path}: no seed in run_start/trial_summary")
        enriched.append((trial_index, path, seed))

    if seeds is not None:
        want = list(seeds)
        by_seed = {seed: (ti, p, seed) for ti, p, seed in enriched}
        missing = [s for s in want if s not in by_seed]
        if missing:
            raise ValueError(f"run missing seeds {missing}")
        selected = [by_seed[s] for s in want]
    else:
        selected = enriched

    if max_trials is not None:
        if max_trials < 1:
            raise ValueError("max_trials must be >= 1")
        selected = selected[:max_trials]
    return selected


def concat_decision_rows(
    selected: list[tuple[int, Path, int]],
) -> list[dict[str, Any]]:
    """Concatenate per-trial decision JSONL rows in selection order."""
    out: list[dict[str, Any]] = []
    for _trial_index, path, _seed in selected:
        out.extend(load_jsonl(path))
    return out


def subset_summary(
    frozen: dict[str, Any],
    *,
    seeds: list[int],
) -> dict[str, Any]:
    """Slice ``summary.json`` to the selected seeds; re-aggregate outcomes.

    Keeps meta fields from the live run but overwrites ``seeds`` / ``n_stages``.
    Recomputes the aggregate via ``aggregate_trials`` so Path B tolerance checks
    stay consistent with the packaged decisions.
    """
    from eval.aggregate import aggregate_trials

    trials = list(frozen.get("trials") or [])
    by_seed: dict[int, dict[str, Any]] = {}
    for t in trials:
        if "seed" not in t:
            raise ValueError("frozen trial missing seed")
        by_seed[int(t["seed"])] = t
    missing = [s for s in seeds if s not in by_seed]
    if missing:
        raise ValueError(f"summary.json missing trials for seeds {missing}")
    slim_trials = [by_seed[s] for s in seeds]
    # Re-index trial field for the fixture (0..n-1) while keeping seed.
    renumbered: list[dict[str, Any]] = []
    for i, t in enumerate(slim_trials):
        row = dict(t)
        row["trial"] = i
        renumbered.append(row)
    summary = aggregate_trials(renumbered)
    summary.setdefault("intent_counts", summary.get("intent_counts_total", {}))
    meta = dict(frozen.get("meta") or {})
    meta["seeds"] = list(seeds)
    meta["n_stages"] = len(seeds)
    meta["fixture_source"] = "pack_eval_run"
    return {"meta": meta, "summary": summary, "trials": renumbered}


def pack_eval_run(
    run_dir: Path,
    out_dir: Path,
    *,
    seeds: list[int] | None = None,
    max_trials: int | None = None,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Write a Path B fixture dir from a live eval run.

    Returns a small report dict (paths, seeds, n).
    """
    run_dir = run_dir.resolve()
    out_dir = out_dir.resolve()
    summary_path = run_dir / "summary.json"
    if not summary_path.is_file():
        raise FileNotFoundError(f"missing {summary_path}")

    trial_logs = list_trial_decision_logs(run_dir)
    selected = select_trial_logs(
        trial_logs, seeds=seeds, max_trials=max_trials
    )
    selected_seeds = [s for _ti, _p, s in selected]
    rows = concat_decision_rows(selected)

    frozen = json.loads(summary_path.read_text(encoding="utf-8"))
    if not isinstance(frozen, dict) or "summary" not in frozen:
        raise ValueError(f"{summary_path}: expected {{meta, summary, trials}}")

    # Always subset/re-aggregate so --seeds/--max-trials stay self-consistent.
    packed = subset_summary(frozen, seeds=selected_seeds)

    if out_dir.exists():
        if not overwrite:
            raise FileExistsError(
                f"out dir exists (pass overwrite=True): {out_dir}"
            )
        if out_dir.resolve() == run_dir.resolve():
            raise ValueError("out_dir must differ from run_dir")
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    decisions_out = out_dir / "decisions.jsonl"
    summary_out = out_dir / "summary.json"
    write_jsonl(decisions_out, rows)
    summary_out.write_text(
        json.dumps(packed, indent=2, default=str) + "\n",
        encoding="utf-8",
    )

    return {
        "run_dir": str(run_dir),
        "out_dir": str(out_dir),
        "decisions_jsonl": str(decisions_out),
        "summary_json": str(summary_out),
        "n": len(selected_seeds),
        "seeds": selected_seeds,
        "config_hash": (packed.get("meta") or {}).get("config_hash"),
        "agent": (packed.get("meta") or {}).get("agent"),
        "model": (packed.get("meta") or {}).get("model"),
    }

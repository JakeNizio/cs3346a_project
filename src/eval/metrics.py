"""Plan §5 metric helpers: Wilson CI, mean CI, median/IQR, paired bootstrap."""

from __future__ import annotations

import math
import random
from typing import Any, Sequence


def wilson_ci(wins: int, n: int, z: float = 1.96) -> dict[str, float | None]:
    """Wilson score interval for a binomial proportion (stage win rate)."""
    if n <= 0:
        return {"low": None, "high": None, "point": None}
    p = wins / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2 * n)) / denom
    half = (z / denom) * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n))
    return {
        "point": float(p),
        "low": float(max(0.0, center - half)),
        "high": float(min(1.0, center + half)),
    }


def mean_ci(xs: list[float], z: float = 1.96) -> dict[str, float | None]:
    """Mean ± z * SE (t-approx via normal for N≥~30; fine for plumbing)."""
    n = len(xs)
    if n == 0:
        return {"mean": None, "low": None, "high": None, "std": None, "n": 0}
    mean = sum(xs) / n
    if n == 1:
        return {"mean": float(mean), "low": float(mean), "high": float(mean), "std": 0.0, "n": 1}
    var = sum((x - mean) ** 2 for x in xs) / (n - 1)
    std = math.sqrt(var)
    half = z * std / math.sqrt(n)
    return {
        "mean": float(mean),
        "low": float(mean - half),
        "high": float(mean + half),
        "std": float(std),
        "n": n,
    }


def median_iqr(xs: list[float]) -> dict[str, float | None]:
    """Median and interquartile range (plan §5 latency reporting)."""
    if not xs:
        return {"median": None, "q1": None, "q3": None, "iqr": None, "n": 0}
    s = sorted(xs)
    n = len(s)

    def _percentile(p: float) -> float:
        if n == 1:
            return float(s[0])
        idx = (n - 1) * p
        lo = int(math.floor(idx))
        hi = int(math.ceil(idx))
        if lo == hi:
            return float(s[lo])
        w = idx - lo
        return float(s[lo] * (1 - w) + s[hi] * w)

    q1 = _percentile(0.25)
    q3 = _percentile(0.75)
    med = _percentile(0.5)
    return {
        "median": med,
        "q1": q1,
        "q3": q3,
        "iqr": float(q3 - q1),
        "n": n,
    }


SPECIAL_SKILLS = frozenset({"hadouken", "shoryu"})


def specials_from_intent_counts(intent_counts: dict[str, Any]) -> dict[str, Any]:
    """Count specials (hadouken/shoryu) from skill/intent histograms."""
    by_skill = {s: int(intent_counts.get(s, 0)) for s in sorted(SPECIAL_SKILLS)}
    return {"total": sum(by_skill.values()), "by_skill": by_skill}


def paired_delta_bootstrap(
    treatment_wins: Sequence[bool],
    control_wins: Sequence[bool],
    *,
    n_boot: int = 10_000,
    seed: int = 0,
    alpha: float = 0.05,
) -> dict[str, float | int | None]:
    """Paired Δ win rate (pp) with percentile bootstrap 95% CI (plan §5).

    ``treatment_wins[i]`` / ``control_wins[i]`` are same-seed outcomes.
    Returns Δ in percentage points (treatment − control) × 100.
    """
    n = len(treatment_wins)
    if n == 0 or n != len(control_wins):
        return {
            "n": n,
            "delta_pp": None,
            "low_pp": None,
            "high_pp": None,
            "n_boot": n_boot,
        }
    t = [1.0 if w else 0.0 for w in treatment_wins]
    c = [1.0 if w else 0.0 for w in control_wins]
    deltas = [ti - ci for ti, ci in zip(t, c, strict=True)]
    point = 100.0 * (sum(deltas) / n)
    rng = random.Random(seed)
    boots: list[float] = []
    for _ in range(n_boot):
        s = 0.0
        for _j in range(n):
            s += deltas[rng.randrange(n)]
        boots.append(100.0 * (s / n))
    boots.sort()
    lo_i = int(math.floor((alpha / 2.0) * n_boot))
    hi_i = int(math.ceil((1.0 - alpha / 2.0) * n_boot)) - 1
    lo_i = max(0, min(n_boot - 1, lo_i))
    hi_i = max(0, min(n_boot - 1, hi_i))
    return {
        "n": n,
        "delta_pp": float(point),
        "low_pp": float(boots[lo_i]),
        "high_pp": float(boots[hi_i]),
        "n_boot": n_boot,
    }


def paired_mean_delta_ci(
    treatment: Sequence[float],
    control: Sequence[float],
    *,
    z: float = 1.96,
) -> dict[str, float | int | None]:
    """Paired mean difference + normal approx 95% CI (e.g. HP margin Δ)."""
    n = len(treatment)
    if n == 0 or n != len(control):
        return {"n": n, "mean": None, "low": None, "high": None, "std": None}
    diffs = [float(t) - float(c) for t, c in zip(treatment, control, strict=True)]
    return {**mean_ci(diffs, z=z), "n": n}

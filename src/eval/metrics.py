"""Plan §5 metric helpers: Wilson CI, mean CI, median/IQR."""

from __future__ import annotations

import math
from typing import Any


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

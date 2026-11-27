"""Unit tests for plan §5 paired bootstrap helpers."""

from __future__ import annotations

import unittest

from eval.metrics import paired_delta_bootstrap, paired_mean_delta_ci


class TestPairedMetrics(unittest.TestCase):
    def test_perfect_lift_point(self) -> None:
        # treatment always wins, control always loses → +100pp
        t = [True] * 10
        c = [False] * 10
        out = paired_delta_bootstrap(t, c, n_boot=2000, seed=1)
        self.assertEqual(out["n"], 10)
        self.assertAlmostEqual(out["delta_pp"], 100.0, places=6)
        self.assertAlmostEqual(out["low_pp"], 100.0, places=6)
        self.assertAlmostEqual(out["high_pp"], 100.0, places=6)

    def test_zero_delta(self) -> None:
        t = [True, False, True, False]
        c = list(t)
        out = paired_delta_bootstrap(t, c, n_boot=1000, seed=0)
        self.assertAlmostEqual(out["delta_pp"], 0.0, places=6)

    def test_hp_margin_mean(self) -> None:
        t = [10.0, 20.0, 30.0]
        c = [0.0, 10.0, 20.0]
        out = paired_mean_delta_ci(t, c)
        self.assertEqual(out["n"], 3)
        self.assertAlmostEqual(out["mean"], 10.0, places=6)


if __name__ == "__main__":
    unittest.main()

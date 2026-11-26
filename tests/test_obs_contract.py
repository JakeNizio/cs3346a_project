"""US3: proxy sample obs keys ⊇ MAME policy keys (fixture equality)."""

from __future__ import annotations

import unittest
from pathlib import Path

from contracts.compact_state import (
    COMPACT_STATE_SCHEMA_VERSION,
    DEFAULT_HEALTH,
    MAX_HP,
    format_compact_state,
)
from contracts.config import load_match_config
from contracts.obs import MAME_POLICY_OBS_KEYS, POLICY_OBS_KEYS, proxy_sample_obs
from contracts.vocabulary import DEFAULT_SKILLS, track_a_choice_mode

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"
TRACK_B = REPO_ROOT / "configs" / "track_b.toml"


class TestObsContract(unittest.TestCase):
    def test_proxy_sample_covers_mame_policy_keys(self) -> None:
        proxy_keys = set(proxy_sample_obs())
        self.assertTrue(
            proxy_keys >= MAME_POLICY_OBS_KEYS,
            f"missing policy keys: {sorted(MAME_POLICY_OBS_KEYS - proxy_keys)}",
        )

    def test_policy_keys_equal_mame_policy_keys(self) -> None:
        # Fixture equality: both envs share one graded policy key set.
        self.assertEqual(POLICY_OBS_KEYS, MAME_POLICY_OBS_KEYS)

    def test_compact_state_v3_format(self) -> None:
        text = format_compact_state(proxy_sample_obs())
        self.assertIn("You are at", text)
        self.assertIn("range", text)
        self.assertIn("on health compared to your opponent", text)
        self.assertIn("seconds left on the timer", text)
        self.assertNotIn("meter_ready=", text)
        self.assertNotIn("range=", text)
        self.assertEqual(COMPACT_STATE_SCHEMA_VERSION, "v3")

    def test_proxy_sample_uses_canonical_max_hp(self) -> None:
        obs = proxy_sample_obs()
        self.assertEqual(obs["own_health"], MAX_HP)
        self.assertEqual(obs["opp_health"], MAX_HP)
        self.assertEqual(MAX_HP, 160)


class TestMatchConfigToml(unittest.TestCase):
    def test_track_a_shared_fields(self) -> None:
        cfg = load_match_config(TRACK_A)
        self.assertEqual(cfg.difficulty, 3)
        self.assertEqual(cfg.intent_hold_k, 6)
        self.assertEqual(cfg.env, "proxy")
        self.assertEqual(cfg.model, "tev1:0.8b")
        self.assertEqual(cfg.seed_dev_start, 0)
        self.assertEqual(cfg.seed_dev_end, 49)
        self.assertEqual(cfg.hold_out_start, 1000)
        self.assertEqual(cfg.hold_out_n, 50)
        self.assertEqual(cfg.compact_state_schema, "v3")
        self.assertEqual(cfg.skills, DEFAULT_SKILLS)
        self.assertEqual(cfg.track_a_choice, "flat_over_V")
        self.assertEqual(track_a_choice_mode(), "flat_over_V")
        self.assertEqual(cfg.health, DEFAULT_HEALTH)
        self.assertEqual(cfg.health.max_hp, 160)

    def test_track_b_same_v(self) -> None:
        a = load_match_config(TRACK_A)
        b = load_match_config(TRACK_B)
        self.assertEqual(a.skills, b.skills)
        self.assertEqual(b.compact_state_schema, "v3")
        self.assertEqual(b.difficulty, a.difficulty)
        self.assertEqual(b.intent_hold_k, a.intent_hold_k)
        self.assertEqual(a.health, b.health)


if __name__ == "__main__":
    unittest.main()

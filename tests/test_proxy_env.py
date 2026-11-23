"""US4: ProxyEnv determinism, V skill physics, trajectory hash, stage completion."""

from __future__ import annotations

import unittest
from pathlib import Path

from agents.heuristic import heuristic
from contracts.config import load_match_config
from contracts.obs import POLICY_OBS_KEYS
from contracts.vocabulary import DEFAULT_SKILLS
from proxy_env import ProxyEnv, derive_seed_factors, step_record, trajectory_hash
from proxy_env.physics import (
    ROUNDS_TO_WIN,
    SKILL_TABLE,
    resolve_combat,
    skill_to_action,
)
from proxy_env.seeds import DIST_TABLE, K_P2_TABLE

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"


def _run_heuristic_stage(seed: int) -> tuple[str, dict]:
    cfg = load_match_config(TRACK_A)
    env = ProxyEnv(cfg)
    obs, info = env.reset(seed=seed)
    records = []
    terminated = truncated = False
    skill = "walk_in"
    for step in range(5000):
        bands = cfg.ranges_proxy
        if info.get("p1_needs_decision", True):
            skill = heuristic(
                obs,
                throw=bands.throw,
                near=bands.near,
                far=bands.far,
                low_health=cfg.health.low,
                skills=cfg.skills,
            )
        obs, reward, terminated, truncated, info = env.step(
            skill_to_action(skill, cfg.skills)
        )
        records.append(
            step_record(
                step=step,
                obs=obs,
                p1_intent=str(info["p1_skill"]),
                p2_intent=str(info["p2_skill"]),
                reward=float(reward),
                terminated=terminated,
                truncated=truncated,
            )
        )
        if terminated or truncated:
            break
    env.close()
    return trajectory_hash(records), obs


class TestSeedFactors(unittest.TestCase):
    def test_decorrelated_not_all_mod3(self) -> None:
        pairs = {
            (derive_seed_factors(s).phase_throw, derive_seed_factors(s).k_p2)
            for s in range(50)
        }
        self.assertGreater(len(pairs), 3)
        ks = {derive_seed_factors(s).k_p2 for s in range(50)}
        self.assertEqual(ks, set(K_P2_TABLE))

    def test_open_dist_mixes_inside_dev_band(self) -> None:
        # Regression: old S//27 put only 90/110 in seeds 0–49.
        dists = {derive_seed_factors(s).open_dist for s in range(50)}
        self.assertEqual(dists, set(DIST_TABLE))
        sides = {derive_seed_factors(s).open_side for s in range(50)}
        self.assertEqual(sides, {0, 1})

    def test_same_seed_same_factors(self) -> None:
        a = derive_seed_factors(1042)
        b = derive_seed_factors(1042)
        self.assertEqual(a, b)


class TestSkillPhysics(unittest.TestCase):
    def test_v_skills_all_have_rows(self) -> None:
        for skill in DEFAULT_SKILLS:
            self.assertIn(skill, SKILL_TABLE)

    def test_st_mk_outranges_st_mp(self) -> None:
        self.assertGreater(SKILL_TABLE["st_mk"].range_max, SKILL_TABLE["st_mp"].range_max)

    def test_fireball_linger_hits_after_hadouken_hold(self) -> None:
        from proxy_env.physics import FIREBALL_LINGER_TICKS, projectile_linger_hit

        self.assertEqual(FIREBALL_LINGER_TICKS, 3)
        dmg, _ = projectile_linger_hit(distance=100, defender_blocks=False)
        self.assertGreater(dmg, 0)
        whiff, _ = projectile_linger_hit(distance=20, defender_blocks=False)
        self.assertEqual(whiff, 0)

    def test_hadouken_hits_mid_shoryu_does_not(self) -> None:
        mid = 100  # > near(80), <= far(140)
        fb = resolve_combat(
            "hadouken",
            "block",
            distance=mid,
            p1_air=False,
            p2_air=False,
        )
        dp = resolve_combat(
            "shoryu",
            "walk_in",
            distance=mid,
            p1_air=False,
            p2_air=False,
        )
        self.assertGreater(fb.dmg_to_p2, 0)
        self.assertEqual(dp.dmg_to_p2, 0)

    def test_shoryu_anti_air_bonus(self) -> None:
        grounded = resolve_combat(
            "shoryu", "walk_in", distance=50, p1_air=False, p2_air=False
        )
        airborne = resolve_combat(
            "shoryu", "jump_in_jmk", distance=50, p1_air=False, p2_air=True
        )
        self.assertGreater(airborne.dmg_to_p2, grounded.dmg_to_p2)


class TestProxyEnv(unittest.TestCase):
    def test_obs_has_policy_keys(self) -> None:
        env = ProxyEnv(load_match_config(TRACK_A))
        obs, info = env.reset(seed=7)
        self.assertTrue(set(obs) >= POLICY_OBS_KEYS)
        self.assertEqual(obs["own_health"], 160)
        self.assertIn("k_p2", info)
        self.assertIn("p1_skill", info)
        self.assertTrue(info["p1_needs_decision"])
        self.assertEqual(info["p1_hold_left"], 0)
        env.close()

    def test_hold_k_defers_next_decision(self) -> None:
        cfg = load_match_config(TRACK_A)
        env = ProxyEnv(cfg)
        obs, info = env.reset(seed=0)
        action = skill_to_action("hadouken", cfg.skills)
        obs, _, _, _, info = env.step(action)
        self.assertFalse(info["p1_needs_decision"])
        self.assertEqual(info["p1_hold_left"], cfg.intent_hold_k - 1)
        env.close()

    def test_stage_first_to_two(self) -> None:
        _, obs = _run_heuristic_stage(0)
        self.assertTrue(
            int(obs["own_wins"]) >= ROUNDS_TO_WIN
            or int(obs["opp_wins"]) >= ROUNDS_TO_WIN
        )

    def test_same_seed_same_trajectory_hash(self) -> None:
        h1, _ = _run_heuristic_stage(42)
        h2, _ = _run_heuristic_stage(42)
        self.assertEqual(h1, h2)

    def test_different_seed_usually_different_hash(self) -> None:
        # Neighbor seeds can collide; require diversity across a wider window.
        hashes = {_run_heuristic_stage(s)[0] for s in (0, 9, 27, 81)}
        self.assertGreater(len(hashes), 1)

    def test_action_space_matches_v(self) -> None:
        env = ProxyEnv(load_match_config(TRACK_A))
        self.assertEqual(env.action_space.n, len(DEFAULT_SKILLS))
        env.close()


if __name__ == "__main__":
    unittest.main()

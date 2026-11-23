"""US5: locked shared V — heuristic + Track A System One + Track B ⊆ V."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import tomllib

from agents.heuristic import heuristic
from agents.system_one import SKILL_CRITERIA, SystemOneAgent, system_one_questions
from contracts.config import load_match_config
from contracts.obs import proxy_sample_obs
from contracts.vocabulary import DEFAULT_SKILLS, V_legal, legal_skills, load_skills
from logging_util import DecisionLog

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACK_A = REPO_ROOT / "configs" / "track_a.toml"
TRACK_B = REPO_ROOT / "configs" / "track_b.toml"


class TestSharedV(unittest.TestCase):
    def test_v_loaded_from_config(self) -> None:
        self.assertEqual(load_skills(TRACK_A), DEFAULT_SKILLS)
        self.assertEqual(load_skills(TRACK_B), DEFAULT_SKILLS)
        cfg = load_match_config(TRACK_A)
        self.assertEqual(cfg.skills, DEFAULT_SKILLS)
        self.assertEqual(cfg.track_a_choice, "flat_over_V")

    def test_track_b_menus_subset_of_v(self) -> None:
        with TRACK_B.open("rb") as f:
            data = tomllib.load(f)
        skills = set(data["vocabulary"]["skills"])
        self.assertEqual(skills, set(DEFAULT_SKILLS))
        for cat, menu in data.get("menus", {}).items():
            for skill in menu:
                self.assertIn(
                    skill,
                    skills,
                    f"Track B menu {cat!r} has skill {skill!r} outside V",
                )

    def test_no_track_b_exclusive_skills(self) -> None:
        a = load_match_config(TRACK_A)
        b = load_match_config(TRACK_B)
        self.assertEqual(a.skills, b.skills)

    def test_v_legal_is_full_v(self) -> None:
        obs = {**proxy_sample_obs(), "opp_air": True, "own_health": -1}
        self.assertEqual(legal_skills(obs), DEFAULT_SKILLS)
        self.assertEqual(V_legal(obs), DEFAULT_SKILLS)
        self.assertIn("tick_throw", legal_skills(obs))


class TestHeuristicSkills(unittest.TestCase):
    def test_emits_skill_in_v(self) -> None:
        obs = proxy_sample_obs()
        for dist in (40, 100, 200):
            obs = {**obs, "distance": dist, "opp_air": False}
            skill = heuristic(obs)
            self.assertIn(skill, DEFAULT_SKILLS)

    def test_anti_air_shoryu(self) -> None:
        obs = {**proxy_sample_obs(), "distance": 60, "opp_air": True}
        self.assertEqual(heuristic(obs), "shoryu")


class TestSystemOneFlatV(unittest.TestCase):
    def test_questions_flat_over_full_v(self) -> None:
        q = system_one_questions(DEFAULT_SKILLS)
        self.assertIn("skill", q)
        self.assertEqual(q["skill"]["type"], "choice")
        self.assertEqual(set(q["skill"]["criteria"]), set(DEFAULT_SKILLS))
        for s in DEFAULT_SKILLS:
            self.assertIn(s, SKILL_CRITERIA)

    def test_act_posts_to_systemone_and_returns_skill(self) -> None:
        obs = {**proxy_sample_obs(), "distance": 160}
        fake = MagicMock()
        fake.raise_for_status = MagicMock()
        fake.json.return_value = {
            "answers": {"skill": {"choice": "walk_in", "confidence": 0.9}}
        }
        with patch("agents.system_one.httpx.Client") as client_cls:
            client = client_cls.return_value
            client.post.return_value = fake
            agent = SystemOneAgent(model="tev1:0.8b", url="http://example/v1/systemone")
            skill = agent.act(obs)
            agent.close()
        self.assertEqual(skill, "walk_in")
        self.assertEqual(agent.last_confidence, 0.9)
        args, kwargs = client.post.call_args
        self.assertEqual(args[0], "http://example/v1/systemone")
        payload = kwargs["json"]
        self.assertEqual(payload["model"], "tev1:0.8b")
        self.assertEqual(
            set(payload["questions"]["skill"]["criteria"]),
            set(DEFAULT_SKILLS),
        )

    def test_choice_outside_v_falls_back(self) -> None:
        obs = {**proxy_sample_obs(), "distance": 160, "opp_air": True}
        fake = MagicMock()
        fake.raise_for_status = MagicMock()
        fake.json.return_value = {
            "answers": {"skill": {"choice": "sa1", "confidence": 0.5}}
        }
        with patch("agents.system_one.httpx.Client") as client_cls:
            client_cls.return_value.post.return_value = fake
            agent = SystemOneAgent(fallback="walk_in")
            skill = agent.act(obs)
            agent.close()
        self.assertEqual(skill, "walk_in")
        # Air throw stays on the menu; only non-V strings are rejected.
        self.assertIn("tick_throw", legal_skills(obs))


class TestDecisionJsonl(unittest.TestCase):
    def test_decision_log_writes_skill_per_episode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log = DecisionLog(
                agent="heuristic",
                runs_dir=tmp,
                filename="decisions.jsonl",
                config_hash="abc",
            )
            obs = proxy_sample_obs()
            log.decision(step=0, skill="hadouken", obs=obs, state_text="range=MID")
            log.finish(1, 1, {"own_wins": 2, "opp_wins": 0})
            log.close()
            lines = Path(log.path).read_text(encoding="utf-8").strip().splitlines()
            events = [json.loads(line)["event"] for line in lines]
            self.assertEqual(events[0], "run_start")
            self.assertIn("decision", events)
            self.assertEqual(events[-1], "run_end")
            decision = next(
                json.loads(line) for line in lines if json.loads(line)["event"] == "decision"
            )
            self.assertEqual(decision["skill"], "hadouken")


if __name__ == "__main__":
    unittest.main()

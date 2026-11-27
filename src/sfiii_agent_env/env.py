from __future__ import annotations

import hashlib
import logging
from pathlib import Path
from typing import Any

import numpy as np
from gymnasium import Env, spaces

try:
    from MAMEToolkit.emulator import Emulator
except ImportError as exc:  # pragma: no cover - optional mame extra
    raise ImportError(
        "MAMEToolkit is required for SFIIIEnv. "
        "Install with: uv sync --extra mame"
    ) from exc

from contracts.obs import (
    derive_air_flags,
    derive_meter_stock_ready,
    derive_round_active,
)
from sfiii_agent_env.mame_buttons import Actions

from sfiii_agent_env.actions import decode_multidiscrete, decode_multidiscrete_p2
from sfiii_agent_env.characters import CHAR_NAME_TO_ID, char_name
from sfiii_agent_env.config import MatchConfig
from sfiii_agent_env.menus import Step, game_settings, new_game, new_versus_game
from sfiii_agent_env.ram import ROM_FILENAME, ROM_SHA256, memory_addresses

logger = logging.getLogger(__name__)


class SFIIIEnv(Env):
    """
    Better-than-DIAMBRA Gymnasium facade over MAMEToolkit.

    - Episode = one stage (first to 2 round wins), then terminate
    - Structured-state-first observations (frame optional via include_frame)
    - MultiDiscrete [move, attack]
    - Named character lock with post-select assert
    """

    metadata = {"render_modes": ["human", "rgb_array"]}

    def __init__(self, config: MatchConfig, *, include_frame: bool = False):
        super().__init__()
        self.config = config
        self.include_frame = include_frame
        self.render_mode = config.render_mode

        rom_path = Path(config.roms_path) / ROM_FILENAME
        if not rom_path.is_file():
            raise FileNotFoundError(
                f"ROM '{ROM_FILENAME}' not found in '{config.roms_path}'"
            )
        digest = hashlib.sha256(rom_path.read_bytes()).hexdigest()
        if digest != ROM_SHA256:
            raise ValueError(
                f"ROM checksum mismatch\nExpected: {ROM_SHA256}\nGot: {digest}"
            )

        self.emu = Emulator(
            config.env_id,
            config.roms_path,
            "sfiii3n",
            memory_addresses(),
            frame_ratio=config.frame_ratio,
            render=config.render_mode == "human",
            throttle=config.throttle,
            frame_skip=0,
            sound=False,
            debug=False,
            binary_path=None,
        )

        self.action_space = spaces.MultiDiscrete([9, 10])
        obs_spaces: dict[str, spaces.Space] = {
            "own_health": spaces.Box(-1, 160, shape=(), dtype=np.int16),
            "opp_health": spaces.Box(-1, 160, shape=(), dtype=np.int16),
            "own_stun": spaces.Box(0, 255, shape=(), dtype=np.uint8),
            "opp_stun": spaces.Box(0, 255, shape=(), dtype=np.uint8),
            "own_super": spaces.Box(0, 255, shape=(), dtype=np.uint8),
            "own_super_count": spaces.Box(0, 3, shape=(), dtype=np.uint8),
            "own_super_max": spaces.Box(1, 3, shape=(), dtype=np.uint8),
            "timer": spaces.Box(0, 100, shape=(), dtype=np.uint8),
            "own_side": spaces.Discrete(2),
            "opp_side": spaces.Discrete(2),
            "own_x": spaces.Box(-32768, 32767, shape=(), dtype=np.int16),
            "opp_x": spaces.Box(-32768, 32767, shape=(), dtype=np.int16),
            "own_y": spaces.Box(-32768, 32767, shape=(), dtype=np.int16),
            "opp_y": spaces.Box(-32768, 32767, shape=(), dtype=np.int16),
            "distance": spaces.Box(0, 65535, shape=(), dtype=np.int32),
            "own_wins": spaces.Box(0, 2, shape=(), dtype=np.uint8),
            "opp_wins": spaces.Box(0, 2, shape=(), dtype=np.uint8),
            "stage": spaces.Box(1, 10, shape=(), dtype=np.uint8),
            # US3 contract adds (POLICY_OBS_KEYS)
            "own_air": spaces.Discrete(2),
            "opp_air": spaces.Discrete(2),
            "round_active": spaces.Discrete(2),
            "meter_stock_ready": spaces.Discrete(2),
        }
        if include_frame:
            obs_spaces["frame"] = spaces.Box(
                0, 255, shape=(224, 384, 3), dtype=np.uint8
            )
        self.observation_space = spaces.Dict(obs_spaces)

        self._data: dict[str, Any] = {}
        self.stage = 1
        self.round_index = 0
        self.round_done = False
        self.stage_done = False
        self.expected_health = {"P1": 0, "P2": 0}
        self.expected_wins = {"P1": 0, "P2": 0}
        self.last_live_health = (160, 160)
        self.round_margins: list[int] = []
        self.round_winners: list[str] = []
        self.special_attempts = 0
        self.special_successes = 0
        self._started = False

        self._p2_wall = str(config.p2_mode).lower() == "wall"
        self._p2_executor = None
        self._p2_factors = None
        self._p2_decision_tick = 0
        self.last_p2_skill: str | None = None
        if self._p2_wall:
            # Lazy: keep mametoolkit import path free of proxy until wall mode.
            from contracts.config import RangeBands
            from executor.skills import SkillExecutor

            self._p2_ranges = RangeBands()  # track_a ranges.mame defaults
            self._p2_executor = SkillExecutor(hold_k=6)

        self._boot()

    def _boot(self) -> None:
        self._run_steps(game_settings(self.config.frame_ratio, self.config.difficulty))
        self._started = True

    def reset(
        self, *, seed: int | None = None, options: dict[str, Any] | None = None
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        super().reset(seed=seed if seed is not None else self.config.seed)
        self.round_margins.clear()
        self.round_winners.clear()
        self.special_attempts = 0
        self.special_successes = 0
        self.round_index = 0
        self.stage = 1
        self.round_done = False
        self.stage_done = False
        self.expected_wins = {"P1": 0, "P2": 0}

        if self._started:
            self._wait_for_continue()
        menu = new_versus_game if self._p2_wall else new_game
        self._run_steps(menu(self.config.frame_ratio, character=self.config.character))
        self.expected_health = {"P1": 0, "P2": 0}
        self._reset_p2_wall(seed if seed is not None else self.config.seed)
        self._wait_for_fight_start()
        self._assert_character()
        return self._get_obs(), self._info()

    def step(
        self, action: np.ndarray | list[int]
    ) -> tuple[dict[str, Any], float, bool, bool, dict[str, Any]]:
        buttons = decode_multidiscrete(action)
        if self._p2_wall:
            buttons = buttons + self._p2_buttons_for_step()
        self._sub_step(buttons)
        self._check_done()

        terminated = False
        truncated = False
        # Snapshot flags for info before between-round bookkeeping clears them.
        info = self._info()
        if self.stage_done or int(self._data.get("winsP2", 0)) >= 2 or int(self._data.get("winsP1", 0)) >= 2:
            # Stage episode: stop after best-of-three, do not auto-continue arcade.
            terminated = True
            self.stage_done = True
            info["stage_done"] = True
        elif self.round_done:
            self._next_round()

        return (
            self._get_obs(),
            float(self._data.get("reward", 0.0)),
            terminated,
            truncated,
            info,
        )

    def step_intent_buttons(
        self, pairs: list[tuple[int, int]]
    ) -> tuple[dict[str, Any], float, bool, bool, dict[str, Any]]:
        """Run a precomputed button plan (executor queue) one env step at a time helper."""
        total_reward = 0.0
        terminated = truncated = False
        info: dict[str, Any] = {}
        obs = self._get_obs()
        for pair in pairs:
            obs, reward, terminated, truncated, info = self.step(np.array(pair, dtype=np.int64))
            total_reward += reward
            if terminated or truncated:
                break
        return obs, total_reward, terminated, truncated, info

    def note_special_attempt(self) -> None:
        self.special_attempts += 1

    def render(self) -> np.ndarray | None:
        frame = self._data.get("frame")
        if frame is None:
            return None
        return np.asarray(frame)

    def close(self) -> None:
        self.emu.close()

    def _assert_character(self) -> None:
        expected = CHAR_NAME_TO_ID[self.config.character]
        got = int(self._data["characterP1"])
        if got != expected:
            raise RuntimeError(
                f"character select failed: wanted {self.config.character} "
                f"(id {expected}), got {char_name(got)} (id {got})"
            )
        if self._p2_wall:
            got_p2 = int(self._data["characterP2"])
            if got_p2 != expected:
                raise RuntimeError(
                    f"P2 character select failed: wanted {self.config.character} "
                    f"(id {expected}), got {char_name(got_p2)} (id {got_p2})"
                )
        logger.info(
            "locked P1=%s P2=%s p2_mode=%s difficulty=%s config=%s",
            self.config.character,
            char_name(int(self._data["characterP2"])),
            self.config.p2_mode,
            self.config.difficulty,
            self.config.config_hash(),
        )

    def _reset_p2_wall(self, seed: int | None) -> None:
        if not self._p2_wall or self._p2_executor is None:
            return
        from proxy_env.seeds import derive_seed_factors

        factors = derive_seed_factors(int(seed or 0))
        self._p2_factors = factors
        self._p2_executor = type(self._p2_executor)(hold_k=int(factors.k_p2))
        self._p2_decision_tick = 0
        self.last_p2_skill = None

    def _clear_p2_wall_queue(self) -> None:
        if self._p2_executor is not None:
            self._p2_executor.clear()
            self.last_p2_skill = None

    def _p2_buttons_for_step(self) -> list[Actions]:
        """Drive P2 ports with frozen proxy wall policy (skills ∈ V)."""
        assert self._p2_executor is not None
        from proxy_env import p2 as p2_policy

        own_h = int(self._data.get("healthP1", -1))
        opp_h = int(self._data.get("healthP2", -1))
        live = own_h >= 0 and opp_h >= 0
        if not live:
            self._clear_p2_wall_queue()
            return []

        if self._p2_executor.empty():
            obs = self._get_obs()
            factors = self._p2_factors
            if factors is None:
                from proxy_env.seeds import derive_seed_factors

                factors = derive_seed_factors(int(self.config.seed or 0))
                self._p2_factors = factors
            skill = p2_policy.p2_decide(
                own_health=int(obs["opp_health"]),
                opp_health=int(obs["own_health"]),
                distance=int(obs["distance"]),
                opp_air=bool(obs["own_air"]),
                own_super=0,
                round_active=bool(obs["round_active"]),
                decision_tick=self._p2_decision_tick,
                factors=factors,
                ranges=self._p2_ranges,
            )
            self.last_p2_skill = skill
            self._p2_decision_tick += 1
            self._p2_executor.enqueue(skill, int(obs["opp_side"]))

        pair = self._p2_executor.pop()
        return decode_multidiscrete_p2(pair)

    def _get_obs(self) -> dict[str, Any]:
        own_h = int(self._data["healthP1"])
        opp_h = int(self._data["healthP2"])
        own_x = int(self._data["posXP1"])
        opp_x = int(self._data["posXP2"])
        own_y = int(self._data["posYP1"])
        opp_y = int(self._data["posYP2"])
        max_bar = max(1, int(self._data["superMaxBarP1"]))
        stocks = int(self._data["superStocksP1"])
        bar = int(self._data["superBarP1"])
        # Normalize super into ~0-128 style when max bar known; keep raw otherwise.
        own_super = min(128, int(128 * (stocks * max_bar + bar) / max(1, int(self._data["superMaxStocksP1"]) * max_bar)))

        own_air, opp_air = derive_air_flags(own_y, opp_y)
        obs: dict[str, Any] = {
            "own_health": np.int16(own_h),
            "opp_health": np.int16(opp_h),
            "own_stun": np.uint8(int(self._data["stunP1"])),
            "opp_stun": np.uint8(int(self._data["stunP2"])),
            "own_super": np.uint8(own_super),
            "own_super_count": np.uint8(stocks),
            "own_super_max": np.uint8(max(1, int(self._data["superMaxStocksP1"]))),
            "timer": np.uint8(int(self._data["timer"])),
            "own_side": int(self._data["sideP1"]) & 1,
            "opp_side": int(self._data["sideP2"]) & 1,
            "own_x": np.int16(own_x),
            "opp_x": np.int16(opp_x),
            "own_y": np.int16(own_y),
            "opp_y": np.int16(opp_y),
            "distance": np.int32(abs(own_x - opp_x)),
            "own_wins": np.uint8(int(self._data["winsP1"])),
            "opp_wins": np.uint8(int(self._data["winsP2"])),
            "stage": np.uint8(self.stage),
            "own_air": bool(own_air),
            "opp_air": bool(opp_air),
            "round_active": bool(derive_round_active(own_h, opp_h)),
            "meter_stock_ready": bool(derive_meter_stock_ready(stocks)),
            # Present in env but excluded from POLICY_OBS_KEYS / prompts
            "own_character": self.config.character,
            "opp_character": char_name(int(self._data["characterP2"])),
        }
        if self.include_frame:
            obs["frame"] = np.asarray(self._data["frame"], dtype=np.uint8)
        return obs

    def _info(self) -> dict[str, Any]:
        return {
            "round_index": self.round_index,
            "stage": self.stage,
            "round_done": self.round_done,
            "stage_done": self.stage_done,
            "round_margins": list(self.round_margins),
            "round_winners": list(self.round_winners),
            "special_attempts": self.special_attempts,
            "special_successes": self.special_successes,
            "config_hash": self.config.config_hash(),
            "opp_character": char_name(int(self._data.get("characterP2", 0))),
            "p2_mode": self.config.p2_mode,
            "p2_skill": self.last_p2_skill,
        }

    def _run_steps(self, steps: list[Step]) -> None:
        for step in steps:
            for _ in range(step["wait"]):
                self.emu.step([])
            self._data = self.emu.step([a.value for a in step["actions"]])

    def _wait_for_fight_start(self) -> None:
        self._data = self.emu.step([])
        while int(self._data["fighting"]) == 0:
            self._data = self.emu.step([])
        self.expected_health = {
            "P1": int(self._data["healthP1"]),
            "P2": int(self._data["healthP2"]),
        }
        self.last_live_health = (
            int(self._data["healthP1"]),
            int(self._data["healthP2"]),
        )
        self._sub_step([])

    def _wait_for_continue(self) -> None:
        self._data = self.emu.step([])
        while np.asarray(self._data["frame"]).sum() != 0:
            self._data = self.emu.step([])

    def _next_round(self) -> None:
        self.round_done = False
        self.expected_health = {"P1": 0, "P2": 0}
        self._clear_p2_wall_queue()
        self._wait_for_fight_start()

    def _run_till_victor(self, data: dict[str, Any]) -> dict[str, Any]:
        while self.expected_wins["P1"] == int(data["winsP1"]) and self.expected_wins[
            "P2"
        ] == int(data["winsP2"]):
            reward = float(self._data.get("reward", 0.0))
            self._sub_step([])
            self._data["reward"] = float(self._data.get("reward", 0.0)) + reward
            data = self._data
        self.expected_wins = {
            "P1": int(data["winsP1"]),
            "P2": int(data["winsP2"]),
        }
        return data

    def _check_done(self) -> None:
        if int(self._data["fighting"]) == 0:
            own_h, opp_h = self.last_live_health
            margin = own_h - opp_h
            wins_before = dict(self.expected_wins)
            self._data = self._run_till_victor(self._data)
            self.round_done = True
            self.round_index += 1
            if int(self._data["winsP1"]) > wins_before["P1"]:
                self.round_winners.append("own")
            elif int(self._data["winsP2"]) > wins_before["P2"]:
                self.round_winners.append("opp")
            else:
                self.round_winners.append("unknown")
            self.round_margins.append(margin)
            if int(self._data["winsP1"]) >= 2 or int(self._data["winsP2"]) >= 2:
                self.stage_done = True

    def _sub_step(self, actions: list[Actions]) -> None:
        self._data = self.emu.step([a.value for a in actions])
        own_h = int(self._data["healthP1"])
        opp_h = int(self._data["healthP2"])
        if own_h >= 0 and opp_h >= 0:
            self.last_live_health = (own_h, opp_h)
        p1_diff = self.expected_health["P1"] - own_h
        p2_diff = self.expected_health["P2"] - opp_h
        self.expected_health = {"P1": own_h, "P2": opp_h}
        self._data["reward"] = float(p2_diff - p1_diff)

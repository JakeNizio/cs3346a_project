"""ROM-free Gymnasium proxy — stage = first to 2 round wins (US4).

Action space is Discrete over locked skill vocabulary ``V`` so proxy physics
and (later) MAME executor share the same move names.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from gymnasium import Env, spaces

from contracts.compact_state import MAX_HP
from contracts.config import MatchConfig, RangeBands, load_match_config
from contracts.obs import (
    POLICY_OBS_KEYS,
    derive_air_flags,
    derive_meter_stock_ready,
    derive_round_active,
)
import proxy_env.p2 as p2_policy
import proxy_env.physics as phys
from proxy_env.physics import (
    AIR_Y,
    GROUND_Y,
    MAX_STEPS_PER_ROUND,
    METER_MAX,
    ROUNDS_TO_WIN,
    STAGE_MAX_X,
    SkillSpec,
    action_to_skill,
    apply_movement_skill,
    build_skill_table,
    clamp_x,
    projectile_linger_hit,
    resolve_combat,
    skill_to_intent,
)
from proxy_env.seeds import ProxySeedFactors, derive_seed_factors


class ProxyEnv(Env):
    """Deterministic proxy fighting lab.

    Action space: Discrete over shared ``V`` (``config.skills``).
    P1 holds each skill for ``intent_hold_k`` (locked method knob).
    P2 holds for seed-selected ``K_p2 ∈ {4,6,8}``.
    """

    metadata = {"render_modes": []}

    def __init__(
        self,
        config: MatchConfig | None = None,
        *,
        config_path: str | None = None,
    ):
        super().__init__()
        if config is None:
            path = config_path or "configs/track_a.toml"
            config = load_match_config(path)
        self.config = config
        self.ranges: RangeBands = config.ranges_proxy
        self.skills: tuple[str, ...] = tuple(config.skills)
        self.skill_table: dict[str, SkillSpec] = build_skill_table(self.ranges)
        self.p1_hold_k = int(config.intent_hold_k)

        self.action_space = spaces.Discrete(len(self.skills))
        self.observation_space = spaces.Dict(
            {
                "own_health": spaces.Box(-1, MAX_HP, shape=(), dtype=np.int16),
                "opp_health": spaces.Box(-1, MAX_HP, shape=(), dtype=np.int16),
                "own_stun": spaces.Box(0, 200, shape=(), dtype=np.int16),
                "opp_stun": spaces.Box(0, 200, shape=(), dtype=np.int16),
                "own_super": spaces.Box(0, METER_MAX, shape=(), dtype=np.int16),
                "own_super_count": spaces.Box(0, 3, shape=(), dtype=np.int16),
                "own_super_max": spaces.Box(0, 3, shape=(), dtype=np.int16),
                "timer": spaces.Box(0, 99, shape=(), dtype=np.int16),
                "own_side": spaces.Box(0, 1, shape=(), dtype=np.int8),
                "opp_side": spaces.Box(0, 1, shape=(), dtype=np.int8),
                "own_x": spaces.Box(0, STAGE_MAX_X, shape=(), dtype=np.int16),
                "opp_x": spaces.Box(0, STAGE_MAX_X, shape=(), dtype=np.int16),
                "distance": spaces.Box(0, STAGE_MAX_X, shape=(), dtype=np.int16),
                "own_y": spaces.Box(0, 64, shape=(), dtype=np.int16),
                "opp_y": spaces.Box(0, 64, shape=(), dtype=np.int16),
                "own_wins": spaces.Box(0, ROUNDS_TO_WIN, shape=(), dtype=np.int8),
                "opp_wins": spaces.Box(0, ROUNDS_TO_WIN, shape=(), dtype=np.int8),
                "stage": spaces.Box(0, 10, shape=(), dtype=np.int8),
                "own_air": spaces.Discrete(2),
                "opp_air": spaces.Discrete(2),
                "round_active": spaces.Discrete(2),
                "meter_stock_ready": spaces.Discrete(2),
            }
        )

        self._factors: ProxySeedFactors | None = None
        self._seed: int = 0
        self._reset_state()

    def _reset_state(self) -> None:
        self.own_wins = 0
        self.opp_wins = 0
        self.stage = 1
        self.step_count = 0
        self.round_steps = 0
        self.p1_skill: str = "walk_in"
        self.p2_skill: str = "walk_in"
        self.p1_hold_left = 0
        self.p2_hold_left = 0
        self.p2_decision_tick = 0
        self.p1_air_ticks = 0
        self.p2_air_ticks = 0
        self.own_super = 0
        self.opp_super = 0
        self.own_super_count = 0
        self.own_super_max = 1
        self.timer = 99
        self.own_x = 100
        self.opp_x = 200
        self.own_y = GROUND_Y
        self.opp_y = GROUND_Y
        self.own_health = MAX_HP
        self.opp_health = MAX_HP
        self.round_active = True
        self.last_p2_skill: str = "walk_in"
        self._hp_before_hit: tuple[int, int] = (MAX_HP, MAX_HP)
        self.last_live_health: tuple[int, int] = (MAX_HP, MAX_HP)
        self.round_margins: list[int] = []
        self.round_winners: list[str] = []
        # Lingering hadouken hazards (ticks remaining after the commit tick).
        self.p1_fb_linger = 0
        self.p2_fb_linger = 0

    def reset(
        self,
        *,
        seed: int | None = None,
        options: dict[str, Any] | None = None,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        super().reset(seed=seed)
        if seed is None:
            seed = 0
        self._seed = int(seed)
        self._factors = derive_seed_factors(self._seed)
        self._reset_state()
        self._apply_opening(self._factors)
        return self._obs(), self._info()

    def _apply_opening(self, factors: ProxySeedFactors) -> None:
        mid = STAGE_MAX_X // 2
        half = factors.open_dist // 2
        if factors.open_side == 0:
            self.own_x = clamp_x(mid - half)
            self.opp_x = clamp_x(mid + half)
        else:
            self.own_x = clamp_x(mid + half)
            self.opp_x = clamp_x(mid - half)
        self.timer = factors.timer_start
        self.own_health = MAX_HP
        self.opp_health = MAX_HP
        self.own_y = GROUND_Y
        self.opp_y = GROUND_Y
        self.p1_air_ticks = 0
        self.p2_air_ticks = 0
        self.round_steps = 0
        self.round_active = True
        self.p1_hold_left = 0
        self.p2_hold_left = 0
        self.p1_fb_linger = 0
        self.p2_fb_linger = 0

    def step(
        self, action: int | np.integer
    ) -> tuple[dict[str, Any], float, bool, bool, dict[str, Any]]:
        if self._factors is None:
            raise RuntimeError("Must call reset() before step()")

        factors = self._factors
        reward = 0.0
        terminated = False
        truncated = False

        if self.p1_hold_left <= 0:
            self.p1_skill = action_to_skill(int(action), self.skills)
            self.p1_hold_left = self.p1_hold_k
        self.p1_hold_left -= 1

        if self.p2_hold_left <= 0:
            self.p2_skill = p2_policy.p2_decide(
                own_health=self.opp_health,
                opp_health=self.own_health,
                distance=self._distance(),
                opp_air=self.p1_air_ticks > 0 or self.own_y >= GROUND_Y + 16,
                own_super=self.opp_super,
                round_active=self.round_active,
                decision_tick=self.p2_decision_tick,
                factors=factors,
                ranges=self.ranges,
            )
            if self.p2_skill not in self.skills:
                raise RuntimeError(f"P2 skill {self.p2_skill!r} not in V")
            self.last_p2_skill = self.p2_skill
            self.p2_decision_tick += 1
            self.p2_hold_left = factors.k_p2
        self.p2_hold_left -= 1

        if self.round_active:
            self._physics_tick()
            reward = 0.0
            self._check_round_end()

        self.step_count += 1
        if self.own_wins >= ROUNDS_TO_WIN or self.opp_wins >= ROUNDS_TO_WIN:
            terminated = True
        elif self.step_count >= MAX_STEPS_PER_ROUND * (ROUNDS_TO_WIN * 2 + 1):
            truncated = True

        return self._obs(), reward, terminated, truncated, self._info()

    def _physics_tick(self) -> None:
        p1_right = self.own_x <= self.opp_x
        p2_right = not p1_right
        prev_order = self.own_x <= self.opp_x
        self.own_x = apply_movement_skill(
            self.p1_skill, self.own_x, facing_right=p1_right, table=self.skill_table
        )
        self.opp_x = apply_movement_skill(
            self.p2_skill, self.opp_x, facing_right=p2_right, table=self.skill_table
        )
        if prev_order and self.own_x > self.opp_x:
            mid = (self.own_x + self.opp_x) // 2
            self.own_x = mid
            self.opp_x = mid
        elif not prev_order and self.opp_x > self.own_x:
            mid = (self.own_x + self.opp_x) // 2
            self.own_x = mid
            self.opp_x = mid

        dist = self._distance()
        p1_blocks = self.p1_skill == "block"
        p2_blocks = self.p2_skill == "block"

        # Prior fireballs still in flight. Only apply while the thrower is no
        # longer holding hadouken (avoids double-dipping with resolve_combat).
        linger_d1 = linger_d2 = 0
        linger_m1 = linger_m2 = 0
        if self.p1_fb_linger > 0:
            if self.p1_skill != "hadouken":
                dmg, mg = projectile_linger_hit(
                    distance=dist,
                    defender_blocks=p2_blocks,
                    table=self.skill_table,
                )
                linger_d2, linger_m1 = dmg, mg
            self.p1_fb_linger -= 1
        if self.p2_fb_linger > 0:
            if self.p2_skill != "hadouken":
                dmg, mg = projectile_linger_hit(
                    distance=dist,
                    defender_blocks=p1_blocks,
                    table=self.skill_table,
                )
                linger_d1, linger_m2 = dmg, mg
            self.p2_fb_linger -= 1

        result = resolve_combat(
            self.p1_skill,
            self.p2_skill,
            distance=dist,
            ranges=self.ranges,
            p1_air=self.p1_air_ticks > 0,
            p2_air=self.p2_air_ticks > 0,
            p1_meter=self.own_super,
            p2_meter=self.opp_super,
            table=self.skill_table,
        )

        # Spawn/refresh linger when hadouken is committed (flies after hold ends).
        if self.p1_skill == "hadouken":
            self.p1_fb_linger = phys.FIREBALL_LINGER_TICKS
        if self.p2_skill == "hadouken":
            self.p2_fb_linger = phys.FIREBALL_LINGER_TICKS

        self._hp_before_hit = (int(self.own_health), int(self.opp_health))
        dmg_p1 = result.dmg_to_p1 + linger_d1
        dmg_p2 = result.dmg_to_p2 + linger_d2
        self.own_health = max(-1, self.own_health - dmg_p1)
        self.opp_health = max(-1, self.opp_health - dmg_p2)
        self.own_super = int(
            np.clip(
                self.own_super + result.p1_meter_delta + linger_m1, 0, METER_MAX
            )
        )
        self.opp_super = int(
            np.clip(
                self.opp_super + result.p2_meter_delta + linger_m2, 0, METER_MAX
            )
        )

        if result.p1_air_ticks > 0:
            self.p1_air_ticks = max(self.p1_air_ticks, result.p1_air_ticks)
        if result.p2_air_ticks > 0:
            self.p2_air_ticks = max(self.p2_air_ticks, result.p2_air_ticks)

        if self.p1_air_ticks > 0:
            self.own_y = AIR_Y
            self.p1_air_ticks -= 1
        else:
            self.own_y = GROUND_Y

        if self.p2_air_ticks > 0:
            self.opp_y = AIR_Y
            self.p2_air_ticks -= 1
        else:
            self.opp_y = GROUND_Y

        self.round_steps += 1
        if self.round_steps % 4 == 0 and self.timer > 0:
            self.timer -= 1

    def _check_round_end(self) -> None:
        timed_out = self.timer <= 0 or self.round_steps >= MAX_STEPS_PER_ROUND
        p1_dead = self.own_health <= 0
        p2_dead = self.opp_health <= 0

        if not (p1_dead or p2_dead or timed_out):
            return

        # Capture margin before opening reset (US6 HP-margin metrics).
        own_h = max(int(self.own_health), 0)
        opp_h = max(int(self.opp_health), 0)
        margin = own_h - opp_h
        self.last_live_health = (own_h, opp_h)

        if p1_dead and p2_dead:
            pre_p1, pre_p2 = self._hp_before_hit
            if pre_p1 >= pre_p2:
                self.own_wins += 1
                self.round_winners.append("own")
            else:
                self.opp_wins += 1
                self.round_winners.append("opp")
        elif p2_dead and not p1_dead:
            self.own_wins += 1
            self.round_winners.append("own")
        elif p1_dead and not p2_dead:
            self.opp_wins += 1
            self.round_winners.append("opp")
        elif timed_out:
            if self.own_health > self.opp_health:
                self.own_wins += 1
                self.round_winners.append("own")
            elif self.opp_health > self.own_health:
                self.opp_wins += 1
                self.round_winners.append("opp")
            else:
                self.own_wins += 1
                self.round_winners.append("own")

        self.round_margins.append(margin)

        if self.own_wins < ROUNDS_TO_WIN and self.opp_wins < ROUNDS_TO_WIN:
            assert self._factors is not None
            self._apply_opening(self._factors)
        else:
            self.round_active = False
            self.own_health = max(self.own_health, 0)
            self.opp_health = max(self.opp_health, 0)

    def _distance(self) -> int:
        return abs(int(self.own_x) - int(self.opp_x))

    def _obs(self) -> dict[str, Any]:
        dist = self._distance()
        own_side = 0 if self.own_x <= self.opp_x else 1
        opp_side = 1 - own_side
        own_air, opp_air = derive_air_flags(self.own_y, self.opp_y)
        if self.p1_air_ticks > 0:
            own_air = True
        if self.p2_air_ticks > 0:
            opp_air = True
        own_h = int(self.own_health)
        opp_h = int(self.opp_health)
        round_active = derive_round_active(own_h, opp_h) and self.round_active
        obs: dict[str, Any] = {
            "own_health": own_h,
            "opp_health": opp_h,
            "own_stun": 0,
            "opp_stun": 0,
            "own_super": int(self.own_super),
            "own_super_count": int(self.own_super_count),
            "own_super_max": int(self.own_super_max),
            "timer": int(self.timer),
            "own_side": own_side,
            "opp_side": opp_side,
            "own_x": int(self.own_x),
            "opp_x": int(self.opp_x),
            "distance": dist,
            "own_y": int(self.own_y),
            "opp_y": int(self.opp_y),
            "own_wins": int(self.own_wins),
            "opp_wins": int(self.opp_wins),
            "stage": int(self.stage),
            "own_air": bool(own_air),
            "opp_air": bool(opp_air),
            "round_active": bool(round_active),
            "meter_stock_ready": derive_meter_stock_ready(self.own_super_count),
        }
        assert POLICY_OBS_KEYS <= set(obs)
        return obs

    def _info(self) -> dict[str, Any]:
        return {
            "seed": self._seed,
            "p1_skill": self.p1_skill,
            "p2_skill": self.last_p2_skill,
            # Legacy aliases for trajectory / scripts during US4→US5 bridge.
            "p1_intent": skill_to_intent(self.p1_skill),
            "p2_intent": skill_to_intent(self.last_p2_skill),
            # Hold window: agent should only pick a new skill when this is 0.
            "p1_hold_left": int(self.p1_hold_left),
            "p1_needs_decision": self.p1_hold_left <= 0,
            "k_p2": self._factors.k_p2 if self._factors else None,
            "phase_throw": self._factors.phase_throw if self._factors else None,
            "phase_special": self._factors.phase_special if self._factors else None,
            "p2_intent_debug": self.last_p2_skill,
            "round_margins": list(self.round_margins),
            "round_winners": list(self.round_winners),
            "special_attempts": None,  # counted in eval from skill picks
            "special_successes": None,
        }

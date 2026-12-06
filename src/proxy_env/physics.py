"""Proxy interaction rules — per-skill ``V`` table (fight-shaped post-US6).

Authored lab physics approximating SFIII *roles* (range / damage / air), not
Capcom frame data. The numbers are the tables in this file. See ``docs/CODE.md``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from contracts.compact_state import MAX_HP
from contracts.config import RangeBands
from contracts.vocabulary import DEFAULT_SKILLS
from executor.intents import INTENTS, Intent

Skill = str  # member of locked V

# Movement / space (proxy world-x).
STAGE_MIN_X: int = 0
STAGE_MAX_X: int = 400
MOVE_STEP: int = 12
JUMP_STEP: int = 16  # jump-in closes slightly faster
GROUND_Y: int = 0
AIR_Y: int = 24  # ≥ AIR_Y_DELTA (16)
SHORYU_AIR_TICKS: int = 3
JUMP_AIR_TICKS: int = 4
# Hadouken stays a hazard after the commit tick so walk-ins eat it (option 8).
FIREBALL_LINGER_TICKS: int = 3

# Meter bar still exists (SA out of V for v1). V specials do **not** spend it —
# matches SFIII: hadouken / shoryu are motions, not SA stocks.
METER_MAX: int = 100
METER_ON_HIT_DEALT: int = 12
METER_ON_HIT_TAKEN: int = 6

ROUNDS_TO_WIN: int = 2
MAX_STEPS_PER_ROUND: int = 400

MoveKind = Literal["none", "approach", "retreat", "jump_approach"]


@dataclass(frozen=True)
class SkillSpec:
    """One row of the proxy skill table (aligned with locked V)."""

    skill: str
    # Max distance that can connect (inclusive). Movement skills use 0.
    range_max: int
    hit: int
    chip: int
    move: MoveKind = "none"
    air_ticks: int = 0  # attacker becomes airborne this many ticks
    anti_air_bonus: int = 0  # extra damage vs airborne defender
    is_throw: bool = False
    is_projectile: bool = False  # can hit beyond NEAR (hadouken)
    range_min: int = 0  # projectiles often whiff point-blank optionally


# Rough SFIII-ish roles on max_hp=160. Calibrated to band cutoffs throw/near/far.
def build_skill_table(ranges: RangeBands) -> dict[str, SkillSpec]:
    t, n, f = ranges.throw, ranges.near, ranges.far
    mid = (n + f) // 2  # ~110 with defaults — standing MK / fireball space
    return {
        "walk_in": SkillSpec("walk_in", 0, 0, 0, move="approach"),
        "retreat": SkillSpec("retreat", 0, 0, 0, move="retreat"),
        "block": SkillSpec("block", 0, 0, 0, move="retreat"),
        # Fight-shaped recal (post-US6): ~40% of US4 hit/chip so holds don't
        # KO in 2–3 commits. Relative roles unchanged; P2 rules untouched.
        # cr.LK — short low poke / tick setup
        "cr_lk": SkillSpec("cr_lk", t + 10, hit=3, chip=1),
        # st.MP — default mid confirm / NEAR poke
        "st_mp": SkillSpec("st_mp", n, hit=5, chip=1),
        # st.MK — longer standing poke into MID
        "st_mk": SkillSpec("st_mk", mid, hit=6, chip=1),
        # j.MK — jump-in: forward air + meaty
        "jump_in_jmk": SkillSpec(
            "jump_in_jmk",
            n,
            hit=6,
            chip=1,
            move="jump_approach",
            air_ticks=JUMP_AIR_TICKS,
        ),
        # Hadouken — fireball through MID/FAR (whiffs throw range)
        "hadouken": SkillSpec(
            "hadouken",
            f,
            hit=4,
            chip=1,
            is_projectile=True,
            range_min=t + 5,
        ),
        # Shoryuken — close DP / anti-air
        "shoryu": SkillSpec(
            "shoryu",
            n,
            hit=8,
            chip=2,
            air_ticks=SHORYU_AIR_TICKS,
            anti_air_bonus=4,
        ),
        # Throw / tick grab
        "tick_throw": SkillSpec(
            "tick_throw", t, hit=7, chip=0, is_throw=True
        ),
    }


# Default table with config band ints (throw=55, near=80, far=140).
SKILL_TABLE: dict[str, SkillSpec] = build_skill_table(RangeBands())


@dataclass(frozen=True)
class CombatResult:
    dmg_to_p1: int
    dmg_to_p2: int
    p1_meter_delta: int
    p2_meter_delta: int
    p1_air_ticks: int
    p2_air_ticks: int


def clamp_x(x: int) -> int:
    return max(STAGE_MIN_X, min(STAGE_MAX_X, int(x)))


def apply_movement_skill(
    skill: Skill,
    x: int,
    facing_right: bool,
    table: dict[str, SkillSpec] | None = None,
) -> int:
    tab = table or SKILL_TABLE
    spec = tab.get(skill) or tab["walk_in"]
    if spec.move == "approach":
        delta = MOVE_STEP if facing_right else -MOVE_STEP
        return clamp_x(x + delta)
    if spec.move == "retreat":
        delta = -MOVE_STEP if facing_right else MOVE_STEP
        return clamp_x(x + delta)
    if spec.move == "jump_approach":
        delta = JUMP_STEP if facing_right else -JUMP_STEP
        return clamp_x(x + delta)
    return clamp_x(x)


def meter_ready(super_bar: int) -> bool:
    """SA-stock style readiness (unused by V specials; kept for obs parity)."""
    return int(super_bar) >= METER_MAX


def projectile_linger_hit(
    *,
    distance: int,
    defender_blocks: bool,
    table: dict[str, SkillSpec] | None = None,
) -> tuple[int, int]:
    """Damage from an already-spawned hadouken hazard (no air ticks).

    Returns ``(damage_to_defender, meter_gain_for_attacker)``.
    """
    tab = table or SKILL_TABLE
    spec = tab["hadouken"]
    if distance < spec.range_min or distance > spec.range_max:
        return 0, 0
    if defender_blocks:
        return spec.chip, METER_ON_HIT_DEALT // 2
    return spec.hit, METER_ON_HIT_DEALT


def _strike(
    skill: Skill,
    *,
    distance: int,
    defender_blocks: bool,
    defender_air: bool,
    table: dict[str, SkillSpec],
) -> tuple[int, int, int]:
    """Return (damage, meter_gain, attacker_air_ticks)."""
    spec = table.get(skill)
    if spec is None:
        return 0, 0, 0

    air = spec.air_ticks

    if spec.move in ("approach", "retreat") and spec.hit == 0 and not spec.is_throw:
        # Pure movement / block — no strike (block handled by defender flag).
        return 0, 0, air

    if spec.is_throw:
        if distance > spec.range_max or defender_air or defender_blocks:
            return 0, 0, 0
        return spec.hit, METER_ON_HIT_DEALT, 0

    if spec.is_projectile:
        if distance < spec.range_min or distance > spec.range_max:
            return 0, 0, 0
        if defender_blocks:
            return spec.chip, METER_ON_HIT_DEALT // 2, 0
        return spec.hit, METER_ON_HIT_DEALT, 0

    # Normals / shoryu / jump-in
    if distance > spec.range_max:
        return 0, 0, air

    dmg = spec.hit
    if defender_air and spec.anti_air_bonus:
        dmg += spec.anti_air_bonus
    if defender_blocks:
        return spec.chip, METER_ON_HIT_DEALT // 2, air
    return dmg, METER_ON_HIT_DEALT, air


def resolve_combat(
    p1_skill: Skill,
    p2_skill: Skill,
    *,
    distance: int,
    ranges: RangeBands | None = None,
    p1_air: bool,
    p2_air: bool,
    p1_meter: int = 0,
    p2_meter: int = 0,
    table: dict[str, SkillSpec] | None = None,
) -> CombatResult:
    """Simultaneous skill resolution on the locked ``V`` table."""
    _ = (p1_meter, p2_meter)
    tab = table or (build_skill_table(ranges) if ranges else SKILL_TABLE)

    p1_blocks = p1_skill == "block"
    p2_blocks = p2_skill == "block"

    # Mutual throw in range → both take throw damage.
    s1 = tab.get(p1_skill)
    s2 = tab.get(p2_skill)
    if (
        s1
        and s2
        and s1.is_throw
        and s2.is_throw
        and distance <= s1.range_max
        and not p1_air
        and not p2_air
    ):
        return CombatResult(
            dmg_to_p1=s1.hit,
            dmg_to_p2=s2.hit,
            p1_meter_delta=METER_ON_HIT_DEALT,
            p2_meter_delta=METER_ON_HIT_DEALT,
            p1_air_ticks=0,
            p2_air_ticks=0,
        )

    d2, g1, air1 = _strike(
        p1_skill,
        distance=distance,
        defender_blocks=p2_blocks,
        defender_air=p2_air,
        table=tab,
    )
    d1, g2, air2 = _strike(
        p2_skill,
        distance=distance,
        defender_blocks=p1_blocks,
        defender_air=p1_air,
        table=tab,
    )

    m1, m2 = g1, g2
    if d1 > 0:
        m1 += METER_ON_HIT_TAKEN // 2
    if d2 > 0:
        m2 += METER_ON_HIT_TAKEN // 2

    return CombatResult(
        dmg_to_p1=d1,
        dmg_to_p2=d2,
        p1_meter_delta=m1,
        p2_meter_delta=m2,
        p1_air_ticks=air1,
        p2_air_ticks=air2,
    )


# --- bridges: legacy intents ↔ default skills (US4; agents emit V directly in US5) ---

INTENT_TO_SKILL: dict[Intent, Skill] = {
    "approach": "walk_in",
    "retreat": "retreat",
    "block": "block",
    "attack": "st_mp",
    "special": "hadouken",
    "throw": "tick_throw",
}


def intent_to_default_skill(
    intent: Intent,
    *,
    distance: int | None = None,
    opp_air: bool = False,
    near: int = 80,
    far: int = 140,
) -> Skill:
    """Map legacy heuristic intents → V skills (US4→US5 bridge).

    Optional state picks a better default in-band (MID→``st_mk``, air→``shoryu``)
    so the bridge is not stuck on ``st_mp`` for every ``attack``.
    """
    if intent == "special":
        return "shoryu" if opp_air else "hadouken"
    if intent == "attack" and distance is not None:
        if distance > near:
            return "st_mk"
        if distance <= 55:  # throw band — keep a low poke when not throwing
            return "cr_lk"
        return "st_mp"
    _ = far
    return INTENT_TO_SKILL[intent]

SKILL_TO_INTENT: dict[str, Intent] = {
    "walk_in": "approach",
    "retreat": "retreat",
    "block": "block",
    "st_mp": "attack",
    "st_mk": "attack",
    "cr_lk": "attack",
    "jump_in_jmk": "attack",
    "hadouken": "special",
    "shoryu": "special",
    "tick_throw": "throw",
}


def skill_to_intent(skill: Skill) -> Intent:
    return SKILL_TO_INTENT.get(skill, "attack")


def skill_to_action(skill: Skill, skills: tuple[str, ...] = DEFAULT_SKILLS) -> int:
    return skills.index(skill)


def action_to_skill(action: int, skills: tuple[str, ...] = DEFAULT_SKILLS) -> Skill:
    idx = int(action)
    if idx < 0 or idx >= len(skills):
        raise ValueError(f"action {action} out of range for skills {skills}")
    return skills[idx]


# Back-compat aliases used by older call sites / docs examples.
def intent_to_action(intent: Intent) -> int:
    return skill_to_action(intent_to_default_skill(intent))


def action_to_intent(action: int) -> Intent:
    # Legacy: treat Discrete(6) intent index.
    idx = int(action)
    if idx < 0 or idx >= len(INTENTS):
        raise ValueError(f"action {action} out of range for intents {INTENTS}")
    return INTENTS[idx]


def apply_movement(intent: Intent, x: int, facing_right: bool) -> int:
    return apply_movement_skill(intent_to_default_skill(intent), x, facing_right)


# Legacy damage constants (docs / tests may reference names).
ATTACK_HIT = SKILL_TABLE["st_mp"].hit
ATTACK_CHIP = SKILL_TABLE["st_mp"].chip
SPECIAL_HIT = SKILL_TABLE["shoryu"].hit
SPECIAL_CHIP = SKILL_TABLE["shoryu"].chip
SPECIAL_ANTI_AIR = SKILL_TABLE["shoryu"].hit + SKILL_TABLE["shoryu"].anti_air_bonus
THROW_HIT = SKILL_TABLE["tick_throw"].hit
FIREBALL_HIT = SKILL_TABLE["hadouken"].hit
SPECIAL_AIR_TICKS = SHORYU_AIR_TICKS
SPECIAL_METER_COST = 0  # V specials are free (SFIII motions)

__all__ = [
    "AIR_Y",
    "ATTACK_CHIP",
    "ATTACK_HIT",
    "CombatResult",
    "DEFAULT_SKILLS",
    "FIREBALL_HIT",
    "GROUND_Y",
    "INTENT_TO_SKILL",
    "JUMP_AIR_TICKS",
    "JUMP_STEP",
    "MAX_HP",
    "MAX_STEPS_PER_ROUND",
    "METER_MAX",
    "METER_ON_HIT_DEALT",
    "METER_ON_HIT_TAKEN",
    "MOVE_STEP",
    "ROUNDS_TO_WIN",
    "SHORYU_AIR_TICKS",
    "SKILL_TABLE",
    "SPECIAL_AIR_TICKS",
    "SPECIAL_ANTI_AIR",
    "SPECIAL_CHIP",
    "SPECIAL_HIT",
    "SPECIAL_METER_COST",
    "STAGE_MAX_X",
    "STAGE_MIN_X",
    "SkillSpec",
    "THROW_HIT",
    "action_to_intent",
    "action_to_skill",
    "apply_movement",
    "apply_movement_skill",
    "build_skill_table",
    "clamp_x",
    "intent_to_action",
    "intent_to_default_skill",
    "meter_ready",
    "resolve_combat",
    "skill_to_action",
    "skill_to_intent",
]

"""Shared MatchConfig aligned with track_*.toml (US3)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import hashlib
import json
from pathlib import Path
from typing import Any, Literal

import tomllib

from contracts.compact_state import (
    COMPACT_STATE_SCHEMA_VERSION,
    DEFAULT_HEALTH,
    HealthScale,
)
from contracts.vocabulary import DEFAULT_SKILLS, TRACK_A_CHOICE_MODE

EnvName = Literal["proxy", "mame"]


@dataclass(frozen=True)
class RangeBands:
    """Per-env distance cutoffs; band *names* are locked in compact_state."""

    throw: int = 55
    near: int = 80
    far: int = 140


@dataclass(frozen=True)
class MatchConfig:
    """Shared experiment knobs — difficulty, intent_hold_k, seeds, model, env."""

    difficulty: int = 3
    intent_hold_k: int = 6
    env: EnvName = "proxy"
    model: str = "tev1:0.8b"
    character: str = "Ken"
    seed_dev_start: int = 0
    seed_dev_end: int = 49
    hold_out_start: int = 1000
    hold_out_n: int = 50
    skills: tuple[str, ...] = DEFAULT_SKILLS
    track_a_choice: str = TRACK_A_CHOICE_MODE
    compact_state_schema: str = COMPACT_STATE_SCHEMA_VERSION
    health: HealthScale = field(default_factory=lambda: DEFAULT_HEALTH)
    ranges_proxy: RangeBands = field(default_factory=RangeBands)
    ranges_mame: RangeBands = field(default_factory=RangeBands)

    def ranges_for_env(self) -> RangeBands:
        return self.ranges_proxy if self.env == "proxy" else self.ranges_mame

    def config_hash(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True)
        return hashlib.sha256(payload.encode()).hexdigest()[:12]


def _range_from(data: dict[str, Any] | None) -> RangeBands:
    if not data:
        return RangeBands()
    return RangeBands(
        throw=int(data.get("throw", 55)),
        near=int(data.get("near", 80)),
        far=int(data.get("far", 140)),
    )


def _health_from(data: dict[str, Any] | None) -> HealthScale:
    """Single shared HP scale — not per-env."""
    if not data:
        return DEFAULT_HEALTH
    return HealthScale(
        max_hp=int(data.get("max_hp", DEFAULT_HEALTH.max_hp)),
        low=int(data.get("low", DEFAULT_HEALTH.low)),
        mid=int(data.get("mid", DEFAULT_HEALTH.mid)),
        score_margin=int(data.get("score_margin", DEFAULT_HEALTH.score_margin)),
    )


def load_match_config(path: str | Path) -> MatchConfig:
    """Load shared MatchConfig from a track toml (track_a.toml / track_b.toml)."""
    cfg_path = Path(path)
    with cfg_path.open("rb") as f:
        data = tomllib.load(f)

    match = data.get("match", {})
    model = data.get("model", {})
    seeds = data.get("seeds", {})
    vocab = data.get("vocabulary", {})
    compact = data.get("compact_state", {})
    ranges = data.get("ranges", {})
    health = data.get("health", {})

    skills = tuple(str(s) for s in vocab.get("skills", DEFAULT_SKILLS))
    env_raw = str(match.get("env", "proxy"))
    if env_raw not in ("proxy", "mame"):
        raise ValueError(f"match.env must be 'proxy' or 'mame', got {env_raw!r}")

    # seeds.dev = [start, end] inclusive endpoints (PROTOCOL convention)
    dev = seeds.get("dev", [0, 49])
    if len(dev) != 2:
        raise ValueError("seeds.dev must be [start, end] inclusive endpoints")

    return MatchConfig(
        difficulty=int(match.get("difficulty", 3)),
        intent_hold_k=int(match.get("intent_hold_k", 6)),
        env=env_raw,  # type: ignore[arg-type]
        model=str(model.get("name", "tev1:0.8b")),
        character=str(match.get("character", "Ken")),
        seed_dev_start=int(dev[0]),
        seed_dev_end=int(dev[1]),
        hold_out_start=int(seeds.get("hold_out_start", 1000)),
        hold_out_n=int(seeds.get("hold_out_n", 50)),
        skills=skills,
        track_a_choice=str(vocab.get("track_a_choice", TRACK_A_CHOICE_MODE)),
        compact_state_schema=str(
            compact.get("schema_version", COMPACT_STATE_SCHEMA_VERSION)
        ),
        health=_health_from(health),
        ranges_proxy=_range_from(ranges.get("proxy")),
        ranges_mame=_range_from(ranges.get("mame")),
    )


def load_track_b_menus(
    path: str | Path,
    *,
    skills: tuple[str, ...] | None = None,
) -> dict[str, tuple[str, ...]]:
    """Load Track B ``[menus]`` from toml; every skill must be ⊆ shared ``V``.

    Kept outside ``MatchConfig`` so Track A ``config_hash`` (H43 freeze) is unchanged.
    """
    cfg_path = Path(path)
    with cfg_path.open("rb") as f:
        data = tomllib.load(f)
    if skills is None:
        vocab = data.get("vocabulary", {})
        skills = tuple(str(s) for s in vocab.get("skills", DEFAULT_SKILLS))
    v_set = set(skills)
    menus_raw = data.get("menus") or {}
    if not menus_raw:
        raise ValueError(f"no [menus] in {cfg_path}")
    menus: dict[str, tuple[str, ...]] = {}
    for cat, menu in menus_raw.items():
        items = tuple(str(s) for s in menu)
        for skill in items:
            if skill not in v_set:
                raise ValueError(
                    f"menus.{cat} skill {skill!r} is outside vocabulary.skills"
                )
        if len(items) > 6:
            raise ValueError(f"menus.{cat} has {len(items)} skills (>6)")
        menus[str(cat)] = items
    return menus

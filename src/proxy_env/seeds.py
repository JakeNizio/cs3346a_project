"""Decorrelated proxy seed factors — deterministic, well-mixed (US4).

Plan intent: do **not** drive every effect from ``S % 3``, and do **not**
assign opening distance in long contiguous blocks (``S // 27`` made seeds
0–49 all close-range and 50–99 all far — win-rate artifact).

Each factor is ``table[_mix(S, salt) % len]`` with a distinct salt so factors
are decorrelated and approximately uniform in any contiguous seed band
(dev 0–49, hold-out 1000–1049, …). Same S → same factors always.
"""

from __future__ import annotations

from dataclasses import dataclass

# Opening distance table (proxy world-x units).
DIST_TABLE: tuple[int, ...] = (90, 110, 130, 150, 170, 200)

TIMER_TABLE: tuple[int, ...] = (90, 95, 99)

# P2 hold lengths — seed-selected; P1 intent_hold_k stays locked in track_a.toml.
K_P2_TABLE: tuple[int, ...] = (4, 6, 8)

SPECIAL_PHASE_N: int = 5

# Distinct salts so factors don't collapse onto one modulus.
_SALT_THROW = 0xA11CE001
_SALT_SPECIAL = 0xA11CE002
_SALT_K = 0xA11CE003
_SALT_DIST = 0xA11CE004
_SALT_SIDE = 0xA11CE005
_SALT_TIMER = 0xA11CE006


def _mix(seed: int, salt: int) -> int:
    """Deterministic 32-bit mix (SplitMix-ish). Not cryptographic."""
    x = (int(seed) + salt) & 0xFFFFFFFF
    x = (x ^ (x >> 16)) * 0x7FEB352D & 0xFFFFFFFF
    x = (x ^ (x >> 15)) * 0x846CA68B & 0xFFFFFFFF
    x = x ^ (x >> 16)
    return int(x)


@dataclass(frozen=True)
class ProxySeedFactors:
    """Episode diversity derived from seed S. Rule table / damage are not here."""

    seed: int
    phase_throw: int
    phase_special: int
    k_p2: int
    open_dist: int
    open_side: int  # 0 = P1 left, 1 = P1 right
    timer_start: int


def derive_seed_factors(seed: int) -> ProxySeedFactors:
    """Map episode seed S → decorrelated, well-mixed factors (pure)."""
    s = int(seed)
    return ProxySeedFactors(
        seed=s,
        phase_throw=_mix(s, _SALT_THROW) % 3,
        phase_special=_mix(s, _SALT_SPECIAL) % SPECIAL_PHASE_N,
        k_p2=K_P2_TABLE[_mix(s, _SALT_K) % len(K_P2_TABLE)],
        open_dist=DIST_TABLE[_mix(s, _SALT_DIST) % len(DIST_TABLE)],
        open_side=_mix(s, _SALT_SIDE) % 2,
        timer_start=TIMER_TABLE[_mix(s, _SALT_TIMER) % len(TIMER_TABLE)],
    )

"""ROM-free proxy env (US4).

Emits ``own_health`` / ``opp_health`` on the canonical scale
``contracts.MAX_HP`` (160) — same band table as MAME.
Distance cutoffs may differ via ``[ranges.proxy]``; HP cutoffs must not.
"""

from proxy_env.env import ProxyEnv
from proxy_env.seeds import ProxySeedFactors, derive_seed_factors
from proxy_env.trajectory import step_record, trajectory_hash

__all__ = [
    "ProxyEnv",
    "ProxySeedFactors",
    "derive_seed_factors",
    "step_record",
    "trajectory_hash",
]

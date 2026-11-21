"""ROM-free proxy env (US4).

When implementing ProxyEnv: emit ``own_health`` / ``opp_health`` on the
canonical scale ``contracts.MAX_HP`` (160) — same band table as MAME.
Distance cutoffs may differ via ``[ranges.proxy]``; HP cutoffs must not.
"""

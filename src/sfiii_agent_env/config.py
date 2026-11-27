from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json


@dataclass(frozen=True)
class MatchConfig:
    """MAME/emulator knobs for SFIIIEnv.

    Shared research fields (difficulty, intent_hold_k, seeds, model, env) live in
    ``contracts.MatchConfig`` / ``configs/track_*.toml`` (US3). Keep these aligned
    when constructing the env (e.g. copy difficulty + intent_hold_k from contracts).
    """

    roms_path: str
    character: str = "Ken"
    difficulty: int = 3
    super_art: int = 1  # reserved; menu path best-effort for now
    frame_ratio: int = 3
    intent_hold_k: int = 6
    episode: str = "stage"  # stage = first to 2 round wins
    render_mode: str = "human"
    throttle: bool = False
    seed: int | None = 0
    env_id: str = "sfiii1"
    # cpu = arcade AI (default author mirror). wall = 2P versus + proxy P2 policy
    # driving P2 ports (same V / p2_decide; real SFIII physics, not proxy).
    p2_mode: str = "cpu"

    def config_hash(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True)
        return hashlib.sha256(payload.encode()).hexdigest()[:12]

from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json


@dataclass(frozen=True)
class MatchConfig:
    """Frozen match knobs written into every run log."""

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

    def config_hash(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True)
        return hashlib.sha256(payload.encode()).hexdigest()[:12]

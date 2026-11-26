# Local System One agent — setup and create

> **Stale / historical setup note (US8a).** Graded Track A System One already lives at  
> [`src/agents/system_one.py`](../src/agents/system_one.py): flat choice over locked skill vocab **`V`**,  
> soft criteria in `SKILL_CRITERIA`, `compact_state` v1. Shared `V` is frozen in  
> [`configs/track_a.toml`](../configs/track_a.toml) / [`src/contracts/vocabulary.py`](../src/contracts/vocabulary.py).  
> The six-intent menu + “create the agent” walkthrough below is a **pre-US5 intent-menu example —  
> non-graded**. Do not treat it as the scored interface. For improve/dev rules see  
> [`experiments/hypotheses.md`](../experiments/hypotheses.md) and [`docs/RESEARCH_PROTOCOL.md`](../docs/RESEARCH_PROTOCOL.md).

**Audience.** You (or a coding agent) wiring the first live Ollama System One P1 into this repo.  
**Depends on.** Heuristic baseline already working (`scripts/sfiii_baseline.py`).  
**Source of graded scope.** [`proposal/CS3346A_Project_Proposal.md`](../proposal/CS3346A_Project_Proposal.md)  
**Current architecture.** [`CONTEXT.md`](CONTEXT.md)

System One is **another intent source**, not a new button policy. It talks to the same `IntentExecutor` and `SFIIIEnv` as the heuristic.

---

## 0. What you are building

```text
obs (structured state)
        │
        ▼
┌───────────────────┐     Intent      ┌─────────────────┐
│ system_one agent  │ ──────────────► │ IntentExecutor  │
│ POST /v1/systemone│                 │ hold K steps    │
└───────────────────┘                 └────────┬────────┘
                                               │ MultiDiscrete
                                               ▼
                                          SFIIIEnv (MAME)
```

| Piece | Path | Status before this doc |
| --- | --- | --- |
| Env + RAM state | `src/sfiii_agent_env/` | Done |
| Intents + executor | `src/executor/` | Done (`throw` included) |
| Heuristic P1 | `src/agents/heuristic.py` | Done |
| System One P1 | `src/agents/system_one.py` | **Create** |
| One-stage script | `scripts/sfiii_system_one.py` | **Create** |

Default TA model: **`tev1:0.8b`**. Larger ladder members later: `tev1` / `tev1:4b`, `nimble`.

---

## 1. Prerequisites

- Linux, Python **3.12** via `uv` (same as the rest of the repo)
- Legal `sfiii3n.zip` under `$HOME/roms` (SHA256 in root `README.md`)
- `uv run python scripts/sfiii_baseline.py` already finishes one stage
- Ollama **≥ 0.35.0** (endpoint `/v1/systemone` does not exist before that)

No Capcom ROM in git. No paid cloud. No API key for local models.

---

## 2. Install / upgrade Ollama

```bash
ollama -v
# need 0.35.0+

# Linux upgrade/install (official script upgrades in place)
curl -fsSL https://ollama.com/install.sh | sh

ollama -v   # confirm again
```

If an old `ollama serve` is still running in the background after an upgrade, restart it (or reboot the service) so the new binary is what answers on `11434`.

**Exit check.** `ollama -v` prints `0.35.0` or higher.

---

## 3. Pull the decision model

Decision models are **not** for `ollama run` chat. Pull, then hit the API.

```bash
# Default for this course (small, TA-friendly)
ollama pull tev1:0.8b

# Optional size ladder later
# ollama pull tev1        # ~4B
# ollama pull nimble      # larger / more accurate, more VRAM
```

Rough disk: `tev1:0.8b` ≈ 0.8–1.5 GB; `tev1` ≈ 4.5 GB; `nimble` ≈ 9.5 GB.

**Exit check.** `ollama list` shows `tev1:0.8b`.

---

## 4. Smoke the System One API (no game yet)

```bash
curl -s http://localhost:11434/v1/systemone \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "tev1:0.8b",
    "state": {
      "own_health": 120,
      "opp_health": 90,
      "distance": 160,
      "own_super": 40,
      "timer": 80
    },
    "questions": {
      "intent": {
        "type": "choice",
        "instructions": "Pick Ken'\''s next high-level fighting intent.",
        "criteria": {
          "approach": "Move closer; opponent is far or you need pressure.",
          "retreat": "Create space; you are losing exchanges or low on HP.",
          "attack": "Strike; opponent is in poke range.",
          "block": "Hold defense; expect a hit.",
          "special": "Fire a special; you have meter and are in range.",
          "throw": "Grab; opponent is very close."
        }
      }
    }
  }' | python -m json.tool
```

Expect JSON with `answers.intent.choice` one of the six intents, plus `probabilities` / `confidence`.

Docs: [System One API](https://docs.ollama.com/api/systemone), [Decision models](https://docs.ollama.com/capabilities/decision), [tev1:0.8b](https://ollama.com/library/tev1:0.8b).

**Exit check.** One valid `choice` string. If you get 404, Ollama is too old or the server did not restart.

---

## 5. Create the agent module

Add `src/agents/system_one.py`. Keep it thin: build compact state → POST → parse intent → return an `Intent` literal.

Suggested shape (adjust names if you prefer, keep the contract):

```python
# src/agents/system_one.py
from __future__ import annotations

from typing import Any

import httpx

from executor.intents import INTENTS, Intent

DEFAULT_MODEL = "tev1:0.8b"
DEFAULT_URL = "http://localhost:11434/v1/systemone"

# Compact state only — Tev1 context is small; never send pixels/frame.
STATE_KEYS = (
    "own_health",
    "opp_health",
    "own_stun",
    "opp_stun",
    "own_super",
    "own_super_count",
    "own_super_max",
    "timer",
    "own_side",
    "distance",
    "own_wins",
    "opp_wins",
)

INTENT_CRITERIA = {
    "approach": "Move closer; opponent is far or you need pressure.",
    "retreat": "Create space; you are losing exchanges or low on HP.",
    "attack": "Strike; opponent is in poke range.",
    "block": "Hold defense; expect a hit.",
    "special": "Fire a special; you have meter and are in range.",
    "throw": "Grab; opponent is very close.",
}


def compact_state(obs: dict[str, Any]) -> dict[str, int]:
    return {k: int(obs[k]) for k in STATE_KEYS if k in obs}


def system_one_questions() -> dict[str, Any]:
    return {
        "intent": {
            "type": "choice",
            "instructions": "Pick Ken's next high-level fighting intent.",
            "criteria": INTENT_CRITERIA,
        }
    }


class SystemOneAgent:
    """P1 challenger: obs → Ollama System One → Intent."""

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        url: str = DEFAULT_URL,
        timeout_s: float = 30.0,
        fallback: Intent = "approach",
    ) -> None:
        self.model = model
        self.url = url
        self.timeout_s = timeout_s
        self.fallback = fallback
        self.last_raw: dict[str, Any] | None = None
        self.last_confidence: float | None = None

    def act(self, obs: dict[str, Any]) -> Intent:
        own_h = int(obs["own_health"])
        opp_h = int(obs["opp_health"])
        if own_h < 0 or opp_h < 0:
            return self.fallback  # loop should no-op until live anyway

        payload = {
            "model": self.model,
            "state": compact_state(obs),
            "questions": system_one_questions(),
        }
        with httpx.Client(timeout=self.timeout_s) as client:
            resp = client.post(self.url, json=payload)
            resp.raise_for_status()
            data = resp.json()

        self.last_raw = data
        answer = data["answers"]["intent"]
        choice = str(answer.get("choice", self.fallback))
        self.last_confidence = float(answer.get("confidence", 0.0))
        if choice not in INTENTS:
            return self.fallback
        return choice  # type: ignore[return-value]
```

Then export it from `src/agents/__init__.py`.

### Dependency

`httpx` (or `requests`) is not in `pyproject.toml` yet. Add one client library:

```bash
uv add httpx
```

Prefer `httpx` for a clean timeout API. Keep the agent free of MAME / Gym imports.

**Exit check.**

```bash
uv run python -c "
from agents.system_one import SystemOneAgent
fake = {
  'own_health': 120, 'opp_health': 90, 'own_stun': 0, 'opp_stun': 0,
  'own_super': 40, 'own_super_count': 0, 'own_super_max': 1,
  'timer': 80, 'own_side': 0, 'distance': 160, 'own_wins': 0, 'opp_wins': 0,
}
a = SystemOneAgent()
print(a.act(fake), a.last_confidence)
"
```

---

## 6. Create the one-stage script

Copy `scripts/sfiii_baseline.py` → `scripts/sfiii_system_one.py` and swap the brain:

- Construct `SystemOneAgent(model=os.environ.get("SFIII_MODEL", "tev1:0.8b"))`
- When `executor.empty()`, call `agent.act(obs)` instead of `heuristic(obs)`
- Keep the same live-check, special attempt counter, round-done `executor.clear()`, and “do not resize the MAME window” note
- Print `intent`, `confidence`, distance, HP every few decisions so you can see stalls

Call **once per intent commit** (when the queue empties), not every `env.step`. With `intent_hold_k=6` and `frame_ratio=3`, that is about 18 emulator frames between model calls. Calling every step will freeze the match.

```bash
export SFIII_ROMS="$HOME/roms"
# optional: export SFIII_MODEL=tev1:0.8b
uv run python scripts/sfiii_system_one.py
```

**Exit check.** One visible stage finishes. Console shows System One intents (not only heuristic-looking spam). Process exits after 2 round wins either side.

---

## 7. Prompt / state rules that matter

1. **Structured state only** — health, stun, super, timer, side, distance, wins. No `frame`.
2. **Keep it short** — Tev1-style models train on short prompts; dump less, not more.
3. **Same intent vocabulary** as `executor.intents.INTENTS` so the executor never sees unknown labels.
4. **Between-round banners** — `health < 0` → no-op buttons; do not burn a model call if you can skip.
5. **Specials** — still go through the hadouken macro; count attempts the same way as the baseline.
6. **Fallback** — if Ollama is down or returns garbage, fall back to a safe intent (or heuristic) and log it; do not crash the stage mid-eval.

Optional later questions (proposal): punish window `noul`, aggression `score`. Do not block v1 on those.

---

## 8. Done checklist

- [ ] `ollama -v` ≥ 0.35.0
- [ ] `ollama list` includes `tev1:0.8b`
- [ ] curl smoke returns a valid `choice`
- [ ] `src/agents/system_one.py` + `httpx` dependency
- [ ] fixture `act()` works without starting MAME
- [ ] `scripts/sfiii_system_one.py` finishes one stage on open MAME
- [ ] Decisions only when the executor queue is empty

---

## 9. Out of scope for this setup pass

- Proxy fighter env (still planned for TA path; same agent should plug in later)
- Batch eval / size ladder CSV (`src/eval/`)
- Decision-log replay for machines without Ollama
- Slow chat-LLM strategist ([`slow_fast_agent_memory.md`](slow_fast_agent_memory.md))

Wire those after one live stage with System One looks sane.

---

## 10. Ops gotchas

| Symptom | Likely cause |
| --- | --- |
| 404 on `/v1/systemone` | Ollama &lt; 0.35 or old server still running |
| Match freezes / MAME looks stuck | Calling System One every step instead of every K |
| FIFO / MAME dies | Resized or clicked the MAME window |
| Nonsense intents | State too huge, or criteria labels ≠ executor intents |
| Python import fails on 3.14 | Use `uv` + project pin 3.12 |
| ROM / character select flakes | Same as baseline; see `CONTEXT.md` ops gotchas |

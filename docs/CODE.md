# Code map

Graded fights are proxy matches. Both players choose a skill from one locked list, `V`. The proxy resolves that skill with its own physics. Street Fighter III uses the same skill names on the real game. That path is optional and needs a ROM you supply.

## One decision

The environment emits a raw observation: health, distance, timer, and air flags. `src/contracts/compact_state.py` turns that into a short natural-language state. The agent returns one skill from `V`.

On the proxy, that skill is applied immediately. On Street Fighter III, `src/executor/` turns it into a button plan and holds the plan for `K` frames. `intent_hold_k` in the config is 6.

A stage ends when one player wins 2 rounds.

## Configs

`configs/track_a.toml` is the flat setup. The model sees every skill in `V`. The file also holds the range bands, health cutoffs, hold length, and the hold-out seeds 1000–1049.

`configs/track_b.toml` keeps the same `V` and adds the hierarchical menus. Code picks the menu from the state. The model picks a skill inside that menu.

## `src/contracts`

Shared types for both environments.

| File | What it is |
| --- | --- |
| `vocabulary.py` | The locked skill list `V` |
| `obs.py` | Raw observation keys both environments fill |
| `config.py` | Loads a toml file into `MatchConfig` |
| `compact_state.py` | The text the model actually reads |

## `src/agents`

| File | What it is |
| --- | --- |
| `heuristic.py` | Range and health rules. No model. |
| `system_one.py` | Local Ollama, flat choice over all of `V`. The H43 teaching text is in this file. |
| `staged_skills.py` | Same teaching text, smaller menu. This is the hierarchical agent. |

System One calls Ollama at `OLLAMA_HOST`. The review commands start that service.

## `src/proxy_env`

The graded Gymnasium environment. No ROM.

| File | What it is |
| --- | --- |
| `env.py` | One stage. First to 2 round wins. |
| `physics.py` | Movement, range, and damage for each skill |
| `p2.py` | The scripted opponent. It also picks from `V`. |
| `seeds.py` | Opening layout derived from the match seed |
| `trajectory.py` | Record of the stage |

The same seed and the same skill list always produce the same stage. That is why a replay can check the saved wins and health margins.

## `src/executor`

Street Fighter III only. `executor.py` and `skills.py` turn a skill name into the button sequence MAME expects, then hold it.

## `src/sfiii_agent_env`

The optional real game. It reads RAM, drives MAME, and fills the same observation keys as the proxy. It starts only when `roms/sfiii3n.zip` is present. `scripts/check_rom.sh` checks the file hash and refuses anything else.

## `src/eval`

| File | What it is |
| --- | --- |
| `proxy_trial.py` | Plays one proxy stage |
| `trial_runner.py` | Plays one Street Fighter III stage |
| `metrics.py` | Wilson interval, health-margin interval, latency, paired differences |
| `replay.py` | Plays a saved skill log back through the proxy |
| `aggregate.py` | Builds the summary for a set of stages |
| `fixture_pack.py` | Reads the committed fixture layout |

Wins and health must match the saved summary. Latency is the original decision time stored with that summary. A replay does not call the model, so it does not reproduce latency by playing.

## `src/logging_util`

`decision_log.py` writes the per-decision JSONL. The fixtures are packed from those logs.

## Scripts the review runs

| Script | What it is |
| --- | --- |
| `scripts/review_scores.py` | Replays all five fixtures and prints the score table |
| `scripts/run_eval.py` | One live proxy fight |
| `scripts/sfiii_eval_trials.py` | One live Street Fighter III stage |
| `scripts/with_xvfb_record.sh` | Records that stage to `video/system_one.mp4` without opening a window |
| `scripts/check_rom.sh` | ROM hash gate. The Street Fighter image runs this first. |

## Fixtures and results

`experiments/fixtures/` holds the five scored proxy logs. Each directory has `decisions.jsonl` (the skills that were played) and `summary.json` (the saved win rate, health margin, and latency).

`results/` holds the written score reports and the paired JSON. `results/us10_behaviour_compare.json` is the job-compliance comparison. Replay does not rebuild that file.

## Docker

`Dockerfile.proxy` is the review image. `Dockerfile` is the Street Fighter image. `docker-compose.yml` runs Ollama on CPU. `docker-compose.gpu.yml` adds the NVIDIA device. A GPU command passes both compose files, or `run` recreates Ollama without the device.

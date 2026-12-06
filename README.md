# System One vs a locked heuristic

Graded artifact for CS3346A. A local System One decision model and a locked heuristic share one action vocabulary and fight a scripted opponent in a proxy fighting game. Street Fighter III on MAME is an optional transfer check. It needs a ROM you supply yourself. Do not commit that ROM.

`main` is the research notebook. Grade this branch.

Start with [`ACADEMIC_REVIEW.md`](ACADEMIC_REVIEW.md). That file is the review: read the paper, replay the scored fights, and play one stage. [`docs/CODE.md`](docs/CODE.md) is the map of the code that remains on this branch.

## What to read

| Path | What it is |
| --- | --- |
| `report/final_report.pdf` | Submission paper |
| `ACADEMIC_REVIEW.md` | How to check the scores and run a fight |
| `docs/CODE.md` | Where each remaining piece of code lives |
| `results/us9_track_a_holdout.md` | Proxy hold-out: flat System One vs the heuristic, and the size ladder |
| `results/us9b_mame_mirror.md` | Street Fighter III transfer check |
| `results/us10_track_b.md` | Hierarchical menus vs flat choice |
| `results/us10_controllability_st_mk.md` | Soft-text controllability note |

## Frozen setup

The H43 teaching text and the hierarchical menus in this branch match commit `a3aeabd`. They have not changed since that commit. Scored proxy runs use seeds 1000–1049 and `tev1:0.8b`.

`configs/track_a.toml` holds the knobs: ranges, health cutoffs, hold length, and the action vocabulary. Eval logs a checksum of those knobs, `99f9572bd2c5`.

## Layout

```text
src/contracts/        shared observation, config, and skill list V
src/agents/           heuristic, flat System One, hierarchical menus
src/proxy_env/        graded game: physics, scripted opponent, seeds
src/executor/         Street Fighter button plans
src/sfiii_agent_env/  optional MAME environment
src/eval/             one stage, metrics, replay
configs/              track_a.toml, track_b.toml
scripts/              review, one proxy fight, optional Street Fighter recording
experiments/fixtures/ scored proxy logs
results/              written score reports
report/final_report.pdf  submission PDF
```

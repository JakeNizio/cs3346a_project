# Academic review

Grade this branch. `main` is the research notebook. Three steps are enough to review the project. Anything past that is optional.

The scored fights are proxy matches on seeds 1000–1049. System One is stochastic, so a fresh model run is not how you check the table. The check is a replay of the skills that were actually played.

## Prerequisites

- **Docker** with Compose. Docker Desktop works on Windows and macOS. It must be running before you start.
- **Disk space and internet.** The first run builds the proxy image and downloads the `tev1:0.8b` model. Both take a while.
- **Ollama is not needed on your machine.** It runs inside a container.
- **GPU path only:** an NVIDIA GPU with drivers and Docker GPU support set up. Skip this if you use the CPU path.
- **Optional, Street Fighter III only:** a legal `sfiii3n.zip` in the `roms/` folder. Do not commit it.

## 1. Read the paper

The submission paper is `report/final_report.pdf`.

These are the proxy numbers in that paper. Step 2 reprints them.

| Challenger | Win rate | Wilson 95% CI | HP margin | Latency median [IQR] ms |
| --- | ---: | --- | ---: | --- |
| Heuristic | 0.34 | [0.224, 0.478] | −5.56 | 0.001 [0.000, 0.001] |
| `tev1:0.8b` | 0.62 | [0.482, 0.741] | +8.34 | 41.2 [40.8, 41.6] |
| `tev1` mid | 0.36 | [0.241, 0.499] | −2.92 | 136.6 [136.2, 137.0] |
| `nimble` | 0.74 | [0.604, 0.841] | +7.74 | 208.9 [208.5, 210.0] |
| Staged `tev1:0.8b` | 0.62 | [0.482, 0.741] | +14.42 | 22.0 [21.5, 24.0] |

HP margin is your health minus the opponent’s health at the end of the stage, averaged over the 50 seeds. Latency is the original decision time on the machine that ran the models.

Same seeds, treatment minus baseline:

| Contrast | Win-rate difference | HP difference |
| --- | --- | --- |
| `tev1:0.8b` − heuristic | +28.0 pp [+14.0, +42.0] | +13.9 [+5.3, +22.5] |
| `tev1` mid − heuristic | +2.0 pp [−20.0, +24.0] | +2.6 [−10.4, +15.7] |
| `nimble` − heuristic | +40.0 pp [+26.0, +54.0] | +13.3 [+6.0, +20.6] |
| Staged − flat `tev1:0.8b` | +0.0 pp [−16.0, +16.0] | +6.1 [−3.0, +15.1] |

The paper text writes the last HP interval as [−3.7, +15.9]. The fixtures recompute [−3.0, +15.1]. The mean is +6.1 either way, and the interval includes zero.

Street Fighter III, N=20, is anecdotal. Heuristic win rate 0.15, `tev1:0.8b` 0.20, paired difference +5.0 pp [−10.0, +20.0]. That interval includes zero. Those fights are not in the replay set.

## 2. Check the proxy scores

This replays all five saved fights. It does not start Ollama and it does not need a ROM. The first run builds the proxy image.

```bash
docker compose --profile proxy run --no-deps --rm proxy-agent \
  python scripts/review_scores.py
```

You should see `OK` and the win rate and HP margin for each row in the table above, then the saved intervals, then the four paired lines, then `Review OK`.

Win rate and HP margin were just replayed. The Wilson intervals, HP intervals, and latency lines are the saved values from the original runs. The paired lines are computed from those replays.

## 3. Play one fight

### Heuristic

This plays the heuristic against the scripted opponent for seed 1000. No model and no ROM. The heuristic is deterministic, so this fight should match the saved record.

```bash
docker compose --profile proxy run --no-deps --rm proxy-agent \
  python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent heuristic \
  --seeds 1000 --n 1 --hold-out
```

Look for this line:

```text
trial 0 done result=loss wins=0-2 margin=-20 decisions=8
```

That is a finished stage: the heuristic lost 0–2, and the last round ended 20 HP behind. The JSON above that line is the run plan. The JSON below it is the one-fight summary.

### System One

System One is the agent from the paper. One stage is enough. The result will not match the saved table, because the model is stochastic. What you are checking is that it chooses skills and finishes a fight.

Follow one path only. `run` recreates Ollama to match the files in that command, so stay inside the path you started.

Look for a line of this shape:

```text
trial 0 done result=win wins=2-0 margin=40 decisions=12
```

`result` may be `win` or `loss`. The margin and the decision count will differ from that example. `latency_median_iqr_ms` in the summary is the model deciding.

#### CPU

Decision time will be on the order of a second, slower than the 41 ms in the table. That is fine.

```bash
docker compose --profile proxy up -d ollama
docker compose --profile proxy exec ollama ollama pull tev1:0.8b
docker compose --profile proxy run --rm proxy-agent \
  python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent system_one \
  --model tev1:0.8b --seeds 0 --n 1
docker compose --profile proxy stop ollama
```

#### NVIDIA GPU

Use these files for every command. Decision time can sit near the 41 ms in the table.

```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up -d ollama
docker compose -f docker-compose.yml -f docker-compose.gpu.yml exec ollama ollama pull tev1:0.8b
docker compose -f docker-compose.yml -f docker-compose.gpu.yml --profile proxy run --rm proxy-agent \
  python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent system_one \
  --model tev1:0.8b --seeds 0 --n 1
docker compose -f docker-compose.yml -f docker-compose.gpu.yml stop ollama
```

## Optional review

### Street Fighter III

Two stages from the original N=20 run are already recorded. Seed 1013 is a 2–1 win: `video/mame_s1_seed1013_replay.mp4`. Seed 1014 is a 0–2 loss: `video/mame_s1_seed1014_replay.mp4`. Both were replayed from the saved decisions, so they match those stages.

To record a new stage, you need a legal `sfiii3n.zip` in the `roms/` folder at the root of this repo. The image checks the file hash and will not start otherwise. The ROM stays out of git.

This records one System One stage against the same scripted P2 wall used in the scored proxy fights. The clip is `video/system_one.mp4`. It does not open a window, and it will not reprint the N=20 table. The model is stochastic.

Follow one path only. `run` recreates Ollama to match the files in that command.

#### CPU (this can take a very long time depending on your hardware)

```bash
docker compose --profile sfiii up -d ollama
docker compose --profile sfiii exec ollama ollama pull tev1:0.8b
docker compose --profile sfiii run --rm sfiii-agent \
  scripts/with_xvfb_record.sh video/system_one.mp4 -- \
  python scripts/sfiii_eval_trials.py --roms /roms \
  -n 1 --agent system_one --model tev1:0.8b --seed 0 --p2 wall \
  --throttle --post-hold-s 5
docker compose --profile sfiii stop ollama
```

#### NVIDIA GPU (~5 minutes)

```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up -d ollama
docker compose -f docker-compose.yml -f docker-compose.gpu.yml exec ollama ollama pull tev1:0.8b
docker compose -f docker-compose.yml -f docker-compose.gpu.yml --profile sfiii run --rm sfiii-agent \
  scripts/with_xvfb_record.sh video/system_one.mp4 -- \
  python scripts/sfiii_eval_trials.py --roms /roms \
  -n 1 --agent system_one --model tev1:0.8b --seed 0 --p2 wall \
  --throttle --post-hold-s 5
docker compose -f docker-compose.yml -f docker-compose.gpu.yml stop ollama
```

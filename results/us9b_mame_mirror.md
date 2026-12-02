# US9b — MAME mirror (author / not graded)

**Date:** 2026-12-01  
**Track A freeze:** H43 soft text (proxy graded hash `99f9572bd2c5`)  
**Seeds:** `1000–1019` (N=20)  
**Env:** MAME `sfiii3n` · `--p2 wall` (same frozen `p2_decide` / `V` as proxy; real SFIII physics)  
**Throttle:** off (uncapped). Re-record highlight seeds later with `--throttle` if needed for video.  
**Run commit:** `bc82a21`

Raw dumps (gitignored): `results/runs/us9b_mame_*_1000_1019/`.

## Per-agent (MAME)

| Challenger | WR | Wilson 95% CI | HP margin mean [95% CI] | Latency median [IQR] ms |
| --- | ---: | --- | --- | --- |
| heuristic | 0.15 | [0.052, 0.360] | −57.2 [−81.8, −32.6] | 0.002 [0.002, 0.002] |
| tev1:0.8b | 0.20 | [0.081, 0.416] | −47.7 [−65.3, −30.0] | 41.6 [41.5, 41.6] |

MatchConfig hashes (MAME `MatchConfig`, includes `env_id`): heuristic `2f776fa0e161`, system_one `6c286a3ad9f9`. Soft criteria still H43; not the proxy freeze hash.

## Paired Δ (same seeds; bootstrap 10k)

| Contrast | Δ WR (pp) | Bootstrap 95% CI | HP Δ mean [95% CI] | Notes |
| --- | ---: | --- | --- | --- |
| tev1:0.8b − heuristic | +5.0 | [−10.0, +20.0] | +9.6 [−14.3, +33.4] | Not RQ1; CI crosses 0 |

Reproduce:

```bash
uv run python scripts/paired_holdout.py \
  --treatment results/runs/us9b_mame_tev1_0.8b_1000_1019 \
  --control results/runs/us9b_mame_heuristic_1000_1019 \
  --label 'mame tev1:0.8b − heuristic'
```

## Notes

- Graded RQ1 remains the **proxy** table (`results/us9_track_a_holdout.md`). This mirror is transfer/sanity + video path only.
- Both P1s struggle vs the scripted wall under real SFIII physics (WR 0.15 / 0.20). Absolute levels are **not** comparable 1:1 to proxy WR.
- Direction agrees weakly with proxy (S1 ≥ heuristic) but effect is small and noisy at N=20.
- Intent mix: heuristic still heavy on retreat / tick_throw / hadouken; `tev1:0.8b` uses more shoryu / st_mp / block.

## Artifacts

| Path | Role |
| --- | --- |
| `results/runs/us9b_mame_heuristic_1000_1019/` | heuristic trials + summary |
| `results/runs/us9b_mame_tev1_0.8b_1000_1019/` | System One trials + summary |
| `results/us9b_mame_paired.json` | paired Δ JSON |

## Video paths (gitignored under `video/`)

| Path | Role |
| --- | --- |
| `video/smoke_20261202T031118Z.mp4` | Docker `record-smoke` validation (~3.4 MB) |
| `video/us12_mame_heuristic_seed1000_wall.mp4` | US12 demo clip — throttled heuristic seed 1000, `--p2 wall` |

Re-record another seed if needed:

```bash
SFIII_RECORD_OUT=video/us12_mame_tev1_0.8b_seedXXXX_wall.mp4 \
  scripts/docker_sfiii.sh --gpu record -- \
  -n 1 --agent system_one --model tev1:0.8b --seed XXXX --p2 wall --throttle
```

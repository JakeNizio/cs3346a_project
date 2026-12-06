# US9b — MAME mirror (author / not graded)

**Date:** 2026-12-01  
**Track A freeze:** H43 soft text (proxy graded hash `99f9572bd2c5`)  
**Seeds:** `1000–1019` (N=20)  
**Env:** MAME `sfiii3n` · `--p2 wall` (same frozen `p2_decide` / `V` as proxy; real SFIII physics)  
**Throttle:** off (uncapped). Re-record highlight seeds later with `--throttle` if needed for video.  
**Run commit:** `bc82a21`

This branch keeps the table and `results/us9b_mame_paired.json`. The raw MAME logs stay on `main`. These fights are not in the proxy replay set.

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

The saved paired numbers are `results/us9b_mame_paired.json`.

## Notes

- Graded RQ1 remains the **proxy** table (`results/us9_track_a_holdout.md`). This mirror is transfer/sanity + video path only.
- Both P1s struggle vs the scripted wall under real SFIII physics (WR 0.15 / 0.20). Absolute levels are **not** comparable 1:1 to proxy WR.
- Direction agrees weakly with proxy (S1 ≥ heuristic) but effect is small and noisy at N=20.
- Intent mix: heuristic still heavy on retreat / tick_throw / hadouken; `tev1:0.8b` uses more shoryu / st_mp / block.

## Artifacts

| Path | Role |
| --- | --- |
| `results/us9b_mame_paired.json` | paired Δ JSON |

A new Street Fighter recording is the optional section of `ACADEMIC_REVIEW.md`. It writes `video/system_one.mp4` and does not reprint this N=20 table.

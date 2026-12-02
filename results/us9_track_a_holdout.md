# US9 — Track A proxy hold-out (scored)

**Date:** 2026-11-26  
**Freeze:** H43 · `config_hash=99f9572bd2c5` · freeze commit `875cb42`  
**Seeds:** `1000–1049` (N=50) · `--hold-out`  
**Env:** proxy · `configs/track_a.toml`  
**Run commit (meta):** `5d667be` (post-freeze tooling; soft text / hash unchanged)

Raw dumps (gitignored): `results/runs/us9_*_1000_1049/`.

## Per-agent (proxy)

| Challenger | WR | Wilson 95% CI | HP margin mean [95% CI] | Latency median [IQR] ms |
| --- | ---: | --- | --- | --- |
| heuristic | 0.34 | [0.224, 0.478] | −5.56 [−15.36, 4.24] | 0.001 [0.000, 0.001] |
| tev1:0.8b | 0.62 | [0.482, 0.741] | +8.34 [−0.90, 17.58] | 41.2 [40.8, 41.6] |
| tev1 (~4B) | 0.36 | [0.241, 0.499] | −2.92 [−9.95, 4.11] | 136.6 [136.2, 137.0] |
| nimble (~9B) | 0.74 | [0.604, 0.841] | +7.74 [0.04, 15.44] | 208.9 [208.5, 210.0] |

All four runs: `config_hash=99f9572bd2c5` (matches freeze).

## Paired Δ vs heuristic (same seeds; bootstrap 10k)

| Contrast | Δ WR (pp) | Bootstrap 95% CI | HP Δ mean [95% CI] | +10pp? |
| --- | ---: | --- | --- | --- |
| **tev1:0.8b − heuristic (RQ1)** | **+28.0** | **[+14.0, +42.0]** | +13.9 [+5.3, +22.5] | **PASS** |
| tev1 − heuristic (ladder) | +2.0 | [−20.0, +24.0] | +2.6 [−10.4, +15.7] | n/a (not primary) |
| nimble − heuristic (ladder) | +40.0 | [+26.0, +54.0] | +13.3 [+6.0, +20.6] | n/a (not primary) |

Primary threshold is **+10pp on `tev1:0.8b` only** — **PASS**.

Reproduce paired numbers:

```bash
uv run python scripts/paired_holdout.py \
  --treatment results/runs/us9_tev1_0.8b_1000_1049 \
  --control results/runs/us9_heuristic_1000_1049 \
  --label 'tev1:0.8b − heuristic'
```

## Size ladder notes (descriptive)

Same frozen H43 criteria/instructions for all System One rungs.

- `tev1:0.8b` strong lift vs heuristic; skill mix includes hadouken/shoryu/walk_in/st_mp/block.
- `tev1` (~4B) did **not** improve over heuristic on this proxy task (WR 0.36); mix skewed to st_mk/cr_lk/shoryu, **0 hadouken**.
- `nimble` highest WR (0.74) but ~5× latency of 0.8b.

## MAME mirror

**Done 2026-12-01 (US9b):** N=20 seeds `1000–1019`, `--p2 wall`, uncapped. Table: [`us9b_mame_mirror.md`](us9b_mame_mirror.md). Heuristic WR 0.15 · `tev1:0.8b` WR 0.20 · paired Δ **+5pp** CI [−10, +20] (not RQ1). Graded path remains proxy.

## Artifacts

| Path | Role |
| --- | --- |
| `results/runs/us9_heuristic_1000_1049/` | heuristic trials + summary |
| `results/runs/us9_tev1_0.8b_1000_1049/` | primary System One |
| `results/runs/us9_tev1_1000_1049/` | size ladder mid |
| `results/runs/us9_nimble_1000_1049/` | size ladder large |
| `results/us9_paired.json` | paired Δ JSON |
| `scripts/paired_holdout.py` | paired bootstrap CLI |
| `results/us9b_mame_mirror.md` | US9b MAME mirror table |
| `results/us9b_mame_paired.json` | MAME paired Δ JSON |
| `video/us12_mame_heuristic_seed1000_wall.mp4` | US12 MAME clip (gitignored) |

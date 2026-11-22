# US4 dev check — heuristic vs frozen P2 (proxy)

**Date:** 2026-11-22  
**Config:** `DEFAULT_PRESSURE=2`; linger A/B below.

## Large-N linger A/B (1000 stages each)

Bands: `0–199`, `200–399`, `500–699`, `1000–1199`, `1200–1399` (200 each).

| Condition | Overall WR | Wins |
| --- | --- | --- |
| Linger **OFF** (`ticks=0`) | **0.471** | 471/1000 |
| Linger **ON** (`ticks=3`, current) | **0.438** | 438/1000 |
| Delta | **−0.033** | −33 |

Linger lowers heuristic WR ~3pp overall; effect is real but modest. Band WRs stay in ~0.36–0.55.

### WR by `open_dist` (linger ON)

| Dist | WR |
| --- | --- |
| 90, 110 | **0.000** (hard cliff) |
| 130 | 0.833 |
| 150 | 0.920 |
| 170 | 0.571 |
| 200 | 0.253 |

Distance still dominates more than linger.

## Small-band snapshot (linger ON)

| Band | WR |
| --- | --- |
| 0–49 | 0.620 |
| 1000–1049 | 0.440 |

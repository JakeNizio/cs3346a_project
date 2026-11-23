# Proxy heuristic vs frozen P2 — dev checks

**Config:** linger ON (`FIREBALL_LINGER_TICKS=3`); shared `V`; P2 rules unchanged.

## Post-US6 fight-shaped recal (2026-11-22)

Hit/chip ~40% of US4 baseline (`docs/PROXY_PHYSICS.md`). Measured with hold-gated heuristic (`scripts/proxy_heuristic_dev_check.py`).

| Band | N | Heuristic WR | Mean decisions / stage | Mean decisions / round |
| --- | --- | --- | --- | --- |
| Dev `0–49` | 50 | **0.420** (21/50) | 27.68 | **11.53** |
| Hold-out preview `1000–1049` | 50 | **0.340** (17/50) | 19.14 | 8.54 |

**Gate:** WR not trivially ≈0% or ≈100% — **pass** on dev.  
**Fight shape:** ~11–12 decisions/round (was ~2–3 on US4 damage) — **pass**.

Do not retune physics again after Track A freeze.

## US4 baseline archive (pre-recal, 2026-11-22)

Large-N linger A/B (1000 stages each) on **US4 damage rows**:

Bands: `0–199`, `200–399`, `500–699`, `1000–1199`, `1200–1399` (200 each).

| Condition | Overall WR | Wins |
| --- | --- | --- |
| Linger **OFF** (`ticks=0`) | **0.471** | 471/1000 |
| Linger **ON** (`ticks=3`) | **0.438** | 438/1000 |
| Delta | **−0.033** | −33 |

### WR by `open_dist` (linger ON, US4 damage)

| Dist | WR |
| --- | --- |
| 90, 110 | **0.000** (hard cliff) |
| 130 | 0.833 |
| 150 | 0.920 |
| 170 | 0.571 |
| 200 | 0.253 |

### Small-band snapshot (linger ON, US4 damage)

| Band | WR |
| --- | --- |
| 0–49 | 0.620 |
| 1000–1049 | 0.440 |

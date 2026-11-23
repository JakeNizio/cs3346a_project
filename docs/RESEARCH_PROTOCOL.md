# Research protocol

**Status:** US6 eval harness live (2026-11-22); improve loop / freeze in US8.  
Full rules: [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §4–§5. CLI: `scripts/run_eval.py`.

## Loop

```text
US6 eval harness
  → (scheduled) proxy fight-shaped physics recalibration on dev seeds
  → seed v0 from heuristic bands → dev seeds 0–49 (N≤15)
  → one hypothesis change → gate vs heuristic
  → freeze (config hash + commit) → hold-out 1000–1049 (N≥50)
  → write table once
```

## Proxy physics window (operator lock — 2026-11-22)

US5 review: current damage/`K` yields ~2–3 decisions per round — too toy vs SFIII-shaped narrative.  
**Recalibrate once after US6, before US8 improve / Track A freeze.** Details: [`PROXY_PHYSICS.md`](PROXY_PHYSICS.md). No physics edits after freeze.

## Rules (locked)

1. Seed v0 from heuristic decision surface — not craft atomic gates.
2. One change per iteration (prompt **or** criteria order **or** single threshold). Physics recalibration is a **separate** pre-improve pass — do not mix with prompt edits.
3. Dev budget ≤15 stages on seeds `0–49`.
4. Promotion: ≥5pp vs heuristic on dev **or** clear HP-margin lift + non-collapsed skill histogram.
5. Hold-out only on frozen configs; **no edits** after freeze (includes proxy damage rows).
6. Size ladder: freeze prompts on `tev1:0.8b`; larger models get the **same** criteria.
7. Track B: same rules; freeze menus before hold-out.
8. Failure to hit +10pp is a reported result, not a license to infinite craft.

## Metrics (locked suite)

- Stage win rate + Wilson 95% CI  
- Mean HP margin + 95% CI  
- Latency median [IQR]  
- Skill mix / entropy (collapse check)  
- Paired Δ + bootstrap CI for RQ1 / RQ3  

Primary success criterion (reported): ≥+10pp win rate vs heuristic for **`tev1:0.8b`** only.

## Test sequence

See [`../experiments/PROTOCOL.md`](../experiments/PROTOCOL.md) and plan §5.

# Research protocol

**Status:** US9 Done — Track A hold-out scored on H43 (2026-11-26); primary +10pp PASS. US9b MAME mirror Done (2026-12-01). US10 Track B Done (2026-12-02; Δ WR 0pp vs flat). US11 first PDF at `report/build/paper.pdf`. **Next = US11b** (manual rewrite from scratch via `report/DRAFT_NOTES.md`) → US12 / **US13** (grading branch; keep `main`).  
Full rules: [`RESEARCH_PLAN.md`](RESEARCH_PLAN.md) §4–§5. CLI: `scripts/run_eval.py`. Stories: [`../PROJECT_MANAGEMENT.md`](../PROJECT_MANAGEMENT.md). Flat-menu attractor notes: [`../experiments/hypotheses.md`](../experiments/hypotheses.md).

## US8a → US8b split

| | US8a (prep) — **Done** | US8b (improve) — **Done / frozen H43** |
| --- | --- | --- |
| Goal | Repo ready for scientific loop | Hands-on criteria edits on dev only |
| Deliverable | [`experiments/hypotheses.md`](../experiments/hypotheses.md) template + `--hold-out` guard | Filled hyp rows + freeze record (`99f9572bd2c5` / `875cb42`) |
| Seeds | Guard refuses `1000–1049` without `--hold-out` | Dev `0–49`, N≤15 per iteration |
| Criteria edits | None | Soft criteria / order / versioned compact_state labels only — **locked after freeze** |

## Loop

```text
US6 eval harness
  → proxy fight-shaped physics recalibration (done 2026-11-22)
  → US8a: hypotheses.md + hold-out seed guard + protocol pointers (done)
  → US8b: seed v0 → dev 0–49 (N≤15) → promote/log → freeze H43 (done 2026-11-26)
  → hold-out 1000–1049 (N≥50, --hold-out)  ← DONE (US9, 2026-11-26)
  → write table once (`results/us9_track_a_holdout.md`)
  → US9b MAME mirror N≥20  ← DONE (2026-12-01)
  → US10 Track B: staged category→menu ⊆ same V (RQ3; controllability + WR)
       — do not retune H43 Track A soft text
```

## Proxy physics window (operator lock — 2026-11-22)

US5 review: US4 damage/`K` yielded ~2–3 decisions per round — too toy vs SFIII-shaped narrative.  
**Recal done after US6 (2026-11-22):** ~40% hit/chip; heuristic WR 0.420 on seeds `0–49`; ~11.5 decisions/round. Details: [`PROXY_PHYSICS.md`](PROXY_PHYSICS.md). **No further physics edits after Track A freeze.**

## Rules (locked)

1. Seed v0 from heuristic decision surface — not craft atomic gates.
2. Prefer constrained **≤3** soft-text packages when multi-change gates pass in [`experiments/hypotheses.md`](../experiments/hypotheses.md) / `.cursor/skills/us8b-improve` (named weaknesses; cross-band or cross-field complementary roles; after known solo failure **or** dead-skill/inert-solo story; dual-field in notes). Single-lever is the fallback. Physics recalibration is a **separate** pre-improve pass — do not mix with prompt edits.
3. Dev budget ≤15 stages on seeds `0–49`. Log every iteration in [`experiments/hypotheses.md`](../experiments/hypotheses.md).
4. Promotion (working baseline): keep a hyp when it clearly helps on the fixed dev band (≥5pp vs heuristic **or** clear HP-margin lift + non-collapsed skill mix). Log **why** in [`experiments/hypotheses.md`](../experiments/hypotheses.md). Intermediate promote ≠ freeze.
5. Hold-out only on frozen configs (`run_eval.py --hold-out`); **no edits** after freeze (includes proxy damage rows).
6. Size ladder: freeze prompts on `tev1:0.8b`; larger models get the **same** criteria.
7. Track B: same rules; freeze menus before hold-out.
8. Failure to hit +10pp is a reported result, not a license to infinite craft.

**Allowed Track A improve surface:** soft criteria / order / versioned `compact_state` labels — not `V`, physics, heuristic, or Track B menus. See hyp log header.

## Promote commits vs freeze

| Event | What to do | Git meaning |
| --- | --- | --- |
| Intermediate `promote=y` | Commit kept soft text + hyp log | Bookmark for **agent files** (e.g. `src/agents/system_one.py`) |
| Track A **freeze** (→ US9) | Commit again; fill freeze record (`config_hash` + `git_commit` + date) | Scored artifact; no further Track A criteria/instructions edits |

To restore an older promote **without** discarding the rest of the repo, checkout the file from that SHA (`git checkout <sha> -- src/agents/system_one.py`), not `git reset --hard`. `config_hash` = toml knobs; `git_commit` = exact prompt/criteria text.

## Metrics (locked suite)

- Stage win rate + Wilson 95% CI  
- Mean HP margin + 95% CI  
- Latency median [IQR]  
- Skill mix / entropy (collapse check)  
- Paired Δ + bootstrap CI for RQ1 / RQ3  

Primary success criterion (reported): ≥+10pp win rate vs heuristic for **`tev1:0.8b`** only.

## Test sequence

See [`../experiments/PROTOCOL.md`](../experiments/PROTOCOL.md) and plan §5.

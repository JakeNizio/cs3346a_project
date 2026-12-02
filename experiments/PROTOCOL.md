# Experiment protocol (test sequence)

Encode of research plan §5 (locked US6). Do not interleave Tuning-style patches between hold-out steps.

**Status (2026-12-02):** US9 Done — Track A hold-out on H43 (`config_hash=99f9572bd2c5`); +10pp **PASS**. US9b MAME mirror Done. US10 Done — Track B staged vs flat Δ WR **0.0pp** CI [−16, +16] (`results/us10_track_b.md`). Track C **Cut** (model-picks-category; low leverage after B). **Next = US11**.

Eval CLI: `uv run python scripts/run_eval.py --track A --env proxy --config configs/track_a.toml --agent heuristic --n 2 --dry-run`

## US8a → US8b split

| Story | What | Seeds |
| --- | --- | --- |
| **US8a** | Hypotheses template + `--hold-out` guard + protocol pointers — **Done** | — |
| **US8b** | Fill [`hypotheses.md`](hypotheses.md); improve + freeze — **Done (H43)** | Dev `0–49` only |
| **US9** | Scored hold-out after freeze (`config_hash` + `git_commit`) — **Done** | `1000–1049` with `--hold-out` |

Improve/dev mode (default): `run_eval.py` **refuses** seeds in `1000–1049` unless `--hold-out` is set.

## Sequence

1. **Unit/smoke:** proxy reset/step deterministic; heuristic one stage; System One one stage with Ollama  
2. **Sanity N=5** proxy: heuristic + tev1:0.8b (dev seeds) — plumbing only  
3. **Proxy fight-shaped recalibration** — **Done 2026-11-22** (after US6): ~40% hit/chip; heuristic WR 0.420 on `0–49`; ~11.5 decisions/round. Docs: `PROXY_PHYSICS.md` + `notes/proxy_us4_dev_check.md`. No further physics edits after Track A freeze.  
4. **US8a — Repo prep:** `experiments/hypotheses.md` template + hold-out seed guard in improve mode  
5. **US8b — Dev ladder** (seeds 0–49, N≤15): iterate plain System One per scientific loop; log each row in `hypotheses.md` — **Done**  
6. **Freeze** Track A soft text + configs — **Done (H43, 2026-11-26)**; **no further** criteria/instructions or proxy physics edits  
7. **Hold-out Track A proxy** N≥50 seeds `1000–1049` (`--hold-out`): heuristic → tev1:0.8b → tev1 → nimble (unload between models) — **Done 2026-11-26** (see `results/us9_track_a_holdout.md`)  
8. **MAME mirror** same configs; target N≥20 per key challenger — **Done 2026-12-01** (`results/us9b_mame_mirror.md`; proxy still graded)  
9. **Replay fixtures** from one frozen proxy heuristic (or decisions) run for TAs — pack with `scripts/pack_replay_fixture.py --run results/runs/… --out experiments/fixtures/… --verify` (replay also accepts live run dirs directly)  
10. **Track B / US10** vs Track A S1 on same `V` — separate table + Wilson CIs; Methods cite flat-menu attractor / controllability motivation  
11. **Figures** from `results/` only after hold-out (Track A required; Track B if claiming RQ3)  

Hypotheses log + freeze record: [`experiments/hypotheses.md`](hypotheses.md). Protocol rules: [`docs/RESEARCH_PROTOCOL.md`](../docs/RESEARCH_PROTOCOL.md).

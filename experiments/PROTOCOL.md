# Experiment protocol (test sequence)

Encode of research plan §5. Do not interleave Tuning-style patches between hold-out steps.

1. **Unit/smoke:** proxy reset/step deterministic; heuristic one stage; System One one stage with Ollama  
2. **Sanity N=5** proxy: heuristic + tev1:0.8b (dev seeds) — plumbing only  
3. **Dev ladder** (seeds 0–49, N≤15): iterate plain System One per scientific loop  
4. **Freeze** Track A configs (`configs/track_a.toml` + commit)  
5. **Hold-out Track A proxy** N≥50 seeds `1000–1049`: heuristic → tev1:0.8b → tev1 → nimble (unload between models)  
6. **MAME mirror** same configs; target N≥20 per key challenger (document if less)  
7. **Replay fixtures** from one frozen proxy heuristic (or decisions) run for TAs  
8. **Track B** vs Track A S1 on same `V` — separate table + Wilson CIs  
9. **Figures** from `results/` only after hold-out  

Hypotheses log (US8): `experiments/hypotheses.md` (create when improve loop starts).

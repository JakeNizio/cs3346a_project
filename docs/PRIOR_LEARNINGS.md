# Prior learnings (distilled — craft atomic as text only)

Condensed from the testbed `Tuning/LEARNINGS.md`. **Not runtime code.** Use these so Track A/B avoid known dead ends.

Craft agents (`atomic_macro`, `macro_micro`, opponent lore loops) are **omitted** from this graded tree. Their lessons feed prompts/criteria design only.

---

## Keep for Track A design

1. **Soft criteria can fail on tiny models.** `tev1:0.8b` often collapses to a range script (FAR→approach, MID→attack, THROW→throw) or a single exclusive tool. Soft text alone is weak; still prefer soft criteria + shared `V` over post-choice rewrites (plan forbids gates/rewrites on scored Track A).
1b. **Flat menus are coupled attractors (US8b → US10).** Soft criteria change *relative pull* across the whole `V`, not local if-then patches. Strong mixes are fragile equilibria; edits snap to discrete scripts with **no clean dial** (see `experiments/hypotheses.md` Model dynamics). That is why Track B stages **category → subset ⊆ same `V`**: test controllability of the interface, not extra moves or craft gates.
2. **Open-ended defend/retreat turtles.** Parking on `block`/`retreat` when behind killed offense (0 wins, huge defend share). Prefer short, threatened-only defense — matches P2/heuristic “block only when low **and** threatened.”
3. **High block rate ≠ good defense.** Mid-range hold-back looked like “success” while dealing no damage.
4. **Don’t meter-gate hadouken as a stock Super.** Executor specials are motion skills; SA stocks are out of `V` for v1.
5. **Throw mash at THROW range is bad.** Point-blank throw every tick loses; tick/throw after light pressure is the intended skill (`tick_throw` in `V`).
6. **Anti-air needs an explicit skill.** `opp_air` + `shoryu` in `V` beats accidental buffered DPs from hadouken motions. Hard AA *rewrites* were temporary scaffolding — destination is model choice on a legal menu.
7. **Matched action space matters.** Huge atomic menus + saturation gates created exclusive-tool flip-flops. Research path freezes a small shared `V` (≤12) for everyone.
8. **Combos won’t emerge from independent hold-K atoms.** Don’t expect links from consecutive unrelated picks; don’t expand scope into combo engines for v1.
9. **Opponent-label / macro stance loops added latency without reliable policy.** Track B v1 uses **code-derived categories from state**, not a live opponent classifier.

---

## Explicitly forbidden on scored Track A (from plan + craft scars)

| Forbidden | Why |
| --- | --- |
| Post-choice intent rewrites (`mid_poke`, `throw_cap`, …) | Hides the model; confounds RQ1 |
| Vocab saturation gates that pop tools mid-fight | Craft clutter; not in protocol |
| Expanding menus with extras only Track B can use | Breaks matched `V` |
| Open-ended Tuning chat as the research method | Replaced by scientific improve loop |
| Opponent lore `.md` as runtime deps | Appendix only |

---

## Allowed improve surface (reminder)

**Track A:** soft criteria text/order, versioned `compact_state` labels, model size ladder (same criteria). **Frozen H43** — do not retune for Track B.  
**Track B:** category rules / menu membership ⊆ `V` / skill criteria inside menus — not new moves outside `V`; motivation is **aimable soft teaching** after flat-menu blast-radius failures.

---

## Hardware / ops notes that still apply

- Leave the MAME window alone (FIFO death on resize/click).
- ROM SHA256 must match; never commit the zip.
- Load one Ollama model at a time for hold-out; unload between ladder rungs.

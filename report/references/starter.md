# Related-work starter seeds (US4b)

**Source:** `[docs/RESEARCH_PLAN.md](../../docs/RESEARCH_PLAN.md)` § starter related work.  
**Goal:** citation base so Background is not written last. Expand to ≥8 IEEE-formatted refs by US11.  
**How to use:** pick 2–3 unread seeds, skim abstract + methods/eval, fill `notes` + set `status: read`.

Status values: `unread` | `skimmed` | `read` | `local-doc`

---

## Honesty notes (AC — cite these honestly)

### DIAMBRA → open MAME pivot

- **Status:** `local-doc`
- **In-repo:** `[test/open_mame_status.md](../../test/open_mame_status.md)`
- **One-liner:** DIAMBRA registration/license failed for new accounts; graded/author runtime is open MAME + `mametoolkit` / `sfiii_agent_env`, not DIAMBRA Arena. Proxy is the graded path; MAME is author/video.
- **notes:** Cite DIAMBRA Arena as related platform literature; state clearly we do **not** run DIAMBRA at eval time.



### Local decision models (System One / Ollama)

- **Status:** `local-doc`
- **In-repo:** `[notes/system_one_local_setup.md](../../notes/system_one_local_setup.md)`
- **External (verify URLs when citing):** Ollama System One / decision-model docs; tev1 & nimble model cards; system-one.dev NPC action demo
- **One-liner:** P1 decisions come from a local Ollama System One endpoint (`/v1/systemone`), not a cloud LLM API — cite as product/docs + model cards, not as peer-reviewed RL papers.
- **notes:** Keep methods transparent: model name locked in `configs/track_a.toml`; unload between size-ladder loads.

---



## Seed list (≥8)



### 1. Neufeld et al. — HTN Fighter

- **Cluster:** Fighting-game / hierarchical AI
- **Cite as:** Neufeld et al., HTN Fighter (FightingICE / HTN planning, CEEC 2017)
- **Why for us:** Hierarchical planning in fighters — ancestor of “high-level decision, low-level execution,” adjacent to skill/`V` layering (not our System One path).
- **Link:** search “HTN Fighter FightingICE CEEC 2017”
- **status:** `unread`
- **notes:**



### 2. Palmas et al. — DIAMBRA Arena

- **Cluster:** Fighting RL platforms
- **Cite as:** Palmas et al., DIAMBRA Arena (arXiv:2210.10595)
- **Why for us:** Standard Gym-style fighting env platform; we cite it then document the pivot to open MAME + proxy.
- **Link:** [https://arxiv.org/abs/2210.10595](https://arxiv.org/abs/2210.10595)
- **status:** `read`
- **notes:** 
  - RAM values contain no hidden state, all could be infered from pixels
  - Usage follows the standard RL interaction framework: the agent sends an action to the environment, which processes it and performs a transition accordingly, from the starting state to the new state, returning the observation and the reward to the agent to close the interaction loop



### 3. LM Fight Arena

- **Cluster:** LLM / VLM fight benchmarks
- **Cite as:** LM Fight Arena (Mortal Kombat II, arXiv:2510.08928)
- **Why for us:** Closest “LLM agent vs fighter + win rate / HP margin” eval story; informs metrics language.
- **Link:** [https://arxiv.org/abs/2510.08928](https://arxiv.org/abs/2510.08928)
- **status:** `read`
- **notes:**
  - similar idea but with llms, having to parse out the commands returned and then execute
  - llms much larger, like 32B min
  - commands are button inputs not high level actions
  - llm given pixel frame data and ram data
  - All models are given an identical system prompt that outlines the game’s objective, the observation format, and the available actions, ensuring a consistent starting point for all competitors.
  - Performance is measured using two key metrics: the primary metric is the binary win/loss record, while a secondary metric of the winner’s remaining health percentage provides a more granular assessment of performance dominance.
  - To ensure scientific rigor, we have taken several steps to promote reproducibility, including using deterministic emulation with fixed random seeds and documenting all model versions.



### 4. llm-colosseum

- **Cluster:** LLM / VLM fight benchmarks
- **Cite as:** llm-colosseum (SFIII + LLMs, OpenGenerativeAI / GitHub)
- **Why for us:** Same game family (SFIII) with LLM agents — contrast structured-state + local System One vs their setup.
- **Link:** search “llm-colosseum OpenGenerativeAI”
- **status:** `unread`
- **notes:**



### 5. Hierarchical Control in Multi-Agent Games (LLM planning + RL skills)

- **Cluster:** Hierarchical LLM + skills
- **Cite as:** Hierarchical Control in Multi-Agent Games: LLM planning + RL skills (arXiv:2606.20014)
- **Why for us:** Adjacent hierarchy pattern (plan → skills). Cite as related structure; our Track A is flat over `V`, Track B is category→subset (not RL skill learning).
- **Link:** [https://arxiv.org/abs/2606.20014](https://arxiv.org/abs/2606.20014)
- **status:** `read`
- **notes:**
  - flat vs hierarchical
  - hand coded hierarchical baseline to select a skill policy
  - llm + rl percieved as the most human like
  - A pretrained LLM acts as a centralized meta-controller for a team of n agents. At each decision step, it observes the global game state and selects for each agent one of m available skill policies. The LLM operates at a slower timescale, issuing decisions based on semantic reasoning over natural-language state representations.
  - not a 2d fighter
  - The LLM operates at approximately 0.5-second intervals (2 Hz), processing a two-part prompt at each decision step (Appendix D). The static system prompt (Listing 1) encodes task-invariant information: game rules, skill usage guidelines, team coordination principles, and output format requirements. The dynamic user prompt provides the current game state (Table 6), including per-agent observations (enemy visibility and distance, health level, distances to goal zone and health pickups, current skill assignment) and team-level state (goal progress, time remaining, inter-agent distance). State variables are discretized into categorical labels (e.g., health: HIGH/MEDIUM/LOW) rather than continuous values to enable semantic reasoning over tactical situations. The generation temperature is set to 0.1 for near-deterministic outputs.
  - llm is gemma27b
  - Practically, the natural-language interface reduces development complexity: designers specify skills while delegating strategic reasoning to the LLM.



### 6. Ollama System One / tev1 / nimble (decision-model docs)

- **Cluster:** Local decision models
- **Cite as:** Ollama System One docs; tev1 & nimble model cards; system-one.dev NPC demo
- **Why for us:** Defines the decision-model interface we call; size ladder (`tev1:0.8b` → `tev1` → `nimble`).
- **Link:** see honesty note above + model cards when packaging IEEE refs
- **status:** `local-doc`
- **notes:** Product/docs citation — pair with peer-reviewed seeds in Related Work so the section isn’t only vendor pages.



### 7. Eval methodology — win rate + HP margins

- **Cluster:** Eval methodology
- **Cite as:** Win rate + remaining health margins (as in LM Fight Arena); Gymnasium-style locked configs / seeds
- **Why for us:** Locks our metric suite language (Wilson CIs, paired Δ, HP margin) and “locked eval” norms.
- **Link:** primarily via LM Fight Arena + Gymnasium docs / ALE-style locked-eval norms
- **status:** `unread`
- **notes:** Can be covered while reading seed 3; no need for a separate paper if LM Fight Arena already states the metrics.



### 8. Gymnasium / ALE-style locked eval norms

- **Cluster:** Eval methodology (proposal-era)
- **Cite as:** Gymnasium (and briefly ALE-style) locked configs / seeds for reproducible agent eval
- **Why for us:** Justifies frozen `track_a.toml`, seed splits (dev 0–49 vs hold-out 1000–1049), and config hashes.
- **Link:** Gymnasium docs / Towers et al. Gymnasium paper if you need a formal cite
- **status:** `unread`
- **notes:**



### Optional (only if space)

- FootsiesGym  
- FightingICE platform papers beyond HTN Fighter

---



## Read queue (pick 2–3)

Suggested first picks for this project:

1. **DIAMBRA Arena** (seed 2) — platform you’re pivoting from
2. **LM Fight Arena** (seed 3) — metrics + LLM-vs-fighter framing
3. **HTN Fighter** (seed 1) *or* **Hierarchical LLM+skills** (seed 5) — hierarchy / skills adjacent to Track A/B

After reading: fill `notes` (3–5 bullets: problem, method, eval, what we take / what we reject) and set `status: read`.

---



## IEEE expansion (later — US11)

Track formatted refs here or in `report/references/refs.bib` when writing the paper. Target ≥8 IEEE citations actually used in Related Work.
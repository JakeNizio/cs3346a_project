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
- **Added relevance:** Methods transparency cite — not a novel claim. Pair with DIAMBRA Arena (seed 2) so Related Work says we know the usual platform and we do not run it at eval time.
- **notes:** Cite DIAMBRA Arena as related platform literature; state clearly we do **not** run DIAMBRA at eval time.



### Local decision models (System One / Ollama)

- **Status:** `local-doc`
- **In-repo:** `[notes/system_one_local_setup.md](../../notes/system_one_local_setup.md)`
- **External:** [Decision guide](https://docs.ollama.com/capabilities/decision); [System One API](https://docs.ollama.com/api/systemone); [tev1:0.8b](https://ollama.com/library/tev1:0.8b); [tev1](https://ollama.com/library/tev1); [nimble](https://ollama.com/library/nimble); [Ollama blog](https://ollama.com/blog/ollama-now-supports-jev-style-decision-models)
- **One-liner:** P1 decisions come from a local Ollama System One endpoint (`/v1/systemone`), not a cloud LLM API — cite as product/docs + model cards, not as peer-reviewed RL papers.
- **Added relevance:** Same as seed 6 — documents the actual P1 decision stack. Methods cite so “System One” is not hand-wavy; pair with peer-reviewed seeds so Related Work is not only vendor pages.
- **notes:** Wiring/setup lives in-repo; cite the Ollama URLs above for Methods. Model locked in `configs/track_a.toml`; unload between size-ladder loads. Full review notes → seed 6.

---



## Seed list (≥8)



### 1. Neufeld et al. — HTN Fighter

- **Cluster:** Fighting-game / hierarchical AI
- **Cite as:** Neufeld et al., HTN Fighter (FightingICE / HTN planning, CEEC 2017)
- **Why for us:** Hierarchical planning in fighters — ancestor of “high-level decision, low-level execution,” adjacent to skill/`V` layering (not our System One path).
- **Added relevance:** Classic fighting AI that plans high-level and leaves low-level moves to an executor — same *shape* as our stack (decide a skill ∈ `V`, then execute). Difference: classical HTN planning vs frozen heuristic / System One. Cite as “hierarchy in fighters isn’t new.”
- **Link:** search “HTN Fighter FightingICE CEEC 2017”
- **status:** `read`
- **notes:**
  - Plans multi-step sequences (not frame-by-frame reaction): HTN decomposes top task `Act` via priority-ordered methods; only replans when plan finishes or fails
  - Defense-first method order (Avoid Projectiles, Escape Corner, …); Use Combo / Knock-Back Attack are the strategic multi-action chains (combo up to 4 hits; KB→KB→KD stun pressure)
  - Low-level attack methods built at match start from character params, sorted by damage; generic hitbox-overlap preconditions → one domain for all characters
  - Simulates plan steps on FightingICE frame-data copies (no hand-authored task effects)
  - Dual loops: execution every frame; planning only on need. Plan failure = previous step didn’t run OR next preconditions broken
  - FightingICE +15f delay is the hard part: CommandCenter is also delayed, so they gate sends (~15f after a command) and replan when hit mid-plan desyncs intended vs actual action
  - **vs us:** same *shape* (high-level choice → low-level buttons) but they commit to multi-step HTN plans; we pick one skill ∈ locked `V` and executor runs that skill’s buttons. Track B category→subset is interface staging, not HTN. Cite as “hierarchy in fighters isn’t new”; our novelty is heuristic vs System One under frozen `V`/eval, not a new planner



### 2. Palmas et al. — DIAMBRA Arena

- **Cluster:** Fighting RL platforms
- **Cite as:** Palmas et al., DIAMBRA Arena (arXiv:2210.10595)
- **Why for us:** Standard Gym-style fighting env platform; we cite it then document the pivot to open MAME + proxy.
- **Added relevance:** Usual Gym-style fighting RL platform. Cite as the standard env path, then honestly say we do not run it (auth/license); graded work is proxy (+ open MAME for author/video). Background for *why* an env abstraction matters, not our runtime.
- **Link:** [https://arxiv.org/abs/2210.10595](https://arxiv.org/abs/2210.10595)
- **status:** `read`
- **notes:** 
  - RAM values contain no hidden state, all could be infered from pixels
  - Usage follows the standard RL interaction framework: the agent sends an action to the environment, which processes it and performs a transition accordingly, from the starting state to the new state, returning the observation and the reward to the agent to close the interaction loop



### 3. LM Fight Arena

- **Cluster:** LLM / VLM fight benchmarks
- **Cite as:** LM Fight Arena (Mortal Kombat II, arXiv:2510.08928)
- **Why for us:** Closest “LLM agent vs fighter + win rate / HP margin” eval story; informs metrics language.
- **Added relevance:** Closest cousin for our **eval language** (win rate, HP margin, locked prompts/seeds). Contrast: they often work at button/pixel level with large models; we choose from a small shared skill menu with local decision models.
- **Link:** [https://arxiv.org/abs/2510.08928](https://arxiv.org/abs/2510.08928)
- **status:** `read`
- **notes:**
  - MKII LMM arena: pixels + RAM → natural-language button commands; models ≥~32B; identical system prompt / same character for fairness
  - **Eval language (also seed 7):** primary = binary win/loss (win rate); secondary = winner’s remaining health % (dominance beyond coin-flip)
  - Repro: deterministic emu + fixed seeds + documented model versions; weak spot they admit = one match per pair (no CIs)
  - **vs us (agent stack):** button/pixel/large-LM tournament vs our `compact_state` → skill ∈ `V` → executor, local System One / heuristic, frozen P2 wall
  - **vs us (metrics):** keep their primary/secondary wording; we add Wilson 95% CIs, paired bootstrap Δ on N=50 same seeds, HP-margin mean+CI, latency / skill-mix. Cite as “win rate + HP margin as in LM Fight Arena”; Methods owns Wilson/paired stats — not another LLM matrix



### 4. llm-colosseum

- **Cluster:** LLM / VLM fight benchmarks
- **Cite as:** llm-colosseum (SFIII + LLMs, OpenGenerativeAI / GitHub)
- **Why for us:** Same game family (SFIII) with LLM agents — contrast structured-state + local System One vs their setup.
- **Added relevance:** LLM agents on **SFIII** specifically — same game family as our MAME path. Use to contrast “LLM drives the fight” setups against ours: structured state + local System One + shared `V` + scripted P2 wall, not open-ended chat control.
- **Link:** [https://github.com/OpenGenerativeAI/llm-colosseum](https://github.com/OpenGenerativeAI/llm-colosseum)
- **status:** `read`
- **notes:**
  - SFIII 3rd Strike arena: LLMs fight each other in real time via DIAMBRA; claim is fighting as an LLM benchmark (fast / smart / resilient), scored with ELO + win-rate matrix (~546 fights)
  - Named move menu (`META_INSTRUCTIONS`: Fireball, Move Closer, punches/kicks, supers) → LLM returns bullet list → `Robot.plan()` expands to button queue → each frame `act()` pops one button; rethink when queue empty
  - TextRobot: color-based positions + super/score/last actions → prose context for chat LLMs; VisionRobot: screenshot → multimodal LLM (same move menu)
  - Both sides often LLMs (cloud chat / VLM or Ollama); RQ = which model ranks highest, not locked-vocab ablation vs a heuristic
  - **vs us:** same *shape* (named high-level move → low-level buttons) and same game family, but different brain/cost class and RQ. They mix large text/VLMs on DIAMBRA (sometimes pixels); we lock Track A to `compact_state` (no pixels), shared `V`, local System One or heuristic, frozen P2 wall, proxy graded. Cite as “SFIII + LLM named-move fighters exist”; our novelty is decision quality under game-dev-friendly constraints, not another LLM ELO board



### 5. Hierarchical Control in Multi-Agent Games (LLM planning + RL skills)

- **Cluster:** Hierarchical LLM + skills
- **Cite as:** Hierarchical Control in Multi-Agent Games: LLM planning + RL skills (arXiv:2606.20014)
- **Why for us:** Adjacent hierarchy pattern (plan → skills). Cite as related structure; our Track A is flat over `V`, Track B is category→subset (not RL skill learning).
- **Added relevance:** LLM as slow meta-controller picking skill policies — adjacent to Track B’s category→subset idea and plan→skill layering. We are not doing multi-agent RL skill learning; Track A is flat over `V`; Track B only changes the *choice interface*. Structural relative, not the same method.
- **Link:** [https://arxiv.org/abs/2606.20014](https://arxiv.org/abs/2606.20014)
- **status:** `read`
- **notes:**
  - flat vs hierarchical
  - hand coded hierarchical baseline to select a skill policy
  - llm + rl percieved as the most human like (the human qualitative research is a cool next steps)
  - A pretrained LLM acts as a centralized meta-controller for a team of n agents. At each decision step, it observes the global game state and selects for each agent one of m available skill policies. The LLM operates at a slower timescale, issuing decisions based on semantic reasoning over natural-language state representations.
  - not a 2d fighter
  - The LLM operates at approximately 0.5-second intervals (2 Hz), processing a two-part prompt at each decision step (Appendix D). The static system prompt (Listing 1) encodes task-invariant information: game rules, skill usage guidelines, team coordination principles, and output format requirements. The dynamic user prompt provides the current game state (Table 6), including per-agent observations (enemy visibility and distance, health level, distances to goal zone and health pickups, current skill assignment) and team-level state (goal progress, time remaining, inter-agent distance). State variables are discretized into categorical labels (e.g., health: HIGH/MEDIUM/LOW) rather than continuous values to enable semantic reasoning over tactical situations. The generation temperature is set to 0.1 for near-deterministic outputs.
  - llm is gemma27b
  - Practically, the natural-language interface reduces development complexity: designers specify skills while delegating strategic reasoning to the LLM.



### 6. Ollama System One / tev1 / nimble (decision-model docs)

- **Cluster:** Local decision models
- **Cite as:** Ollama System One / Decision docs; tev1 & nimble model cards (Together AI / Bespoke Labs via Ollama); optional blog for latency framing
- **Why for us:** Defines the decision-model interface we call; size ladder (`tev1:0.8b` → `tev1` → `nimble`).
- **Added relevance:** Product/docs for the actual P1 decision stack (`/v1/systemone`, size ladder). Methods/Related Work need this so “System One” isn’t hand-wavy. Pair with peer-reviewed seeds so the section isn’t only vendor pages.
- **Link:** [https://docs.ollama.com/capabilities/decision](https://docs.ollama.com/capabilities/decision); [https://docs.ollama.com/api/systemone](https://docs.ollama.com/api/systemone); [tev1:0.8b](https://ollama.com/library/tev1:0.8b); [tev1](https://ollama.com/library/tev1); [nimble](https://ollama.com/library/nimble); [blog](https://ollama.com/blog/ollama-now-supports-jev-style-decision-models)
- **status:** `read`
- **notes:**
  - **What it is:** Ollama ≥0.35 typed decision API (`POST /v1/systemone`, Jev-style). Send `state` + named `questions`; get structured answers — not chat tokens. Question types: `choice` (option + probs + confidence), `noul` (P(true)), `score` (expected rubric level). Models score option tokens; no CoT / free-text plan.
  - **Size ladder (vendor):** `tev1:0.8b` (Together, ~0.8B, ~2k ctx) → `tev1`/`tev1:4b` (~4B) → `nimble` (Bespoke, ~9B). Same API; larger ≈ better on their ticket/routing benches (vendor macro means ~63.5% / 73.3% / 75.7% on a 13-dataset suite — not fighter eval).
  - **Our wiring decisions (locked):** (1) Call `/v1/systemone`, never `ollama run` chat — Tev1 in chat drifts to prose. (2) Track A = one `choice` whose `criteria` keys = skills ∈ locked shared `V` (flat); Track B only changes the menu (category→subset), same `V`. (3) `state` = `compact_state` v1 only — short structured text/JSON; **no pixels** on Track A (Tev1 context is tiny; docs say keep inputs short). (4) Primary reported model = `tev1:0.8b` in `configs/track_a.toml`; larger ladder rungs get the **same** frozen criteria; unload (`keep_alive=0`) between loads. (5) Executor owns buttons / hold-K; System One only emits a skill when `p1_needs_decision`. (6) Do **not** gate or rewrite scored Track A choices on `confidence` — docs say confidence is distribution concentration, not calibrated P(correct); plan forbids post-choice gates.
  - **What we take for the game-dev story:** local, discrete, designer-authored option menus; low latency vs cloud VLM/chat; size ladder for “small enough to ship” without changing the interface.
  - **What we reject / don’t claim:** not a peer-reviewed fighter paper; vendor benches ≠ SFIII win rate; not DIAMBRA/pixels/button-level LLM control; Pac-Man / NPC demos are motivation only. Pair with seeds 1–5, 8 so Related Work isn’t only product pages.
  - **vs us:** same *brain class* we actually run (local System One over a fixed menu); our novelty is the *eval* — heuristic vs System One under frozen `V`/executor/proxy knobs + size ladder — not inventing the decision API. Cite as “local decision-model product path (`/v1/systemone`, tev1→nimble)”; Methods transparency + Related Work honesty.



### 7. Eval methodology — win rate + HP margins

- **Cluster:** Eval methodology
- **Cite as:** Win rate + remaining health margins (as in LM Fight Arena); Gymnasium-style locked configs / seeds
- **Why for us:** Locks our metric suite language (Wilson CIs, paired Δ, HP margin) and “locked eval” norms.
- **Added relevance:** Metric convention we adopt more than a standalone paper: primary = win rate (Wilson CIs / paired Δ), secondary = HP margin. Justifies why our tables look this way instead of inventing a custom score. Mostly covered by seed 3.
- **Link:** primarily via LM Fight Arena + Gymnasium docs / ALE-style locked-eval norms
- **status:** `skimmed`
- **notes:**
  - Not a separate paper — metric convention lives in **seed 3** (win rate + remaining HP) + locked-config norms in **seed 8**
  - Our extras (Wilson / paired bootstrap / N=50 / frozen P2) are Methods (`RESEARCH_PLAN` §5), not Related Work novelty
  - **vs us:** keep the seed for Methods table wording only; do not cite seed 7 as its own source



### 8. Gymnasium / ALE-style locked eval norms

- **Cluster:** Eval methodology (proposal-era)
- **Cite as:** Towers et al., Gymnasium (NeurIPS 2025 / arXiv:2407.17032); ALE-style locked configs / seeds
- **Why for us:** Justifies frozen `track_a.toml`, seed splits (dev 0–49 vs hold-out 1000–1049), and config hashes.
- **Added relevance:** Norms for frozen configs, seeds, and reproducible agent eval. Supports locked `track_a.toml`, config hashes, dev `0–49` vs hold-out `1000–1049`, no post-freeze edits. Towers et al. (Gymnasium) is the clean IEEE-style cite if we need one paper.
- **Link:** [https://arxiv.org/abs/2407.17032](https://arxiv.org/abs/2407.17032); [https://gymnasium.farama.org/](https://gymnasium.farama.org/)
- **status:** `read`
- **notes:**
  - Maintained Gym successor: standard `Env` API (`reset`/`step`, spaces, registry, wrappers) so envs and training libs interoperate; version bump when behavior changes
  - Episode end split: `terminated` (state-based done) vs `truncated` (time/budget cutoff) — matters for value targets; Gym conflated them into one bool
  - First-class `VectorEnv` + autoreset modes; optional `FuncEnv` (POMDP-shaped, JAX-friendly); richer spaces (Text/Graph/Sequence/OneOf)
  - Paper is API/tooling + adoption + throughput, not an agent win-rate eval; graded runtime for us remains proxy (+ MAME author/video)
  - **vs us:** we adopt the *repro norm* (frozen configs, seeds, versioned env behavior / config hash), not Gymnasium as graded env. Decision unit stays skill ∈ `V` → executor, not raw `action_space`. Cite as “Gymnasium-style locked configs/seeds for reproducible agent eval”



### Optional (only if space)

- **FootsiesGym** — **Added relevance:** Extra fighter-platform cite; skip unless Related Work feels thin.
- **FightingICE platform papers beyond HTN Fighter** — **Added relevance:** More fighter-AI platform literature; only if space after seed 1.

---



## Game-dev goal tracker

**North star (practical):** low-difficulty implementation, low latency, small resource footprint — decision agents that a game team could actually ship (NPC / fighter brain), not a cloud VLM demo.

Update this table when a seed’s `notes` change. Columns: what the source gives the goal → what we took → what fights the goal → how we reconcile.

### How *our* design supports the goal

- Policy never sees pixels on Track A — `compact_state` from structured / engine-like fields (cheap, deterministic, designer-owned).
- Decision unit is one skill ∈ locked shared `V`; executor owns buttons — designers author skills, not frame scripts for the model.
- Local System One size ladder (or locked heuristic) on Ollama — no per-frame cloud multimodal tax.
- Proxy graded + frozen configs/seeds — reproducible science without DIAMBRA auth or ROM-in-CI; MAME is author/video / transfer, not the only path.
- Frozen P2 wall — score P1 decision quality without LLM-vs-LLM arena complexity.



### Related work ↔ game-dev goal


| Source                      | Supports the goal                                                                                                          | We applied                                                                                                                             | Fights the goal / doesn’t fit                                                                                      | Reconcile                                                                                                                                                       |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1 HTN Fighter**           | High-level plan / skill, low-level execute; rethink only when needed — shippable hierarchy shape                           | Same shape: skill ∈ `V` → executor; dual timescale (decide on need, act every step)                                                    | Classical HTN + multi-step commit + FightingICE delay machinery; not a small local decision model                  | Cite hierarchy as prior art; we keep flat `V` (Track B = menu only) and swap HTN for heuristic / System One                                                     |
| **2 DIAMBRA Arena**         | Gym-style env + structured RAM obs; RAM often redundant with pixels *in theory* → structured state is enough for decisions | Env abstraction mindset; honesty that RAM/structured fields are a valid agent interface                                                | Platform auth/license blocked us; full RL loop isn’t our RQ                                                        | Cite as literature platform; graded path = proxy (+ MAME author/video); do **not** claim we run DIAMBRA                                                         |
| **3 LM Fight Arena**        | Locked prompts/seeds; win rate + HP margin language                                                                        | Primary/secondary metrics + Wilson/paired CIs (Methods); seed 7 folded here                                                            | Button-level actions; pixels **and** RAM; large LLMs (≥~32B); 1 fight/pair — no CIs                                | Keep their *eval language*; reject button/pixel/large-LM stack; stats rigor is ours                                                                             |
| **4 llm-colosseum**         | Named-move menu → button expand on **SFIII** proves chat agents can use a skill vocabulary                                 | Same hierarchical *shape* as `V` → executor; SFIII family contrast for Related Work                                                    | DIAMBRA + often LLM-vs-LLM; Text *or* Vision into large chat/VLMs; ELO ranking RQ; vision path = high latency/cost | Cite same game + named moves; argue structured `compact_state` + small local decision models for implementability / latency / footprint vs their arena/VLM path |
| **5 Hier. LLM + RL skills** | Natural-language state + designer-specified skills; slow meta-controller; categorical buckets                              | Bucketed semantic state (like `compact_state`); skills as the action vocabulary; optional Track B category→subset as interface staging | Multi-agent non-fighter; large LLM (e.g. Gemma 27B); RL-learned skill policies under the LLM                       | Take the *interface* lesson (designers own skills; model picks among them); we don’t train RL skills or run a 27B cloud brain                                   |
| **6 System One / Ollama**   | Local typed `choice` over designer options; size ladder; sub-100ms-class latency story vs cloud chat                       | `/v1/systemone` + `compact_state` → skill ∈ `V`; primary `tev1:0.8b`; same criteria up the ladder; unload between loads; no confidence gates on scored Track A | Vendor benches ≠ fighter win rate; product pages not peer-reviewed science; chat path would break Tev1             | Methods cite the API/model cards; Related Work pairs with academic seeds; RQ = decision quality under frozen `V`, not “new decision API”                        |
| **7 Eval metrics**          | (pointer) win rate + HP margin via seed 3                                                                                  | Methods table wording only                                                                                                             | No standalone paper / no agent                                                                                     | Notes folded into seed 3; locked configs stay seed 8                                                                                                            |
| **8 Gymnasium**             | Versioned env + seeds/wrappers → trustworthy comparisons without demo theater                                              | Frozen `track_a.toml`, config hash, dev `0–49` vs hold-out `1000–1049`, no post-freeze edits                                           | API library, not our runtime; raw actions / RL train loop aren’t our RQ                                            | Cite Towers et al. for locked-eval *norms*; graded path stays proxy (+ MAME author/video)                                                                       |




### Working Related Work honesty line (game-dev)

Prior fighter / LLM work often shows the right *shape* (high-level choice → low-level execution) but targets arenas, large models, or pixel/button control. We keep the shape and deliberately constrain observation (`compact_state`, no Track A pixels), action vocabulary (locked `V`), and decision stack (local System One / heuristic) so results speak to low-cost game-agent deployment—not which frontier VLM wins SFIII.

---



## Read queue (pick 2–3)

Still useful if thin:

1. Optional FootsiesGym / FightingICE only if Related Work needs another platform sentence

Done for hierarchy / LLM-fighter / decision-stack / metrics / eval-norm cluster: seeds **1–6, 8**. Seed **7** is a pointer — notes live on seed **3**. Honesty note for System One stays `local-doc` (wiring); seed **6** is the citable vendor-doc review.

After reading: fill `notes` (3–5 bullets: problem, method, eval, what we take / what we reject) and set `status: read`. Also refresh the **Game-dev goal tracker** row for that seed.

---



## IEEE expansion (later — US11)

Track formatted refs here or in `report/references/refs.bib` when writing the paper. Target ≥8 IEEE citations actually used in Related Work.
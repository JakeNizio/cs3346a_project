# CS3346A Group Project Proposal

## 1 Team and title

**Working project title.** Ollama System One vs Street Fighter III. Local decision models as a high level fighting game policy.

**Course code.** CS3346A

**Contact email.** [wsteven8@uwo.ca](mailto:wsteven8@uwo.ca)

| Member name and student number          | Initial responsibility                                           |
| --------------------------------------- | ---------------------------------------------------------------- |
| William Jacob Stevens Nizio (251307518) | Solo work on environments, agents, evaluation, report, and video |

## 2 Problem and scope

### Problem and motivation

Street Fighter III 3rd Strike has a huge low level action space, so frame perfect button policies are a poor fit here. Players think in intents like approach, block, or attack. I will test whether a local Jev style decision model (Ollama System One) can pick those intents from structured state and beat a simple P1 heuristic against a fixed opponent policy. I will also compare model sizes, since a small local model may help game developers ship without cloud APIs. The question is win rate and HP margin versus the heuristic, and how quality changes with smaller models.

### Minimum deliverable

I will build Python code that ties these pieces together

- a ROM free proxy fighter that uses the same kind of state fields DIAMBRA exposes
- optional real SFIII runs through DIAMBRA (game id sfiii3n, Ken versus the built in CPU) on my machine when a legal ROM is available, for demo and extra results beyond the proxy path
- P1 heuristic and System One intent agents, plus a scripted executor as an interface layer from intents to env actions
- an automated comparison script that runs many rounds and reports win rate and HP margin for the heuristic and for at least two System One sizes (small tev1 0.8b, plus a larger model such as tev1 or nimble) under the same settings

I am leaving out vision, online play, multi character work, and RL training.

**Possible extension (not required for the minimum).** If time allows, a slower local chat LLM may run much less often than System One, read short memory of recent intents and results, and retune prompts or knobs mid match as an ablation only.

## 3 Proposed AI approach

### Model and method

Inputs are structured state only (health, stun, timer, side, super bar, distance), no pixels. Every K steps, System One returns typed intents (choice, optional noul, aggression score). A scripted executor is the interface layer that maps intents to proxy rules or DIAMBRA macros. Heuristic and System One share that interface. I will compare tev1 0.8b, tev1, and nimble when hardware allows. This fits intelligent agents and decisions under uncertainty.

## 4 Data or other inputs

### Source and access

Primary TA path is a synthetic proxy fighter that mirrors DIAMBRA SFIII style fields (health, stun, super bar, timer) with rules I write and no ROM. I can use it because I own the code. An extra path uses DIAMBRA SFIII with a private legal ROM on my PC, confirmed only after checksum passes. Scope is Ken, at least 50 rounds per P1 challenger against one locked P2 policy.

### Constraints

No Capcom ROM in GitHub or the TA package. Default graded path is the proxy fighter, with optional decision logs for weak machines. No paid cloud. No personal data. Proxy specials are meter gated rules. DIAMBRA specials are best effort macros.

## 5 Baseline and evaluation

### Baseline

P1 challengers are a transparent heuristic (far approach, near attack, low HP block or retreat, special with meter when near) and System One at different sizes. All fight the same locked P2 (DIAMBRA CPU or proxy script). Scored baseline is the P1 heuristic, not P2.

### Metrics and success

Primary metric is round win rate (percent, higher better). Secondary is mean HP margin and latency. I will also report a size ladder across those models. Success is at least one System One model beating the heuristic by 10 percentage points. Default TA model is tev1 0.8b.

### Test conditions

At least 50 rounds per challenger and model size with locked tunings, intents, execution layer, and frame intervals. Hold out one seed block and difficulty.

### Failure or limitation

Failed specials, when System One asks for special but the move does not land. I will track special attempts versus successes, and check if confidence stays high when that success rate drops.

## 6 Delivery plan and feasibility

| Milestone and timing                                  | Planned evidence                                                                                 | Coordinator                 |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------ | --------------------------- |
| Baseline and evaluation plan. Week 8, Nov 2 to 6      | Proxy smoke test, locked P2 plus heuristic win rate sample, and evaluation protocol.             | William Jacob Stevens Nizio |
| Midpoint evidence. Week 10, Nov 16 to 20              | System One on proxy (live tev1 0.8b or replay), early size table, and DIAMBRA SFIII status note. | William Jacob Stevens Nizio |
| Final report and artifact. Dec 7 to 9 per Brightspace | IEEE PDF, GitHub code with TA proxy path, 5 min video, and reproducibility notes.                | William Jacob Stevens Nizio |

### Resources and risks

Linux, Python and Ollama. Docker and DIAMBRA only for my real SFIII runs. Risk one is DIAMBRA or ROM blocking TAs, so proxy stays the main deliverable. Risk two is flaky DIAMBRA special macros, so proxy uses meter rules and DIAMBRA may map special to a simple attack.

### Team records and reproducibility

GitHub for code and issues with no ROM. Experiment log covers versions, seeds, models, metrics, env mode, and limits. Solo weekly notes stand in for meetings. Final appendix covers env, provenance, seeds, metrics, limits, and solo labour.

## 7 Review and submission

### Approval by the team and open question

Reviewed by William Jacob Stevens Nizio.

**Open question for the instructor.** For TA review, is the ROM free proxy fighter (optional decision log replay, default tev1 0.8b) acceptable as the runnable artifact, with DIAMBRA SFIII only on my hardware for video and extra results.
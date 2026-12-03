# Draft notes for my own rewrite

---

## Abstract

- skill-level -> high-level
- local System One endpoint ->  local System One decision model
- based on RAM state and not pixels
- ROM-free proxy -> proxy fighting game environment
- do not mention graded path or MAME
- Track A soft text-> Track A is flat action surface over V
- Track B -> Track B is hierarchical action groups over V
- Anecdotal examination of teachability and transferability to a fighting game with real physics

---

## I. Introduction

- Game teams -> Game developers
- We don't know that this is what game developers want, there is no reference, but I believe that it could be a useful tool for game developers who want to define intelligent agent behaviour with natural language.
- again: skill-level -> high-level
- local System One decision endpoint -> local System One decision model
- rather than a high latency cloud chat or vision model
- on RAM state information rather than pixels
- ROM-free proxy -> proxy fighting game environment, hereby refered to as proxy.
- do not mention graded path or MAME or DIAMBRA
- RQ1, what is the locked scaffolding
- RQ2, what is the size ladder, heavier models note the actual sizes
- RQ3, hierarchical action groups
- Don't mention RQ4
- Small MAME mirror -> MAME fighting envrionment with SFIII as anecdotal transfer
- Don't need to mention course pass/fail
- Contributions section and everything after not needed
- I would like to include in this that we are measuring performance against a fixed P2 deterministic fighter and comparing that performance to a separate P1 heuristic against the same fixed P2 deterministic fighter
- I would also like to explain instructions, actions, and compact_state
- compact_state should just be compact state

---

## II. Related Work

- Start with standard gym-style fighting RL infrastructure section
- DIAMBRA environment was not accessible at the time of this research and looks to be an abandoned project, we can say what it offered as RAM state and how we built our environment to improve on it
- compact_state should just be compact state
- Does Gymnasium supply the modern Env API or  does DIAMBRA?
- Don't need to mention the ALE conflate or the Gynasium as a substitute for the freeze/hold-out lock or anything after it

---

## III. Methods

### A. Problem and Shared Contracts

- Don't need to mention supers out of V for this study
- raw obeservations -> Raw RAM state observations
- never see frames -> never see pixels

### B. Environments and Frozen P2 Wall

- don't need to mention graded environment, thi is just the proxy fighting game environment
- fight-shaped damage/range rows -> action damage and range mimic sfiii
- again track A naming, lets decide what this should be
- we can mention the open mame environment here as anecdotal transfer and video
- don't need to mention its not graded
- We do not run any of the environments referenced in the related work.
- Explain the difference between p2 and p1 heuristic

### C. Track A, Track B, and Decision Interface

- again replace track a naming
- I do not like the arrows over the decision pipeline, it should be explained with words.
- should prob show the heuristic decision model
- again need to figure out config_hash and wether this is the right way to do it i thought the instructions and action descriptions were the important freeze (but then again there was the ordering, where did that happen?)
- dont need to mention craft hierarchy agents
- again replace track b naming
- should prob show how the hierarchy action is selected
- track_b.toml does not seem that valuable to me to be honest
- do not need to mention course grade gate

### D. Freeze / Hold-Out Protocol

- update track a wording again
- explain H43
- do i need --hold-out prob not
- update track b wording again

### E. Metrics, Scaffolding, and Stochasticity

- primary outcome language -> Our primary outcome metric
- skill-mix statistics as a collapse/behaviour check might need to be explained more
- fact check 10k resamples line
- dont need to mention host uv and compose proxy profiles provde the ta re-run path or anything after it

---

## IV. Results and Analysis

- We need to report the frozen model better, H43 is ok but config_hash doesn't mean much if not explained
- I don't think the config really matters to be honest, I think I can present this in a better way
- dont need to mention the graded path or DIAMBRA or craft agents

### A. RQ1: Track A win rate vs. heuristic

- compare results to expectations
- dont need to mention reported resarch outcome of PASS or (not a course grade criterion)

### B. RQ2: size ladder

- compare results to expectations

### C. RQ3: Track B interface ablation

- Not nearly enough talk about teachability, even though this is anecdotal it is important
- compare resutls to expectations

### D. MAME mirror and limitations

- don't need to mention it is not graded, but mention it is anecdotal
- I also want to know the exact winrates and performance, this is interesting

## V. Conclusions and Future Work

- I'd like more discussion into what these results actually mean, what might have went wrong and what are future paths to prove those interpretations
- dont need to mention craft tuning agents or graded path. don't need to mention track c.

---

## Figures

- I want to show examples of the instructions and the choices and what the hierarchy looked like
- should i do my figures inline?

---

## Appendix

- Reproducibility can point to the repo I think, not sure I need the explicit commands and such here
- Individual contribution should be separate from AI Disclosure and vice-versa

---

## General

- I think I can get rid of Track A and Track B altogether or rename it better.
- pointing to the repo should be hyperlinks probably
- Not nearly enough discussion overall about the difficulty of finding the right settings practically and how it didnt at all feel like the words I chose directed behaviour. This is what I believe to be the most interesting part of the paper. 
- Do not need to mention tuning craft agents, but it might be nice to indicate that I tried to keep this all natural language
- Should I be mentioning expectations prior to methods, maybe add a hypotheses section
- Don't need to talk about track C
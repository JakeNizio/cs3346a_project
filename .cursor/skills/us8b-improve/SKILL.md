---
name: us8b-improve
description: >-
  Explicit US8b Track A improve ritual: progress from hypotheses.md, diagnose
  strengths/weaknesses, prefer a gated ≤3 multi-change package that works with
  model dynamics (fallback: one lever), then lock → eval → log. Invoke by name
  only (/us8b-improve). Never auto-apply.
disable-model-invocation: true
---

# US8b improve ritual

Hands-on Track A improve on **dev seeds only**. Prefer a constrained **≤3** package when the multi-change gates pass; single-lever is the fallback. Do not invent a second protocol — locks live in `experiments/hypotheses.md` and `docs/RESEARCH_PROTOCOL.md`.

## Hard rules

- Dev seeds `0–49` only. Never pass `--hold-out`. Never use `1000–1049`.
- N≤15 stages per locked iteration.
- Allowed surface only: soft criteria text / order / versioned `compact_state` labels. Primary lever: `SKILL_CRITERIA` / question instructions in `src/agents/system_one.py`.
- Forbidden as Track A improve: `V`, proxy/MAME physics, heuristic, Track B menus, craft agents, gates, post-choice rewrites.
- **No code edits until the user locks a proposal** (see phases).
- **Prefer multi (≤3) when gates pass.** Still **one hyp row** per lock; note dual-field in decision notes. Log the row before starting another propose cycle. Single-lever only when gates fail or the edit is a lonely probe on/near the win-condition skill.
- **Shell:** every `uv` / `uv run` / `run_eval` / `diagnose_run` / `results/runs/` command must use `required_permissions: ["all"]` on the first try (sandbox = read-only `.venv` + blocked run dumps). See `.cursor/rules/shell-uv-sandbox.mdc`.

## Multi-change first (≤3)

Tiny flat-choice models often need **coordinated pull** — a solo line can miss (H34 retreat-alone → turtle; H31 hadouken criteria-alone stayed 0) while a complementary package lands (H35; H31 demand+bind; H38). Multi-change is how we **work with** attractor dynamics, not an exception to apologize for.

**Default in Phase 2:** lead with **1–2 lockable packages (≤3 lines)** that pass the gates. Offer a single-lever alternative only if gates fail, the user asks to shrink, or you are probing one risky lever on the win skill.

### Multi-change gates

Use a package when **all** hold:

1. Each line maps to a **named weakness** from Phase 1.
2. Roles are **cross-band complementary**, **cross-field complementary** (e.g. instructions demand + criteria menu-bind — H31/H38), or otherwise clearly non-competing — **not** same-band rivals fighting one attractor (H36 anti-pattern).
3. Prefer pairing **after a known solo failure** (H34→H35) **or** a clear dead-skill / inert-solo story (H31 criteria-alone → dual demand+bind; H38 `cr_lk` already named POINTBLANK but stayed 0). Blind “brake + destination” copy without that story is not enough.
4. Package stays on the allowed surface; still no `V`/physics/heuristic edits.
5. Proposal lists **attractor risk** + collateral zeros to watch; decision notes mark **dual-field** (cannot split credit).

If gates fail → propose single-lever only. When the package would **edit the skill currently paying WR**, shrink or keep that line off the package unless the user overrides.

### Good package shapes (work *with* dynamics)

- **Cross-band roles** (H35): brake in band A + destination in band A + anti-spam in band B.
- **Demand + menu bind** (H31, H38): instructions create/amplify a job; criteria bind that job to a skill id — especially for watched zeros.
- **Brake + keep after solo miss** (H34→H35): re-apply the half that worked; add the complementary keep so spillover doesn’t turtle.

### Bad package shapes (work *against*)

- Same-band brake + destination (H36 grab tighten + `st_mp`@POINTBLANK).
- Stacking two edits on the win-condition skill “because multi is good.”
- FAR danger + retreat invite (H32) or other known landmines without a new reason.

## Working with tiny choice models (not against them)

`tev1:0.8b`-class System One is a **flat menu picker** guided by soft text. It is not executing your English as local rules. Read `experiments/hypotheses.md` → **Model dynamics** on every invoke; summarize below.

**What it does**
- Criteria/instructions change **relative pull** among options in a coupled menu.
- Behavior settles into **band attractors** (range scripts), not a careful policy.
- A promote-worthy mix is a **fragile economy** — editing one failure mode can erase the win condition.

**Work with it**
- Prefer **gated ≤3 packages** with cross-band or cross-field complementary roles over lonely paraphrases of a sticky failure.
- Prefer **sparse bad-for** / anti-spam / off-attractor nudges over rewriting the skill that currently pays WR.
- Pair “brake + destination” **only** after a known solo failure (H34→H35); use **demand + bind** when a skill stays zero despite soft invites (H31/H38).
- On a strong baseline: packages still **off** the primary WR attractor when possible; scoreboard first.

**Work against it (avoid)**
- Same-band brake + destination (e.g. grab tighten + invite `st_mp` into POINTBLANK) → new mono attractor / collateral death of unrelated skills.
- Assuming **good-for narrowing** ≈ softer **bad-for** — different failure family (H37).
- Analogizing a successful package across band geometry without new evidence.
- Chasing residual HP by editing the win-condition skill when WR already beats heuristic.
- Defaulting to single-lever when a complementary package clearly fits the gates (under-using multi).

**Propose/diagnose checks**
- Name which band attractor you are touching and whether the edit is same-band competition vs cross-band / cross-field complement.
- If an unrelated skill collapses after an edit, treat it as global identity shift — not a local miss.
- Do not propose grab+jab / win-skill rewrites on H35/H38-class baselines unless the user explicitly overrides these notes.

## On every invoke — Phase 0: progress

Read `experiments/hypotheses.md` (including **Model dynamics**) and report:

| Field | How |
| --- | --- |
| Iterations logged | Rows with a non-empty `result` (include H0 baseline when filled) |
| Promoted | Count of `promote=y` |
| Last id / change | Latest filled row |
| Freeze status | Whether freeze/promotion record is filled |
| Toward goal | Reminder: promote gate ≈ ≥+5pp vs heuristic on **dev** (or clear HP-margin lift + non-collapsed skill mix) → freeze → US9 hold-out; paper success = +10pp on hold-out `tev1:0.8b` only |

Example opener:

```text
Progress: 2 iterations logged (H0–H1), 0 promoted, freeze open.
Goal: beat heuristic on dev enough to freeze, then +10pp on hold-out 0.8b.
```

If H0 baseline is empty, say so and prefer logging baseline before proposing criteria edits.

## Phase 1: diagnose (before any proposal)

Gather evidence (as available): last hyp `result`, then deeper run dumps, then current criteria.

**Run dumps stay ignored for normal search.** `results/runs/` is in `.cursorignore` / `.gitignore` on purpose so other chats don’t index JSONL. This skill still needs them for strengths/weaknesses:

1. Start from paths named in the latest hyp `result` (e.g. `results/runs/h1_system_one_0_14`).
2. Prefer the skill helper via Shell with `required_permissions: ["all"]` (mandatory — see Hard rules):

```bash
uv run python .cursor/skills/us8b-improve/scripts/diagnose_run.py \
  results/runs/h1_system_one_0_14
# optional heuristic / prior-hyp diff, focal skill context, per-trial strip:
uv run python .cursor/skills/us8b-improve/scripts/diagnose_run.py \
  results/runs/h1_system_one_0_14 --compare results/runs/h0_heuristic_0_14 \
  --focus block --trials
```

   It prints WR, HP, intent mix, latency, **skill × range** (rebuilt from `trial_*/decisions.jsonl` — summary `intent_counts_by_range_*` is often empty), collapse bands, watched zero-counts (`st_mp` / `hadouken` / `jump_in_jmk`), **focus contexts** (`--focus`, default `auto` = mix leader), and optional **`--trials`** (seed / W-L / HP / top intents).
3. Only fall back to hand-reading `summary.json` / `decisions.jsonl` if the helper fails. Do **not** remove the ignore, copy dumps into the repo tree, or grepping `results/runs/` outside this phase.

Also skim current `SKILL_CRITERIA` / instructions in `src/agents/system_one.py`.

Output **before** candidates:

### Strengths
- What looks good (e.g. non-collapsed mix, solid FAR approach, HP margin)

### Weaknesses
- Concrete failure modes (e.g. walk_in spam, missing anti-air, throw every THROW beat, criteria contradicting bands)

Stop if evidence is missing: ask for a baseline run or path to a summary rather than guessing.

## Phase 2: propose (collaborate — no edits)

Offer **1–3 candidates**. **Lead with packages** when gates pass:

- **Package (≤3)** (preferred): one lockable block with numbered lines + gate justification, **or**
- **Single-lever** (fallback): exactly one allowed edit when gates fail / user shrinks / lonely win-skill probe

Each candidate must:

1. Map to named weakness(es) from Phase 1  
2. Stay inside the allowed surface  
3. Respect **Working with tiny choice models** (band geometry, protect win attractor, no blind H35-pattern copy)  
4. Include one line on **attractor risk** (band script touched; same-band fight vs cross-band / cross-field complement; collateral zeros to watch)  
5. If package: explicitly justify gates (solo-failure or dead-skill story; why not same-band rivalry)

Then **wait**. Refine with the user (tweak wording, drop a candidate, shrink a package to one lever). Do **not** edit files in this phase.

## Phase 3: lock → eval → log

Only when the user clearly locks (e.g. “lock H2”, “go with candidate 1”, “lock it in”):

1. Apply **that** locked change or ≤3 package (nothing else).  
2. Run small-N proxy eval via Shell with `required_permissions: ["all"]`, e.g.:

```bash
uv run python scripts/run_eval.py --track A --env proxy \
  --config configs/track_a.toml --agent system_one \
  --model tev1:0.8b --seeds 0-14 --n 15
```

   (Adjust N/seeds only within `0–49` and N≤15; never `--hold-out`. Never sandboxed `uv` — see Hard rules.)

3. Append/update the hyp row in `experiments/hypotheses.md` (`id`, `change`, `N`, `seeds`, `result`, `promote` y/n — ask user for promote if unclear). Write **decision notes** (background intent + why y/n + caveats). If ≤3 package: mark **dual-field** / cannot split credit.  
4. On intermediate promote `y`: suggest a commit of kept agent text + hyp log (bookmark). Do **not** fill the US9 freeze record yet.  
5. On user-announced **freeze** only: fill freeze record (`config_hash`, `git_commit`, date) before any hold-out talk.  
6. Stop. Next improve = new invoke / new propose cycle.

**Git restore:** a promote commit bookmarks prompt files — revive with `git checkout <sha> -- src/agents/system_one.py`, never imply `git reset --hard` of the whole repo.

If the user aborts after lock but before eval, leave the hyp row incomplete and say so.

## Out of scope

- US9 hold-out / `--hold-out`
- Editing heuristic, physics, `V`, or Track B as “improve”
- Auto-promoting or announcing freeze without user confirmation
- Completing US8b story status unless the user asks after freeze is real

## Pointers

- Hyp log + allowed table + **Model dynamics**: `experiments/hypotheses.md`
- Protocol split: `docs/RESEARCH_PROTOCOL.md`, `experiments/PROTOCOL.md`
- Story AC: `PROJECT_MANAGEMENT.md` → US8b

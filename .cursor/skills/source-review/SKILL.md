---
name: source-review
description: >-
  Review related-work sources for the SFIII / System One report: summarize,
  deepen mechanisms, walk lifecycle, compare to this repo, and write notes into
  report/references/starter.md. Use when the user pastes paper text, raw HTML
  from a website or GitHub page, a source URL, or asks to review/skim a seed,
  fill starter.md notes, or run a source review.
---

# Source review (related-work seeds)

Interactive review of one citation seed — same arc as a good paper club, then durable notes in `report/references/starter.md`.

## Inputs (any one)

| Input | What to do |
| --- | --- |
| Pasted excerpt / PDF text | Use as-is (trim IEEE watermark / license footers) |
| Raw HTML (Save Page / View Source / scraped) | Run `scripts/html_to_text.py` (below), then review the text |
| URL | Fetch if tools allow; else ask user to paste text or HTML |
| Seed name only (“do HTN Fighter”) | Open that seed in `starter.md`; ask for text/HTML if notes are thin |

**HTML helper** (from repo root):

```bash
uv run python .cursor/skills/source-review/scripts/html_to_text.py path/to/page.html
# or stdin:
uv run python .cursor/skills/source-review/scripts/html_to_text.py - < page.html
```

Prefer main content (article / README / abstract+methods). Drop nav, cookie banners, “Authorized licensed use…”, download stamps.

## Before reviewing

1. Read the matching seed block in `report/references/starter.md` (Why / Added relevance).
2. Skim locks if comparing: `docs/AGENT_CONTEXT.md`, `docs/ARCHITECTURE.md` pipeline (`obs → compact_state → skill ∈ V → executor`), Track A vs B one-liners.
3. Do **not** invent protocol details that contradict `docs/RESEARCH_PLAN.md`.

## Review arc (chat)

Default: walk these steps with the user. Keep answers pointed (smart burnt-out junior). Batch steps only if they say “full review” / “notes only.”

1. **Summarize** — What the source *does* and claims (methods + eval shape, not abstract fluff).
2. **Mechanism** — How the core idea works (e.g. how plans/policies/actions are produced). Clarify “planning vs reaction,” “learned vs scripted,” etc. when the source invites it.
3. **Lifecycle** — Match start → decision → action → replan/next decision (only if the source is an agent/system).
4. **Compare to this project** — Same shape? Different brain? Table or bullets: decision unit, who decides, low-level execution, when they rethink, env, research question. End with a **cite line** for Related Work honesty.
5. **Notes → starter.md** — When user agrees (or asks), update that seed’s `notes` + `status` (see below). Do not commit unless asked.

If they only want notes, skip teaching prose and jump to step 5 after a silent pass over 1–4.

## Notes format (`starter.md`)

- Bullets under `**notes:**` — short, scannable, report-ready.
- Include: mechanism, env/constraints, eval if present, **`vs us:`** contrast + how to cite.
- Keep existing Why / Added relevance unless they ask to rewrite.
- Status:
  - `skimmed` — section/methods pass (default after this skill)
  - `read` — full paper / full README+methods page
  - leave `local-doc` alone for honesty notes

Example bullet shape:

```markdown
- **notes:**
  - <mechanism in one line>
  - <important constraint (delay, pixels, button-level, …)>
  - <eval / claim if useful>
  - **vs us:** <same shape / different X>; cite as "<short honesty phrase>"
```

## Tone

- Direct; bold sparingly.
- Prefer one sharp distinction over long paraphrase.
- No copyrighted verbatim dumps into the repo — paraphrase into notes.

## Anti-patterns

- Do not resurrect craft agents (`atomic_macro`, etc.) as “our approach” in comparisons.
- Do not claim we run DIAMBRA or HTN planning unless docs say so.
- Do not expand `V` or invent skills when comparing.
- Do not mark `read` after only an abstract.

## Optional deep dive

For HTML edge cases and seed templates, see [reference.md](reference.md).

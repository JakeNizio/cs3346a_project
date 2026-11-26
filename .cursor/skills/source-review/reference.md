# Source review — reference

## Project anchors (for “vs us”)

| Ours | Locked meaning |
| --- | --- |
| Decision unit | One skill ∈ shared `V` (Track A flat; Track B category → subset of same `V`) |
| Who decides | Locked heuristic **or** local System One (Ollama) |
| Low level | Executor / `skill_to_action` — not the policy’s job |
| When rethink | `p1_needs_decision` (skill done / need new choice) |
| Graded env | Proxy; MAME author/video; **not** DIAMBRA at eval |
| RQ shape | Under locked `V`/executor/knobs, does System One beat heuristic? + size ladder |

Craft agents (`atomic_macro`, `macro_micro`, `memory`) are **not** our graded path.

## HTML / GitHub tips

- **arXiv HTML / publisher pages:** prefer abstract + methods + eval; drop references dump unless citing specifics.
- **GitHub repo page:** README body matters; ignore star/fork chrome. For code claims, also open linked docs or `README` raw if HTML is noisy.
- **GitHub raw:** `https://raw.githubusercontent.com/...` is often cleaner than the blob HTML — paste that or fetch it.
- If `html_to_text.py` still leaves junk, manually keep from title/abstract through methods; discard cookie/consent blobs.

## Seed block template

When adding a **new** seed (rare; usually fill existing):

```markdown
### N. Author — Short title

- **Cluster:** …
- **Cite as:** …
- **Why for us:** …
- **Added relevance:** …
- **Link:** …
- **status:** `skimmed`
- **notes:**
  - …
  - **vs us:** …
```

## Chat patterns that should trigger this skill

- “summarize:” + long excerpt
- “review this source” / “fill starter notes”
- pasted `<html>…` or “here’s the page source”
- “how does this compare to my project?” after a paper dump (offer to write notes)
- “source review seed 3”

## Full-review one-shot

If user says “full review and update starter”:

1. Ingest → strip HTML if needed  
2. Silent 1–4 of the review arc  
3. Patch `starter.md` notes + status  
4. Reply with: 2–4 sentence summary, the **vs us** line, and confirmation of which seed was updated  

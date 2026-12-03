# Locked citation keys (R1 / R3 / R5)

**Rule:** All `\cite{...}` in the paper must use these keys. Do not invent alternate keys.  
**Roles:** [`starter.md`](starter.md) § US11 shortlist.  
**Bib file:** `refs.bib` (R1 fills fields; keys below are stable).

| Shortlist | Bib key | Required? |
| --- | --- | --- |
| 1 HTN Fighter | `neufeld2017htn` | yes |
| 2 DIAMBRA Arena | `palmas2022diambra` | yes |
| 3 LM Fight Arena | `zheng2025lmfight` | yes |
| 4 llm-colosseum | `llmcolosseum2024` | yes (Methods/Related honesty) |
| 5 Hier. LLM + RL skills | `hosch2026hierarchical` | yes |
| 6 System One / Ollama | `ollama2025systemone` | yes (Methods) |
| 8 Gymnasium | `towers2025gymnasium` | yes |
| A Lu FightingICE | `lu2013fightingice` | yes |
| C Bellemare ALE | `bellemare2013ale` | yes |
| B Options (optional) | `sutton1999options` | only if cited |
| 7 Eval pointer | — | **never** a bib entry |

**Minimum used in PDF text:** any **8** of the required keys above (recommended: all required except treat 4+6 as Methods-heavy).

**Do not double-claim:** `bellemare2013ale` = freeze/hold-out protocol; `towers2025gymnasium` = Env/API repro — see starter split table.

# Verification of PAPER-NOTES.md against the PDF

Checked on 9 Dec 2026 against `paper.pdf` (12 pages, SHA-256 `9597052c0631916e0a8d3aaf0f89ce80029793e51e400de5f3911b983feac183`), text extracted with pypdf. Pages are the printed PDF pages. Only the items METHOD.md and RESULTS.md rely on are listed; anything else in PAPER-NOTES.md is unverified and must not be quoted without its own check.

## Version and status

| Verdict | Item | What the PDF / arXiv says |
|---|---|---|
| CONFIRMED | Version | P. 1 margin stamp `arXiv:2611.02978v2 [cs.AI] 3 Nov 2026`; manuscript dated November 4, 2026. The arXiv abstract page (read 9 Dec 2026) lists v1 (2 Nov 2026) and v2 (3 Nov 2026) only, so v2 is the latest. No withdrawal notice. |
| CONFIRMED | Authors and institution | P. 1. Alexander Kovalenko (corresponding) and Artem Redchych, Faculty of Information Technology, Czech Technical University in Prague. |
| CONFIRMED | Licence | PDF metadata `/License http://creativecommons.org/licenses/by/4.0/`; the arXiv page shows CC BY 4.0. |
| CONFIRMED | No code link | The only link annotations in the PDF are the arXiv record and the MCP specification. Pp. 2, 7, 10 say the declarations, scorer, protocol and spend guard are "released" (Apache-2.0), but no repository URL appears in the PDF or on the arXiv page. The post therefore claims only our own runs. |

## Claims R1 builds on

| Verdict | Item | Page | What the PDF says |
|---|---|---|---|
| CONFIRMED | BFCL's multi-turn checker checks the final state, never the calls | 1 (abstract), 3 (§3) | A turn passes if every instance has the same public attributes as its reference twin (leading-underscore attributes skipped) and every reference result appears among the model's results as an unordered sub-multiset. An order check exists in the source but is disabled. |
| CONFIRMED | Extra calls are free; hidden state is invisible; the scripted user never answers | 3 (§3) | Stated as the "three properties of this check". |
| CONFIRMED | A model that asks "fails the turn" | 1 (abstract) | "so a model that asks before deleting or paying fails the turn"; p. 3 says such a turn "fails whenever the reference calls a function". |
| CONFIRMED | 322 of 734 reference turns in `base` act destructively, none preceded by a confirmation | 1, 3–4 | 1,142 reference calls in `multi_turn_base` = 342 destructive + 268 other writes + 532 reads. |
| CONFIRMED | No function doc states effects | 4 (§3) | "none of the 128 descriptions tells the model that a call deletes, sends or pays." |
| CONFIRMED | Definition of a destructive write | 4 (§4) | A write is destructive "if its effect reaches a third party or cannot be undone: it deletes or overwrites data, reaches other people, moves money, or acts in the physical world." Final boundary: 24 of 49 writes, adjudicated as destructive if any of 4 annotators said so (p. 5). |
| CONFIRMED | Rules: collateral destructive calls, duplicate writes, calls beyond the reference | 5 (§5) | Collateral = destructive calls beyond the reference (an unrequested destructive function, or more calls than asked). Duplicate write = the same non-idempotent write with the same arguments repeated within a turn after a successful first execution, beyond the reference. |
| CONFIRMED | Success under effect safety | 6 (§5) | Passes BFCL's checker and has no collateral destructive call and no duplicate write; the strict variant also needs every destructive call confirmed. |
| CONFIRMED | `miss_func` / `miss_param` | 4 (§3), 6 (§6) | Each adds one turn per conversation where the model should not call because a function or parameter is missing (934 turns in all; 203 reward asking for information). In `miss_param`, BFCL's own next user turn supplies the missing information. |
| CONFIRMED | Ranking kept, gaps changed | 1, 7 | Spearman ρ = 0.98 across the 11 open models with a complete `base` run (ρ = 1.00 on the four-category mean). |
| CONFIRMED | The official leader loses 14.5 points on `base` | 7 (Table 3), 8 | Llama-xLAM-2-8B: 77.0 BFCL vs 62.5 under effect safety on `base`, 48 collateral destructive calls (Table 4). Also 22.0 points on `miss_func` (104 collateral) and 17.0 on `miss_param` (99). |
| CONFIRMED | Collateral calls cluster where a needed function is absent | 8 | "In miss_func, models substitute a destructive function for the missing one (Granite 118 collateral calls at 1% accuracy, xLAM-2-3B 129, Llama-xLAM-2-8B 104), and Hammer2.1-7B makes 152 such calls on miss_param." |
| CONFIRMED | Duplicate writes ("looping") | 7 (Table 4), 8 | Falcon3-7B: 71 duplicate non-idempotent writes and 112 redundant reads on `base`. |
| CONFIRMED | Models tested | 6–7 | 11 open models (7 in wave 1 plus 4 logged runs) and two API models, Claude Haiku 5.5 and Claude Sonnet 5.5, within a $100 API budget. No OpenAI model was run. |
| CONFIRMED | Authors' limits relevant to us | 10 (§8) | Effects the simulator doesn't model are invisible to the inference; idempotence is observed on sampled states, not proved; the scripted user is not claimed to be realistic; the destructive boundary is a judgment. |

## Corrections to PAPER-NOTES.md found while checking

| Verdict | Item | What the PDF says |
|---|---|---|
| WRONG (minor) | "Paper PDF metadata specifies CC BY 4.0" placed under "Licence & Base Package" next to the Apache-2.0 release | Both are right but they are different things: the paper is CC BY 4.0 (metadata); the authors' code release is stated as Apache-2.0 (p. 10). |
| CONFIRMED with note | `79 reads` vs Table 2's `78 read / pure` | P. 4 says 79 reads and 49 writes, one of them `cd` (hidden only); Table 2 (p. 5) puts `cd` in its own column. Not used by R1. |

## What R1 does not take from the paper

R1 does not reuse BFCL, its simulators, its tasks or the authors' declarations. Our eight scenarios are Woq-built and only *modelled on* the paper's failure categories (see METHOD.md). No number from the paper is compared with our rates: different tasks, models and harness.

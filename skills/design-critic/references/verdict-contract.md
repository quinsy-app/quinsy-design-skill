# Verdict contract: the review shape and its gates

Load this before writing any critic verdict. It names WHERE each mechanical check lives, so a verdict never claims more than
its gates cover. The critic edits nothing and has no builder context: it gets the request, the blend files, the contract, the
screenshots, the conform report and `rules/FLOOR.md`.

## The gate-to-defect-class table

| Defect class | The gate that covers it | Run on |
|---|---|---|
| source slop (hype copy, emoji, empty catches, missing alt, disabled zoom) | `anti-slop/scripts/slop_scan.py` | source files |
| render defects (scroll, text floor, contrast, palette drift, accent share, void share, first-viewport action) | `tools/render.py` then `tools/conform.py` (ids C01-C12) | rendered page |
| layout tells and slop catalog | `rules/07-layout-tells.md`, `rules/01-slop-tell-catalog.md`, read on the PNGs | rendered page |
| story, motif, first viewport, app-graft | the contract and `rules/FLOOR.md` F01-F07, judged on the PNGs | rendered page |

Gates this contract does not cover are judgments and are labelled as such. Never accept a gate PASS as proof for a defect
class it does not cover (slop_scan is blind to render defects; a source-clean file can be render-broken).

## Check 0: evidence (before any other check)
All three PNGs and the probe json exist, are newer than the html, show the document top, and no region is blank or half
loaded. When any is missing or invalid the whole review is `disposition: recapture`: one section naming the files, no scores.
A verdict derived from broken captures is invalid.

## The report shape (binding)
1. The FIRST line is `disposition: ship`, `fix`, `rebuild` or `recapture`; these four words are the whole vocabulary and the
   word is derived, never felt: `recapture` when check 0 fails, `rebuild` when the screen fails the contract or the blend
   wholesale, `fix` when there is any material fix, `ship` only when there is none and no hard conform finding stands.
2. One consolidated findings table, at most eight material fixes ordered by weight; one root cause per row; every row cites the
   element and the rule id or file it violates (evidence rule: a finding without the exact element is dropped, not softened).
3. "Considered but rejected" (what was checked and passed) and one line `keep:` naming what must not be diluted while fixing.
4. The job lens: the first finding line states which job the visitor is doing here; every finding refers back to it.

## Rounds are bounded
Round 1 is the full review. Round 2 is a verdict pass: for each round-1 fix write `resolved`, `partial` or `unresolved` from
what the NEW screenshots show (the builder's narration is not evidence), name at most three regressions, then the disposition
recomputed. Unresolved or partial fixes can never recompute to `ship`. After round 2 the owner decides; the builder may not
soften a disposition, and evidence from the owner reopens a full review by a fresh critic.

## Scales, so no number is compared with a different one
- Owner-facing verdict: the disposition word. Nothing else is the verdict.
- Builder's pre-presentation gate (`rules/03-scored-design-gate.md`): 0-100, present from 80 up; floor items block at any score.
- Critic's craft criteria (`specs/DESIGN-CRITIC-BLUEPRINT.md`): seven criteria, 0-5, pass at average 4.0 with none below 3. A
  pass here does not override a hard conform finding or a `fix` disposition.
- Scores out of 10 appear only in the example READMEs and are not comparable with the above.

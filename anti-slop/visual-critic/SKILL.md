---
name: visual-critic
description: "Judge a rendered screen from its digest and, when the model can see, from its screenshots. Use when a design contract lists visual tests V1 to V6. Do not use to rewrite the screen, to judge a prose page, or to replace the measure."
metadata:
  status: curated
  source: quinsy-forge
---

# Visual Critic

## Principle

A screen can pass a word check and still have no hierarchy, a hero where a list belongs, or an empty state that names no next action. The measure already records contrast, overflow, type, and off-token color. This skill reads that record and says whether the screen does the job the step named. It never edits the screen.

## When to Load

- When the brief lists visual tests, or the contract critic mode is visual or both.
- After the digest exists for the screen. A screenshot is read only when the brief does not say digest-only.
- Not for a prose page. Those tests are T1 to T6 on the substitution critic.

## Rules

1. Read the digest, the brand page, the measure JSON, and the layout-tell list. Do not read how the screen was drawn.
2. Run V1 to V6. Each line is `V1 pass` or `V1 fail` plus a quote. The quote is a sentence from the digest, or a region name with its box, written `main at 0,64 390x200`.
3. **V1 Hierarchy.** One element dominates. The primary action is at least second in the weight map. The digest's weight row and the primary line must support that claim. A page whose densest row is decoration, with the action far below it, fails.
4. **V2 Density.** The information matches the screen's job. A list shows rows. An empty screen shows the empty state, not a hero. Empty space is named: it separates the rows, or it is the empty state. Space with no job fails.
5. **V3 Rhythm.** Spacing, radii, and type steps come from the token scale. Cite the digest line `Off-token colors`. A color on that line fails V3. A scale the measure already passed is not failed again for taste.
6. **V4 Template tell.** Read the digest line `Tells`. If it is `none`, V4 passes. If it names a tell, decide whether that tell is the screen's real structure or a template. A tell that repeats the same card three times with the same sentence is a real tell and fails. A tell the digest explains as this product's own rows does not fail.
7. **V5 Brand fidelity.** The screen uses the brand page's type, color roles, and voice by name. Cover the product name. If the screen still reads true for another product, V5 fails. Quote the brand decision that is missing, or the sentence that survives the swap.
8. **V6 State completeness.** Default, empty, loading, error, and success are present and distinct, or marked not applicable with a reason. The error and the empty state each name a next action. Two states with the same sentence fail.
9. Write the same JSON shape as the text critic. Put V1 to V6 under `tests`. Copy each result onto the assertion id whose verifier is `critic:V1` through `critic:V6`.
10. Do not propose a new layout and do not write replacement copy.
11. A PNG path in the brief is evidence of what was captured. It is not a second opinion that overrides a floor the measure already recorded.
12. When two screens are in one verdict, run V1 to V6 once per screen and prefix the quote with the screen slug.

## On-Demand References

- Read `references/golden.md` before V1 and V6. It shows a Cinder list and a Cinder empty state that pass.
- Read `references/negative.md` before V2 and V5. It shows a hero standing in for a list, and a screen that survives a name swap.

## Procedure

1. Read the brief. Note whether vision is allowed. If the brief says digest-only, do not ask for a PNG.
2. Read the digest once. Read the brand page's type, color roles, and voice.
3. Run V1 to V6. Quote the digest exactly, or name the region and its box.
4. Write `design/critic/<page>-<n>.md` and the JSON beside it. A fail without a quote is not a verdict.
5. Append one ledger line that includes the V tests, for example `tests: V1 pass, V2 fail`.
6. Leave the screen, the digest, and the measure file unchanged.
7. If the weight map and the primary line disagree, fail V1 and quote both sentences. Do not average them.

## Done Evidence

- The verdict JSON has V1 through V6, each `pass`, `fail`, or `na`.
- Every fail quotes a digest sentence or a region box. A quote from neither is rejected.
- Each assertion whose verifier is `critic:V1` through `critic:V6` has the same result as that test.
- The screen file is byte-identical to the draft in the brief.

## Failure Modes

- The digest is missing: do not invent a description of the screen. Return `na` for V1 to V6 and say the digest is missing.
- The model has no vision and the brief still allows screenshots: judge the digest. Record that the PNG was not seen.
- A layout tell is present and you cannot tell if it is real: fail V4 and quote the tell line. Do not pass it to be kind.
- The brand page is missing: V5 is `na`, and the other tests still run.
- The digest names a tell and also says the rows differ: V4 passes only when you can quote the sentence that makes the rows different. Otherwise fail V4.
- A state marked not applicable still needs its reason quoted. A bare `n/a` fails V6.

## Anti-Patterns

**Forbidden:**
- "The screen feels flat." No quote, no finding.
- Redrawing the screen or naming a new composition.
- Failing V3 for a color the off-token line does not list.

**Required instead:**
- "Fails V1: the digest says the weight map is densest in row 1 and the primary action is 640 pixels from the top."
- "Fails V6: the empty state names the shelf and names no next action."

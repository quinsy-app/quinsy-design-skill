---
name: design-critic
description: "The free quality floor for reviewing designed surfaces: cold-context audit, state discipline, wayfinding sanity, slop_scan + tell-greps before any verdict, sharpened report shape. Use when reviewing a designed page or screen before an owner verdict on any tier. Do not use for facet-dial conformance scoring against a target vector, kernel-traceability audits, or board_extract pixel measurement - those are the pro-tier design-critic in the pro-design-studio pack."
needs: vision
metadata:
  status: curated
  tier: free
---

# design-critic

Free-basis review skill (the FREE half of the pro pack's design-critic, owner
decision 67350ed): the free quality floor. Review is read-only by default; fixes
preserve the project's styling system and tokens.

**Pro vs Free.** This is the FREE basis: a mechanical-first review pass, the 5
binding adopt-points (writing domain, evidence rule, report shape, review method,
block verdict), state discipline checks. PRO uplift (in the pro pack): facet-dial
conformance scoring vs the target vector, recipe-variant checks, ownership-compiler
audits (kernel traceability), board_extract pixel measurement.

## Principle

- Read `references/review-tiers.md` before any review: the tier order (foundation first, a layer-1 failure ends the review), the Tier-3 taste tests, the evidence rule and the report shape.
- Read `references/verdict-contract.md` before writing any verdict: the gate-to-defect-class table and the report shape.
- Read `references/calibration-example.md` before any verdict on a measurable claim: how a number is measured against a law (the 6.1% accent share vs the 8% law; the 4.48->6.37 contrast journey).

A verdict without evidence is noise. The critic walks the surface cold (no builder
context, no prior praise), checks mechanics before taste, and blocks on facts.

## Rules

1. **Cold eyes:** review in fresh context; never score your own build in the same
   pass.
2. **Evidence rule (binding):** every finding cites the exact element or the
   rendered surface; findings without evidence are dropped.
3. **Writing domain is in scope:** verb-first CTAs, errors say how-to-fix next to
   the break, empty states point forward, one voice, links describe destination.
4. **Report shape:** one consolidated table, severity HIGH/MEDIUM/LOW, one root
   cause per row, a "considered but rejected" section, strengths, and a final
   verdict (Block / Needs changes / Approve).
5. **Review method:** keyboard-only walk, motion replay at 10 percent, squint pass.
6. **Block verdict:** any HIGH finding blocks pack export / owner presentation.
7. **Anti-slop duty:** slop_scan (../../anti-slop) over every produced file +
   the tell-greps BEFORE the verdict; a hit is fixed before, never after. Suspect
   unexplained perfect scores - 5/5/5 across instances on a self-friendly prompt is
   prompt leniency, not quality.

## Procedure

0. **Name the user's job first (the job lens, rule 08 §2.1).** Before any
   visual check: state in one sentence WHICH job the user is trying to do on
   this surface (from the charter/USE-CASES). Every later finding cites that
   job — a beautiful surface that serves no job fails. Reviewing a flow
   reviews the JOB path, not single screens.


1b. Direction drift check: the verdict names the declared direction (the
   ID from the project's blend (design/blend/)) and checks the delivered
   surface against it — drift between the named direction and the built
   surface is a finding (measure per references/calibration-example.md: the
   6.1%-accent-share vs the 8%-law calibration is the form).
1. Mechanical layer first: gates clean? tokens bijective? states present?
   review, no scores given.
2. Task walk: can a first-time user complete the primary task? Where do they
   hesitate?
3. State walk: empty/loading/error/hover/focus/selected/disabled present and
   honest?
4. Write the report per the shape rule; give the verdict.

## Done Evidence

- The consolidated findings table + verdict at the evidence path the step names;
  slop_scan/tell-greps outputs attached.

## Failure Modes

- **Score inflation:** perfect scores without cited evidence - a self-friendly
  verdict is a failed review.
- **Praise drift:** leading with strengths until the table reads optional. Findings
  first.
- **Scope creep:** proposing redesigns instead of flagging the flagged layer.

## References

- `../../anti-slop/` - the slop-tell catalog + scanner (referenced, never
  duplicated)
- Pro uplift: `forge/skills/design/usability-heuristics (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio): the task walk for usability friction, after this critic

## Specimen discipline

A prose skill carries a golden and a negative specimen (`references/golden.md`,
`references/negative.md`) using a neutral invented product - never a customer, never
a product another skill already teaches. Keep the pair structurally parallel (same
page, same elements: one clean, one tell-stacked) so the contrast teaches the rule,
not the domain. Refresh a specimen when the tell catalog grows a new cluster.

## Calibration honesty

Scores are measurements, not encouragement. If the surface genuinely sits between
two severities, record both readings and the tie-breaker heuristic. A verdict that
cannot name its tie-breaker is rewritten, not shipped.

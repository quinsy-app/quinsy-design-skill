---
name: design-critic
description: "The quality floor for reviewing designed surfaces: cold-context audit, evidence check, four-word disposition, state discipline, wayfinding sanity, conform report and slop_scan before any verdict, bounded rounds. Use when reviewing a designed page or screen before an owner verdict. Do not use for kernel-traceability audits across a design library."
needs: vision
metadata:
  status: curated
  tier: free
---

# design-critic

Free-basis review skill (the FREE half of the pro pack's design-critic, owner
decision 67350ed): the free quality floor. Review is read-only by default; fixes
preserve the project's styling system and tokens.

**Scope.** A mechanical-first review: `tools/conform.py` numbers against the blend's own files, the evidence rule, the
four-word disposition, state discipline. It does not audit a design library or a kernel registry; there is none in this skill.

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
   cause per row (at most eight), a "considered but rejected" section, and the first line
   `disposition: ship|fix|rebuild|recapture` (`references/verdict-contract.md`).

5. **Review method:** keyboard-only walk, motion replay at 10 percent, squint pass.
6. **Block verdict:** any HIGH finding blocks pack export / owner presentation.
7. **Anti-slop duty:** slop_scan (../../anti-slop) over every produced file +
   the tell-greps BEFORE the verdict; a hit is fixed before, never after. Suspect
   unexplained perfect scores - 5/5/5 across instances on a self-friendly prompt is
   prompt leniency, not quality.

## Evidence (a review without it does not count)

Every review file carries, after its first line, an evidence block that `phase.py` checks:
```
<!-- EVIDENCE
reviewer-model: <the critic's model, which passed preflight.py vision --role critic>
context: fresh
saw: design/renders/<name>-1440.png sha256:<first 16 hex of the file>
saw: design/renders/<name>-760.png sha256:...
saw: design/renders/<name>-390.png sha256:...
-->
```
Compute the hashes from the files you looked at (`shasum -a 256` or `python3 -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" <png>`). No block, a reviewer that is the builder's model, a context that is not fresh or a hash that does not match the current render: the disposition does not count.
Before the first review, run `python3 tools/preflight.py vision <code> --role critic --model "<your model>"` on
`design/preflight/vision-check.png`. If you cannot see the picture, write no review: say so and stop.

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
1. Mechanical layer first: read `design/conform/<screen>.json` (hard findings stand or carry a waiver reason), slop_scan, states present?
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

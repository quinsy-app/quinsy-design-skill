# The review tiers — foundation first (the quality law)

Review order = foundation first; a layer-1 failure ENDS the review (no scores
given past a layer-1 fail). Cold context: no builder context, no prior praise.

## Tier 1 — MECHANICAL (layer 1, ends review on fail)

- `tools/conform.py` has no hard finding; hex/token values verbatim vs tokens.css; DESIGN.md parity
  (bijective law); structure_id/mode locks unaltered; states present
  (8 states on the finish pass); motion citations present; content realism;
  splice entries 3-6 declared and canon-pure elsewhere (L0 conformance);
  control realism (no object-form controls); accent <=8%.

## Tier 2 — TASK WALK

- Cold H1-H5 usability walk on the working route with cited sub-4 scores;
  contract fidelity; 3 widths (viewport budget); 4 states minimum;
  keyboard-only walk; brand drift check (every element traceable to an
  owner-approved brand decision); class-regime respect (no creativity in
  chrome under CONVENTION-FIRST).

## Tier 3 — TASTE

- Focal test (one focal point per view); logo-off test; anti-template sweep;
  mirror test vs design log; benchmark credibility ("would this sit
  unexplained on stripe.com/apple.com?" — below 4.0 = reject); splice
  findability at first glance (at least one full section treatment carrying
  kernel DNA, per the 20/80 ratio); anti-slop test (if the reviewer can name
  the generator, the splice is too weak); writing domain (the 7 copy rules);
  void rhythm per section; media slots target vs rendered; full-page capture
  (never viewport-only).

Added 2026-12 (standalone design skill probe), Tier 3 on persuade surfaces:
- Story: does a headline-only read explain the product, and does every feature
  the brief sells have its own beat (design-craft `references/page-story.md`)?
- Template test: could a section move unchanged to another page or product?
  Count the signature headline form and repeated section splits on the render
  (cap 3 each, design-craft `references/grid-breaks.md`).
- Ornament provenance: is every pattern drawn from the product's own objects?
- Facts: does any fact contradict another on the page or the fact source?
- Accent: count accent marks per viewport, not only the area share.
- Owner lessons: check every rule in `design/blend/lessons.md` on
  every screen; a breach is HIGH (design-craft `references/owner-lessons.md`).

## Review method (partially scriptable)

Slow the interface down: keyboard-only walk; replay motion at 10% speed;
squint pass for hierarchy; resize to real content lengths; walk EVERY state;
full-page capture. These find what rules miss.

## Evidence rule

Every finding cites file:line or the exact rendered surface. A visual claim
needs a rendered inspection; a code claim needs source. Findings without
evidence are DROPPED.

## Report shape (one consolidated table)

| Column | Rule |
|---|---|
| Severity | HIGH blocks / MEDIUM / LOW |
| Root cause | ONE per row, all locations listed |
| Evidence | file:line or rendered surface; no evidence = dropped |

Plus: a finding CAP (anti checklist-dump), a "Strengths" section, a
"Considered but rejected" section (real candidates inspected and declined,
with reasons), and the final verdict: **Block / Needs changes / Approve**.
BLOCK VERDICT: any HIGH finding = Block — no pack export — until resolved.
The verdict line names the weakest two criteria first. Two cold passes must
agree within one point on every criterion, else the rubric recalibrates.
Retries: at most 2 automatic revision rounds per screen, then escalate to
the owner with both verdict files.

All owner feedback lands as anchor-scoped (data-qf-id), severity-tagged
ledger entries — stable selectors, no prose coordinates.

## Report shape ledger line

`design-critic: <page> | verdict: pass|fail|blocked | score: <avg> (min <lowest>) | tiers: 1 2 3`

## Dark-field caveat (found on example-pack v6)

The near() void metric saturates on pages whose field AND panels share one
near-black family — everything counts as void, band rhythm goes flat even
when the layout rhythm is real. On dark-field packs, publish the whole-page
deviation as a DECLARED kernel-owned exception and supplement with a
content-density rhythm (bright-pixel share, luma > 70, per section/band)
instead of retuning the field or the tolerance.

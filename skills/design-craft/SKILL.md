---
name: design-craft
description: "The free craft canon for designing and reviewing a product surface: restraint law, type scale, spacing, state discipline, control realism, DESIGN.md parity. Use when building or revising any designed page or screen on the free tier. Do not use for kernel-based pack generation, ownership-compiler token emission, facet dials, or recipe variants - those are the pro-tier design-craft in the pro-design-studio pack."
metadata:
  status: curated
  tier: free
---

# design-craft

Free-basis craft skill (the FREE half of the pro pack's design-craft, owner decision
67350ed / Compiler-Spec v1.9): Free designs craft-wise. This skill carries the L0
contemporary canon and the quality floor; the compile machinery lives only in the
pro pack.

**Pro vs Free.** This is the FREE basis: L0 canon (restraint law, type scale,
spacing, state discipline, control realism), standard gates, DESIGN.md bijective
parity. PRO uplift (in `forge/skills/design/design-directions (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio)):
ownership-compiler token emission, facet dials on spacing/type, recipe variants
(per-surface section-recipe sheets), archetype convention sections, media-slot
dialing by EXPRESSION.

## Principle

- Read `references/rubric.md` when building or revising a surface: the C1-C15 criteria with their thresholds (accent share, type scale, spacing, color, tokens, states, motion budget) — the rubric is the craft law.
- Read `references/craft-floor-map.md` when building or revising a surface: where each canon concern lives (rules 06-10, the kit, DESIGN.md parity).
- Read `references/page-story.md` before drafting a persuade surface: the story beats from the customer narrative come before any layout; one fact source.
- Read `references/grid-breaks.md` before composing a page: named breaks, the swap test, formula counts on the render, ornament from the product's own objects.
- Read `references/before-the-screen.md` when a new direction or board precedes the first screen: the owner's yes, and an accent that reads as an accent.
- Read `references/owner-lessons.md` when the owner corrects a design in words: the correction becomes checkable rules in `design/blend/lessons.md`.
- **Name the user's job first** (rule 08 §2.1, jobs and flows — not single screens): one sentence, from the charter/USE-CASES, WHICH job the user does on this surface. The surface serves the job; every decision cites it. A design without a named job is decorative, not designed.

Restraint is the default voice. The canon is contemporary and boring on purpose:
learned mechanics, calm fields, honest states. A screen that needs no explanation
is the goal; a screen that wants applause needs a reason.

## Rules

- Load `../../knowledge/13-standards-delta.md` (WCAG 2.2 additions + modern CSS) when the base knowledge file leaves a 2026-standard question open.

- Load `../../knowledge/01-gestalt-principles.md` when composition depth is needed; `02-typography-scale.md` for scale decisions; `03-color-theory.md` for palette work. Method, not defaults — never import its examples' numbers as facts about this product.

1. **Restraint law:** no gradient chrome the design system does not declare (`--gradient-*` is kept), no decoration without information, accent
   saturation on live/danger/primary only, one primary action per view.
2. **Type scale:** one scale, consistent weights; sentence case everywhere; tabular
   numerals for data.
3. **Spacing:** one spacing scale from tokens; no magic numbers.
4. **State discipline:** every interactive element ships default/hover/focus-visible/
   active/disabled; every list ships empty/loading/error - and the empty state
   points forward (why empty + the one verb that fills it).
5. **Control realism:** controls are typographic/geometric primitives - never
   object-form (plaque/plate/stamp buttons are skeuomorphic tells).
6. **Tokens bijective:** every color/spacing/type value comes from the token sheet;
   a hex literal in a screen is a finding.

6b. **Design leads, the kit follows (KIT-R1, owner 2026-11-24):** designs are never
   limited by the UI kit. A needed component that does not exist is NOT degraded onto
   a less-fitting existing one - it is REPORTED and DEFINED: purpose, atomic
   composition (which atoms/molecules it composes from) and the full state matrix
   (9 states x themes, the sheet's honesty rules: real states, honest n/a). The
   definition becomes a Kit-Growth ticket; once built it enters the FC registry
   and is reusable from then on. The kit is never "finished" - it grows
   from real design needs, one component at a time, each with its state matrix and
   provenance. Squeezing a design into kit vocabulary (using a component far outside
   its purpose) is a drift finding, not a solution.
7. **Anti-slop duty:** run `slop_scan.py` (../../anti-slop) over every
   produced file and the tell-greps before any verdict - a gate result goes in the
   evidence, not a self-score.
8. **Component kit-cycle (binding):** before creating any component, follow the component lookup order in `references/kit-cycle.md` — project UI-kit first, global kit second, a new component only with owner acceptance and a kit-growth ticket.
9. **Grid arithmetic (the layout skeleton):** load `references/grid-arithmetic.md` before any layout — the 4px base unit, the per-class columns and gutters, the responsive collapse; no magic values.
   evidence, not a self-score.

## Procedure

1. Read the surface contract (archetype, surface mode, class regime) before building.
2. Name the direction: the direction ID and the class baseline values come from the project's blend (design/blend/) (the design-system definition) — never invent a direction from prose.
3. Name the archetype row: the archetype conventions in the project's blend (design/blend/) — the Haltung comes from the measured vector, the break target and the delight slot are named BEFORE the build.
4. Compose from the token sheet and the type scale; place per class regime
   (CONVENTION-FIRST classes keep chrome conventional).
5. Ship the state matrix and the empty/loading/error trio.
6. Self-critique against this skill's rules; fix before review.
7. Run slop_scan + tell-greps; record outputs as evidence.
8. Narrate the phases to the owner as HTML artifacts — the decisions
   page (phase 1), the break-target page (phase 2), the built screen
   (phase 3), the critique page (phase 4), the corrected screen
   (phase 5) — each lands under design/screens/ and is
   visible in the studio's Documents area. The narration is the
   process, not decoration: the owner walks it like the ui-design-loop
   shows its phases.

## Done Evidence

- The produced file(s) plus the slop_scan/tell-greps outputs and the state matrix
  in the run evidence the step names.

## Failure Modes

- **Decor creep:** an undeclared gradient, an emoji, an object-form control - each is a reject.
- **State gaps:** shipping the happy path only; the trio (empty/loading/error) is
  not optional.
- **Token bypass:** hard-coded values instead of the bijective token sheet.

## References

- `../../rules/` - the design gate rules (loaded as needed)
- Pro uplift: `forge/skills/design/design-directions (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio) (if the pro pack
  is installed) - compiler emission, facet dials, recipe variants

## Specimen discipline

A prose skill carries a golden and a negative specimen (`references/golden.md`,
`references/negative.md`) using a neutral invented product - never a customer, never
a product another skill already teaches, never a test-fixture sentence. When adding
worked examples to this skill, write them against the neutral product and keep the
two specimens structurally parallel (same page, same elements: one clean, one
tell-stacked) so the contrast teaches the rule, not the domain.

## Review contract with the critic

This skill produces; design-critic (the FREE floor) judges. The producer never
scores its own work in the same pass: build, self-critique against THIS skill's
rules, then hand to the critic in fresh context. A producer verdict is not a gate.



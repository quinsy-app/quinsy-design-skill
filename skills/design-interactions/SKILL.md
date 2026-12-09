---
name: design-interactions
description: "The free motion and interaction fundamentals for designed surfaces: motion purpose, reduced-motion duty, interaction feedback, keyboard affordances. Use when adding or reviewing interaction behavior on any page or screen. Do not use for the calibrated preset library (durations, easing, stagger matrix - the pro-tier motion-presets skill in the pro-design-studio pack) or for delight placement (delight-moments)."
metadata:
  status: curated
  tier: free
---

# design-interactions

Free-basis interaction skill (the FREE half of the pro pack's design-interactions,
owner decision 67350ed): motion purpose, feedback, and the reduced-motion duty.

**Pro vs Free.** This is the FREE basis: motion fundamentals (purpose, feedback,
reduced motion), keyboard affordances, state transitions. PRO uplift (in the pro
pack): the motion signature system, the preset library with persona modulation
(motion-presets), delight placement (delight-moments), interaction flowcharts per
surface set.

## Principle

- Read `references/interaction-rubric.md` when choreographing or reviewing interactions: the I1-I10 criteria with thresholds (duration tiers, easing semantics, lead/follow, parity, state survival, the 5 microinteraction jobs) — the rubric is the interaction law.
- Read `references/interaction-principles.md` when adding or reviewing interaction behavior: the motion/feedback/reduced-motion anchors and checks.

Motion explains, never entertains. Every transition answers: what changed, where
did it come from, what can I do now. An animation that carries no information is
decoration and gets cut.

## Rules

- Load `../../knowledge/12-animation-patterns.md` when the preset library does not cover the interaction's depth (method, not defaults).

1. **Purpose rule:** animate state changes (enter, leave, update), never decorate.
   If removing the animation loses no information, remove the animation.
2. **Feedback rule:** every interactive element responds to hover and press within
   240ms, transform/opacity only.
3. **Reduced-motion duty:** with `prefers-reduced-motion: reduce`, every animated
   element resolves to its settled state instantly and the static state is
   designed - it must stand on its own.
4. **Keyboard parity:** every pointer interaction has a keyboard equivalent; focus
   order matches visual order; focus-visible is always visible.
5. **No layout-shift motion:** animation never moves content the user is reading.
6. **Chrome stays still:** navigation, footer, sticky headers do not animate.

## Procedure

1. List the interactions the surface needs (state changes, feedback, reveals).
2. For each: name the information it carries; cut the ones that carry none.
3. Implement with transform/opacity only; measure durations are modest (entrances
   under ~1s, feedback 150-240ms; the pro preset library calibrates exact numbers).
4. Verify the reduced-motion matrix and keyboard parity in the browser.
5. Evidence: computed-style audit or a recorded walkthrough at the path the step
   names.

## Done Evidence

- The interaction inventory (what animates, why) + reduced-motion verification at
  the evidence path the step names.

## Failure Modes

- **Decoration motion:** autoplaying loops and entrance cascades with no
  information - cut.
- **Reduced-motion as afterthought:** the static state is degenerate; redesign it.
- **Keyboard gaps:** hover-only affordances with no focus path.

## References

- Pro uplift: `forge/skills/design/motion-presets (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio) (calibrated
  numbers + persona corridor) and `design/delight-moments` (placement) - if the
  pro pack is installed

## Specimen discipline

A prose skill carries a golden and a negative specimen (`references/golden.md`,
`references/negative.md`) using a neutral invented product - never a customer, never
a product another skill already teaches. The interaction pair shows the same state
change once with purposeful motion and once as decoration, so the purpose rule is
visible, not argued.

## The signature boundary

This skill owns motion FUNDAMENTALS; the direction's motion SIGNATURE (what makes
the movement recognizable as THIS direction) is a design-directions/pack concern on
the pro tier. When a project wants a signature, declare it in the direction
definition and keep the fundamentals here untouched - signature never overrides the
reduced-motion duty or the keyboard parity rules.

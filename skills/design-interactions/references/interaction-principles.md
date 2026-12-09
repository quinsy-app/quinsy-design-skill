# Interaction principles — motion and feedback anchors

Load this when adding or reviewing interaction behavior. The principles:
motion communicates state change, never decoration; feedback on every
interaction; reduced-motion is a duty, not a feature.

## Engine anchors

- Motion purpose and taste: `../../../rules/06-motion-with-taste.md`.
- State matrices: rule 10 (`10-atomic-build-pipeline.md`) — every
  interactive element lands with its FULL state matrix; an interaction
  without its hover/focus/active/disabled/reduced-motion boxes is
  incomplete work, not a style choice.
- Keyboard affordance: rule 08 §1.5 Accessibility (WCAG 2.2 AA, Floor):
  focus-visible on every interactive element, keyboard order matches
  visual order.
- Feedback: rule 08 §1.4 Feedback on every interaction — every action
  shows WHAT happened (inline seal/toast; the durations are locked in the
  motion-presets tokens reference).

## The checks

1. Every state change a user can perceive is animated within the 400ms
   ceiling (motion-presets references/motion-tokens.md); nothing animates
   as decoration.
2. `prefers-reduced-motion: reduce` collapses every animation to its
   settled end state — the kill switch is part of the state matrix.
3. One easing family per surface.
4. Controls stay honest: no object-form or animated controls (control
   realism law).

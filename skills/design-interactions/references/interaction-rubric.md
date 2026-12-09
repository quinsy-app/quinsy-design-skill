# The interaction rubric — I1-I10 with thresholds (the quality law)

Score I1-I10; I1/I4/I5/I7/I9 failures block. The class-specific measured
values come from the project's blend (design/blend/); the thresholds are law.

| # | Criterion | Threshold |
|---|-----------|-----------|
| I1 | Duration tiers respected: 150-200ms feedback, 200-300ms overlay, 300-400ms scene; nothing outside 150-400ms | all pass |
| I2 | Easing semantics: ease-out default; NO springs; easing matches meaning (enter/exit/attention) | all pass |
| I3 | Lead/follow: one element leads, others follow; no simultaneous equal-weight motion | pass |
| I4 | Motion-never-owns-state: motion communicates state changes that exist in DOM; no state defined only by animation | pass |
| I5 | Input parity: hover behavior has touch + keyboard fallback; 44px touch targets; focus-visible carried through transitions | all surfaces |
| I6 | State transitions: every interactive element survives all 8 states through the transition (disabled mid-flight, loading, error) | all surfaces |
| I7 | Delight placement: delight ONLY in unblocked low-stakes moments; intensity scaled to stakes; error copy stays plain (no whimsy in errors) | pass |
| I8 | Form interaction: blur validation preserves input; keyboard-complete flows (details in design-craft C10; this skill owns the transition behavior) | pass |
| I9 | Reduced motion: kill switch removes all non-essential motion, hierarchy intact without animation | pass |
| I10 | Microinteraction jobs: each animation answers one of the five jobs (feedback, orientation, causality, attention, personality) or it is deleted | 5 jobs |

## Method

1. Inventory interactive elements per surface; assign one microinteraction job each; delete the rest.
2. Choreograph: duration tier + easing + lead/follow per transition; log motion ids.
3. Parity pass: touch, keyboard, reduced-motion variants for every hover/animation.
4. State-survival pass: walk transitions across all states (mid-flight disable, error interrupt).
5. Delight audit: locate delight moments; verify unblocked + low-stakes + intensity appropriate.
6. Prototype check: interactions verified on a real in-app route with real tokens/components and mock data — never on invented layouts.

## Evidence rule

Every interaction claim cites the rendered route or file:line (the transition
definition). Claims without evidence are dropped; motion judged from code
alone does not pass.

## Report shape

One consolidated table: element, job, tier/easing, parity, verdict, evidence.
Final verdict: **Approve / Needs changes / Block**. Any HIGH (motion owning
state, missing reduced-motion, delight in error paths, parity gap) = Block.
Strengths section (which interactions give the surface personality without
slop). Considered-but-rejected section (animation candidates declined, with
reasons).

## When not to use

- Static craft questions (tokens, hierarchy, copy) — design-craft.
- Verdicts on finished pages — design-critic (which checks I1-I9 mechanically
  at tier 1-2).
- Choosing WHAT to build (direction/locks) — design-directions.

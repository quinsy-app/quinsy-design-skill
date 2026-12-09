# Motion With Taste — Restraint Budgets and Avoid-When Rules


## The core problem with AI-generated motion

AI-generated motion has two failure modes:
1. **Everything fades in at once.** No choreography. Everything appears simultaneously at load.
2. **A fireworks show.** Every element has a custom entrance, hover, and exit. The page
   performs at the visitor instead of serving them.

Both failures happen because the agent has no taste constraint. It either uses the default (fade)
or uses everything it knows (every animation). Neither is design.

## Restraint budgets

A restraint budget defines how much motion is enough for a surface before it becomes too much.

```
Surface               Budget
Marketing page        1 hero entrance + scroll-linked reveals (optional)
Webapp operate        State changes only: loading → content, hover, focus
Dense data tool       None except: row-level loading state, sort indicator
Portal/account        None except: destructive confirmation modal entrance
Onboarding            Step transition (slide or fade) + success moment
AI chat               Streaming text render + first-message entrance only
```

A view that exceeds its budget is a restraint violation. The agent names the violation and
removes the excess before presenting.

**How to check:** Count the distinct animated moments in one user interaction cycle (arrive at
page, do primary task, leave page). If the count exceeds 3 for an operate surface, it exceeds
the budget. Marketing allows more; dense data allows fewer.

## Avoid-when rules

Every motion definition in `design/motion.md` must carry an `avoid_when` field:

```markdown
| Definition id  | Avoid when |
|---|---|
| page-entrance  | The user triggered a data-fetch; show loading state instead of re-entering |
| chrome-sidebar | The sidebar is open to 100% width on a small screen (the transition obscures content) |
| trigger-press  | The element is in a dense list where simultaneous presses may occur |
| view-change    | The previous view is still loading (never transition while loading) |
```

The `avoid_when` is checked before applying a motion definition. If the condition matches,
the motion is skipped and a static state transition is used instead.

## Five motion postures

A posture is not a preset. It is an adjective that describes the product's motion character.
One posture is chosen for the whole product and recorded in `design/motion.md`.

### Decisive
State changes are instant or near-instant (50–80ms). No easing curves. No spring. The UI
responds immediately. The user is not made to wait for the UI to catch up with their intention.
Best for: dense data tools, developer tools, monitoring dashboards.

### Confident
State changes use a short ease-out (100–150ms). No spring. The UI responds quickly and settles
cleanly. No bounce. Best for: B2B SaaS, enterprise applications, portal surfaces.

### Calm
State changes use a medium ease-in-out (200–250ms). Smooth, unhurried. No spring. No bounce.
The UI feels considered. Best for: consumer apps with a trust or reliability positioning.

### Alive
State changes use spring physics: fast enter, slight overshoot, settle. 300–400ms total.
The UI responds with physical energy. Best for: consumer apps with delight positioning,
social apps, creative tools.

### Expressive
State changes are deliberate, sometimes dramatic. Hero entrances are choreographed.
Scroll-driven reveals are used for narrative. 400–600ms. Best for: marketing pages for
creative or premium brands, brand-moment surfaces.

## Motion in the design system (step 1c-design-system)

At step 1c-design-system, after the owner picks one of the three haptic variants:

1. The picked posture (Decisive / Confident / Calm / Alive / Expressive) is locked.
2. `design/motion.md` is written with:
   - The posture name and its duration range
   - The `avoid_when` table for each of the four motion dimensions
   - The restraint budget for each surface type in this product
   - The reduced-motion fallback (always: instant state change, no animation)
3. Every component in the catalog names which motion definition it uses. A component with a
   loading state names `trigger-load`. A view transition names `view-change`.
4. A component that only matches brand colors, with motion left unstated, fails Stage A.

## Checking motion in the finish gate

In the scored design gate (03-scored-design-gate.md), the motion check runs:
- Does every animated component name its motion definition? (Reflex: −5 if not)
- Does every animation have a reduced-motion fallback? (Reflex: −10 if not)
- Does any view exceed its restraint budget? (Reflex: −10 per violation)
- Does any animation violate its avoid_when condition? (Reflex: −10 per violation)

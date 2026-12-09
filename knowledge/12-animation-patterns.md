# Design Knowledge — Animation and Motion Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## When animation is justified

Animation earns its place by answering at least one of these questions:
- **What just changed?** (state change — a toggle switching, a row appearing)
- **What is happening?** (ongoing process — a loading indicator spinning)
- **Where did that come from?** (spatial relationship — a panel sliding in from the left)

Animation that answers none of these is decoration. Decoration is a usability risk —
it delays the user and can mask the meaningful motion.

## Page entrance patterns

| Pattern | Character | When to use |
|---|---|---|
| Instant | No animation | Dense operational tools, returning to a view you know |
| Fade in | Calm, editorial | First load of a page, entry to a new context |
| Slide + fade | Directional, spatial | Navigation between related views (back/forward) |
| Scale + fade | Layered, modal | Opening a dialog or sheet above the current content |
| Reveal (top to bottom) | Sequential, structured | Onboarding, guided flows |

**Rule:** entrance animations play once per transition. They do not repeat on every
render, every scroll, or every data refresh.

## State change timing

| Event | Duration | Easing |
|---|---|---|
| Hover (highlight) | 80–120ms | ease-out |
| Press (active state) | 50–80ms | ease-in-out |
| Toggle switch | 150–200ms | ease-in-out |
| Dropdown open | 150–200ms | ease-out (content eases in) |
| Toast in | 200–250ms | ease-out |
| Toast out | 150–200ms | ease-in (faster exit than entrance) |
| Modal open | 200ms | ease-out |
| Modal close | 150ms | ease-in |
| Page/view transition | 250–350ms | ease-in-out |

**General rule:** exits are faster than entrances. The user triggered the exit — do not
make them wait for it. Entrances can be slightly slower to let the new content settle.

## List animations

| List size | Animation approach |
|---|---|
| ≤ 5 items | Staggered entrance (each item 30–50ms after the previous) |
| 6–15 items | Fade in together (too many to stagger without feeling slow) |
| > 15 items | Instant (stagger would take seconds; not worth it) |

**New item added to list:** fade in + slide down from above its final position (40–60px
travel). Duration: 200ms.
**Item removed from list:** fade out + collapse height to 0px. Duration: 200ms.

## Hover animations

| Context | Appropriate | Not appropriate |
|---|---|---|
| Isolated card | Scale 1.00 → 1.03 + slight shadow | Dense list (scale causes layout shift) |
| Navigation link | Background color change | Scale (too intense for navigation) |
| CTA button | Background color shift | Transform/scale (draws too much attention) |
| Data row | Background color change | Any transform (density makes it jarring) |

**Rule:** hover animations are subtle. The purpose is to confirm interactivity, not to
entertain. Scale transforms of more than 3–4% on interactive elements look nervous.

## Interrupt handling (the native path)

Same-document View Transitions are the Baseline mechanism for entrance/exit
choreography: `document.startViewTransition(() => update())` captures old and new
states and animates the cross-fade — interruption via `ViewTransition.skipTransition()`.
Scroll-driven (`animation-timeline: view()/scroll()`) builds reveal/stagger without
scroll listeners, and both collapse automatically under reduced-motion.

## Interrupt handling

Animation must not block interaction. If the user clicks during an animation:
- The click is processed immediately
- The animation accelerates to its end state (spring physics handle this naturally)
- The UI does not wait for the animation to finish before responding

**Wrong:** a button that becomes unresponsive for 200ms after a previous animation.
The user pressed it twice because the first press appeared to do nothing.

## Reduced motion

Every animation must have a fallback for `prefers-reduced-motion: reduce`.

**Standard fallback:** instant state change, no transition. The semantic state changes
(active, loading, error) remain; the motion is removed.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

**Test:** toggle reduced motion in the OS and verify the product is fully usable.
Every interactive element, every loading state, every page transition must work
without animation.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- the 0.01ms reduced-motion reset is an anti-pattern — scope to decoration, restore informational motion
- View Transitions API (same-document Baseline) for page entrances
- scroll-driven animations for stagger/reveal without JS
- interrupt handling via ViewTransition.skipTransition()

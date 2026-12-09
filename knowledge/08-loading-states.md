# Design Knowledge — Loading States and Perceived Performance

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Duration thresholds

| Duration | User perception | Recommended treatment |
|---|---|---|
| < 200ms | Instant | No loading indicator needed |
| 200ms – 1s | Brief pause | Spinner is acceptable |
| 1s – 3s | Noticeable wait | Spinner with a label; consider skeleton |
| 3s – 10s | Long wait | Progress indicator with a reason ("Loading your data") |
| > 10s | Very long wait | Progress with a step count, or allow navigation away |

**Rule:** adding a loading indicator to a 100ms action makes the product feel slower.
Measure first. Add indicators only where the threshold is crossed.

## Skeleton vs spinner — decision table

| Pattern | Use when | Why |
|---|---|---|
| Skeleton screen | The loaded content has a known, stable shape (a list, a card grid, a table) | Reduces layout shift; sets expectations for content shape |
| Spinner | Duration is unknown; shape of content is unknown or variable | Low implementation cost; universal understanding |
| Progress bar | Duration is predictable or the number of steps is known (file upload, multi-step import) | Communicates progress; reduces perceived wait |
| Inline skeleton | A single section of a page is loading while the rest is visible | Preserves context while one section loads |

**Key insight on skeleton vs spinner:** skeleton is not better than spinner by default.
A skeleton that covers 400ms of loading communicates the shape, but the shape alone is
not useful. Use skeleton when the layout would significantly shift when content loads — to
prevent CLS (Cumulative Layout Shift) and to preserve the user's visual context.

## Optimistic UI

Optimistic UI shows the result of an action immediately, before the server confirms it,
and reverts if the action fails.

**When appropriate:**
- The action is statistically almost always successful (deleting an item, liking a post)
- The user can tolerate a brief flash if it fails
- The network is fast and reliable for this operation

**Required for optimistic UI:**
- An undo mechanism for the user to reverse the action
- A rollback that is smooth, not jarring (not a full page refresh)
- A failure message that is specific and allows recovery

**When NOT appropriate:** financial transactions, destructive operations with
consequences the user cannot undo, any operation where showing the wrong state has
legal or trust implications.

## Loading state requirements for every interactive element

**A button that submits a form or triggers an async action:**
1. On click: immediately enter loading state (disabled + spinner or progress indicator)
2. Disable the button to prevent double-submit
3. Show a brief label if the action takes > 1s ("Saving..." not "Save")
4. On success: return to normal state or show success feedback
5. On error: return to normal state with error message

**A list that fetches more data:**
1. Show a loading row at the bottom during fetch
2. Append new rows without clearing existing rows
3. On error: show error at the bottom with a retry option

## Loading state position

Loading indicators are positioned where the content will appear, not at the top of the
screen (unless the whole page is loading) or in the center of the viewport (unless the
user is waiting for the entire view).

**Wrong:** full-screen spinner covering existing content when only one section is loading.
**Right:** skeleton or spinner in the content area that is loading; existing content remains.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- reduced-motion: shimmer/spinner collapse to static states
- loading needs aria-live/status role (ARIA27)
- optimistic UI rollback must be a rendered state change (View Transitions as the native path)

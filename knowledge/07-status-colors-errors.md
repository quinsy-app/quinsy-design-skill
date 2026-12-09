# Design Knowledge — Status Colors and Error Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Status color triple construction

Every status (success, warning, error, info) requires three tokens:

| Token role | Purpose | Light mode | Dark mode |
|---|---|---|---|
| Foreground | Text and icons on the tinted background | Saturated, readable against background | Same or slightly lighter |
| Background | The tinted surface for status areas | Very light tint of the status hue | Very dark tint |
| Border | The edge of a status box or badge | Between foreground and background lightness | Same approach |

**Construction rule:** build the foreground first, then derive background and border.
The foreground must pass 4.5:1 contrast against the background. If it does not, adjust
foreground lightness until it does.

## Status hue selection

| Status | Hue range (OKLCH) | Why |
|---|---|---|
| Success | 140–165° (green) | Universal convention, vegetation association |
| Warning | 70–90° (amber/yellow) | Caution signal in every culture |
| Error | 15–30° (red) | Universal danger signal |
| Info | 220–250° (blue) | Neutral, informational, not alarming |

**Rule:** these hue ranges are conventions, not constraints. A product with a green
brand can use teal for success and yellow for warning. What matters is internal
consistency: the same hue means the same thing across the entire product.

## Color cannot be the only signal

A red error message passes WCAG color contrast but still fails accessibility if the only
indicator is color. A user with deuteranopia (red-green color blindness) sees the same
lightness in red and green.

**Required dual coding:**
- An icon alongside the color (✓ for success, ✗ or ⚠ for error/warning)
- A text label that includes the status ("Error:", "Warning:", "Done")
- Shape or position in addition to color (error field has a different border style)

## Error recovery pattern

An error message is not a stop — it is a signpost. Every error message tells the user
what to do next.

**Structure:** `[What happened]` + `[What to do]`

**Examples:**
- "Card declined — try a different payment method or contact your bank"
- "Session expired — sign in again to continue where you left off"
- "File too large — the maximum is 10MB. Compress the file and try again"

**Error messages do not blame the user.** "You entered an invalid email" is worse than
"This email address doesn't look right — check for missing @ or typos."

## Warning vs error distinction

| Warning | Error |
|---|---|
| Advisory — the action can proceed | Blocking — the action cannot proceed |
| The user should consider acting | The user must act to continue |
| Amber color, ⚠ icon | Red color, ✗ icon |
| Does not prevent form submission | Prevents form submission |

**Failure mode:** using error styling for warnings. This trains the user to ignore red
messages because they can submit anyway. When a true error appears, it is dismissed.

## Inline vs toast vs page error

| Placement | Use when |
|---|---|
| Inline (below the field) | Validation error on a specific input |
| Toast (bottom of screen) | Non-blocking feedback, action confirmation, undoable action |
| Banner (top of view) | Persistent, view-scoped condition (server degraded, trial expiring) |
| Page error (full view) | Catastrophic failure — 404, 500, auth expired |

**Toast rules:** 3–5 seconds for read-only messages. Persistent with a close button for
actions that require a response. No more than one toast visible at a time.
Queue toasts; do not stack them.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- forced-colors mode fallbacks (systemColors, forced-colors-adjust)
- prefers-contrast strengthens status foregrounds via token swap
- APCA is WCAG 3 draft — ratio method still the 2.2 standard
- status changes need aria-live (ARIA27 technique)

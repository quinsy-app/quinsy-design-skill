# Design Knowledge — Modal and Overlay Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Decision table: which overlay to use

| Pattern | Use when | Avoid when |
|---|---|---|
| Modal dialog | Blocking decision required, action has irreversible consequence | Multi-step flows, information-heavy content, mobile primary tasks |
| Sheet (bottom drawer) | Mobile: contextual action without full navigation | Desktop as primary pattern (desktop expects dialog, not sheet) |
| Drawer (side panel) | Supplementary content, detail view, non-blocking edit | Blocking decisions (use modal instead) |
| Popover | Contextual information, inline edit of one field | Multi-field editing, complex confirmation |
| Toast / Snackbar | Non-blocking feedback, undoable action | Error messages requiring user action |

## Modal dialog requirements

**Focus trap:** when a modal opens, Tab cycles through only the elements inside the modal.
Focus cannot leave until the modal is dismissed. This is a WCAG Floor requirement.

**Dismiss methods:** Escape key, clicking the backdrop, and an explicit close button are
all required. Never make a modal impossible to dismiss without completing the action
(only acceptable for destructive confirmation where cancel is the safe path).

**Focus restoration:** when the modal closes, focus returns to the element that opened it.
If that element is gone, focus goes to the next logical element.

**Animation:** modal enters with a short fade + slight scale (200ms). Exits faster than
it entered (150ms). The backdrop dims to at least 40% opacity. Less than 40% and the
modal does not read as elevated.

## Stacked modals

Never stack more than two levels of overlays. A modal that opens another modal that
opens another is a navigation failure — the content belongs in a multi-step flow, not
in nested modals.

**When a step inside a modal requires confirmation:** use an inline confirmation within
the modal, not a second modal on top of it.

## Drawer (side panel)

Drawers are for supplementary content that the user may want while keeping the main
view visible. A detail panel for a selected row in a table. A settings drawer for
a specific item.

**Width:** 320–480px on desktop. At narrower widths the content becomes cramped.
**Mobile:** full-width drawer at 100% viewport width, or a sheet from the bottom.

**Non-blocking:** a drawer does not require dismissal before the user interacts with
the main content. If interaction requires dismissal, use a modal.

## Bottom sheet (mobile)

A bottom sheet slides up from the bottom of the screen and partially covers the
content below. It is the mobile equivalent of a contextual popover.

**Use for:** action sheets (list of actions for a selected item), quick settings,
contextual input that requires the keyboard.

**Avoid for:** large amounts of content. If the sheet needs to scroll independently,
consider full-screen navigation instead.

**Handle:** always include a drag handle (a small pill above the content). Swipe down
to dismiss. Swipe up to expand to full screen.

## Popover

A popover is attached to a trigger element and contains focused content or a small form.

**Position:** above the trigger when there is space. Fall back to below when near the
top edge. Never off-screen.

**When to close:** clicking outside, pressing Escape, or completing the action inside.

**What to put in a popover:** one field (inline rename), a date picker, a color
selector, a short contextual help text with a link. Not multi-field forms — use a drawer.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- focus not obscured (2.4.11): focus must not sit under the overlay
- HTML popover attribute (light dismiss, escape, top layer) as the native path
- bottom-sheet drag handles need a single-pointer close (2.5.7)
- toasts: reduced-motion = opacity fallback, async announcement

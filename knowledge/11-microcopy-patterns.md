# Design Knowledge — Microcopy Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

Microcopy is the small text that guides users through a product: button labels, error
messages, empty states, tooltips, confirmation dialogs, success messages. It is the
largest surface of text in a product and usually the least designed.

## Button labels

**Structure:** verb + object. The verb names the action; the object names what is being
acted on.

| Vague | Specific |
|---|---|
| Submit | Save changes |
| Confirm | Confirm removal |
| Continue | Continue to payment |
| OK | Got it |
| Download | Download invoice |

**When the object is clear from context:** "Save" is acceptable when the page is a
settings form and there is nothing else to save. Specificity is a tool, not a rule.

**Sentence case:** "Save changes" not "Save Changes." Exception: proper nouns.

**Length:** button labels are short. A 30-character button label is a failed label — the
action is too complex to perform. Split the action or redesign the flow.

## Empty state copy

**Three-part structure:**
1. Object name ("No invoices yet")
2. Value of having them ("Invoices you create will appear here")
3. Action ("Create an invoice →")

**Returning empty (filtered to zero):** different from "never had data."
"No invoices match this filter" + "Clear filters" or "Change the date range."

**Deleted everything:** "All invoices removed" + "Undo" (if available within the window).

## Error messages

**What failed + how to fix.** Not "Error." Not "Invalid." Not the HTTP status code.

| Failure type | Template |
|---|---|
| Validation | "[Field name] [constraint]. [How to fix]." |
| Network | "Couldn't [action]. Check your connection and try again." |
| Auth | "[Specific reason]. [What to do]." |
| Not found | "[Thing] not found. It may have been removed or the link may be outdated." |
| Server error | "[Action] failed. Try again, or contact support if this keeps happening." |

**Active voice:** "Couldn't save changes" not "Changes could not be saved."

## Tooltip and help text

**Tooltip:** appears on hover or focus. For clarification of a non-obvious element.
Not for essential information (it is hidden by default).

**When NOT to use tooltips:** when the label alone should be sufficient; when the
content is long enough to read; on mobile (hover does not exist).

**Help text (below input):** for format guidance ("Must be at least 8 characters") or
context ("This is shown on your public profile"). Always visible, not hidden behind a
tooltip.

## Confirmation dialogs

A confirmation dialog asks the user to confirm an action with significant consequences.

**Title:** describe the consequence, not the action.
- "Delete this project?" not "Are you sure?"
- "Remove this device?" not "Confirm removal"

**Body:** describe what will be lost or changed, specifically.
- "This project and all 23 files inside it will be permanently deleted. This cannot be undone."

**Buttons:** name the consequence, not the action.
- Primary (destructive): "Delete project"
- Cancel: "Keep project"
- Not: "Yes" / "No" / "OK" / "Cancel"

## Success messages

A success message confirms that an action completed. It names what happened, and if
relevant, names what comes next.

| Context | Copy |
|---|---|
| Form saved | "Changes saved" |
| Email sent | "Email sent to [address]" |
| File exported | "Export ready — [Download it]" |
| Subscription cancelled | "Your subscription ends on [date]. You can still access [product] until then." |

**Length:** success messages are short. If the success has consequences to explain,
explain them in context (not in a toast that disappears in 3 seconds).

## Placeholder text

Placeholder text is for format examples only. It disappears when the user types.

**Appropriate:** `+1 555 000 0000` in a phone field. `YYYY-MM-DD` in a date field.
**Not appropriate:** the field label. "Enter your email" as a placeholder with no
visible label is an accessibility failure.

**Rule:** if the user might need the placeholder content while they are filling out the
field, it belongs in persistent help text, not in the placeholder.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- error/success copy needs an announcement layer (role=alert / aria-live; ARIA27)
- tooltips: WCAG 1.4.13 (dismissible, hoverable, persistent)
- icon-only status needs forced-colors fallbacks

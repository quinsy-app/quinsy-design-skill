# Design Knowledge — Form Design Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Label placement

| Placement | When to use | When to avoid |
|---|---|---|
| Top-aligned | Default for most web forms | Very wide labels (>20ch) on narrow viewports |
| Inline (placeholder) | Never as the only label | Always (placeholder text disappears on input) |
| Left-aligned | Multi-column dense forms, admin UIs | Mobile, long label text |
| Floating label | When vertical space is constrained | First-time users (animation can confuse) |

**Rule:** a placeholder is not a label. It disappears the moment the user starts
typing. If the user needs to see the field's purpose while typing (which is almost
always), the placeholder has failed.

**Required:** every field has a visible, persistent label. Placeholder text is
supplementary format guidance only ("YYYY-MM-DD", "+1 555 000 0000").

## Single column vs multi-column layouts

**Single column works almost everywhere.** Eye movement is linear: label → input,
next label → next input. The user never has to scan horizontally.

**Multi-column is appropriate only when:**
- Fields are strongly related and logically paired (First name / Last name)
- The user is a trained expert who uses the form repeatedly (dense admin table)
- The form is on a surface with ≥768px width guaranteed

**Multi-column fails on mobile.** A two-column form at 390px produces 160px inputs —
too narrow for comfortable typing. Never use multi-column without testing at 390px.

## Validation timing

| Event | Whether to validate | Reason |
|---|---|---|
| On keystroke | No (almost always) | Interrupts the user mid-word. "Invalid email" at "jo" is incorrect and annoying. |
| On blur (leaving the field) | Yes | The user has finished their input. Catch the error before they forget. |
| On submit | Yes (all fields) | Catch everything the user didn't trigger on blur. |
| After fix and blur | Yes (re-validate) | Confirm the fix worked. |

**On submit:** show all errors at once. A form that reveals one error per submit forces
the user to submit N times to see N errors.

**Error persistence:** an error message stays visible until the error is corrected.
It does not dismiss on the next keystroke.

## Error message placement

Error messages live directly below the field they describe. They are not grouped at
the top of the form (too far from the field) or in a toast (too far, and disappears).

**Error message anatomy:** what failed + how to fix.
- "Email address is already registered" + "Sign in instead, or use a different email"
- "Password is too short" + "Add at least 3 more characters"

**Forbidden:** "Invalid input", "Error in field 2", error codes.

## Input grouping and progressive disclosure

**Grouping:** fields that belong to one concept are visually grouped (proximity).
Fields in different concepts have a visible gap or section header between them.

**Progressive disclosure:** a field that is only relevant when another field has a
specific value should be hidden until that value is selected. A "Company name" field
hidden by default and revealed only when "Business account" is selected reduces
cognitive load for personal users.

**Rule for progressive disclosure:** the hidden field fades in; it does not jump in.
The form does not reflow abruptly. Reserve space or animate.

## Default values

Sensible defaults reduce user effort. They are not faked or invented.

**Appropriate defaults:**
- Country: use the user's inferred locale (from browser or account)
- Date: today's date for "start date" fields in scheduling
- Plan: the most popular plan, visually distinguished
- Quantity: 1

**Never:** default to a value that costs the user money (a larger quantity, an upgraded
plan) unless the user explicitly selected it.

## Target size and input purpose (WCAG 2.2, AA)

- Interactive targets (checkbox, radio, select) are at least 24x24 CSS px (2.5.8
  Target Size Minimum).
- Every drag interaction (reorder, date scrubber) has a single-pointer
  alternative (2.5.7 Dragging Movements).
- Focused elements are not hidden behind sticky chrome (2.4.11 Focus Not
  Obscured).
- Fields carry `autocomplete` attributes for name, email, and address (1.3.5
  Identify Input Purpose).

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- WCAG 2.2 target size 24x24 (2.5.8)
- dragging movements need single-pointer alternatives (2.5.7)
- focus appearance metrics (2.4.13)
- autocomplete attributes (1.3.5) in the field anatomy
- container queries for multi-column forms

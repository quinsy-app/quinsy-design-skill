# Design Knowledge — Data Display Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Table vs card vs list — decision table

| Pattern | Use when | Avoid when |
|---|---|---|
| Table | The user compares values across multiple items on the same attribute | Mobile (narrow viewport), items have very different shapes |
| Card grid | Items are visually distinct, browsed not compared, media-heavy | Dense data, the user needs to compare specific attributes |
| List (single column) | Simple inventory, uniform items, mobile primary | Comparison-heavy tasks (use table), media-heavy (use cards) |
| Master-detail | The user selects one item to work on; the detail panel is the work surface | The list and detail are unrelated; navigation is the right model |

**Key insight:** cards hide the second column. If the user needs to compare the price of
three items, three rows in a table let them scan vertically. Three cards make them
read three separate blocks.

## Tabular numbers

Numbers in tables must be right-aligned and use a monospace digit width (tabular figures).

**Why:** proportional digits (the default in most typefaces) produce columns that
visually misalign. `1,234` and `9,876` have the same number of characters but different
widths. Right-aligned tabular numbers produce columns that the eye can compare vertically.

**CSS:** `font-variant-numeric: tabular-nums; text-align: right;`

**Unit placement:** the unit belongs to the column header, not repeated on every row.
A currency amount repeated on every row is noise. The unit and its symbol belong in the column header; the cells carry plain numbers.

## Sort and filter placement

Sort and filter controls belong above the data, in a persistent bar. They are not in
a sidebar (too far from the data), not in a drawer (too hidden), not in the header of
each individual column (too small a touch target on mobile).

**Primary filter:** 1–3 most used filter options as chips or a segmented control at
the top of the view.
**Advanced filter:** a filter row or a "More filters" drawer for complex queries.
**Sort:** a dropdown in the control bar, or a click on the column header (desktop only).

## Empty vs zero states

| State | Description | Copy direction |
|---|---|---|
| Empty (never had data) | First use, no data ever created | Explain the value + call to action to create the first item |
| Zero (had data, now has none) | Search returns no results, filtered to zero | Explain why + option to clear the filter |
| Zero (deleted everything) | User removed all items | Confirm it is intentional + option to undo (if still possible) |

These are three different states that require three different messages.

## Inline editing vs form page

| Inline editing | Separate form page |
|---|---|
| Single field or a few closely related fields | Many fields (>5) |
| The edit context is immediately clear | The user needs to understand the full object before editing |
| The table or list is the primary workspace | The object has complex relationships to show during editing |
| The save is fast and reversible | The save is slow or has consequences to review first |

**Inline editing requirements:** the edited field must have a visible editing state
(input border, focus ring). Save must be explicit (Enter or a small Save button). Cancel
must be available (Escape). Never auto-save without indicating that saving occurred.

## Pagination vs infinite scroll

| Pagination | Infinite scroll |
|---|---|
| The user needs to reach a specific position in the list | The user is browsing, not searching |
| Items have meaning by position (ranked results) | Items are roughly equivalent (a feed) |
| The user may leave and return to the same page | The user stays in a continuous session |
| The dataset is large and navigation is intentional | Discovery is the goal |

**Rule:** if the user ever needs to go "back to page 3," use pagination. Infinite scroll
destroys the ability to return to a known position.

**Infinite scroll and accessibility:** provide a "Load more" button in addition to
automatic loading. This gives keyboard users a way to reach the end.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- table-card switching at the container (container queries, cqi)
- scroll-state container queries for sticky headers without JS
- inline action buttons: 24x24 target floor (2.5.8)
- drag-reorder needs single-pointer alternative
- infinite scroll: announce loads (aria-live)

# Honest axes — the chart honesty law as provable checks

Load this before building or auditing any charted surface. The law is this
skill's rule 3 (honest axes) and rule 4 (label discipline). In Pro, the
design studio pack adds a mechanical gate (`dataviz_lint.py`) for the same
checks; without it, run them by hand from the table below.
Nothing here invents numbers.

## The law (per form)

| Form | Axis rule | Declaration duty |
|---|---|---|
| bar | the length axis starts at ZERO — bars encode by length | none: a nonzero bar axis is a reject, no note saves it |
| line | zooming is legal | the zoom is DECLARED on the page ("axis starts at 90", "zoomed") — an undeclared off-zero line axis is a finding |
| dual axis | two scales only when the series share a unit story | labeled on BOTH sides (data-shared-unit / same-unit pair) |
| any | ticks state their spacing honestly | equal gaps, no duplicate values |
| any | palette from the kit tokens | hex outside the kit allowlist (design/ui-kit/component-sheet.html) is freehand — a finding |

## The mechanical proof

Run the gate on the built markup before the verdict:
`python3 dataviz_lint.py <page.html>` — the finding classes are
BAR-AXIS-TRUNCATION, LINE-ZOOM-UNDECLARED, DUAL-AXIS-UNJUSTIFIED,
TICK-SPACING-UNEVEN, PALETTE-OFF-TOKEN. Its calibrated fixture pair
(poisoned FAIL with all named findings, clean PASS) is the calibration
proof, the render check of `tools/render.py`.

## Scale integrity extras (not linted — walked)

- No truncated axis that exaggerates the delta (the reason zoom exists must
  survive the declaration).
- Values labeled directly where the reader compares them; axis titles or
  self-evident units.

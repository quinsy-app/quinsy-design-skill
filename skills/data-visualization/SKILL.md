---
name: data-visualization
description: "Choose, build and audit data visualizations: the chart decision per data question, the full chart-library surface (the one behind the shadcn chart wrapper), honest axes, and the when-no-chart rule. Use when a surface shows data as charts, when a dashboard/trading surface needs a viz decision, or when auditing existing charts. Do not use for table design (typed-table recipes), for decorative imagery, or to invent a custom visualization before the research-first protocol runs."
metadata:
  status: curated
  tier: free
---


# data-visualization

Charts are answers to data questions, not decoration. This skill owns the decision
(chart or not, which form), the honest rendering of the chosen form, and the audit of
built charts. It documents the FULL surface of the chart library behind the shadcn
chart wrapper (the wrapper is a consumer, not the ceiling): composed charts, radar,
treemap, scatter, funnel, radial, bar, line, area, pie - each mapped to the data
question it answers.

**Pro vs Free.** This is the FREE basis (owner decision 2026-11-24): the chart
decision, the core repertoire, honest axes, the slop guards, the research-first
protocol (the agent PROPOSES the library - the skill names no library). PRO uplift
(in `forge/skills/design/data-visualization-uplift (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio)): custom visualization recipes, large-dataset performance patterns,
finance and trading chart patterns per class profiles.

## Examples

- Read `references/golden.md` for a worked example on the reference world and `references/negative.md` for what the critic refuses.

## Principle

The table beats the chart when the reader needs exact values; the chart beats the
table when the reader needs a shape. Every chart on a surface must earn its pixels
by answering one data question the table cannot answer faster.

## Rules

1. **When NO chart (the primary rule):** fewer than ~5 data points, exact-value
   reading required, one-dimensional comparison of a handful of items, or the data is
   categorical labels only -> the table (or a stat row) wins. A chart that restates a
   table row-for-row is chart junk.
2. **Decision map (data question -> form):**
   - Trend over time -> line / area
   - Comparison across categories -> bar (horizontal when labels are long)
   - Part-of-a-whole -> donut/pie ONLY at <= 4 slices, otherwise treemap or stacked bar
   - Distribution -> histogram / box plot
   - Relationship / correlation -> scatter
   - Multi-metric profile -> radar (max 6-8 axes)
   - Funnel/stage drop-off -> funnel
   - Progress toward a target -> radial gauge (one per surface max)
   - Composition over time -> stacked area / composed chart
3. **Honest axes:** bar charts start at zero; line charts may zoom but declare it;
   no truncated axes that exaggerate deltas; no dual-axis unless the two series share
   a unit story and the pairing is labeled on both sides - dual-axis abuse is a reject.
4. **Label discipline:** axis titles or self-evident units; values labeled directly
   on the chart when precision matters; legend only for multi-series; tabular
   numerals; sentence case.
5. **Color is data:** series colors from the token sheet, distinguishable in
   grayscale, red reserved for negative/error semantics (owner law), no decorative
   gradients on data ink.
6. **States:** loading (skeleton matching the chart block), empty ("no data yet" +
   the verb that fills it), error (inline with retry) designed per chart surface -
   a chart surface that only renders the happy path is incomplete.
7. **Viz slop tells (reject-at-review guards):** 3D pies, exploded pie slices,
   truncated axes, dual-axis without shared-unit justification, decorative gradients
   on data ink, chart junk (gridlines heavier than data, redundant legends, animated
   entrance on data that changes rarely), rainbow palettes.

## Procedure

- Load `../../knowledge/06-data-display-patterns.md` when choosing the table-vs-chart or encoding depth; `08-loading-states.md` for the chart's loading/error states (method, not defaults).

1. Write the data question(s) the surface must answer; answer "chart or table?" per
   question (rule 1) before choosing a form.
2. Pick the form from the decision map; note the honest-axis implications.
3. Build from the chart library surface (composed charts when one chart answers two
   related questions; do not split one question into two charts).
4. Design the states trio + tooltips/legend behavior; keyboard: chart data must have
   an accessible alternative (table or summary text with the values).
5. Audit with the slop tells; every finding cites the chart element.

## Done Evidence

- The chart decision (question -> form -> why) in the surface contract, plus the
  built charts and the audit at the evidence path the step names.

## Failure Modes

- **Default-chart reflex:** reaching for a bar chart because the library renders it
  first - the decision map outranks habit.
- **Decoration charts:** a chart whose answer fits in one sentence next to it - use
  the stat row.
- **Honesty drift:** truncated axis or dual-axis "because the delta is small".
- **Research skip:** building a custom visualization before the research-first
  protocol (below) ran and is documented.

## Research-first protocol (custom requirements, and library choice is a proposal)

The skill names NO library. The AGENT proposes the library: per requirement, research
the established, maintained library landscape, propose the best-fit candidate(s), and
put the proposal (with the licence check) in the surface contract for approval.
1. RESEARCH first: check whether an established, maintained library covers the
   requirement (the established ecosystem of chart/geometry/viz libraries - e.g. the
   d3-family, scientific plotting and canvas/webgl charting stacks). Record the
   candidates and the fit verdict.
2. PROPOSE: the agent's library proposal states fit, bundle size, maintenance status
   and integration cost - the proposal is decided in the contract, not by habit.
3. LICENSE GATE: kit-eligible licences only (MIT / ISC / Apache-2.0); copyleft
   (GPL/AGPL-family) is not kit-eligible.
4. FROM SCRATCH only when the research found nothing suitable; the from-scratch
   build follows the same decision map and slop guards.
5. DOCUMENTATION: the research (candidates, verdict, licence check) and the decision
   land in the pack provenance (provenance.md / pack.json provenance text).

## References

- shadcn chart wrapper - a consumer of the chart library, not the ceiling
- `../../rules/` - the design gate rules
- Read `references/honest-axes.md` before building or auditing any charted surface (the honesty law as provable checks, the dataviz_lint finding classes)
- Pro uplift: `forge/skills/design/data-visualization-uplift (Quinsy Forge only, not part of this skill)` (if-exists: pack pro-design-studio)

## Chart accessibility floor

Every chart ships an accessible alternative: a data table or a summary sentence with
the values the chart shows, linked via aria-describedby; series colors meet contrast
in both themes; the chart block is keyboard-reachable and its states are announced
(role/aria-live on error and loading). A chart the keyboard cannot reach is a reject.

## Interfaces with the recipes

Dashboard recipes (class-baselines/recipes/dashboards-analytics) name this decision
per data-surface recipe; class profiles declare the vizCompanion as mandatory. The
recipe carries the surface contract, this skill carries the chart decision inside
it - neither replaces the other.

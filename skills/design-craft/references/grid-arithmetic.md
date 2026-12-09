# Grid Arithmetic per Class — the layout skeleton (no improvisation)

## Grid arithmetic per class (the layout skeleton — no improvisation)

Base unit: **4px** — every padding, gap, and offset is a multiple of 4;
macro rhythm on 8. Spacing scale: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96.
Never arbitrary values (32px card padding where the scale says 32 — no "about
30px"). Type line-heights sit on the same rhythm (multiples of 4).

| Class | Columns | Container | Gutters | Notes |
|---|---|---|---|---|
| webapp/SaaS, CRM | 12 | max 1200–1440px, centered | 24 | work-surface = full grid; sidebar fixed 240–280 + flexible content |
| dashboards/analytics | 12 | fluid, full-width | 16 | denser: card padding 16, row height 32–40, tabular numerals |
| finance/trading | 12 | fluid | 16 | dense panels, real-time cells, risk states — grid is non-negotiable |
| brand/marketing | free | content-first, max ~1280 | 24–32 | asymmetric compositions allowed; measure 65–75ch; whitespace IS the design |
| blog/news | 1 (+12 for features) | 65–72ch single column | 32 | article column never wider |
| ecommerce/marketplace | 12 | max 1280 | 24 | product grid 3–4 cols desktop, 2 mobile |
| desktop app (Tauri) | panel grid | fixed sidebar 240–280 + flexible | 16 | native window behavior, no page-scroll metaphor |
| mobile | 4 | screen-width, margins 16 | 16 | 8dp iOS / 8dp Android rhythm, thumb-reachable actions |
| unknown | — | ask the owner (per platform rule) | | never guess |

Responsive behavior: breakpoints 480 / 768 / 1024 / 1440 — grids collapse
12→4→2→1 (marketing) or 12→2→1 columns (app classes); gutters shrink on
the same scale; mobile margins 16 fixed.
Don'ts: no centering columns to arbitrary widths, no mixing gutter values in
one view, no baseline grid that ignores the type scale, no horizontal scroll
below 320px content minimum.

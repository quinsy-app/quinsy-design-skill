# Use-case archetypes - the component inventories per work context (v1)
Companion to SURFACE-MATRIX.md. A surface answers "what kind of product"; an archetype answers "what does the
user DO in it". Every pack template set must cover the archetypes it claims, with the FULL component inventory.

## Desktop application (real desktop anatomy - not a webpage in a frame)
- menu bar: File/Edit/View/Data/Help with dropdown behavior + shortcut hints (Cmd-key badges)
- toolbar: primary actions as icon+label groups, grouped with separators, customizing hint
- navigator pane: tree/list navigation, collapsible sections, active state
- work pane: master-detail or dense table; column sort indicators; row selection/hover/disabled states;
  inline status chips; empty state; loading state
- inspector pane: contextual detail of selection, grouped fields, inline edit affordance
- status bar: connection/context counters, progress, keyboard hints
- toasts/notifications: corner stack, severity levels; modal only for destructive confirm
- keyboard-first: visible shortcuts, focus rings (accessibility), command palette (Cmd+K)

## Web app archetypes
- PRODUCTIVITY tool: document/list-centric. Top bar (workspace switcher, search, share), left rail (structure),
  canvas or list, right comment/meta pane, bottom status. Density: medium. Examples: writing tool, task board.
- ADMINISTRATION: config-centric. Section nav, forms with grouped fields, validation states, audit log,
  role/permission views, danger zones. Density: high. Examples: user admin, settings consoles.
- ANALYTICS: data-centric. KPI row, time-range controls, chart grid (line/bar/donut/sparklines), breakdown
  tables, filters, export. Density: high, data-ink first. Examples: dashboards, reports.
- MANAGEMENT (ops): queue-centric. Filter bar, prioritized list, detail drawer, assignment/status flows,
  activity feed. Density: high. Examples: order/queue/case management.

## Commerce pages
- PDP (product detail page): gallery, variants, price/stock states, trust badges, related items
- listing/category: filters sidebar, sort, grid/list toggle, pagination, compare
- cart/checkout: line items, totals, steps, express paths

## Marketing family
- BRAND site: narrative architecture, full-bleed bands, editorial asymmetry (extremity 100%)
- LANDING page: single-goal architecture: hero promise -> social proof -> benefit blocks -> objection handling
  -> CTA rhythm + sticky CTA; A/B-clean block structure (extremity 80%)
- PRODUCT marketing: feature storytelling with screenshots/diagrams, comparison, pricing tiers

RULES: templates are built FROM the layout-system vocabulary + archetypes (never freestyle); the direction's
extremity dial per surface applies ON TOP of the archetype inventory; every archetype demo shows hover/focus/
selected/empty states in at least one component.

# Quinsy Forge UI Craft Floor (`../rules/CRAFT_FLOOR.md`)

Canonical UI quality baseline loaded immediately before any UI, prototype, or frontend edit (`Hard Rule 9`).
Tokens define *what* exists; this document defines *how well* it is built. Every design and UI ticket is judged against
this floor on the **rendered page**, never from source code alone.

## 1. Viewport Budget, Density & Typographic Scale (`Anti-Marketing on Operate Views`)

1. **Operate Viewport Chrome Budget (`<= 12%`):** on logged-in workspaces, queues, admin screens, and tools (`Operate`
   mode), persistent header/toolbar chrome consumes **`<= 12%` of vertical viewport height** (`40–48px` command bar).
   Interactive work begins within the top `160px`. Zero marketing hero banners, zero billboard empty voids inside tools.
2. **Operate Typographic Scale & `<= 2.2x` Numeral Ratio:**
   - Dense data/operate screens: body/table cells `13–14px`, secondary meta `12px`, column/micro labels `11px`, section
     headings `15–17px` semibold, view title `20–21px`.
   - **Checked KPI Ratio Rule:** primary anchor numeral `<= 28–32px`; secondary KPI numerals `<= 2.2x` body font size
     with `11–12px` muted label stacked **above** the numeral (never oversized `48–56px` marketing numbers on dashboards).
   - **Tracking:** tight tracking (`-0.015em` to `-0.025em`) on display headings and large numerals only; `0` on body copy;
     subtle `+0.02em` on `11px` labels.
3. **Spatial Rhythm (4pt / 8pt Grid):** `8–12px` inside related control groups, `20–24px` inside container bands,
   `32–40px` between distinct sections (`64–96px` reserved strictly for `Persuade` marketing pages).

## 2. Surfaces, Containment & Elevation (`Hairlines Over Shadows`)

1. **Single Containment Layer (`QF-DG-04`):** `1px` solid `--border` hairline on light/dark containers — **never** put drop
   shadows on flat cards, and **never** nest a bordered card inside another bordered card.
2. **Floating Layer Exception:** reserve elevation shadows (`0 8px 24px rgba(0,0,0,0.12)` + `1px` `--border`) exclusively
   for genuinely floating layers (`Select`, `Popover`, `DropdownMenu`, `Dialog`, `Sheet`, `Toast`).
3. **Dark-Surface Craft:** near-black panels (`#0a0a0a`–`#18191d`) use crisp `1px` `#212327` structural seams (optional
   `inset 0 1px 0 rgba(255,255,255,0.05)` top edge), never pure `#000000` paired with harsh `#ffffff` fills and **zero**
   neon/Tailwind-400 glow borders (`QF-DG-02`).
4. **Concentric Stepped Radii (`QF-DG-05`, `QF-DG-32`):** derive inner radii mathematically from `--radius` (`outer = R`,
   `inner = max(2px, R - 2px)`). Operational tools use crisp `4px–8px` corners; `20px+` bubble cards fail the critic's sight check (F05).

## 3. Tables, KPI Strips & Data Charts

1. **Table Anatomy:** `11–12px` muted sentence-case header with `border-b` hairline (no heavy fill); `44–48px` row height
   with `divide-y` hairlines and subtle `5%` hover wash (`hover:bg-muted/60`, never row scale/shadow lift); primary entity
   column `13.5px` medium/semibold; numeric/currency/timestamp columns fixed-width, right-aligned, `tabular-nums`.
2. **Status Badges:** subtle `8–12%` tinted wash + `1px` semantic border (`--status-*-{fg,bg,border}`), `11.5px` — never
   rainbow solid-filled pills across every row.
3. **Chart Restraint:** `1.75–2px` stroke (`vector-effect: non-scaling-stroke`), zero vertical gridlines, max `3` subtle
   dashed horizontal reference hairlines (`10% / 50% / 90%`), first/middle/last X-axis ticks only.

## 4. Interaction, Accessibility & Motion Craft

1. **Eight Complete States:** `default`, `hover` (always paired with non-hover touch affordance), `focus-visible` (`>= 3:1`
   ring without layout shift), `active` (`opacity-80` or subtle press, zero layout jump), `disabled`, `loading` (layout-matched
   skeleton only when wait `> 300ms`), `empty` (what this view is + why empty + 1 primary CTA), and `error` (3-part Wroblewski
   rubric: what happened + why + inline fix control, preserving user input).
2. **Active Nav Indicator:** font-weight/ink shift or `2px` underline/border slot (transparent border reserved on inactive
   items so clicking never shifts text horizontally).
3. **GPU-Only Motion:** transition explicit properties (`background-color, border-color, color, opacity, transform`) at
   `120–180ms ease-out`; zero `transition: all`, zero `width/height/top/left` animation, mandatory `prefers-reduced-motion: reduce` collapse.
4. **Interactive Truth (`QF-DG-20`):** any control declaring `aria-expanded`, `aria-checked`, `aria-pressed`, or `aria-sort`
   must mutate real state on click (the critic clicks it on the running page; no tool in this skill does).

## 5. Mandatory Decision Stamp & 2-Loop Rendered Self-Critique

1. **Decision Stamp Header:** every prototype/mock/view file carries a top comment recording `view`, `mode`, `reference/contract`,
   `absent` (proofs deliberately not claimed: unverified logos/metrics), and `usability` heuristic scores.
2. **Two-Pass Rendered Critique Loop (Binding):** (1) render in browser -> (2) inspect at `1280px` & `375px` -> (3) list
   concrete craft-floor deltas -> (4) fix one dimension cleanly -> (5) re-render & run `tools/render.py` + `tools/conform.py`.

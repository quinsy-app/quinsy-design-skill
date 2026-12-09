# 2026 standards delta — WCAG 2.2 + modern CSS (addendum, not a replacement)
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.


Load when the base knowledge file for the surface's concern has been read
and the question is what changed since it was written. Supplements only —
the design-pack pipeline (kernels, class baselines, the motion tokens)
stays the excellence bar; nothing here overrides locked tokens.

## WCAG 2.2 additions (Floor-relevant)

- Target Size Minimum 2.5.8 (AA): interactive targets >= 24x24 CSS px.
- Dragging Movements 2.5.7 (AA): every drag function needs a
  single-pointer alternative (drag-to-reorder, sheet swipe).
- Focus Not Obscured (Minimum) 2.4.11: focused elements must not be hidden
  behind sticky/floating chrome (modals, toasts, sticky headers).
- Focus Appearance 2.4.13 (AAA but the 2px-area + 3:1 metrics define
  focus-ring design).
- Identify Input Purpose 1.3.5: autocomplete attributes on name/email
  fields.
- Status/live announcements: state changes need aria-live / role=status
  besides color (WCAG techniques, ARIA27 path).
- Source: https://www.w3.org/WAI/WCAG22/Understanding/

## Modern CSS (Baseline since the base files were written)

- Container Queries: spacing/grouping/table-card switches can key off the
  component container, not the viewport (design tokens in cqi units).
- light-dark() + color-scheme: one custom property carries both modes;
  color-scheme: dark required so native controls follow.
- oklch() and relative color syntax: palettes derive per-step with calc();
  DTCG Design Tokens Format (2025.10, stable) is the machine-readable
  token shape ($value/$type, colorSpace/components).
- View Transitions API (same-document Baseline): spatial continuity for
  view changes and modal open/close without hand-built slides.
- Scroll-driven animations (animation-timeline) for reveal/stagger without
  JS listeners — automatically disabled under reduced-motion.
- prefers-reduced-motion: the universal 0.01ms !important reset is an
  anti-pattern (breaks animationend logic); scope the reset to decoration
  and restore informational motion (spinner, focus, toast) with higher
  specificity. Sources: MDN View Transition API / animation-timeline /
  oklch; https://www.designtokens.org/TR/2025.10/format/

## Usage rule

External sources cited as of 2026-11-27: verify a standard's current text
before a verdict relies on it (the compliance pattern — never quote a
number from memory or from this file without checking the live source).

# Design Knowledge — Dark Mode Design Patterns

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Dark mode is not inverted light mode

Inverting a light mode palette produces a result that looks wrong. The problems:

1. **Text contrast is too high:** pure black on pure white becomes pure white on pure black.
   The contrast ratio of 21:1 causes visual halation — the light bleeds into the perceived text.
   The recommended maximum contrast for body text in dark mode is around 15:1.

2. **Shadow does not work:** drop shadows are darker than the surface they sit on.
   In dark mode, everything is already dark. A shadow that is darker than a dark surface
   is invisible or looks like a hole.

3. **Color saturation becomes uncomfortable:** a fully saturated brand color on a dark
   background vibrates. The eye keeps adjusting between the high-contrast surfaces.

## Dark mode surface hierarchy

In light mode, surfaces are graded from white (page background) down to slightly grey
(cards) down to grey (inputs, secondary surfaces).

In dark mode, the hierarchy is the same but inverted in luminosity:

| Level | Light mode | Dark mode |
|---|---|---|
| Background (canvas) | Near-white (96–98% lightness) | Near-black (10–15% lightness) |
| Surface (cards, panels) | Light grey (93–96%) | Dark grey (15–20%) |
| Surface raised (modals) | White (100%) | Lighter grey (22–28%) |
| Border | Light grey (88–92%) | Subtle grey (25–30%) |

**Rule:** elevation in dark mode is communicated by lightness, not by shadow.
A modal is lighter than the page background. A floating action button is lighter still.

## Color saturation adjustment

Fully saturated colors look good in light mode against white backgrounds. In dark mode,
the same colors become uncomfortable — the eye cannot settle.

**Adjustment:** reduce chroma (saturation) by 10–15% in OKLCH for dark mode tokens.
A brand color of `oklch(0.55 0.20 265°)` in light mode becomes approximately
`oklch(0.65 0.17 265°)` in dark mode — lighter and less saturated.

**Status colors:** the same reduction applies. A success green that is vivid in light
mode needs to be softer in dark mode. The hue stays the same; chroma decreases.

## Shadow replacement in dark mode

Replace box shadows with one or more of:
- **Thin bright border:** a 1px border that is slightly lighter than the surface beneath
- **Glow:** a subtle inset shadow using the brand color at 20% opacity
- **Overlay:** a surface that is 5–8 lightness points lighter than its background

**None of these should dominate.** Dark mode UI is quiet. The content is the light source.

## System preference detection

Respect the user's OS preference as the default. Provide a manual override.

**Implementation:**
```css
@media (prefers-color-scheme: dark) {
  :root { /* dark mode tokens */ }
}
```

**Manual override:** a toggle that persists the user's choice in localStorage or their
account settings. The toggle overrides the media query.

**Rule:** test both modes independently. Dark mode is not an afterthought — test it at
Gate B and Gate D with the same rigor as light mode.

## Images and media in dark mode

**Photographs:** generally fine in dark mode. Consider a subtle border on photos that
are near-white to prevent them from bleeding into the dark background.

**Icons:** SVG icons that are designed for light mode (black strokes) are fine if they
use `currentColor` — they inherit the body text color and invert automatically.

**Logos:** many logos are designed for light backgrounds only. Provide a separate dark
mode variant of the logo, or use a version with sufficient contrast in both modes.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- light-dark() single-property theming (Baseline): `--surface: light-dark(#f6f6f6, #282727)`
  replaces the paired :root blocks; the `color-scheme` property must be set so native
  form controls and scrollbars follow the same switch
- color-scheme property so native controls follow
- prefers-contrast / forced-colors cascade above dark mode
- the 15:1 dark-text rule is non-normative author practice — anchor gate checks to WCAG ratios
- DTCG 2025.10 semantic tokens for dark/light overrides

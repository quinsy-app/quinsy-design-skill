# Design Knowledge — Color Theory for UI

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

## Why OKLCH instead of HSL

HSL seems intuitive but is perceptually non-uniform. A 50% lightness in HSL produces
visually different lightness depending on the hue. Yellow at 50% lightness looks much
brighter than blue at 50% lightness.

OKLCH is perceptually uniform. The same lightness value produces the same perceived
lightness across all hues. This matters for:
- Building contrast-compliant color scales
- Creating status colors (success/warning/error) that have equal visual weight
- Dark mode: inverting the lightness axis produces predictable results

**Practical rule:** define colors in OKLCH for the token system, export as hex for CSS
variables. Many design tools now support OKLCH directly.

**Modern derivation (2026 standard):** relative color syntax derives the ramp in the
browser — `oklch(from var(--brand) calc(l + 0.1) c h)` produces each step from ONE
token, so a brand change repaints the whole scale. Test the gamut intent (CSS Color 4
specifies OKLCH gamut mapping; browsers may still clip on wide-gamut displays).

## Semantic color roles

Color in UI communicates meaning before it communicates brand. These roles are binding:

| Role | Meaning | Principle |
|---|---|---|
| Background / Canvas | The resting state of the surface | Lightest or darkest |
| Surface | Elevated content areas above the canvas | 1 step toward mid |
| Border | Structural separation | Visible but not competing |
| Text primary | The main reading material | Highest contrast (≥7:1) |
| Text secondary | Supporting content | Medium contrast (≥4.5:1) |
| Action / Brand | The primary interactive element | Signature color |
| Status success | Completion, confirmation | Green family |
| Status warning | Caution, needs attention | Amber family |
| Status error | Failure, blocking | Red family |
| Status info | Neutral information, context | Blue family |

**Rule:** a color that serves no semantic role does not belong in the token system. If
you cannot name the role, the color is decoration — and decoration is not a token.

## 60-30-10 rule applied to dark mode

In light mode: 60% neutral background, 30% surface/text, 10% accent.
In dark mode the same ratio applies, but the values are inverted.

**Dark mode surface hierarchy is reversed from light mode:**
In light mode, elevation = shadow (darker drop shadow under a surface that is lighter
than the background). In dark mode, elevation = lighter surface (a card that is elevated
above the dark canvas appears lighter, not shadowed).

**Dark mode color saturation:** reduce saturation by 10–15% compared to the light mode
equivalent. Fully saturated colors vibrate against dark backgrounds — this is called
simultaneous contrast, and it causes visual discomfort.

## Contrast requirements

| Context | Minimum ratio | WCAG level |
|---|---|---|
| Normal text (< 18pt) | 4.5:1 | AA |
| Large text (≥ 18pt regular, ≥ 14pt bold) | 3:1 | AA |
| UI components and graphic information | 3:1 | AA |
| Normal text | 7:1 | AAA |

**How to verify:** `oklch()` values → convert to relative luminance → calculate ratio.
In practice: use the browser DevTools accessibility panel or a contrast checker.
The check must be run at the actual rendered size, not the designed size.

## Status color construction

Status colors are sets of three: foreground, background, border.

**Construction method (for each status):**
1. Choose a hue (green for success, amber for warning, red for error, blue for info)
2. Set lightness to 60–70% in OKLCH for the foreground (readable on white)
3. Reduce lightness to 92–95% for the background (pale tint)
4. Set border to 70–80% lightness (visible against both foreground and background)

**Check the contrast ratio for each foreground against its own background.** A success
badge with green text on a green-tinted background that fails contrast is a WCAG failure
and a Floor finding at Gate B.

## Accessible grey ramp construction

A grey ramp for text, borders, and backgrounds in a UI typically needs 9–11 steps.

**OKLCH construction:**
- Fix chroma at 0 (true neutral) or add a small chroma tint (0.005–0.01) for warmth
- Distribute lightness from 15% (darkest, near-black text) to 97% (near-white bg)
- Space steps so each passes AA contrast against the next one

**Test:** does text-secondary (the fourth lightest step) pass 4.5:1 against the
background? If not, the ramp spacing needs adjustment.

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- oklch() + relative color syntax for ramp derivation (no hex export needed)
- CSS Color 4 gamut mapping (color-gamut media query)
- prefers-contrast / forced-colors as token-swap layers
- DTCG color module: colorSpace/components

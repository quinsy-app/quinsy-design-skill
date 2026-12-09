# Design Knowledge — Typography Scale

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (`design/blend/definition.md`) and `design/tokens.css`. The example numbers in this file are illustrations — never import them as facts about the product.

A type scale is a set of sizes where each step has a defined relationship to the next.
Without a scale, type sizes are chosen by feel, and feel drifts. With a scale, every
size has a reason, and the hierarchy is legible without color or weight.

## Scale ratios

| Ratio | Name | Character |
|---|---|---|
| 1.067 | Minor second | Very tight, nearly flat — only use for dense data |
| 1.125 | Major second | Tight, good for dense operational tools |
| 1.200 | Minor third | The default for SaaS applications |
| 1.250 | Major third | Moderate — good for content-heavy products |
| 1.333 | Perfect fourth | Louder — good for marketing or editorial |
| 1.414 | Augmented fourth | Dramatic — use with restraint |
| 1.500 | Perfect fifth | Very loud — editorial, single-purpose surfaces |

**Fluid scales (2026 standard):** size the steps with `clamp(min, preferred, max)`
and container-query units so the scale keys off the component container, not the
viewport — a sidebar widget keeps its ratio inside a narrow rail.

**Choose one ratio for the product and apply it.** Mixing ratios produces an arbitrary
scale that does not read as designed.

## Standard type roles

| Role | Use | Scale step |
|---|---|---|
| Display | Hero headline on marketing surfaces | +3 or +4 from base |
| H1 / View title | Page title, primary heading | +2 from base |
| H2 / Section head | Section header within a view | +1 from base |
| Body | The majority of text content | Base (100%) |
| Small / Caption | Supporting labels, timestamps, hints | −1 from base |
| Monospace | Code, numbers requiring alignment | Base, different face |

**Base:** choose 16px for general use. 14px for dense operational tools.

## Line height rules per role

Line height governs reading comfort. Too tight and lines run together. Too loose and
the eye loses the next line.

| Role | Line height |
|---|---|
| Display | 1.1 – 1.2 (tight, decorative) |
| H1 / H2 | 1.2 – 1.3 |
| Body | 1.5 – 1.6 (readable, comfortable) |
| Small / Caption | 1.4 (compact but legible) |
| Monospace | 1.6 – 1.7 (code needs breathing room) |

## Letter spacing

Letter spacing adjusts the perceived color of text. Normal body text needs no
adjustment. All-caps labels are the common exception.

| Context | Tracking |
|---|---|
| Body text | 0 (default) |
| All-caps labels | +0.05em to +0.1em |
| Display (very large, >60px) | Slight negative (−0.01em to −0.02em) |
| Small all-caps (10–12px) | +0.08em to +0.12em |

## Optical sizing

Large type at 64px has different proportions than the same typeface at 14px. The thin
strokes become too delicate; the spacing feels wide.

**Adjust at large sizes:** reduce letter-spacing slightly. Many modern variable fonts
include an optical size axis — use it.

**Rule:** test type at its actual rendered size on the actual device. A 64px headline
on a 1440px monitor looks different than on a 390px phone.

## Two-typeface system

One face for display/heading. One face for body. More than two faces in a UI is a
visual argument that cannot be won.

**Display face signals:** personality, editorial character, brand DNA.
**Body face signals:** readability, neutrality, trust.

**Common combinations that work:**
- Serif display + geometric sans body (editorial)
- Geometric sans display + humanist sans body (SaaS)
- Monospace display + grotesque body (technical/developer)

## Standards delta 2026 (supplements — full context in 13-standards-delta.md)

The base content above stands. These additions name what changed since it
was written; sources and the verify-before-verdict duty live in
13-standards-delta.md.

- fluid type via clamp() + cqi units
- font-optical-sizing + variable font axes (width/grade) as token fields
- WCAG 1.4.12 text spacing floors (1.5x line height)
- DTCG 2025.10 token format for type scales

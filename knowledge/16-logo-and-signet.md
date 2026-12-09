# Design Knowledge — Logo & Signet Development

> **Method, not a default.** The examples, names, rates and screens in this file belong to other products. Take the shape. Take nouns, numbers and screens from `design/world.md` and the user's own decisions. Never import a rate or threshold from this file as a fact about this product; write `not measured` instead.
> **Method, not defaults.** The measurable values a design decision may cite live in the project's blend (design/blend/) (`design/tokens.css` and `design/blend/definition.md`). The example numbers in this file are illustrations — never import them as facts about the product.

## 1. Core Definitions (Seven Sign Types)

Quinsy Forge treats seven sign types as first-class directions (`design_sign.py` and `signature-and-copy`), selected by brand persona and name length:

- **Wordmark:** The brand name set in a distinct display typeface.
- **Lettermark / Monogram:** An emblem formed from initials.
- **Pictorial Mark:** A simplified, recognizable symbol or object.
- **Abstract Mark:** A geometric or conceptual symbol encoding an active principle.
- **Combination Mark:** Signet + wordmark designed to work both together (lockup) and independently.
- **Emblem:** Mark enclosed inside a badge, frame, or seal.
- **Mascot:** Character mark (drawn by hand when persona and audience call for it).

## 2. Prerequisites Before Sketching

Never sketch before locking both product and brand fundamentals in `design/sign-brief.json`:

- **Product Constraints:** Primary touchpoints and minimum sizes (16 x 16 px browser favicon, 32 px app header, large hero), category clichés to strike (never draw the product literally one-to-one), light/dark/monochrome environments, and whether sub-products share a visual family.
- **Brand Direction:** Name length and letter rhythm, the single active principle (`core`), 3–5 persona adjectives, three words it must feel like and three it must not, and the ten nearest competitors.

## 3. The Design Process

1. **Conceptual Exploration & Metaphor Mapping:** Translate the active principle into a literal, abstract, or negative-space metaphor. Choose **geometric** structure (grids, precision, stability) or **organic** curves (warmth, agility) from the persona.
2. **Monochrome Vector Construction First:** Build every mark in pure black on white (`#000000` on `#FFFFFF`) before adding accent colour. Max 6 simple vector shapes, no gradients, no drop shadows, no filters, no raster `<image>`. Use optical overshoot on curves and clean negative space so small sizes stay crisp.
3. **Stress-Testing & Legal Notice:**
   - *Simplicity:* Recognizable after a 5-second glance.
   - *Scalability:* Readable at **16 x 16 px** and **32 x 32 px** without strokes bleeding together.
   - *Versatility:* Works in full colour, one colour (`currentColor`), and reversed on dark ground.
   - *Distinctiveness & Rights:* Inform the owner once that Forge does not run trademark searches — new names and signs must be checked at DPMA, EUIPO, or the local trademark office before public use.
4. **Responsive Logo System:** Always deliver four vector files in `forge/docs/brand/signature/ (Quinsy Forge only, not part of this skill)`: `sign.svg` (full), `sign-mono.svg` (`currentColor`), `sign-reversed.svg` (dark ground), and `favicon.svg` (1:1 signet readable at 16 px).

## 4. Presentation Contexts for HITL Review

Never present a lone mark on a blank background or pick on the owner's behalf:

1. **Strategic Narrative:** Recap the agreed adjectives, active principle, and avoided cliché in 2–3 sentences.
2. **Functional Proof:** Show three genuinely different sign directions at **128 px**, **32 px**, and **16 px**, in monochrome and reversed, beside the brand name in the chosen display typeface (`forge/docs/signs/index.html (Quinsy Forge only, not part of this skill)`).
3. **Real-World Touchpoints:** Show how the mark sits in the product's actual surface (app shell header, browser favicon, light and dark UI cards).
4. **Targeted Feedback:** Ask which direction carries the persona and avoids category clichés — then record the pick with the user's own words in `design/blend/lessons.md`.

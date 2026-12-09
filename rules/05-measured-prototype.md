# Measured Prototype — Evidence-First Prototyping from References


## The core rule

Every color, metric, and spacing value in a prototype that is based on a reference traces to a
measurement of that reference. Values that "look about right" are how the prototype quietly stops
being a prototype and becomes an approximation.

This is not about cloning. It is about using references correctly. When the brand intake R0
produces Like-references, those references are the source of the token values. Not "inspired by" —
measured from.

## The measurement workflow

### Phase 1 — Annotate the reference before measuring

Before measuring any value, annotate the reference:
- Name each region (not coordinates — names: "navigation bar," "primary CTA," "feature card").
- State what each region is structurally (a container, a text block, a control, a separator).
- Note the visual hierarchy: which region is loudest, which is quietest.

This annotation is done by reading the reference as a designer, not by sampling pixels. If the
annotation cannot be done, the reference is not understood well enough to derive from it.

### Phase 2 — Derive token values from named regions

For each named region, derive the token value by looking at it, then verifying:

**Color:**
- Look at the region. What color family is it? (cool neutral, warm neutral, saturated accent?)
- Find the named CSS variable that maps to that role in the product's token system.
- If the reference uses a specific hex that the product's palette doesn't have, ask: should the
  product's palette expand, or is this reference showing a family that the product's chosen
  palette captures with a different specific value?
- Record the derivation: "Background color of the navigation bar in ref-linear.png → --surface-1"

**Spacing:**
- Measure visually by comparison. The padding inside a card is approximately 2× the row gap.
  State the relationship, not just the absolute value.
- Record: "Card padding = 16px; row gap = 8px; ratio = 2:1 → --spacing-md = 16px"

**Typography:**
- State the size in relation to other text: "Display text is approximately 3× body text."
- Record: "Display text in ref-linear.png ≈ 48px relative to body ≈ 16px → --text-display = 3rem"

**Radius:**
- Categorize: sharp (0–2px), small (4–6px), medium (8–12px), large (16px+), pill (999px).
- Record: "Buttons in ref-linear.png: pill radius → --radius-button = 999px"

### Phase 3 — Build from tokens, not from pixels

Build the prototype by wiring token values to components. Never hardcode the hex or the pixel
value directly. The token is the evidence chain.

If a component's visual output doesn't match the reference:
1. Check the token value first (is `--surface-1` the right color?)
2. Check the component's application of the token (is it being used correctly?)
3. If still off, adjust the token value — not the component's inline style.

### Phase 4 — Compare against the reference

After the first build:
- Place the reference alongside the prototype at the same scale.
- For each named region, ask: does the prototype's version read as the same visual intent?
  (Not pixel-identical — same visual intent.)
- Record discrepancies: "Card elevation in prototype reads as flatter than ref-linear.png.
  → Increase --shadow-card from 0 2px 4px to 0 4px 8px"

This is the diff. The diff is the last quality check before presenting.

## When to apply this in quinsy-forge

At step 1c-identity (brand intake), after the Like-references are established, the brand-designer
derives the direction candidates FROM the references using this measurement workflow. The
direction preview files are not "inspired by" the references — they are measured derivations.

At step 1c-prototype (prototype), when a surface has a Like-reference specified in the surface contract
(`Inherited aspects` field), the prototype is built from that reference using this workflow.

At Phase 3 (design tickets), every mock that uses a reference in its `Inherited aspects` field
is built with this workflow. The diff check is part of the finish pass in `design/design-critic`.

## What this produces

A prototype that the owner can point at a Like-reference and say: "Yes, that's the visual intent."
Or: "No, that specific thing is wrong" — naming the specific thing, not "it feels off."

The measurement workflow makes feedback specific because it makes the derivation transparent.
"The card elevation is lighter than the ref-linear reference" is a specific fix. "It feels a
bit flat" is not.

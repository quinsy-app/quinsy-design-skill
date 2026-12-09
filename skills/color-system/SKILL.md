---
name: color-system
description: "Build the colour craft of a brand system at specialist level: brand colours, a neutral scale from 50 to 950, semantic and chart colours, every one a light and dark pair in OKLCH, the proportion of each, usage rules, and the text pairs whose contrast is checked under WCAG 2.2 with APCA beside it and under three colour vision deficiencies. Use when the blend's palette and the design tokens are built, and when the user asks to change a colour. Do not use: do not use to pick colours from memory or from a competitor, or to colour screens (that is the UI step)."
metadata:
  status: curated
  source: quinsy-design (standalone edition of the Quinsy Forge colour skill)
---

# Colour System — A Palette That Holds in Light, Dark and Every Eye

## Principle

A palette is not an accent and a few greys. It is a system that holds in light and dark, for people who see
colour differently, at the proportion the brand intends. The colour specialist builds it from the persona and the
creative brief, writes every value in OKLCH with its dark pair and its reason, and proves the contrast and the
distinctness with numbers before anyone looks at it. The craft critic reads the numbers, not the swatches.

## When to Load

- Step 3 of the skill (the blend's palette in `design/blend/definition.md`), after every reference is read and measured; step 4 when `design/tokens.css` is written.
- When the user corrects a colour (the correction also becomes a lesson in `design/blend/lessons.md`), and when a screen needs a colour the tokens do not have.
- Read `references/accent-visibility.md` before choosing an accent: strength, one meaning, marks counted per viewport, fill or text.
- Read `references/golden.md` and `references/negative.md` before writing.

## Critic

- The craft critic runs twice, in a fresh agent or session without the builder's context (step 7 of the skill), on the critic model `../../method/models.md` names for the tool in use.

## Rules

### 1. OKLCH, With Its Dark Pair
Every colour is `oklch(L C H)` with its dark pair (in `design/tokens.css` a light value and a dark value). Lightness steps are even in perception,
which hex steps are not. A colour outside sRGB says `gamut: p3` and names its sRGB fallback.

### 2. A Full Neutral Scale
Eleven steps from 50 to 950, lightness falling, a little of the accent's hue in the chroma so the greys
belong to the brand. Surfaces, rules and text come from this scale, not from new greys.

### 3. Semantic Means One Thing
Success, warning, danger and info each mean one thing. Red is for errors only. Success and danger differ
in lightness, not only in hue, so they stay apart under protanopia and deuteranopia.
An accent close to the error red (a brick, a rust) moves the red, not the accent: choose the danger hue
from 340 to 45 degrees in OKLCH (default 27) and write the moved value into the tokens.

### 4. Charts Are Their Own Set
At least six chart colours, distinct under the three colour vision deficiencies (OKLab distance at least
0.06 after simulation). A chart never borrows the semantic colours.

### 5. Pairs Are Proven
Name every text pair the product uses (`pairs`: fg, bg, use). Text holds 4.5:1, large text and interface
lines 3:1, in light and in dark. APCA Lc is written beside each pair for the critic (`apca`: the light and
the dark Lc as measured, never estimated).

### 6. Proportion and Usage
Say how much of each colour a screen carries (neutral, primary, semantic, chart; adding up to 100) and at
least three usage rules, such as one primary action per view.

### 7. Every Value Has a Reason
Each colour in `design/blend/definition.md` says why and where it came from: a reference (by number), the
persona, the user, a derivation or research.

## Critic Rubric

The craft critic answers each line with pass or fail and the value or sentence that decides it.

- The accent's role is one sentence a designer can act on.
- Every colour is OKLCH with a dark pair.
- The neutral scale has eleven steps and falls in lightness.
- Greys carry a trace of the accent hue, or say why not.
- Success and danger differ in lightness by at least 0.15.
- Every semantic and chart pair stays apart under the three simulations.
- Every text pair holds 4.5:1, large text and lines 3:1, in both modes.
- APCA Lc is written beside each pair.
- The proportion adds up to 100 and fits the persona's expression axis.
- At least three usage rules, each testable on a screen.
- No value without a reason and a source.
- Out-of-gamut values name their sRGB fallback.

## Procedure

1. Read the persona numbers, the blend card and the reference reads (`design/refs/*-read.md`, `design/refs/measure.json`), anti-references included.
2. Choose the accent and its role; write it with its dark pair and its reason.
3. Build the neutral scale, the semantic set and the chart set in OKLCH.
4. Name the pairs, the proportion and the usage rules.
5. Measure every pair (WCAG 2.2 ratio and APCA Lc, light and dark) and the three colour vision simulations; fix values, never the rule.
6. Ask the craft critic for two rounds; record both in `design/critic/`.

## Done Evidence

- Every pair carries its measured WCAG ratio and APCA Lc in `design/blend/definition.md`; the board shows the palette at its shares.
- Two critic rounds on another model, the last one passing.
- No colour without a dark pair, a reason and a source.

## Anti-Patterns (Forbidden vs Required)

**Forbidden:**
- An accent from the category's standard blue because it feels safe.
- Hex greys picked by eye; a semantic red used for a sale banner.
- Contrast checked only in light mode.

**Required Instead:**
- OKLCH values with dark pairs, proven pairs, a chart set safe for every eye, and a proportion the UI can follow.

## Failure Modes

- Success and danger look the same to one man in twelve, and an error reads as a success.
- The dark mode is an afterthought and body text falls to 3:1.
- Every screen invents its own grey, and the brand dissolves by the third sprint.

Read `references/golden.md` and `references/negative.md` before writing; the deliverable must sit nearer the golden shape, and the critic names the sentence that decides.

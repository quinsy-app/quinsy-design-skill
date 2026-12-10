# Composition: choose, do not invent

Gates stop a page from breaking. They do not make it deep: a board can pass every gate and still be a stack of tidy,
interchangeable sections. Small models judge well and invent layouts badly, so this skill turns composition into a
choice. Pick from a deck, show three options, measure for repetition.

## 1. The object comes first
Before any layout, `design/product.md` names the **Object**. That is the tangible thing the product makes, keeps or
moves: a receipt, a firing log, a jar, a route, a plan, a seat. Write it down with one real fact.

Every page is built around drawing or showing that object: in parts, in states, at scale, in use. A page whose
first viewport could belong to any product in the category has no object. Placeholder bars, grey boxes and "screenshot
here" frames are not objects (FLOOR R08). If the object cannot be drawn yet, draw its outline with real labels.

## 2. The category default is the counter-example
`design/refs/category-default.md` describes what a typical page of this product's category looks like. For an
AI tool, for example: dark field, glowing gradient, centred claim, three feature cards, a logo strip. The design must
beat that page.

At least two of the feel references come from outside the category: print, objects, rooms, film, signage or another
trade. References from inside the category teach its default (method/intake.md).

## 3. Three variants, the owner picks (`phase.py` step `variants`)
Build three first viewports plus the section after them. Each is a small page in `design/blend/variants/v1.html` to
`v3.html`, and each starts with this comment:

```
<!-- VARIANT
ROLE: assigned | alternative | default
IDEA: the one composition idea, in plain words
RECIPES: hook r01, turn r04
-->
```

- `assigned`: the blend as written.
- `alternative`: the strongest other reading of the same references, such as another skeleton/intruder or another
  object view.
- `default`: the category default from `category-default.md`, built well and with the blend's tokens, as the control.

Render all three (`tools/render.py`). Show the owner the 1440 and 390 renders side by side, without labels saying
which one is the default. Record their pick with `phase.py approve variant --pick v2 --by owner --note "<their words>"`.
The board grows from the pick, and its contract line `VARIANT:` names it.

If the owner picks the default, the default was better than the blend: go back to `method/blend.md` before the board.

## 4. Recipes: a plan per section
`recipes/` holds twenty starting compositions (`python3 tools/recipes.py list`). Each one names:
- the story beats it serves;
- the grid break it performs;
- what it needs from the world;
- its **slop twin**, the default layout it replaces.

`python3 tools/recipes.py sheet --out design/recipes/sheet.html` renders the deck. Look at it before you plan.

Plan before you build. The screen contract line `RECIPES` lists one entry per section, in order:
`beat -> recipe -> break`, for example `hook r01, situation r03, turn r04, how r05, proof r06, offer r11, invitation r12`.
A section the deck does not cover is written as `own: <the composition in words>`.

Every `<section>` carries `data-beat="<beat>"` and `data-recipe="<id or own>"`.

Rules:
- A recipe is a start, not a section. Replace every word, number and drawing from `design/world.md`, map every
  `--variable` to `design/tokens.css`, and add the blend's signature devices. If a visitor could tell which recipe you
  used, you have not adapted it.
- A recipe is used at most once per screen. Two sections in a row must not share a skeleton (conform C15).
- No row of three or more equal boxes as a section's structure, more than once per page (C16). That is the card page.
- Recipe r09 (one voice) needs a real quote. Without one, do not use it.

## 5. The motif test
Every motif on the board and the screens passes one test: **strike it out, and does the visitor lose information?**
If not, it is decoration. Make it carry a product fact, or remove it.

The board contract line `MOTIF:` says what the main motif carries, for example: "the firing curve carries the peak and
the hold".

## 6. What the measurement sees (`tools/probe.js`, `tools/conform.py`)
Every top-level section gets a fingerprint, made of:
- its rows;
- the column proportions in twelfths;
- the structure inside its largest block;
- where its heading sits;
- whether it has a row of equal cards;
- whether a drawing or image carries it.

The checks are:
- C15 fires when two neighbours match, a fingerprint occurs three times, or a recipe is used twice. It is hard on
  persuade and read screens and on the board; advisory on app screens.
- C16 fires on card rows: hard from two sections on.
- C17 lists sections without a beat or a recipe.

The fingerprint cannot see taste. It sees sameness, which is the most common way a page becomes generic.

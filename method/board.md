# The board: the owner's first look, and the proof the blend is worth building

The board is where the owner decides whether this direction is worth a whole product. It must make them FEEL the design in the
first second, then show how it is built. A sheet of tokens and sample components does neither; it reads as a style guide and
the owner judges the direction as plain and unfinished. Two sample boards in `examples/` run 39 KB and 141 KB with 14 and 29
drawn objects: that is the density the owner compares against.

## What the board tells
Tell the future page as a chapter arc, not a list of parts: the problem the visitor knows, the turn (what this product does
differently), the mechanism shown rather than described, the entry (what they do next), what they keep. Each chapter gets its own
composition idea; take them from `recipes/` (method/composition.md) and adapt them. Two chapters in a row with the same
skeleton, or two stacks of equal cards, is a fail even when every token is present: `phase.py` reads the board's render
and refuses it (C15, C16).
Palette, type specimen and controls come LAST, as one materials chapter, and show the blend's numbers (shares, scale, recipe).

## The board contract (checked by `tools/phase.py`)
`board.html` starts with `<!-- BOARD ... -->` holding these lines, each `KEY: three or more words`:
`THESIS` (the one idea this direction owns and the category default it refuses), `FEELING` (what the owner should feel in the first
second, in plain words), `CHAPTERS` (five or more, in order), `OBJECT` (the drawn or built product object that carries the
page, and which product fact it shows), `MOTIF` (the main motif and the information it carries: strike it out, and what is lost?),
`VARIANT` (the owner's pick from the three variants, e.g. `v2`, and what the board keeps from it), `SIGNATURE` (three or more devices that recur in every chapter: a mark, a divider, an
annotation style, a motion), `MEMORY` (what the owner would describe an hour later).

## Depth floors (measured, `attributes.board`, defaults)
At least 20 KB of source, six `<section>` chapters, three inline `<svg>` drawn objects. They do not make a board good; they refuse a
board that has not tried. They are a minimum, not studio density: the two sample boards carry 14 and 29 drawn objects, and each
object is finished (every part the designer.md promises, real labels, no lines hanging free). A board that just clears the floors
is thin. Raise them for richer worlds; lowering them needs the owner's reason in `waivers`.

## Drawn objects are finished
The main object is drawn so a person from the trade would recognise it and find nothing wrong: a bike stand holds a bike, a
chainring has teeth, a part that is replaced is not called adjusted. Every badge or number on a drawing has a leader line to the part it
names. Labels inside a drawing stay at 9 px or more at 390 (conform C02 measures them).

## Real content
The product's own name, numbers, dates and objects from `design/world.md` and `design/product.md` appear on the board. A sample
that says "Feature one" or "Lorem" fails the floor in `rules/FLOOR.md` (R08).
Words inside drawings (tags, stamps, labels) are copy too: they use the page's language and the world's facts. A "PREISE" tag on
an English page, or "from EUR 18" where the world says fixed prices, is a finding (F10).

## Before the owner sees it
1. Render at three widths and LOOK at each PNG. Check that every font and weight loaded (`document.fonts.check`): a missing weight looks
   exactly like a taste problem in a screenshot.
2. A fresh agent with vision (not the builder) reviews the render against this file and the contract and writes
   `design/critic/board-r1.md`, first line `disposition: ship|fix|rebuild|recapture`, then the EVIDENCE block of
   `skills/design-critic` (reviewer model, `context: fresh`, `saw: design/renders/board-<w>.png sha256:...`). `phase.py` asks for it before the owner is.
   The owner is never the first reviewer.
3. Only then ask the owner. Keep older boards as `board-v<N>.html`; they are the design history.

## When the owner says it is plain
Do not polish the same layout. Ask for two or three references of what they consider higher quality, read them for presence,
scale, rhythm and material, and re-derive the skeleton of the chapters. Keep the vocabulary; change the architecture.

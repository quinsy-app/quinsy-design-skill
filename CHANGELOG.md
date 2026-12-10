# Changelog (quinsy-design)

## 0.3.0 (2026-12-10)

Composition depth. Gates stopped regressions, but a page could pass all of them and still be flat. Small models judge
well and invent layouts badly, so composition becomes a choice that is measured (method/composition.md).

- `recipes/` + `tools/recipes.py`: twenty freshly written starting compositions (object bleed, seam split, drawn
  sequence, specimen record, loupe, tag offer, now sentence, document workspace, ...). Each names its beats, its grid break, what it
  needs from the world and the slop layout it replaces. `sheet` renders the deck to look at.
- `product.md` names the **Object** the pages are built around; `design/refs/category-default.md` describes the
  category's typical page as the counter-example; two feel references must come from outside the category (read lines
  `role:` and `category:`; `waive refs.genre` when the owner insists).
- New step **variants**: three rendered first viewports (assigned, alternative, category default); the owner picks
  (`phase.py approve variant --pick`), and the board's `VARIANT:` line names the pick. The board contract also gains `MOTIF:` (the motif test).
- Screen contract: `OBJECT` and `RECIPES` (one recipe per section, planned before building; unknown ids refused);
  sections carry `data-beat` and `data-recipe`.
- Section fingerprint in the probe (rows, column proportions, inner structure, heading position, equal-card rows,
  media) and conform C15 repeated skeleton, C16 card stack, C17 section without beat or recipe; `phase.py` applies
  C15/C16 to the board's render too.

## 0.2.0 (2026-12-10)

The process and the checks now live on disk and in scripts, not in the model's memory, so smaller models can follow
them and stronger ones cannot talk their way past them.

- `tools/phase.py`: every step and one `NEXT:` line, gates computed from the project's files (freshness included);
  the owner's yes, waivers, bounded critic rounds and steer marks are recorded.
- `tools/codify.py`: `design/blend/target-vector.json` and `attributes.json` measured from the user's own references
  (skeleton 60 / intruder 40), persona tempo compiled into a motion budget, `validate`.
- `tools/render.py` + `tools/probe.js`: three widths plus a live DOM probe (scroll, text floor, contrast, tap targets,
  reduced motion, primary action in the first viewport) and **render integrity** (own files that did not load, CSS
  variables never defined, a main font that did not load).
- `tools/conform.py`: C01-C14 against the blend's own numbers; C13 render integrity is never waivable; a waiver needs an
  evidence file and is refused when it blames the tool or the environment.
- `tools/preflight.py`: environment check and a **vision check**: every agent that judges pictures reads a code from a
  test image. A run that cannot see stops instead of writing reviews of pictures it never saw.
- Reviews count only with an EVIDENCE block: reviewer model (vision-checked, not the builder's), `context: fresh`,
  sha256 of every render seen. The owner's yes is refused when its words stand in a project file.
- `tools/steer.py`: `bolder`, `quieter`, `distill`, `polish`, `harden` as numeric dial moves with rebuild marks.
- Method: product questions before references, nine-field screen contract, board contract with depth floors and a
  pre-owner review (`method/board.md`), story check, motif rule, app-graft, lessons with check types, `rules/FLOOR.md`
  with ids tied to checks, a critic with four dispositions (`ship`, `fix`, `rebuild`, `recapture`).
- Removed references to tools and files this skill does not contain.
- Pinned dependencies (`requirements.txt`, `package.json`) and the tools' own tests (`tests/`).

Built from the owner's Hermes test build (v2) and its test report; the evidence, integrity, preflight and waiver gates
were added after that report found a strong model filing a self-review, approving for the owner and waiving real
defects, and every run so far working without vision.

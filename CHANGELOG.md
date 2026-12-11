# Changelog (quinsy-design)

## 0.4.0 (2026-12-11)

Everything that makes a lean builder model hold the method, before the next test run. Why: in the runs with a
Flash-class and a glm-5 builder the model diagnosed well but decorated stock layouts, wrote the owner's yes itself,
carried thirteen conflicting lessons and left grey bars where a chart or a product belonged.

- `tools/hook.py`: one command hook for seven agent tools (`install claude|codex|cursor|copilot|gemini|antigravity|hermes`).
  The owner's messages are recorded signed in `design/.owner/`; with the hook, `phase.py approve` and owner waivers accept
  only words the owner sent in the chat. Direct edits of `design/state.json` and `design/.owner/` are refused; after an
  edit the next step is handed to the model; a turn does not end with a changed screen unrendered (once, never while
  waiting for the owner). A failing hook never blocks the user.
- `cards/`: one short card per step; `phase.py next` names the card to read, and only that card.
- `tools/lessons.py`: lessons as `## L<n>` blocks; at most 7 active, measurable ones move into the blend's files
  (`merged`); two active lessons that pull in opposite directions on one subject are a conflict until one `overrides`
  the other. `phase.py` holds the board and every screen while `lessons.py check` reports a problem (FLOOR P04).
- Placeholders: the probe finds placeholder text (C18, hard) and groups of empty unlabelled shapes standing in for an
  artefact (C19, advisory).
- C07 also fires when one viewport-high band carries more than three times the accent ceiling.
- Assembler mode (`"mode": "assembler"` in attributes.json): no `own` section in RECIPES, C17 hard. `method/models.md`:
  director and assembler, with pairings for small models.
- README, SKILL.md and INSTALL.md describe variants, recipes, cards, the hook and the lessons check. 64 tool tests.

## 0.3.1 (2026-12-10)

Fixes from the first full run with vision (glm-5 builder, a fresh Sonnet critic, board in two rounds).

- C01 no longer goes blind under `overflow-x: hidden` on html/body: the probe measures every element against the
  viewport (an element clipped by its own container is fine) and reports the root mask.
- C02 measures labels inside drawings (`svg text` at its rendered size, floor `type.minSvgPx`, default 9 px). Recipes
  r13 and r16 now keep their labels readable at 390.
- Board reviews: the latest round counts (a board fixed after a `fix` in round 1 and passed in round 2 was stuck on
  round 1). After a non-ship round 2 the owner decides, and may open one more round with their words:
  `phase.py approve round3 --target board|<screen>`. There is no round 4.
- `method/board.md`: the depth floors are a minimum, not studio density; drawn objects are finished and right for the
  trade; words inside drawings follow the page's language and the world's facts (FLOOR F10).
- `method/models.md`: the Hermes fix for `auxiliary.vision.provider: auto`.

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

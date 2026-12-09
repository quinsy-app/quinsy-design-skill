---
name: quinsy-design
description: "Turns a user's reference images into a new design blend and builds product pages and app screens from it at reference quality: reference intake, board read and measurement of every image, a skeleton x intruder blend with a persona, then a craft loop per screen (contract, draft, render at 1440/760/390, self-critique, revise) and an independent critic. Use when a project needs designed HTML screens or a visual direction of its own."
license: MIT. LICENSE.txt has the terms
metadata:
  author: Quinsy
  version: "0.1.0"
---

# quinsy-design (standalone)

This folder needs Python 3 with Pillow, and Node.js with the `playwright` package and its Chromium
(`npm install playwright && npx playwright install chromium`) for rendering; ffmpeg only for video references.
Where to put this folder in each agent tool: `INSTALL.md`. Paths below are relative to this folder; everything
you produce goes into the user's project under `design/`.

The skill carries no style library. The direction is built fresh, every time, from the user's own references.
That is the point: the result belongs to the user's product and looks like nothing else.

## Folder

| Path | What | When |
|---|---|---|
| `method/intake.md` | how to ask for references and what to do with the answers | step 1 |
| `method/board-read.md` | reading one reference image: inventory, zoom passes, material classes, vibe, transfer table | step 2 |
| `method/blend.md` | skeleton x intruder, the 20% splice quota, ownership rule, persona mix, new emotion target | step 3 |
| `method/persona.md` | the eight persona axes and what each one does to a screen | step 3 |
| `method/craft-loop.md` | the loop per screen, render step, distinctness, structure families, 390 checklist | steps 5-6 |
| `method/imagery.md` | how a page gets images when the user has none | step 4 |
| `method/storytelling.md` | the narrative (skills/storytelling) told as a page: beats, explain by showing | steps 4-6 |
| `method/models.md` | which model builds and which one judges, per tool (Claude Code, Cursor, VS Code, Antigravity, Codex, Gemini CLI, Hermes) | before step 1 and at step 7 |
| `method/learning.md` | every user correction becomes a rule in design/blend/lessons.md, checked by the critic | always |
| `tools/measure_refs.py` | measures each reference: palette with shares, void share, symmetry, saturation, key | step 2 |
| `tools/video_frames.py` | turns reference videos into stills (needs ffmpeg) | step 2 |
| `tools/crop_tall.py` | cuts full-page screenshots into screen-high slices, and any image into quarters for zoom passes | step 2 |
| `tools/render.py` | renders a page at 1440, 760 and 390 (and with motion, for states); warns on horizontal scroll | step 6 |
| `specs/` | `CONTEMPORARY-CANON-SPEC.md`, `QUALITY-CALIBRATION.md`, `USE-CASE-ARCHETYPES.md`, `SURFACE-MATRIX.md`, `PRODUCT-TAXONOMY.md`, `DESIGN-CRITIC-BLUEPRINT.md` | contract and review |
| `skills/` | `design-craft`, `design-critic`, `design-interactions`, `typography`, `color-system`, `data-visualization`, `storytelling`, `copywriting-baseline`, `voice-system` | build, words and review |
| `examples/` | two finished runs of this skill (brief, board, lessons, screens, previews): what the method produces | to show what it does |
| `rules/`, `knowledge/`, `anti-slop/` | craft floor, slop tells, layout tells, motion; `anti-slop/scripts/slop_scan.py` | as named |

## The way (the loop IS the quality: never skip a step)

1. **Ask for references** (`method/intake.md`). Before any design: ask the user for 3 to 5 images of how the
   product should FEEL (screenshots, photos, posters, packaging, interiors, anything) and 1 or 2 images they
   do NOT want. Ask in one short message; if they have none, offer to proceed from a written mood instead and
   say that references give a stronger result. Also ask for brand assets they already have (logo, fonts,
   colours, photos): those are locked and win over everything else.
2. **Read and measure every reference.** Videos first become stills: `python3 tools/video_frames.py design/refs/frames <videos...>`.
   Tall screenshots and zoom passes: `python3 tools/crop_tall.py design/refs/crops <refs...> --quadrants`.
   Then `python3 tools/measure_refs.py <ref files and frames...> > design/refs/measure.json`,
   then a board read per image with vision (`method/board-read.md`) into `design/refs/<n>-read.md`.
   Anti-references become the never-list.
3. **Build the blend** (`method/blend.md`): choose the skeleton reference(s) and one intruder, write
   `design/blend/card.md` (skeleton, intruder, dosage, emotion target, never-list), `definition.md`
   (palette with shares, type voice, composition metrics, control language, persona numbers and prose),
   `designer.md` (signature, rhythm, motion vocabulary, voice) and `splice-plan.md` (3-6 intruder
   moments). Then build `design/blend/board.html`: one page that shows the blend's vocabulary (palette
   chips at their shares, type specimen, controls, motifs, materials, one sample section) and render it.
   **Show the board to the user and ask for a yes or a correction before any screen.** Every correction
   goes into `design/blend/lessons.md` (`method/learning.md`).
4. **World and tokens.** `design/world.md`: the brand's canonical facts (offer, catalogue with real names
   and numbers, prices, dates, people, address, voice). `design/tokens.css` from the blend definition only.
   Plan imagery (`method/imagery.md`) and write the story beats of every page (`method/storytelling.md`).
5. **Shared chrome first**: one masthead, nav and footer for public pages, one shell for app screens, all
   in the blend's control language.
6. **One screen at a time through the craft loop** (`method/craft-loop.md`): contract comment, draft,
   render at 1440, 760 and 390 and LOOK at every PNG, self-critique (questions a-f), revise until all are
   yes, `python3 anti-slop/scripts/slop_scan.py <file>`.
7. **Independent critic, two rounds.** A FRESH agent or session without builder context, on the critic model of
   `method/models.md`, reviews the rendered screens with `skills/design-critic`, against the blend's
   `definition.md` and persona. Revise after each round. A producer never scores its own work.
8. **Hand over**: screens, tokens, world, the blend folder, the reference reads and the critic reports.

## Quality bar

A named world with real numbers; the blend recognisable at a glance and at signature intensity (safe is a
fail); its own control language used everywhere; pricing and app screens re-thought in the blend's grammar,
not stock layouts with new colours; every state designed; clean at 390 px. "Clean but generic" is a fail.

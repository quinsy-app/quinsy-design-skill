---
name: quinsy-design
description: "Turns a user's reference images into a new design blend and builds product pages and app screens from it at reference quality: reference intake, board read and measurement of every image, a skeleton x intruder blend with a persona, then a craft loop per screen (contract, draft, render at 1440/760/390, self-critique, revise) and an independent critic. Use when a project needs designed HTML screens or a visual direction of its own."
license: MIT. LICENSE.txt has the terms
metadata:
  author: Quinsy
  version: "0.4.0"
---

# quinsy-design (standalone)

This folder needs Python 3 with Pillow (`pip install -r requirements.txt`) and Node.js (`npm install` in this folder; the
render tool finds an installed Chromium or Chrome by itself); ffmpeg only for video references. Check the tools:
`python3 -m unittest discover -s tests`.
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
| `method/composition.md` | the object first, the category default as counter-example, three variants to pick from, a recipe per section, the motif test | steps 1-6 |
| `recipes/`, `tools/recipes.py` | twenty starting compositions, each with the slop layout it replaces; `list`, `show`, `sheet` | steps 3-6 |
| `method/storytelling.md` | the narrative (skills/storytelling) told as a page: beats, explain by showing | steps 4-6 |
| `method/models.md` | which model builds and which one judges, per tool (Claude Code, Cursor, VS Code, Antigravity, Codex, Gemini CLI, Hermes); director and assembler for small models | before step 1 and at step 7 |
| `method/learning.md` | every user correction becomes a rule in design/blend/lessons.md, checked by the critic | always |
| `tools/measure_refs.py` | measures each reference: palette with shares, void share, symmetry, saturation, key | step 2 |
| `tools/video_frames.py` | turns reference videos into stills (needs ffmpeg) | step 2 |
| `tools/crop_tall.py` | cuts full-page screenshots into screen-high slices, and any image into quarters for zoom passes | step 2 |
| `tools/render.py` | renders a page at 1440, 760 and 390 and probes the live DOM: horizontal scroll, text under the floor, contrast, tap targets, reduced-motion rule, primary action in the first viewport | step 6 |
| `tools/preflight.py` | proves the run can see and render: environment check, then every agent that judges pictures reads a code from a test image with its vision | step 0 |
| `tools/phase.py` | the process on disk: `status` prints every step and one `NEXT:` line naming the step card; gates read the project's files | always |
| `cards/` | one short card per step: the step's whole job; read only the card `NEXT:` names | always |
| `tools/hook.py` | installs a command hook in the agent tool (`install <tool>`: claude, codex, cursor, copilot, gemini, antigravity, hermes): the owner's yes only from a real chat message, no direct edits of the state, unrendered changes rendered before the turn ends | step 0 |
| `tools/lessons.py` | `check`: at most 7 active lessons, no two contradicting; `active`: what the builder reads before a screen | from step 3 |
| `tools/codify.py` | writes and validates `design/blend/target-vector.json` and `attributes.json` from the measured references | step 3 |
| `tools/conform.py` | checks a rendered screen against those two files (ids C01-C19, C15-C17 the section skeletons, C18-C19 placeholders, `rules/FLOOR.md`); hard findings block; C13 render integrity (a file, variable or font that did not load) is never waivable | step 6 |
| `tools/steer.py` | owner verbs (`bolder`, `quieter`, `distill`, `polish`, `harden`) as numeric moves on the dials | after step 6 |
| `method/board.md` | what the board must be: chapter arc, BOARD contract, depth floors, pre-owner review | step 3 |
| `method/steer.md` | what each verb changes and how rebuilds are marked | after step 6 |
| `rules/FLOOR.md` | the floor with ids; load before every UI edit | step 6 |
| `specs/` | `CONTEMPORARY-CANON-SPEC.md`, `QUALITY-CALIBRATION.md`, `USE-CASE-ARCHETYPES.md`, `SURFACE-MATRIX.md`, `PRODUCT-TAXONOMY.md`, `DESIGN-CRITIC-BLUEPRINT.md` | contract and review |
| `skills/` | `design-craft`, `design-critic`, `design-interactions`, `typography`, `color-system`, `data-visualization`, `storytelling`, `copywriting-baseline`, `voice-system` | build, words and review |
| `examples/` | two finished runs of this skill (brief, board, lessons, screens, previews): what the method produces | to show what it does |
| `rules/`, `knowledge/`, `anti-slop/` | craft floor, slop tells, layout tells, motion; `anti-slop/scripts/slop_scan.py` | as named |

## The way (the loop IS the quality: never skip a step)

**Before step 0, once per project: `python3 tools/preflight.py run`**, then look at `design/preflight/vision-check.png`
with your vision and `python3 tools/preflight.py vision <code> --role builder --model "<your model>"`. Then, once per
project, `python3 tools/hook.py install <tool>` for the agent tool in use (`INSTALL.md`); from then on the owner's yes is
taken only from what the owner really wrote in the chat. Every critic
agent does the same with `--role critic` before it reviews. If the code is wrong or the tools are missing, STOP and tell
the owner what is missing (`method/models.md`): a run that cannot see writes reviews of pictures it never saw.

**Step 0, always: `python3 tools/phase.py status`.** It reads `design/` and prints every step plus one line `NEXT: ...`.
Read the card it names (`cards/<step>.md`) and only that card, do what the line says, nothing ahead of it, and run `status` again after each step. A model that remembers the
process wrongly is corrected by the files; a gate that says no stays no. The only ways past a gate are the owner's
recorded yes (`phase.py approve board --by owner --note "<their words>"`) and a recorded waiver
(`phase.py waive <step> --reason "<why>"`, only for the story, a conform finding or critic round 2; a conform waiver needs
`--evidence <file>` with a measurement that refutes the finding, and "the tool is wrong" is a bug report, not a reason);
both are listed in every `status`. The owner's yes comes from the owner in the conversation: words that stand in any
project file are refused. `approve` still cannot prove the owner is human, so the owner reads `status` and the log.

1. **Product, then references** (`method/intake.md`). First at most three product questions (who uses it, the job,
   what a neighbouring product could not truthfully claim, what real evidence exists) into `design/product.md`,
   including the **Object** the pages are built around; never ask about looks in this step. Then ask for 3 to 5 images of how the product should FEEL and 1 or 2 it must
   NOT look like, plus brand assets (locked, they win over everything). Two of the feel images come from outside the
   product's category; `design/refs/category-default.md` describes the category's typical page as the counter-example. No references: `method/blend.md` has a path.
2. **Read and measure every reference.** Videos first become stills: `python3 tools/video_frames.py design/refs/frames <videos...>`.
   Tall screenshots and zoom passes: `python3 tools/crop_tall.py design/refs/crops <refs...> --quadrants`.
   Then `python3 tools/measure_refs.py <ref files and frames...> > design/refs/measure.json` and a board read per
   image with vision (`method/board-read.md`) into `design/refs/<n>-read.md`. Anti-references become the never-list.
3. **Build and codify the blend** (`method/blend.md`): `card.md`, `definition.md`, `designer.md`, `splice-plan.md`,
   then `python3 tools/codify.py init --measure design/refs/measure.json --skeleton N --intruder M`, fill what it lists as null (persona axes,
   palette roles, accent ceiling and rule, void floors, faces, states), `codify.py motion`, `codify.py validate`.
   The numbers come from the references; every number keeps its source.
   **Three variants** (`method/composition.md`): first viewports `design/blend/variants/v1-v3.html` (assigned,
   alternative, category default), rendered; the owner picks one. Then build `design/blend/board.html` as `method/board.md` says (chapter arc, BOARD contract, depth floors), render it, have a
   fresh agent with vision review it (`design/critic/board-r1.md`), then
   **show it to the owner and wait for the yes or a correction before any screen.** Corrections go into
   `design/blend/lessons.md` with a check type (`method/learning.md`); at most 7 stay active and none contradicts another
   (`python3 tools/lessons.py check`). A small model builds in assembler mode (`method/models.md`).
4. **World and tokens.** `design/world.md` (real names, numbers, dates), `design/tokens.css` from the blend only,
   `design/story/narratives.json` (`skills/storytelling`), imagery plan (`method/imagery.md`).
5. **Shared chrome first** in the blend's control language.
6. **One screen at a time**: `phase.py screen add <name> --surface persuade|operate|read|experience`, then the craft
   loop (`method/craft-loop.md`): CONTRACT comment with all eleven fields (RECIPES: one recipe per section, planned
   before building; `python3 tools/recipes.py list`), draft, `tools/render.py` and LOOK at every
   PNG, `tools/conform.py` (hard findings are fixed or waived with a reason), self-critique a-g, `slop_scan.py`.
7. **Independent critic, two rounds, bounded.** A FRESH agent on the critic model of `method/models.md` reviews with
   `skills/design-critic` and writes `design/critic/<screen>-r1.md` whose first line is `disposition: ship|fix|rebuild|recapture`,
   followed by the EVIDENCE block (`skills/design-critic`): reviewer model, `context: fresh`, the sha256 of every render it saw.
   Round 2 is a verdict pass on the recaptures. After round 2 the owner decides: accept it, or open ONE more round with
   their words (`phase.py approve round3 --target <screen|board>`). There is no round 4.
8. **Steer and hand over.** The owner steers with verbs (`method/steer.md`); `handover.md` lists screens, tokens, world,
   the blend, the reads, the lessons and the critic reports.

## Quality bar

A named world with real numbers; the blend recognisable at a glance and at signature intensity (safe is a
fail); its own control language used everywhere; pricing and app screens re-thought in the blend's grammar,
not stock layouts with new colours; every state designed; clean at 390 px; the floor measured, not claimed.
"Clean but generic" is a fail.

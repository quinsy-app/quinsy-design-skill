# quinsy-design

**Your references in, a design of your own out.**
An agent skill that turns the pictures you like into a design direction nobody else has, and then builds real
product pages and app screens from it: rendered, checked at three screen widths and judged by a second model.

<table>
<tr>
<td width="33%"><img src="examples/brinehouse/previews/landing-1440-top.jpg" alt="Brinehouse landing page: a drawn jar No. 041 with pins for batch, salt and dates"></td>
<td width="33%"><img src="examples/brinehouse/previews/pricing-1440-top.jpg" alt="Brinehouse pricing: a crate you build instead of three plan cards"></td>
<td width="33%"><img src="examples/brinehouse/previews/dashboard-1440-top.jpg" alt="Brinehouse member dashboard"></td>
</tr>
</table>

<sub>Made by the skill from a short brief and the owner's reference pictures, for an invented fermentation cellar.
No template, no design library, no photo.</sub>

Works in Claude Code, Cursor, VS Code with Copilot, Antigravity, Codex, Gemini CLI and Hermes. MIT licence.

---

## What is it?

`quinsy-design` is a design method packed as an [Agent Skill](https://agentskills.io): a folder your coding
agent reads and follows. You ask for screens, it asks you for pictures of how your product should feel, and it
designs from those, step by step, the way a good studio would: look closely, decide on a direction, show it,
build, check, let someone else judge.

It is the design method of [Quinsy Forge](https://github.com/quinsy-app/quinsy-forge), taken out on its own.

## What does it do?

- **Reads your references.** Screenshots, photos, posters, packaging, screen recordings: it measures each one
  (colours and their shares, white space, symmetry) and describes what makes it work.
- **Blends a direction of its own.** It does not copy one of your pictures. It mixes them into a new direction
  and shows it to you on one board page, with colours, type, controls and a sample section.
- **Shows you three first views.** Before the board, three first screens: the assigned direction, an alternative,
  and the typical page of your category as the counter-example. You pick one.
- **Composes, not decorates.** Each section is planned from one of twenty compositions (`recipes/`), each named with
  the stock layout it replaces, and built around one tangible object of your product. A tool refuses repeated section
  skeletons and rows of equal cards.
- **Waits for your yes.** No screen is built before you agree with the board or correct it.
- **Tells the product's story.** Before a page has a layout, it writes what a visitor must understand, in which
  order. The headlines alone should tell it.
- **Builds screen by screen.** Landing pages, pricing, dashboards, app views: each one drafted, rendered at
  1440, 760 and 390 px, looked at, criticised and revised.
- **Gets judged by a second model.** A fresh agent that has not seen the work reviews the screens, twice.
- **Learns from you.** Every correction you make becomes a rule that is checked on every later screen; at most
  seven stay active, and two that contradict each other are flagged.
- **Keeps itself honest.** A hook for your agent tool takes your "yes" only from what you really wrote in the chat,
  and does not let a turn end with a screen changed but never rendered.

## Why it matters

Most AI-made interfaces look alike: a centered hero, three feature cards, a pricing table, a gradient. They are
clean, and they could belong to any product. People notice, and they stop trusting what they see.

`quinsy-design` aims at the opposite: a site and an app that could only belong to **your** product, that
explain it simply, and that hold up on a phone. You keep everything it makes: the screens, the design tokens,
the direction and the reasons behind each decision.

## Why it is different

| Most design skills | quinsy-design |
|---|---|
| Ship a set of styles or a theme you pick from | Ship no style at all: the direction is built fresh from **your** references, every time |
| Generate the whole page in one go | Work one screen at a time, and look at every render before going on |
| Check the code, not the picture | Render at three widths and check what a person would actually see |
| Let the same model grade its own work | A fresh agent on a different model judges, without the builder's context |
| Forget your feedback after the chat | Turn each correction into a rule the critic enforces on every screen |
| Lay out sections, then fill in words | Write the story first; every section must answer "which part of the story am I?" |

Behind it sits a long catalogue of what makes generated design look generated (the "AI tells") and a craft
floor for type, contrast, states and small screens. The skill checks its own work against both.

## Examples

Two complete runs, each in an empty project with nothing but the skill, a short brief and the owner's reference
pictures. The products are invented; the reference pictures are not included, only what the skill made.
Scores are from a blind final critic (fresh context, different model) on uniqueness, storytelling and craft.

### Brinehouse: a fermentation cellar. Blind critic 8.3 / 10

A small cellar sells batch-numbered jars, a monthly crate and workshops. The pages build a drawn world around one
jar, No. 041. Pricing is a crate you build, not three cards. The dashboard answers "what is happening, what needs
me, what comes next".

<table>
<tr>
<td width="33%"><img src="examples/brinehouse/previews/landing-1440-top.jpg" alt="Brinehouse landing"><br><sub>Landing</sub></td>
<td width="33%"><img src="examples/brinehouse/previews/pricing-1440-top.jpg" alt="Brinehouse pricing"><br><sub>Pricing</sub></td>
<td width="33%"><img src="examples/brinehouse/previews/dashboard-1440-top.jpg" alt="Brinehouse dashboard"><br><sub>Member dashboard</sub></td>
</tr>
</table>

### Taktwerk: scheduling for physiotherapy practices. Blind critic 7.5 / 10

One calendar for all rooms, every prescription with its remaining sessions, short treatment notes. Pages in
German. The board's correction ("an accent colour is missing") became a rule: a warm yellow that means only
"now", at most three marks per view.

<table>
<tr>
<td width="33%"><img src="examples/taktwerk/previews/landing-1440-top.jpg" alt="Taktwerk landing"><br><sub>Landing</sub></td>
<td width="33%"><img src="examples/taktwerk/previews/pricing-1440-top.jpg" alt="Taktwerk pricing"><br><sub>Pricing</sub></td>
<td width="33%"><img src="examples/taktwerk/previews/today-1440-top.jpg" alt="Taktwerk app day view"><br><sub>App: today</sub></td>
</tr>
</table>

Each example folder holds the brief, the board, the finished screens as HTML you can open in a browser, and
pictures at 1440 and 390 px: [examples/](examples/README.md).

## Install

You need Python 3 with Pillow, Node.js with Playwright and its Chromium, and an agent model that can look at
pictures. ffmpeg only if you give videos as references.

```sh
pip install pillow
npm install playwright && npx playwright install chromium
```

1. Get the skill:

   ```sh
   git clone https://github.com/quinsy-app/quinsy-design-skill quinsy-design
   ```

   Or download the ZIP from the green Code button and unpack it as `quinsy-design/`.
2. Put it where your tool looks for skills, or let the script do it from your project folder:

   ```sh
   ./quinsy-design/install.sh claude          # Claude Code, this project
   ./quinsy-design/install.sh cursor --user   # Cursor, all your projects
   ```

   Tools: `claude`, `cursor`, `vscode`, `antigravity`, `hermes`, `codex`, `gemini`, or `agents` (the shared
   `.agents/skills/` most tools read). The script never deletes anything.
3. Restart the agent if the skill does not show up. Every folder per tool: [INSTALL.md](INSTALL.md).
4. Pick the models: which model should build and which should judge, per tool: [method/models.md](method/models.md).
   A small or fast model works best as the assembler under a stronger director model (same page).
5. In your project, once: `python3 quinsy-design/tools/hook.py install claude` (or `codex`, `cursor`, `copilot`,
   `gemini`, `antigravity`, `hermes`). Details: [INSTALL.md](INSTALL.md).

## Use

1. **Ask.** `/quinsy-design landing page, pricing and dashboard for <your product>`, or just ask for designed
   screens. (Codex: `$quinsy-design`.)
2. **Give pictures.** It asks for 3 to 5 pictures of how the product should feel, 1 or 2 of how it should not,
   and any logo, fonts or colours you already have (those are kept as they are). In a terminal, put them in
   `design/refs/` first.
3. **Answer a few questions** about the product: what it offers, for whom, with real names and numbers.
4. **Pick a first view.** Three variants of the landing's first screen; say which one, or what to take from each.
5. **Look at the board.** One page that shows the direction. Say yes, or say what is wrong in your own words.
6. **Watch the screens come.** One at a time, each rendered and revised. Correct anything; it becomes a rule.
7. **Read the critic's report.** Two rounds by a fresh agent, with the fixes made after each.

## What you get

Everything lands in `design/` in your project:

| Path | What |
|---|---|
| `design/screens/` | the finished screens as self-contained HTML, linked to each other |
| `design/tokens.css` | colours, type, spacing and motion as design tokens, ready for your code |
| `design/blend/` | the direction: three variants, board page, palette with shares, type voice, controls, persona, the reasons |
| `design/blend/lessons.md` | your corrections, as rules |
| `design/world.md` | the product's facts every screen uses (offer, names, prices, dates) |
| `design/story/` | the customer narrative the pages tell |
| `design/refs/` | what it measured and read in each of your references |
| `design/critic/` | the critic's reports |

## A closer look

### The way, step by step

```mermaid
flowchart LR
  A[Your references] --> B[Read and measure]
  B --> C[Blend a direction]
  C --> V{Pick 1 of 3 variants}
  V --> W[Board]
  W --> D{Your yes?}
  D -- correction --> L[Lesson] --> C
  D -- yes --> E[World, story, tokens]
  E --> F[Shared chrome]
  F --> G[Screen loop]
  G --> H[Fresh critic, 2 rounds]
  H --> I[Hand-over]
  L -. checked on every screen .-> G
```

The screen loop is the core: a short contract for the screen, a draft, renders at 1440, 760 and 390 px, a look
at every picture, a self-critique with fixed questions, revisions until every answer is yes, and a scan for AI
tells. Only then the next screen.

### What is inside

| Part | What it does |
|---|---|
| `method/` | the steps: intake, reading a reference, blending, persona, screen loop, imagery, storytelling, learning, models |
| `cards/` | one short card per step: what a model reads for the step it is on, nothing more |
| `recipes/` | twenty section compositions, each with the stock layout it replaces |
| `tools/` | measuring references, stills from videos, rendering at three widths, the step gates (`phase.py`), the conform check against the direction's numbers, the hook, the lessons check |
| `skills/design-craft` | the screen loop, grid breaks, the craft floor |
| `skills/design-critic` | the independent review: what it checks, how it scores, the report |
| `skills/typography`, `skills/color-system` | type pairing and scale; colour in light and dark with checked contrast |
| `skills/design-interactions`, `skills/data-visualization` | states and motion; honest charts |
| `skills/storytelling`, `skills/copywriting-baseline`, `skills/voice-system` | the narrative, the words on the screens, the voice |
| `rules/`, `knowledge/`, `anti-slop/`, `specs/` | the catalogue of AI tells, layout tells, the craft floor, design knowledge and the quality bar |
| `examples/` | the two runs above |

### How the parts work together

The **method** decides the order, and `tools/phase.py` holds it on disk: it prints the one next step and refuses to
skip a gate. The **tools** give the agent numbers instead of impressions: a measured
palette, a render it has to look at. The **craft skills** set the floor every screen must clear (type, colour,
states, charts, words). The **critic** sees only the result and the agreed direction, never the builder's
reasoning, so it cannot be talked into a pass. Your **lessons** sit on top of all of it and win.

### What is possible

Marketing sites, pricing and sign-up flows, dashboards, app screens for desktop and phone, design-system pages,
in any language you write the brief in. The output is HTML and CSS you can open, show and hand to a developer.
It does not connect to your backend. For pictures it uses your own photos first, generates images if your tool
has an image model, and otherwise draws the product's own objects in the direction's style.

## Licence

MIT, see [LICENSE.txt](LICENSE.txt). Made by Quinsy.

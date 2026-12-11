# Models: which model builds and which one judges

The skill has two roles. Each needs a model that can **look at pictures**: the method reads the user's
references and its own renders.

- **Builder** (steps 1-6 and 8: intake, board read, blend, world, chrome, screens, handover): the strongest
  model the tool offers. Not a small or fast variant (names with Fast, Flash, Lite, Mini, Nano, Haiku), not
  "Auto": the router saves cost exactly where this method needs depth.
- **Critic** (step 7): a fresh agent or session without the builder's context, on a **different model**,
  from another provider where the tool offers one. A producer never scores its own work; a second family
  catches what the first one is blind to.

## Criteria first, names second
The criteria hold when names rot: the builder is the strongest vision model of the provider in use and never a fast or
small variant; the critic is a fresh context on a different model, from another provider where there is one; the tool gets
`tools/phase.py` and the files, not trust. The table below is an example that was checked on one day; replace a named model
the day it is gone, and say which one you took.

## Defaults per tool (checked 2026-12-09)

Model lists change every few weeks. When a named model is gone, take the newest top model of the same
provider, and tell the user which one you used.

| Tool | Builder | Critic | How to set it |
|---|---|---|---|
| Claude Code | Claude Opus 5.5 | Claude Fable 5.2 (Claude Code runs Claude models only: another model, fresh subagent) | `/model` for the session; the critic subagent gets its own model |
| Cursor / Grok Build | Claude Opus 5.5 | Gemini 4 Neon (or Grok 4.7) | model picker in the agent window; switch Auto off |
| VS Code with Copilot | Claude Opus 5.5 | GPT-6.1 Sol (or Gemini 4 Argon) | model picker in the chat; a new chat for the critic |
| Antigravity (app and `agy` CLI) | Gemini 4 Neon (the default) | another model from the picker; if only Gemini models are offered, a new conversation on another Gemini 4 model | model picker; a new conversation for the critic |
| Codex CLI | gpt-6.2-astra | gpt-6.2-sol in a new session | `codex -m <model>` or `/model` |
| Gemini CLI | Auto (Gemini 3) or the newest Gemini Pro | a new session on another model | `/model`; since June 2026 only with Code Assist Standard or Enterprise or an API key, otherwise use Antigravity CLI |
| Hermes Agent | the strongest vision model of your provider (for example Claude Opus 5.5) | the `review` slot on another provider (for example Gemini 4 Neon) | `hermes model`, or `~/.hermes/config.yaml`: `model.default`; `auxiliary.review` and `auxiliary.vision` (a vision model). Without `auxiliary.vision`, subagents answer "No LLM provider configured for task=vision" and work blind: `tools/preflight.py` stops the run there. If `auxiliary.vision.provider` is `auto`, set it: `hermes config set auxiliary.vision.provider openrouter` plus a vision model |

Not confirmed when this was checked: whether gpt-6.2-astra and gpt-6.2-sol read images in Codex (attach a
reference with `-i` and ask for a description first); which Gemini model Gemini CLI's Auto picks today.

## Small models: director and assembler
A small or fast model can follow the steps, read a card and fix what a tool measured. What it cannot do well is invent a
composition: left alone it decorates a stock layout (an early run with a Flash-class model ended in a hero, three cards
and a band, dressed in gradients). The fix is to split the roles:

- **Director** (the strongest vision model you can reach, even for a few calls): the blend, `codify.py`, the three
  variants, the board, and the RECIPES line of each screen's contract. These are the decisions.
- **Assembler** (the small model): builds each section from the recipe the director named (`python3 tools/recipes.py
  show <id>`), fills it with words and numbers from `design/world.md`, renders, runs `conform.py`, fixes. It does not
  invent sections.
- **Critic**: a vision model from another provider than the assembler, as always.

Switch it on with `"mode": "assembler"` in `design/blend/attributes.json`. Then `phase.py` refuses an `own` composition
in a contract's RECIPES line, and C17 (a section without `data-recipe`) is a hard finding. The assembler reads only the
card `phase.py next` names (`cards/`) and the active lessons (`python3 tools/lessons.py active`), never all of `method/`.

| Setup | Director | Assembler | Critic |
|---|---|---|---|
| Hermes on a lean budget | a top vision model via OpenRouter (for example Claude Opus 5.5 or Gemini 4 Neon) | glm-5 / GLM-5.3-Flash | a vision model of a third provider in `auxiliary.review` (for example GPT-6.1 Sol) |
| Cursor / VS Code | Claude Opus 5.5 | a Fast/Mini model from the picker | Gemini 4 Neon or GPT-6.1 Sol in a new chat |
| One provider only | its top model | its small model | a fresh session on the top model, owner waiver `critic.same-model` |

Every one of the three passes `tools/preflight.py vision` first; a blind assembler cannot look at its renders, and then
the loop is only numbers. If no director model is reachable at all, the owner picks one of the three variants and the
assembler still works from recipes only: that is slower but stays out of the stock layout.

## What the user sees

Say once, at the start, which model builds and which one will judge, in one line. If the tool cannot reach a
second model, say so: `phase.py` does not accept a review written by the builder's model. The owner decides whether
a fresh session on the same model may judge (`phase.py waive critic.same-model --reason "<owner's words>"`); a fresh
context is the part that is never skipped.

## Vision is a precondition, not a preference
Every agent that judges pictures (the builder reading references and renders, every critic) passes
`tools/preflight.py vision` once: it reads a five-character code from `design/preflight/vision-check.png`. A wrong code
means the agent cannot see; stop and give it a vision model. Reviews are accepted only from a model that passed.

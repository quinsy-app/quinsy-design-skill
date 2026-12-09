# Models: which model builds and which one judges

The skill has two roles. Each needs a model that can **look at pictures**: the method reads the user's
references and its own renders.

- **Builder** (steps 1-6 and 8: intake, board read, blend, world, chrome, screens, handover): the strongest
  model the tool offers. Not a small or fast variant (names with Fast, Flash, Lite, Mini, Nano, Haiku), not
  "Auto": the router saves cost exactly where this method needs depth.
- **Critic** (step 7): a fresh agent or session without the builder's context, on a **different model**,
  from another provider where the tool offers one. A producer never scores its own work; a second family
  catches what the first one is blind to.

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
| Hermes Agent | the strongest vision model of your provider (for example Claude Opus 5.5) | the `review` slot on another provider (for example Gemini 4 Neon) | `hermes model`, or `~/.hermes/config.yaml`: `model.default`; `auxiliary.review` and `auxiliary.vision` (a vision model) |

Not confirmed when this was checked: whether gpt-6.2-astra and gpt-6.2-sol read images in Codex (attach a
reference with `-i` and ask for a description first); which Gemini model Gemini CLI's Auto picks today.

## What the user sees

Say once, at the start, which model builds and which one will judge, in one line. If the tool cannot reach a
second model, say so and run the critic in a fresh session on the same model: a fresh context is the part
that must not be skipped.

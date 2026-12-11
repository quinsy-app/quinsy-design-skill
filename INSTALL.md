# Installing quinsy-design

A skill is this folder: `quinsy-design/` with `SKILL.md` inside. Every tool below reads that format (Agent
Skills), so nothing is converted. Put the folder in one of the places below, then call it by name, or just ask
for designed screens and let the agent pick it up. Locations checked against each tool's documentation on
2026-12-09; tools change them, so check the tool's docs when a skill does not show up.

| Tool | In one project | For all your projects | Call it |
|---|---|---|---|
| Claude Code (terminal, desktop, IDE) | `.claude/skills/quinsy-design/` | `~/.claude/skills/quinsy-design/` | `/quinsy-design` |
| Cursor (Grok Build agents window) | `.cursor/skills/` or `.agents/skills/` | `~/.cursor/skills/` or `~/.agents/skills/` | `/quinsy-design` |
| VS Code with GitHub Copilot (agent mode) | `.github/skills/` (local sessions also read `.claude/skills/`, `.agents/skills/`) | `~/.copilot/skills/` | `/quinsy-design` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | `/quinsy-design` |
| Hermes Agent | `.hermes/skills/` or `.agents/skills/`, then run `hermes skills trust` | `~/.hermes/skills/` | `/quinsy-design` |
| Codex CLI | `.agents/skills/` | `~/.agents/skills/` | `$quinsy-design` or `/skills` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | ask; confirm when it offers the skill |

One copy in `.agents/skills/` serves Cursor, VS Code, Antigravity, Hermes (after `trust`), Codex and Gemini CLI.
Claude Code reads only `.claude/skills/`.

## With the script

    ./install.sh <tool> [--user | --project <folder>] [--force]

`<tool>` is one of `claude`, `cursor`, `vscode`, `antigravity`, `hermes`, `codex`, `gemini`, `agents` (the shared
`.agents/skills/`). Default is `--project .` (the current folder). An existing `quinsy-design` there is kept
unless you pass `--force`; then it is moved aside to `quinsy-design.bak-<time>` next to the skills folder (so the tool does not see two
skills of the same name), never deleted.

## The hook (once per project, recommended)

Without a hook the gates run only when the model calls them, and a model in a hurry can write the owner's "yes" itself.
In the user's project (the folder that holds or will hold `design/`):

    python3 <skill folder>/tools/hook.py install <tool>

| `<tool>` | Writes | Then |
|---|---|---|
| `claude` | `.claude/settings.json` (UserPromptSubmit, PreToolUse, PostToolUse, Stop) | nothing |
| `codex` | `.codex/hooks.json` | trust the hooks once with `/hooks` in Codex |
| `cursor` | `.cursor/hooks.json` (beforeSubmitPrompt, beforeShellExecution, preToolUse, stop); also Grok Build | nothing |
| `copilot` | `.github/hooks/quinsy-design.json` (VS Code / GitHub Copilot agent) | nothing |
| `gemini` | `.gemini/settings.json` (BeforeAgent, BeforeTool, AfterTool, AfterAgent) | nothing |
| `antigravity` | `.agents/hooks.json` (PreToolUse, Stop; the user's message comes with each event) | nothing |
| `hermes` | prints a block and saves it as `design/hermes-hooks.yaml` | paste it under `hooks:` in `~/.hermes/config.yaml` and accept each hook when Hermes asks the first time |

What it does: every message the owner sends is recorded, signed with a key in `~/.quinsy-design/hook.key`, in
`design/.owner/messages.jsonl`; `phase.py approve` and the owner waivers then accept only words found there. Direct edits of
`design/state.json` and `design/.owner/` are refused. After an edit in `design/` the model is told the next step; before it
ends a turn with a screen changed but not rendered and checked, the turn goes on with that step (once, never while it
waits for the owner). `python3 <skill folder>/tools/hook.py status` shows whether it is active. Hook formats change: if
a tool ignores the file, check its hook docs. A hook that fails lets the work go on; it never blocks the user.

## What the computer needs

- Python 3 with Pillow (`pip install -r requirements.txt`): measuring references, the conform check, the phase tool.
- Node.js (`npm install` in the skill folder, which installs the pinned `playwright`): rendering and probing every screen at
  1440, 760 and 390 px. The render tool finds a Chromium by itself (env `QUINSY_CHROME`, the Playwright default, the newest
  Playwright cache, system Chrome); if none is found run `npx playwright install chromium`.
- ffmpeg, only for video references.
- An agent model that can look at pictures: the method reads references and its own renders. Which model to pick for
  building and for the critic: `method/models.md`.
- Check the tools: `python3 -m unittest discover -s tests` (the probe tests need the Node install).
- In every new project, first `python3 tools/preflight.py run`: it checks Pillow, Node, Playwright and a launchable
  browser and asks each agent to prove it can see (`method/models.md`). Nothing else starts before it passes.

## First run

Ask for what you need, for example `/quinsy-design landing page, pricing and dashboard for <product>`. The
skill first asks you for 3 to 5 pictures of how the product should feel and 1 or 2 it should not look like.
In a terminal, put them in `design/refs/` first and say so. Everything it makes goes into `design/` in your
project. `examples/` shows two finished runs.

## Licence

MIT, see `LICENSE.txt`: use, change and pass it on freely, also commercially.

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

## What the computer needs

- Python 3 with Pillow (`pip install pillow`): measuring and cutting references.
- Node.js with Playwright and its Chromium (`npm install playwright && npx playwright install chromium`):
  rendering every screen at 1440, 760 and 390 px.
- ffmpeg, only for video references.
- An agent model that can look at pictures: the method reads references and its own renders. Which model to
  pick in each tool, for building and for the critic: `method/models.md`.

## First run

Ask for what you need, for example `/quinsy-design landing page, pricing and dashboard for <product>`. The
skill first asks you for 3 to 5 pictures of how the product should feel and 1 or 2 it should not look like.
In a terminal, put them in `design/refs/` first and say so. Everything it makes goes into `design/` in your
project. `examples/` shows two finished runs.

## Licence

MIT, see `LICENSE.txt`: use, change and pass it on freely, also commercially.

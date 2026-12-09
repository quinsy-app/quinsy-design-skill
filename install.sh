#!/usr/bin/env bash
# Install this skill folder for one agent tool. See INSTALL.md. Never deletes: --force moves an old copy aside.
set -euo pipefail

usage() {
  echo "usage: ./install.sh <claude|cursor|vscode|antigravity|hermes|codex|gemini|agents> [--user | --project <folder>] [--force]" >&2
  exit 2
}

[ $# -ge 1 ] || usage
tool="$1"; shift
scope="project"; project="."; force="no"
while [ $# -gt 0 ]; do
  case "$1" in
    --user) scope="user" ;;
    --project) [ $# -ge 2 ] || usage; scope="project"; project="$2"; shift ;;
    --force) force="yes" ;;
    *) usage ;;
  esac
  shift
done

case "$tool:$scope" in
  claude:project) rel=".claude/skills" ;;          claude:user) rel=".claude/skills" ;;
  cursor:project) rel=".cursor/skills" ;;          cursor:user) rel=".cursor/skills" ;;
  vscode:project) rel=".github/skills" ;;          vscode:user) rel=".copilot/skills" ;;
  antigravity:project) rel=".agents/skills" ;;     antigravity:user) rel=".gemini/config/skills" ;;
  hermes:project) rel=".hermes/skills" ;;          hermes:user) rel=".hermes/skills" ;;
  codex:project) rel=".agents/skills" ;;           codex:user) rel=".agents/skills" ;;
  gemini:project) rel=".gemini/skills" ;;          gemini:user) rel=".gemini/skills" ;;
  agents:project) rel=".agents/skills" ;;          agents:user) rel=".agents/skills" ;;
  *) usage ;;
esac

if [ "$scope" = "user" ]; then base="$HOME"; else base="$(cd "$project" && pwd)"; fi
src="$(cd "$(dirname "$0")" && pwd)"
dest="$base/$rel/quinsy-design"

if [ "$src" = "$dest" ]; then echo "already installed here: $dest"; exit 0; fi
if [ -e "$dest" ]; then
  if [ "$force" != "yes" ]; then
    echo "$dest exists; nothing changed (pass --force to move it aside and install this copy)" >&2
    exit 1
  fi
  backup="$(dirname "$base/$rel")/quinsy-design.bak-$(date +%Y%m%d-%H%M%S)"  # outside the skills folder: no second skill
  mv "$dest" "$backup"
  echo "moved the old copy to $backup"
fi
mkdir -p "$dest"
(cd "$src" && tar cf - --exclude=.git .) | (cd "$dest" && tar xf -)  # a git clone keeps its .git out of the skill
echo "installed quinsy-design to $dest"
if [ "$tool" = "hermes" ] && [ "$scope" = "project" ]; then
  echo "Hermes reads project skills only after: cd \"$base\" && hermes skills trust"
fi
echo "call it with /quinsy-design (Codex: \$quinsy-design)"

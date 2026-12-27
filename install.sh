#!/bin/sh
# Install Stormbreaker into every agent skills directory on this machine.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
for d in "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.cursor/skills" "$HOME/.config/opencode/skills" "$HOME/.agents/skills"; do
  mkdir -p "$d/stormbreaker"
  cp "$SRC/SKILL.md" "$SRC/skill.yaml" "$d/stormbreaker/"
  cp -r "$SRC/references" "$SRC/scripts" "$d/stormbreaker/"
  echo "installed: $d/stormbreaker"
done

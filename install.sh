#!/bin/sh
# Install Stormbreaker into the agent skills directories already on this
# machine. Use --all to create every common directory instead.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
if [ ! -f "$SRC/SKILL.md" ]; then
  echo "error: SKILL.md not found next to install.sh." >&2
  echo "Clone the repository first, then run ./install.sh from the clone." >&2
  exit 1
fi
ALL=0
case "${1:-}" in
  --all) ALL=1 ;;
  --help|-h)
    echo "usage: ./install.sh [--all]"
    echo "  default: install into agent skills directories that already exist"
    echo "           (falls back to ~/.agents/skills when none exist)"
    echo "  --all:   create and install into every common agent directory"
    exit 0 ;;
  "") ;;
  *) echo "error: unknown option: $1 (try --help)" >&2; exit 1 ;;
esac
DIRS="$HOME/.claude/skills $HOME/.codex/skills $HOME/.cursor/skills $HOME/.config/opencode/skills $HOME/.agents/skills"
INSTALLED=0
for d in $DIRS; do
  # An agent counts as present when its config directory exists.
  parent="$(dirname "$d")"
  if [ "$ALL" -eq 0 ] && [ ! -d "$parent" ]; then
    continue
  fi
  mkdir -p "$d/stormbreaker"
  cp "$SRC/SKILL.md" "$SRC/skill.yaml" "$d/stormbreaker/"
  cp -r "$SRC/references" "$SRC/scripts" "$d/stormbreaker/"
  if [ ! -f "$d/stormbreaker/SKILL.md" ]; then
    echo "error: install verification failed for $d/stormbreaker" >&2
    exit 1
  fi
  echo "installed: $d/stormbreaker"
  INSTALLED=$((INSTALLED + 1))
done
if [ "$INSTALLED" -eq 0 ]; then
  d="$HOME/.agents/skills"
  mkdir -p "$d/stormbreaker"
  cp "$SRC/SKILL.md" "$SRC/skill.yaml" "$d/stormbreaker/"
  cp -r "$SRC/references" "$SRC/scripts" "$d/stormbreaker/"
  echo "installed: $d/stormbreaker (no existing agent directory found)"
fi
echo "Next: prompt your agent to use the stormbreaker skill on an artifact you own."

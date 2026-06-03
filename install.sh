#!/bin/bash
# Install author skills into a project

set -e

PROJECT_DIR="${1:-.}"
SKILLS_DST="$PROJECT_DIR/.claude/skills"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -d "$PROJECT_DIR" ]; then
  echo "error: directory not found: $PROJECT_DIR"
  exit 1
fi

mkdir -p "$SKILLS_DST"

for skill_dir in "$SCRIPT_DIR/skills"/*/; do
  skill_name="$(basename "$skill_dir")"
  cp -r "$skill_dir" "$SKILLS_DST/"
  echo "✓ $skill_name"
done

echo ""
echo "Installed to $SKILLS_DST"
echo "Run /dev-flow to start."

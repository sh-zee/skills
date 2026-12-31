#!/usr/bin/env bash
#
# Link every skill in global/ into ~/.claude/skills, where Claude Code looks
# for it. Safe to run again. It never replaces a real file or folder.
#
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"

mkdir -p "$SKILLS_DIR"
for skill in "$REPO_DIR"/global/*/; do
	skill="${skill%/}"
	target="$SKILLS_DIR/$(basename "$skill")"
	if [ -e "$target" ] && [ ! -L "$target" ]; then
		echo "skipped: $target exists and isn't a link" >&2
		continue
	fi
	ln -sfn "$skill" "$target"
	echo "linked:  $target"
done

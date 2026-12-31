#!/usr/bin/env bash
#
# Link every skill in this repo to where Claude Code looks for it.
# Safe to run again. It never replaces a real file or folder.
#
#   global/    -> ~/.claude/skills
#   open-aiq/  -> $AIQ_DIR/.claude/skills
#
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AIQ_DIR="${AIQ_DIR:-$HOME/Documents/dev/open-source/aiq}"

link_all() {
	local source_dir="$1" target_dir="$2" skill target
	mkdir -p "$target_dir"
	for skill in "$source_dir"/*/; do
		skill="${skill%/}"
		target="$target_dir/$(basename "$skill")"
		if [ -e "$target" ] && [ ! -L "$target" ]; then
			echo "skipped: $target exists and isn't a link" >&2
			continue
		fi
		ln -sfn "$skill" "$target"
		echo "linked:  $target"
	done
}

link_all "$REPO_DIR/global" "$HOME/.claude/skills"

if [ -d "$AIQ_DIR" ]; then
	link_all "$REPO_DIR/open-aiq" "$AIQ_DIR/.claude/skills"
else
	echo "skipped: no Open AIQ workspace at $AIQ_DIR" >&2
fi

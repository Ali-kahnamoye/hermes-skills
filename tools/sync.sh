#!/usr/bin/env bash
# Refresh this archive from the live Hermes skills directory, then rebuild the docs.
#
#   ./tools/sync.sh
#   HERMES_SKILLS=/path/to/skills ./tools/sync.sh
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ -n "${HERMES_SKILLS:-}" ]; then
  src="$HERMES_SKILLS"
elif [ -n "${LOCALAPPDATA:-}" ] && [ -d "$HOME/AppData/Local/hermes/skills" ]; then
  src="$HOME/AppData/Local/hermes/skills"
else
  src="$HOME/.hermes/skills"
fi

[ -d "$src" ] || { echo "error: source skills dir not found: $src" >&2; exit 1; }

echo "source: $src"
echo "target: $here/skills"

rm -rf "$here/skills"
mkdir -p "$here/skills"
find "$src" -mindepth 1 -maxdepth 1 ! -name '.hub' ! -name '.*' -exec cp -a {} "$here/skills/" \;
find "$here/skills" -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
find "$here/skills" -type f \( -name '*.pyc' -o -name 'Thumbs.db' -o -name '.DS_Store' \) -delete

python3 "$here/tools/build_index.py" "$here"
echo "done. review with 'git status' and commit."

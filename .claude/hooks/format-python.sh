#!/usr/bin/env bash
# PostToolUse: format and lint the Python file Claude just edited.
set -euo pipefail

file=$(jq -r '.tool_input.file_path // empty')
[[ "$file" == "$CLAUDE_PROJECT_DIR"/*.py && -f "$file" ]] || exit 0

cd "$CLAUDE_PROJECT_DIR"
export UV_FROZEN=1 # never rewrite uv.lock from a hook

# F401 is left to the Stop gate: an import is often added one edit before its first use.
status=0
uv run ruff check --fix --ignore F401 --force-exclude "$file" >&2 || status=2
uv run ruff format --force-exclude "$file" >&2 || status=2
exit "$status" # exit 2 shows stderr to Claude

#!/usr/bin/env bash
# Stop: block completion until the backend checks pass, when Python files changed.
set -euo pipefail

# Already continuing because of this hook: let Claude stop instead of looping.
[[ "$(jq -r '.stop_hook_active // false')" == "true" ]] && exit 0

cd "$CLAUDE_PROJECT_DIR"
changed=$(git status --porcelain --untracked-files=all -- '*.py' pyproject.toml uv.lock)
[[ -n "$changed" ]] || exit 0

export UV_FROZEN=1 # never rewrite uv.lock from a hook
make check-backend >&2 || exit 2 # exit 2 feeds stderr back to Claude

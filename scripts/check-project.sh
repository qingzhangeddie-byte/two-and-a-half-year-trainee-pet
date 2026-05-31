#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

for PYTHON in \
  "${CODEX_PYTHON:-}" \
  "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" \
  python3 \
  python
do
  if [[ -n "$PYTHON" ]] && command -v "$PYTHON" >/dev/null 2>&1; then
    "$PYTHON" "$ROOT_DIR/scripts/check-project.py"
    exit 0
  fi
done

echo "No Python runtime found" >&2
exit 1

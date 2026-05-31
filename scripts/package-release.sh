#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="$(tr -d '[:space:]' < "$ROOT_DIR/VERSION")"
NAME="two-and-a-half-year-trainee-pet"
DIST_DIR="$ROOT_DIR/dist"
ARCHIVE="$DIST_DIR/$NAME-v$VERSION.zip"

mkdir -p "$DIST_DIR"
rm -f "$ARCHIVE"

(
  cd "$ROOT_DIR"
  zip -r "$ARCHIVE" . \
    -x ".git/*" \
    -x "dist/*" \
    -x "__pycache__/*" \
    -x "*.pyc" \
    -x "*.tmp" \
    -x "*.log" \
    -x ".DS_Store"
)

echo "Wrote $ARCHIVE"

#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PET_ID="two-and-a-half-year-trainee"
SOURCE_DIR="$ROOT_DIR/pets/$PET_ID"
TARGET_DIR="${CODEX_HOME:-$HOME/.codex}/pets/$PET_ID"
CONFIG_FILE="${CODEX_HOME:-$HOME/.codex}/config.toml"

mkdir -p "$(dirname "$TARGET_DIR")"
rm -rf "$TARGET_DIR"
cp -R "$SOURCE_DIR" "$TARGET_DIR"

if [[ "${1:-}" == "--select" ]]; then
  if [[ -f "$CONFIG_FILE" ]]; then
    if grep -q 'selected-avatar-id = ' "$CONFIG_FILE"; then
      perl -0pi -e 's/selected-avatar-id = "custom:[^"]+"/selected-avatar-id = "custom:two-and-a-half-year-trainee"/' "$CONFIG_FILE"
    else
      printf '\nselected-avatar-id = "custom:two-and-a-half-year-trainee"\n' >> "$CONFIG_FILE"
    fi
  else
    mkdir -p "$(dirname "$CONFIG_FILE")"
    printf 'selected-avatar-id = "custom:two-and-a-half-year-trainee"\n' > "$CONFIG_FILE"
  fi
fi

echo "Installed $PET_ID to $TARGET_DIR"
if [[ "${1:-}" == "--select" ]]; then
  echo "Selected custom:$PET_ID in $CONFIG_FILE"
else
  echo "To select it, set selected-avatar-id = \"custom:$PET_ID\" in $CONFIG_FILE"
fi

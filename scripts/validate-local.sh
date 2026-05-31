#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPRITESHEET="$ROOT_DIR/pets/two-and-a-half-year-trainee/spritesheet.webp"

VALIDATOR="${CODEX_HOME:-$HOME/.codex}/skills/hatch-pet/scripts/validate_atlas.py"

if [[ -f "$VALIDATOR" ]]; then
  for PYTHON in \
    "${CODEX_PYTHON:-}" \
    "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" \
    python3
  do
    if [[ -n "$PYTHON" ]] && command -v "$PYTHON" >/dev/null 2>&1; then
      "$PYTHON" "$VALIDATOR" "$SPRITESHEET" && exit 0
    fi
  done
fi

python3 - "$SPRITESHEET" <<'PY'
import sys
from pathlib import Path

try:
    from PIL import Image
except Exception as exc:
    raise SystemExit(
        "Pillow is required for fallback validation. Install pillow or run inside a Codex environment with hatch-pet validation. "
        f"Original error: {exc}"
    )

path = Path(sys.argv[1])
with Image.open(path) as image:
    ok = image.size == (1536, 1872) and image.mode == "RGBA"
    print({
        "ok": ok,
        "file": str(path),
        "format": image.format,
        "mode": image.mode,
        "width": image.width,
        "height": image.height,
    })
    raise SystemExit(0 if ok else 1)
PY

#!/usr/bin/env python3
"""Repository-level validation for CI and releases."""

from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

try:
    from PIL import Image
except Exception as exc:  # pragma: no cover - exercised by CI environment setup.
    raise SystemExit(f"Pillow is required: {exc}")


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_VERSION = "0.1.1"
PET_ID = "two-and-a-half-year-trainee"
SPRITESHEET = ROOT / "pets" / PET_ID / "spritesheet.webp"
PROJECT_JSON = ROOT / "project.json"
PET_JSON = ROOT / "pets" / PET_ID / "pet.json"
TEXT_FILES = [
    "README.md",
    "README.zh-CN.md",
    "NOTICE.md",
    "CHANGELOG.md",
    "docs/asset-spec.md",
    "docs/release-checklist.md",
    "docs/states.md",
    "project.json",
    f"pets/{PET_ID}/pet.json",
]
FORBIDDEN_PATTERNS = [
    r"/Users/",
    r"kun-basketball",
    r"kun-computer-worker",
    r"ikun",
    r"鸡你",
    r"只因",
]
REQUIRED_KEYWORDS = [
    "两年半练习生",
    "唱跳 Rap",
    "唱跳rap",
    "篮球",
    "Codex pet",
    "pixel pet",
    "two-and-a-half-year trainee",
    "rap dance",
    "basketball dance",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check_versions() -> None:
    root_version = read(ROOT / "VERSION").strip()
    package_version = read(ROOT / "pets" / PET_ID / "VERSION").strip()
    project = json.loads(read(PROJECT_JSON))
    if root_version != EXPECTED_VERSION:
        fail(f"VERSION is {root_version}, expected {EXPECTED_VERSION}")
    if package_version != EXPECTED_VERSION:
        fail(f"package VERSION is {package_version}, expected {EXPECTED_VERSION}")
    if project["version"] != EXPECTED_VERSION:
        fail(f"project.json version is {project['version']}, expected {EXPECTED_VERSION}")
    if f"## {EXPECTED_VERSION} -" not in read(ROOT / "CHANGELOG.md"):
        fail("CHANGELOG.md is missing the current version entry")


def check_json() -> None:
    project = json.loads(read(PROJECT_JSON))
    pet = json.loads(read(PET_JSON))
    if project["petId"] != PET_ID:
        fail("project.json petId mismatch")
    if pet["id"] != PET_ID:
        fail("pet.json id mismatch")
    if pet["spritesheetPath"] != "spritesheet.webp":
        fail("pet.json spritesheetPath must be spritesheet.webp")
    for keyword in REQUIRED_KEYWORDS:
        if keyword not in project.get("keywords", []):
            fail(f"project.json keywords missing {keyword!r}")


def check_spritesheet() -> None:
    with Image.open(SPRITESHEET) as image:
        if image.format != "WEBP":
            fail(f"spritesheet format is {image.format}, expected WEBP")
        if image.mode != "RGBA":
            fail(f"spritesheet mode is {image.mode}, expected RGBA")
        if image.size != (1536, 1872):
            fail(f"spritesheet size is {image.size}, expected 1536x1872")

        rgba = image.convert("RGBA").tobytes()
        for index in range(0, len(rgba), 4):
            r, g, b, a = rgba[index : index + 4]
            if a == 0 and (r or g or b):
                fail("spritesheet contains RGB residue in fully transparent pixels")


def check_text_hygiene() -> None:
    for rel in TEXT_FILES:
        text = read(ROOT / rel)
        for pattern in FORBIDDEN_PATTERNS:
            if re.search(pattern, text, flags=re.IGNORECASE):
                fail(f"{rel} contains forbidden pattern {pattern!r}")
    combined = "\n".join(read(ROOT / rel) for rel in ["README.md", "README.zh-CN.md"])
    for keyword in REQUIRED_KEYWORDS:
        if keyword not in combined:
            fail(f"README keywords missing {keyword!r}")


def check_release_archive_if_present() -> None:
    archive = ROOT / "dist" / f"two-and-a-half-year-trainee-pet-v{EXPECTED_VERSION}.zip"
    if not archive.exists():
        return
    with zipfile.ZipFile(archive) as zf:
        names = set(zf.namelist())
        forbidden_prefixes = (".git/", "dist/",)
        for name in names:
            if name.startswith(forbidden_prefixes):
                fail(f"release archive contains forbidden path {name}")
        for required in [
            "README.md",
            "VERSION",
            f"pets/{PET_ID}/pet.json",
            f"pets/{PET_ID}/spritesheet.webp",
        ]:
            if required not in names:
                fail(f"release archive missing {required}")


def main() -> None:
    check_versions()
    check_json()
    check_spritesheet()
    check_text_hygiene()
    check_release_archive_if_present()
    print("project check passed")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Create GitHub-friendly preview GIFs on a light checkerboard background."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageSequence


PREVIEWS = {
    "idle.gif": "preview-idle.gif",
    "running.gif": "preview-work.gif",
    "waving.gif": "preview-hover.gif",
    "waiting.gif": "preview-waiting.gif",
}


def checkerboard(size: tuple[int, int], cell: int = 16) -> Image.Image:
    image = Image.new("RGBA", size, "#ffffff")
    pixels = image.load()
    for y in range(size[1]):
        for x in range(size[0]):
            if ((x // cell) + (y // cell)) % 2:
                pixels[x, y] = (238, 238, 238, 255)
            else:
                pixels[x, y] = (250, 250, 250, 255)
    return image


def composite_gif(source: Path, target: Path, scale: int = 2) -> None:
    with Image.open(source) as gif:
        frames: list[Image.Image] = []
        durations: list[int] = []
        for frame in ImageSequence.Iterator(gif):
            rgba = frame.convert("RGBA")
            if scale != 1:
                rgba = rgba.resize((rgba.width * scale, rgba.height * scale), Image.Resampling.NEAREST)
            bg = checkerboard(rgba.size)
            bg.alpha_composite(rgba)
            frames.append(bg.convert("P", palette=Image.Palette.ADAPTIVE))
            durations.append(frame.info.get("duration", gif.info.get("duration", 140)))

    target.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        target,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=False,
        disposal=2,
    )


def make_showcase(output_dir: Path) -> None:
    sources = [
        output_dir / "preview-idle.gif",
        output_dir / "preview-hover.gif",
        output_dir / "preview-waiting.gif",
    ]
    opened = [Image.open(path) for path in sources]
    frame_sets = [[frame.convert("RGBA") for frame in ImageSequence.Iterator(gif)] for gif in opened]
    durations = [gif.info.get("duration", 140) for gif in opened]

    width = sum(frames[0].width for frames in frame_sets)
    height = max(frames[0].height for frames in frame_sets)
    total = max(len(frames) for frames in frame_sets)
    combined: list[Image.Image] = []

    for index in range(total):
        canvas = checkerboard((width, height))
        x = 0
        for frames in frame_sets:
            frame = frames[index % len(frames)]
            y = height - frame.height
            canvas.alpha_composite(frame, (x, y))
            x += frame.width
        combined.append(canvas.convert("P", palette=Image.Palette.ADAPTIVE))

    for gif in opened:
        gif.close()

    combined[0].save(
        output_dir / "preview-showcase.gif",
        save_all=True,
        append_images=combined[1:],
        duration=min(durations),
        loop=0,
        optimize=False,
        disposal=2,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-preview-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()

    for source_name, target_name in PREVIEWS.items():
        composite_gif(args.source_preview_dir / source_name, args.output_dir / target_name)
    make_showcase(args.output_dir)


if __name__ == "__main__":
    main()

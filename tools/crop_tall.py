#!/usr/bin/env python3
"""Cut reference images into pieces a vision model can read sharply. Needs Pillow.

Usage: python3 crop_tall.py <outdir> <image> [<image> ...] [--quadrants] [--width N]

A tall image (a full-page screenshot, taller than 1.5 times its width) becomes slices of about one screen
each, top to bottom, with a 10 % overlap so nothing is lost at a cut: <name>-s01.png, <name>-s02.png ...
--quadrants also writes the four quarters of every image or slice (<name>-q1.png ... q4, reading order) for
the zoom passes of the board read. Pieces wider than --width (default 1600) are scaled down, never up.
Uniform borders (black or white bars) are trimmed first. Prints one line per piece written.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageOps


def trim(im: Image.Image, tolerance: int = 18) -> Image.Image:
    bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > tolerance else 0).getbbox()
    return im.crop(box) if box and (box[2] - box[0]) * (box[3] - box[1]) > 0.3 * im.width * im.height else im


def slices(im: Image.Image) -> list:
    w, h = im.size
    if h <= 1.5 * w:
        return [im]
    step_h = max(w * 3 // 4, 600)  # about one screen of a desktop screenshot
    overlap = step_h // 10
    out, top = [], 0
    while top < h:
        bottom = min(h, top + step_h)
        out.append(im.crop((0, top, w, bottom)))
        if bottom == h:
            break
        top = bottom - overlap
    return out


def quadrants(im: Image.Image) -> list:
    w, h = im.size
    return [im.crop(box) for box in ((0, 0, w // 2, h // 2), (w // 2, 0, w, h // 2),
                                     (0, h // 2, w // 2, h), (w // 2, h // 2, w, h))]


def fit(im: Image.Image, width: int) -> Image.Image:
    return im if im.width <= width else im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


def main(argv: list) -> int:
    quads = "--quadrants" in argv
    width = 1600
    if "--width" in argv:
        width = int(argv[argv.index("--width") + 1])
        argv = argv[:argv.index("--width")] + argv[argv.index("--width") + 2:]
    args = [a for a in argv if a != "--quadrants"]
    if len(args) < 2:
        print(__doc__)
        return 2
    out = Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    for name in args[1:]:
        src = Path(name)
        im = trim(ImageOps.exif_transpose(Image.open(src)).convert("RGB"))
        parts = slices(im)
        if len(parts) == 1 and not quads:
            print(f"{src}: not tall, nothing to cut (use --quadrants for zoom passes)")
        for i, part in enumerate(parts, 1):
            stem = src.stem if len(parts) == 1 else f"{src.stem}-s{i:02d}"
            if len(parts) > 1:
                fit(part, width).save(out / f"{stem}.png")
                print(out / f"{stem}.png")
            if quads:
                for q, piece in enumerate(quadrants(part), 1):
                    fit(piece, width).save(out / f"{stem}-q{q}.png")
                    print(out / f"{stem}-q{q}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

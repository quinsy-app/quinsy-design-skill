#!/usr/bin/env python3
"""Measure reference images: palette with shares, void share, symmetry, saturation, key. Needs Pillow.

Usage: python3 measure_refs.py [--k N] <image> [<image> ...]  -> JSON on stdout

Before measuring, uniform borders (the black or white bars of a screen recording or a screenshot) are cut off,
and a tall image (taller than twice its width, a full-page screenshot) is measured in square-ish slices; the
result then lists each slice and the whole. Accent candidates are picked before quantising, so a small bright
accent is not averaged into a neighbouring brown.
"""
from __future__ import annotations

import colorsys
import json
import sys

from PIL import Image, ImageChops, ImageFilter, ImageOps


def _px(img: Image.Image) -> list:
    """The pixels as a list (Pillow 12 renamed getdata)."""
    getter = getattr(img, "get_flattened_data", None) or img.getdata
    return list(getter())


def trim_borders(im: Image.Image, tolerance: int = 18) -> Image.Image:
    """Cut uniform bars on all four sides (colour of the top-left pixel)."""
    bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > tolerance else 0)
    box = diff.getbbox()
    if not box:
        return im
    w, h = im.size
    cut = (box[2] - box[0]) * (box[3] - box[1])
    return im.crop(box) if cut > 0.3 * w * h else im


def accent_candidates(im: Image.Image, limit: int = 3) -> list:
    """The most saturated colours that cover at least 0.3% of the image, measured before quantising."""
    small = im.copy()
    small.thumbnail((160, 160))
    counts = {}
    for r, g, b in _px(small):
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if s < 0.45 or l < 0.15 or l > 0.85:      # near-white creams read as saturated in HLS; they are the field, not an accent
            continue
        key = (round(h * 24) % 24, round(l * 4))
        entry = counts.setdefault(key, [0, 0, 0, 0])
        entry[0] += 1
        entry[1] += r
        entry[2] += g
        entry[3] += b
    total = small.size[0] * small.size[1]
    found = []
    for n, r, g, b in sorted(counts.values(), reverse=True):
        if n / total < 0.003:
            break
        found.append({"hex": f"#{r // n:02x}{g // n:02x}{b // n:02x}", "share": round(n / total, 3)})
        if len(found) == limit:
            break
    return found


def measure_one(im: Image.Image, k: int) -> dict:
    im = im.copy()
    im.thumbnail((480, 480))
    w, h = im.size
    q = im.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: k * 3]
    total = w * h
    palette = []
    for n, idx in sorted(q.getcolors(), reverse=True):
        r, g, b = pal[idx * 3: idx * 3 + 3]
        _, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        palette.append({"hex": f"#{r:02x}{g:02x}{b:02x}", "share": round(n / total, 3),
                        "lightness": round(light, 2), "saturation": round(sat, 2)})
    px = _px(im)
    # HLS saturation, ignoring near-black and near-white pixels (HSV calls a near-black red fully saturated)
    sats = [colorsys.rgb_to_hls(*(c / 255 for c in p))[2] for p in px
            if 0.08 < (0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]) / 255 < 0.95]
    lum = [0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2] for p in px]
    mean_l = sum(lum) / len(lum)
    edges = im.convert("L").filter(ImageFilter.FIND_EDGES)
    cells = quiet = 0
    step = max(8, min(w, h) // 30)
    for y in range(0, h - step + 1, step):
        for x in range(0, w - step + 1, step):
            cells += 1
            if max(_px(edges.crop((x, y, x + step, y + step)))) < 24:
                quiet += 1
    grey = im.convert("L")
    mirror = ImageOps.mirror(grey)
    diff = sum(abs(a - b) for a, b in zip(_px(grey), _px(mirror))) / (255 * w * h)
    return {"size": [w, h], "palette": palette,
            "mean_saturation": round(sum(sats) / len(sats), 2) if sats else 0.0,
            "mean_luminance": round(mean_l / 255, 2),
            "key": "dark" if mean_l < 100 else "light" if mean_l > 170 else "mid",
            "void_share": round(quiet / max(cells, 1), 2),
            "left_right_symmetry": round(1 - diff, 2),
            "accent_candidates": accent_candidates(im)}


def measure(path: str, k: int = 6) -> dict:
    original = Image.open(path).convert("RGB")
    im = trim_borders(original)
    result = {"file": path, "trimmed": im.size != original.size}
    result.update(measure_one(im, k))
    w, h = im.size
    if h > 2 * w:
        result["slices"] = [measure_one(im.crop((0, y, w, min(h, y + w))), k) for y in range(0, h, w)]
    return result


def main(argv: list) -> int:
    k = 6
    if "--k" in argv:
        i = argv.index("--k")
        k = int(argv[i + 1])
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 2
    print(json.dumps([measure(p, k) for p in argv], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

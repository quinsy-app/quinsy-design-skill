#!/usr/bin/env python3
"""Render a page at 1440, 760 and 390 px and probe the live DOM (replaces the render-only v0.1 script).

Usage: python3 render.py <page.html> <outdir> [--action "<css selector>"] [--min-px 11] [--motion]

Writes <outdir>/<name>-<width>.png (full page) and <outdir>/<name>-probe.json (horizontal scroll, text under the
floor, contrast, tap targets, reduced-motion rule, first-viewport action, render integrity: files that did not load,
CSS variables never defined, a main font that did not load). Finds a browser itself: QUINSY_CHROME,
the Playwright default, the newest Playwright cache Chromium, then system Chrome. Needs: npm install (see package.json).
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv):
    args = list(argv)
    if len(args) < 2:
        print(__doc__)
        return 2
    opts = {"minPx": 11, "action": None, "motion": False}
    if "--motion" in args:
        args.remove("--motion")
        opts["motion"] = True
    for flag, key, cast in (("--action", "action", str), ("--min-px", "minPx", float)):
        if flag in args:
            i = args.index(flag)
            opts[key] = cast(args[i + 1])
            del args[i:i + 2]
    page, out = Path(args[0]).resolve(), Path(args[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["node", str(HERE / "probe.js"), str(page), str(out), json.dumps(opts)],
                       cwd=str(HERE.parent), capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr.strip() or r.stdout.strip())
        print("render failed: run `npm install` in the skill folder first")
        return 1
    probe = json.loads((out / f"{page.stem}-probe.json").read_text())
    for w, p in probe["widths"].items():
        flags = []
        if p["scrollWidth"] > p["innerWidth"]:
            flags.append(f"HORIZONTAL SCROLL ({p['scrollWidth']}px)")
        if p["smallText"]["count"]:
            flags.append(f"{p['smallText']['count']} text elements under {opts['minPx']}px")
        if p["lowContrast"]["count"]:
            flags.append(f"{p['lowContrast']['count']} low-contrast texts")
        i = p.get("integrity") or {}
        if i.get("failedRequests"):
            flags.append(f"BROKEN: {len(i['failedRequests'])} file(s) did not load ({i['failedRequests'][0]['url']})")
        if i.get("unresolvedCount"):
            flags.append(f"BROKEN: {i['unresolvedCount']} CSS variable(s) never defined ({', '.join(i['unresolvedVars'][:3])})")
        if i.get("dominantFontMissing"):
            flags.append(f"BROKEN: main font {i['dominantFont']!r} did not load (the page shows a fallback face)")
        print(f"{w}px: " + ("; ".join(flags) if flags else "clean"))
    print(f"rendered {page.name} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

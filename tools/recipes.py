#!/usr/bin/env python3
"""recipes.py: the composition deck (recipes/). A small model does not invent layouts well; it picks and adapts them well.

  list [--beat B] [--surface S]   one line per recipe: id, name, beats, surfaces, and the slop default it replaces
  show <id>                       print the recipe file (the RECIPE comment says what it needs and how to adapt it)
  sheet --out <file.html> [--ids r01,r05,...]   one page with the chosen (or all) recipes, each labelled, rendered with
                                  neutral defaults: python3 tools/render.py <file.html> design/renders, then LOOK at it

Recipes are starting compositions, never finished sections: every word, number and drawing is replaced from
design/world.md, every --variable is mapped to design/tokens.css, and the blend's signature devices are added.
A screen uses each recipe at most once (conform C15). The deck is generic on purpose; the blend makes it yours.
"""
import argparse
import re
import sys
from pathlib import Path

DECK = Path(__file__).resolve().parent.parent / "recipes"
FIELDS = ("id", "name", "beats", "surfaces", "break", "needs", "slop-twin", "adapt")


def parse(path):
    txt = Path(path).read_text(encoding="utf-8")
    m = re.search(r"<!--\s*RECIPE(.*?)-->", txt, re.S)
    meta, key = {}, None
    for line in (m.group(1) if m else "").splitlines():
        k = re.match(r"^([a-z-]+):\s*(.*)$", line)
        if k and k.group(1) in FIELDS:
            key = k.group(1)
            meta[key] = k.group(2).strip()
        elif key and line.strip():
            meta[key] += " " + line.strip()
    meta["file"] = Path(path).name
    meta["body"] = txt[m.end():].strip() if m else txt
    for k in ("beats", "surfaces"):
        meta[k] = [x.strip() for x in meta.get(k, "").split(",") if x.strip()]
    return meta


def deck():
    return [parse(p) for p in sorted(DECK.glob("r[0-9][0-9]-*.html"))]


def ids():
    return {r["id"] for r in deck()}


def problems():
    """Deck integrity, for the tests: every recipe complete, ids unique and matching the file and data-recipe."""
    out, seen = [], set()
    for r in deck():
        miss = [k for k in FIELDS if not r.get(k)]
        if miss:
            out.append(f"{r['file']}: RECIPE lacks {', '.join(miss)}")
        if r.get("id") in seen:
            out.append(f"{r['file']}: duplicate id {r['id']}")
        seen.add(r.get("id"))
        if not r["file"].startswith(str(r.get("id"))):
            out.append(f"{r['file']}: file name does not start with its id")
        if f'data-recipe="{r.get("id")}"' not in r["body"]:
            out.append(f"{r['file']}: the section lacks data-recipe=\"{r.get('id')}\"")
        if "data-beat=" not in r["body"]:
            out.append(f"{r['file']}: the section lacks data-beat")
    return out


def sheet(chosen=None):
    base = (DECK / "_base.css").read_text(encoding="utf-8")
    parts = []
    for r in deck():
        if chosen and r["id"] not in chosen:
            continue
        parts.append(f'<p class="recipe-label">{r["id"]} · {r["name"]} · beats: {", ".join(r["beats"])} · '
                     f'replaces: {r["slop-twin"]}</p>\n{r["body"]}')
    return ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" "
            "content=\"width=device-width, initial-scale=1\"><title>recipe sheet</title><style>" + base +
            "</style></head><body>\n" + "\n".join(parts) + "\n</body></html>\n")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    ls = sub.add_parser("list")
    ls.add_argument("--beat")
    ls.add_argument("--surface")
    sh = sub.add_parser("show")
    sh.add_argument("id")
    st = sub.add_parser("sheet")
    st.add_argument("--out", required=True)
    st.add_argument("--ids")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        for r in deck():
            if (a.beat and a.beat not in r["beats"]) or (a.surface and a.surface not in r["surfaces"]):
                continue
            print(f"{r['id']}  {r['name']:<22} beats: {', '.join(r['beats']):<22} surfaces: {', '.join(r['surfaces']):<26} "
                  f"replaces: {r['slop-twin']}")
        return 0
    if a.cmd == "show":
        for r in deck():
            if r["id"] == a.id:
                print((DECK / r["file"]).read_text(encoding="utf-8"))
                return 0
        print(f"no recipe {a.id}; python3 tools/recipes.py list")
        return 2
    chosen = {x.strip() for x in a.ids.split(",")} if a.ids else None
    if chosen and chosen - ids():
        print("unknown recipe id(s): " + ", ".join(sorted(chosen - ids())))
        return 2
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sheet(chosen), encoding="utf-8")
    print(f"wrote {out} ({len(chosen) if chosen else len(deck())} recipes). Render: python3 tools/render.py {out} design/renders")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

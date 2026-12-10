#!/usr/bin/env python3
"""codify.py: turn the blend into two machine-readable files the rest of the pipeline can check.

  design/blend/target-vector.json   persona axes (0-100), numeric targets measured from the user's references, sources
  design/blend/attributes.json      palette, accent ceiling, void floors, contrast, type, motion, touch, states, waivers

Commands
  init     --measure design/refs/measure.json [--skeleton N] [--out design/blend]
           numeric targets are measured (skeleton reference weighs 60, the rest 40); everything the agent must still
           decide is written as null and listed under "needs"
  tokens   --from <tokens.css|page.html> [--out design/blend]
           retrofit an existing project: palette from every custom property that holds a colour
  motion   [--dir design/blend]   compile persona tempo into the motion budget (see method/persona.md)
  validate [--dir design/blend]   exit 0 only when nothing is left unset and every value is in range
Names are the skill's own; they are not a copy of any other tool's schema.
"""
import argparse
import json
import re
import sys
from pathlib import Path

AXES = ["tempo", "expression", "formality", "warmth", "structure", "assertion", "modality", "depth"]
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def norm_hex(h):
    h = h.strip().lower()
    if re.fullmatch(r"#[0-9a-f]{3}", h):
        h = "#" + "".join(c * 2 for c in h[1:])
    return h


def load(p):
    return json.loads(Path(p).read_text())


def save(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def wmean(values, weights):
    pairs = [(v, w) for v, w in zip(values, weights) if v is not None]
    tw = sum(w for _, w in pairs)
    return round(sum(v * w for v, w in pairs) / tw, 3) if tw else None


def compile_motion(persona):
    """tempo 0 -> slow (reveal 1600 ms), 100 -> quick (250 ms); the persona.md mapping made executable."""
    t = persona.get("tempo")
    if t is None:
        return None
    reveal = round(1600 - 13.5 * t)
    return {
        "revealMs": reveal,
        "microMs": max(120, round(reveal * 0.3)),
        "cappedStaggerMs": round(max(40, 120 - 0.8 * t)),
        "revealAllFallbackMs": 1500,
        "oneRevealPerViewport": t < 50,
        "maxMs": max(reveal, 400),
        "derived": "persona.tempo",
    }


def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def blank_attributes():
    return {
        "palette": {},
        "accent": {"hex": None, "shareCeiling": None, "rule": None},
        "void": {"floors": {}},
        "contrast": {"min": 4.5, "large": 3.0},
        "type": {"families": [], "minPx": 11},
        "motion": None,
        "touch": {"minPx": 44},
        "states": {},
        "primaryAction": {},
        "waivers": [],
        "derived": [],
    }


def cmd_init(a):
    m = load(a.measure)
    out = Path(a.out)
    sk = a.skeleton if a.skeleton is not None else 0
    if a.intruder is not None:                      # skeleton 60, intruder 40, donors 0 (method/blend.md)
        weights = [60 if i == sk else 40 if i == a.intruder else 0 for i in range(len(m))]
    else:                                           # no intruder named: skeleton 60, the rest share 40
        weights = [60 if i == sk else 40 / max(1, len(m) - 1) for i in range(len(m))]
    tv = {
        "persona": {k: None for k in AXES},
        "numeric": {
            "mean_saturation": wmean([x.get("mean_saturation") for x in m], weights),
            "symmetry": wmean([x.get("left_right_symmetry") for x in m], weights),
            "void_share": wmean([x.get("void_share") for x in m], weights),
        },
        "tolerance": {"mean_saturation": 0.15, "symmetry": 0.2, "void_share": 0.2},
        "sources": [{"file": x["file"], "weight": round(w, 2)} for x, w in zip(m, weights)],
        "surface_overrides": {},
    }
    at = blank_attributes()
    at["accent"]["candidates"] = [{"hex": c["hex"], "share": c["share"], "from": x["file"]}
                                  for x in m for c in x.get("accent_candidates", [])][:6]
    save(out / "target-vector.json", tv)
    save(out / "attributes.json", at)
    print(f"wrote {out}/target-vector.json and attributes.json; fill the nulls, then run: codify.py validate")
    return 0


def cmd_tokens(a):
    src = Path(a.from_).read_text()
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    # every custom property that holds a colour, in any block (:root, themes, components); literals stay drift
    pal = {name: norm_hex(val) for name, val in re.findall(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", src)}
    out = Path(a.out)
    at_path = out / "attributes.json"
    at = load(at_path) if at_path.exists() else blank_attributes()
    at["palette"] = pal
    at["derived"] = sorted(set(at.get("derived", []) + ["palette from " + str(a.from_)]))
    save(at_path, at)
    print(f"{len(pal)} palette colours from {a.from_} -> {at_path}")
    return 0


def cmd_motion(a):
    d = Path(a.dir)
    tv, at = load(d / "target-vector.json"), load(d / "attributes.json")
    m = compile_motion(tv["persona"])
    if not m:
        print("persona.tempo is null; set the persona axes first")
        return 2
    at["motion"] = m
    save(d / "attributes.json", at)
    print(f"motion compiled from tempo={tv['persona']['tempo']}: reveal {m['revealMs']} ms, micro {m['microMs']} ms")
    return 0


def problems(d):
    d = Path(d)
    for f in ("target-vector.json", "attributes.json"):
        if not (d / f).exists():
            return [f"{f} missing"]
    tv, at = load(d / "target-vector.json"), load(d / "attributes.json")
    out = []
    for k in AXES:
        v = tv.get("persona", {}).get(k)
        if v is None:
            out.append(f"target-vector persona.{k} not set")
        elif not 0 <= v <= 100:
            out.append(f"persona.{k}={v} outside 0-100")
    for k, v in tv.get("numeric", {}).items():
        if v is None or not 0 <= v <= 1:
            out.append(f"numeric.{k} must be a measured number between 0 and 1")
    if not tv.get("sources"):
        out.append("target-vector has no sources (every number must trace to a reference)")
    pal = at.get("palette") or {}
    if len(pal) < 4:
        out.append("palette needs at least field, ink, muted and accent roles (4 colours)")
    for k, v in pal.items():
        if not isinstance(v, str) or not HEX.match(v):
            out.append(f"palette.{k} is not a #rrggbb colour")
    field = pal.get("field")
    floor = at.get("contrast", {}).get("min", 4.5)
    for role in ("ink", "muted"):                    # text roles must be readable on the field they sit on
        if field and HEX.match(field) and pal.get(role) and HEX.match(pal[role]) and contrast(pal[role], field) < floor:
            out.append(f"palette.{role} {pal[role]} on field {field} is {contrast(pal[role], field):.1f}:1, under {floor}:1")
    acc = at.get("accent", {})
    if not acc.get("hex") or not HEX.match(str(acc.get("hex"))):
        out.append("accent.hex missing")
    if acc.get("shareCeiling") is None or not 0 < acc["shareCeiling"] <= 1:
        out.append("accent.shareCeiling must be a share between 0 and 1")
    if not acc.get("rule"):
        out.append("accent.rule (where the accent may and may not appear) missing")
    if not at.get("void", {}).get("floors"):
        out.append("void.floors missing (per surface kind: persuade, operate, read, experience)")
    fams = at.get("type", {}).get("families") or []
    if not fams:
        out.append("type.families missing (the real face names the blend uses, as they appear in font-family)")
    for f in fams:
        if ":" in f or len(f) > 40 or len(f.split()) > 5:
            out.append(f"type.families entry {f!r} is a description; list real face names such as \"Libre Franklin\" (the voice goes into definition.md)")
    if not at.get("motion"):
        out.append("motion budget missing (run: codify.py motion)")
    if not at.get("states"):
        out.append("states missing (per surface: which states must be designed)")
    return out


def cmd_validate(a):
    p = problems(a.dir)
    if p:
        print(f"INVALID ({len(p)}):")
        for x in p:
            print("  -", x)
        return 2
    print("VALID: target-vector.json and attributes.json are complete")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init")
    i.add_argument("--measure", required=True)
    i.add_argument("--skeleton", type=int)
    i.add_argument("--intruder", type=int)
    i.add_argument("--out", default="design/blend")
    t = sub.add_parser("tokens")
    t.add_argument("--from", dest="from_", required=True)
    t.add_argument("--out", default="design/blend")
    m = sub.add_parser("motion")
    m.add_argument("--dir", default="design/blend")
    v = sub.add_parser("validate")
    v.add_argument("--dir", default="design/blend")
    a = ap.parse_args(argv)
    return {"init": cmd_init, "tokens": cmd_tokens, "motion": cmd_motion, "validate": cmd_validate}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

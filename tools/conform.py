#!/usr/bin/env python3
"""conform.py: check one rendered screen against the blend's own numbers (attributes.json, target-vector.json).

Usage: python3 conform.py <page.html> --blend design/blend --renders design/renders [--surface persuade|operate|read|experience]
                          [--out design/conform]
Needs the output of tools/render.py for the page (probe json and the three PNGs). Exit 0 = no hard finding, 2 = hard finding.

Every finding has an id. HARD ones block the screen, ADVISORY ones go to the critic. A waiver in attributes.json
({"rule": "C05", "reason": "..."}) turns a hard finding into a recorded exception, never a silent one.

  C01 horizontal scroll        C02 text under the size floor     C03 motion without reduced-motion rule
  C04 primary action not in first viewport                       C05 colours outside the palette
  C06 font not in the blend's faces (or a model-default face)    C07 accent share over the ceiling
  C08 void share under the floor   C09 vector drift (advisory)   C10 tap targets (advisory)
  C11 contrast under the floor     C12 motion over budget (advisory)
  C13 render integrity: a file that did not load, a CSS variable never defined, the main font not loaded.
      NEVER waivable: the page is not the page the spec describes.
  C14 a secondary font that did not load (advisory)
  C15 repeated skeleton: two sections in a row with the same grid fingerprint, one fingerprint three times, or one
      recipe used twice on the page (persuade and read surfaces; advisory on operate and experience)
  C16 card stack: a row of three or more equal boxes (the icon-heading-text card page) in two or more sections
      (one such section is advisory)
  C17 a section without data-beat (which story beat it is) or data-recipe (which composition it uses) (advisory)
  C18 placeholder text (lorem, 'image here', TODO)   C19 groups of empty unlabelled shapes standing in for an artefact (advisory)
  C07 also fires when one viewport-high band of the page carries more than three times the accent ceiling

A waiver needs evidence: {"rule": "C11", "reason": "...", "evidence": "design/conform/evidence/<file>"} where the file is a
measurement that refutes the finding (a pixel sample, a crop, numbers). "The tool is wrong" is a bug report, not a waiver:
such reasons are refused and the finding stays hard.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image  # noqa: E402
import measure_refs  # noqa: E402

REFLEX_FONTS = {"inter", "roboto", "fraunces", "geist", "plus jakarta sans", "space grotesk", "playfair display",
                "dm sans", "dm serif display", "outfit", "instrument sans", "cormorant", "lora", "newsreader"}
HEXRE = re.compile(r"#[0-9a-fA-F]{3,8}\b")


def norm(h):
    h = h.lower()
    if re.fullmatch(r"#[0-9a-f]{3}", h):
        h = "#" + "".join(c * 2 for c in h[1:])
    return h[:7]


def style_text(html):
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    html = re.sub(r"/\*.*?\*/", "", html, flags=re.S)       # CSS comments name colours without using them
    blocks = re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I)
    inline = re.findall(r'style="([^"]*)"', html)
    return "\n".join(blocks + inline)


def rgb(h):
    h = norm(h)
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def accent_share(png, accent_hex, tol=36):
    im = Image.open(png).convert("RGB")
    im.thumbnail((480, 4000))
    ar, ag, ab = rgb(accent_hex)
    getter = getattr(im, "get_flattened_data", None) or im.getdata
    px = list(getter())
    near = sum(1 for r, g, b in px if math.sqrt((r - ar) ** 2 + (g - ag) ** 2 + (b - ab) ** 2) <= tol)
    return near / max(1, len(px))


def viewport_accent(png, accent_hex, vh=900, tol=36):
    """Accent share per viewport-high band of the full-page render; returns (index, share) of the worst band."""
    im = Image.open(png).convert("RGB")
    w, h = im.size
    worst, idx = 0.0, 0
    for i, top in enumerate(range(0, h, vh)):
        band = im.crop((0, top, w, min(h, top + vh)))
        if band.size[1] < vh * 0.4 and i > 0:
            break
        tmp = Path(png).with_suffix(f".band{i}.png")
        band.save(tmp)
        try:
            s = accent_share(tmp, accent_hex, tol)
        finally:
            tmp.unlink()
        if s > worst:
            worst, idx = s, i
    return idx, worst


TOOL_FAULT = re.compile(r"\b(tool|probe|script|checker|detector)\b.*\b(limit|wrong|bug|broken|false|cannot|can't|fails?)|"
                        r"\b(no network|offline|no internet|not available here|environment)\b", re.I)


def waiver_ok(wv, page):
    """A waiver stands only with a reason and an evidence file that exists; tool-fault reasons are bug reports."""
    reason = (wv.get("reason") or "").strip()
    if wv.get("rule") == "C13":
        return False, "render integrity (C13) can never be waived"
    if len(reason.split()) < 3:
        return False, "no real reason"
    if TOOL_FAULT.search(reason):
        return False, "the reason blames the tool or the environment: fix the cause or file a bug, do not waive"
    ev = wv.get("evidence")
    if not ev:
        return False, "no evidence file (a measurement that refutes the finding)"
    cands = [Path(ev), Path(page).resolve().parent / ev, Path.cwd() / ev]
    if not any(c.is_file() for c in cands):
        return False, f"evidence file {ev} does not exist"
    return True, ""


MIN_SECTION_PX = 160


def skeleton_findings(sections, surface="persuade", assembler=False):
    """C15-C17 from the probe's section fingerprints. Returns (id, hard, message, evidence) tuples.
    Also used by phase.py on the board's own render."""
    res = []
    strict = surface in ("persuade", "read")
    secs = [s for s in sections or [] if s.get("height", 0) >= MIN_SECTION_PX]
    seen, adj = {}, []
    for a, b in zip(secs, secs[1:]):
        if a["fingerprint"] == b["fingerprint"]:
            adj.append(f"sections {a['index']} and {b['index']} ({a['fingerprint']})")
    for s in secs:
        seen.setdefault(s["fingerprint"], []).append(s["index"])
    triple = [f"{fp} in sections {ix}" for fp, ix in seen.items() if len(ix) >= 3]
    rec = {}
    for s in secs:
        if s.get("recipe"):
            rec.setdefault(s["recipe"], []).append(s["index"])
    twice = [f"recipe {r} in sections {ix}" for r, ix in rec.items() if len(ix) >= 2]
    if adj or triple or twice:
        res.append(("C15", strict, "the page repeats a section skeleton: give each beat its own composition "
                    "(method/composition.md, recipes/)", (adj + triple + twice)[:6]))
    cards = [s["index"] for s in secs if s.get("eqRow", 0) >= 3]
    if cards:
        res.append(("C16", strict and len(cards) >= 2, f"{len(cards)} section(s) are rows of three or more equal boxes "
                    "(R01, the card page); show the object instead (recipes/)", cards[:6]))
    if surface == "persuade":
        bare = [s["index"] for s in secs if not s.get("beat") or not s.get("recipe")]
        if bare:
            res.append(("C17", assembler, f"{len(bare)} section(s) without data-beat or data-recipe: every section names its "
                        "story beat and its composition" + (" (assembler mode: every section is a recipe)" if assembler else ""), bare[:6]))
    return res


def run(page, blend, renders, surface, out):
    page = Path(page)
    at = json.loads((Path(blend) / "attributes.json").read_text())
    tv = json.loads((Path(blend) / "target-vector.json").read_text())
    probe = json.loads((Path(renders) / f"{page.stem}-probe.json").read_text())
    waivers, refused = {}, []
    for wv in at.get("waivers", []):
        ok, why = waiver_ok(wv, page)
        if ok:
            waivers[wv["rule"]] = wv["reason"]
        else:
            refused.append(f"{wv.get('rule')}: {why}")
    findings = []

    def add(fid, hard, msg, evidence=None):
        findings.append({"id": fid, "severity": "hard" if hard else "advisory", "message": msg, "evidence": evidence,
                         "waived": waivers.get(fid)})

    w = probe["widths"]
    integ = w["1440"].get("integrity")
    if integ is None:
        add("C13", True, "the probe has no integrity block: render again with this skill's tools/render.py")
    else:
        if integ.get("failedRequests"):
            add("C13", True, f"{len(integ['failedRequests'])} file(s) did not load (stylesheet, font, image or script)",
                integ["failedRequests"][:4])
        if integ.get("unresolvedCount"):
            add("C13", True, f"{integ['unresolvedCount']} CSS variable(s) used but never defined", integ["unresolvedVars"][:6])
        if integ.get("dominantFontMissing"):
            add("C13", True, f"main font {integ['dominantFont']!r} did not load; the render shows a fallback face "
                "(ship the font files beside the page or use a face installed on the machine)")
        rest = [f for f in integ.get("missingFonts", []) if f != integ.get("dominantFont")]
        if rest:
            add("C14", False, f"font(s) that did not load: {', '.join(rest[:4])}")
    for width, p in w.items():
        ov = p.get("overflow") or {}
        if p["scrollWidth"] > p["innerWidth"]:
            add("C01", True, f"horizontal scroll at {width}px ({p['scrollWidth']}px wide)")
        elif ov.get("count"):
            add("C01", True, f"{ov['count']} element(s) run past the viewport at {width}px" +
                (" and overflow-x on html/body hides it: that is a cut-off page, not a fix" if ov.get("rootHidden") else ""),
                ov.get("samples", [])[:3])
    for width, p in w.items():
        sv = p.get("svgSmallText") or {}
        if sv.get("count"):
            add("C02", True, f"{sv['count']} label(s) inside drawings render under {at.get('type', {}).get('minSvgPx', 9)}px at {width}px "
                "(scale the drawing's text with the viewport, or move the labels out of the drawing at small widths)", sv["samples"][:3])
            break
    min_px = at.get("type", {}).get("minPx", 11)
    p1440, p390 = w["1440"], w["390"]
    for width, p in w.items():
        if p["smallText"]["count"]:
            add("C02", True, f"{p['smallText']['count']} text elements under {min_px}px at {width}px", p["smallText"]["samples"][:3])
            break
    for width in ("1440", "390"):
        p = w[width]
        if p["lowContrast"]["count"]:
            add("C11", True, f"{p['lowContrast']['count']} texts below the contrast floor at {width}px", p["lowContrast"]["samples"][:3])
            break
    if p1440["motion"]["elements"] and not p1440["reducedMotionRule"]:
        add("C03", True, "motion present but no prefers-reduced-motion rule")
    motion = at.get("motion") or {}
    if motion.get("maxMs") and p1440["motion"]["maxMs"] > motion["maxMs"] * 1.25:
        add("C12", False, f"longest transition/animation {p1440['motion']['maxMs']} ms exceeds budget {motion['maxMs']} ms")
    pa = at.get("primaryAction") or {}
    act = pa.get(page.stem) or pa.get("default")
    if act:
        for width in ("1440", "390"):
            a = w[width].get("action")
            if a is None:
                add("C04", True, f"primary action {act!r} not probed at {width}px (render with --action)")
            elif not a.get("found"):
                add("C04", True, f"primary action {act!r} not found at {width}px")
            elif not a.get("inFirstViewport"):
                add("C04", True, f"primary action {act!r} not inside the first viewport at {width}px", a)
    if p390["smallTargets"]["count"]:
        add("C10", False, f"{p390['smallTargets']['count']} tap targets under {at.get('touch', {}).get('minPx', 44)}px at 390px",
            p390["smallTargets"]["samples"][:3])

    ph = p1440.get("placeholders") or {}
    if ph.get("text"):
        add("C18", True, f"{ph['text']} placeholder text(s) (lorem, 'image here', TODO): write the real words from world.md",
            ph.get("textSamples", [])[:3])
    if ph.get("emptyGroups"):
        add("C19", False, f"{ph['emptyGroups']} group(s) of empty, unlabelled shapes: bars or boxes standing in for an "
            "artefact; draw the real object with real labels (FLOOR R08)", ph.get("groupSamples", [])[:3])
    for fid, hard, msg, ev in skeleton_findings(p1440.get("sections"), surface, at.get("mode") == "assembler"):
        add(fid, hard, msg, ev)

    css = style_text(page.read_text(errors="replace"))
    allowed = {norm(v) for v in at.get("palette", {}).values()} | {norm(v) for v in at.get("derivedColors", [])}
    used = {norm(h) for h in HEXRE.findall(css) if len(h) in (4, 7, 9)}
    off = sorted(used - allowed)
    if allowed and len(off) > at.get("driftTolerance", 3):
        add("C05", True, f"{len(off)} colours in the CSS are not in the palette", off[:8])
    fams = [f.lower() for f in at.get("type", {}).get("families", [])]
    top = sorted(p1440["fonts"].items(), key=lambda x: -x[1])
    if fams and top and top[0][0].lower() not in fams:
        add("C06", True, f"dominant font {top[0][0]!r} is not one of the blend's faces {fams}")
    elif not fams and top and top[0][0].lower() in REFLEX_FONTS:
        add("C06", False, f"dominant font {top[0][0]!r} is a model-default face and the blend names none; declare type.families or justify")

    png = Path(renders) / f"{page.stem}-1440.png"
    acc = at.get("accent", {})
    if png.exists() and acc.get("hex") and acc.get("shareCeiling"):
        share = accent_share(png, acc["hex"])
        if share > acc["shareCeiling"]:
            add("C07", True, f"accent covers {share:.1%} of the page; ceiling is {acc['shareCeiling']:.1%}")
        else:
            band, worst = viewport_accent(png, acc["hex"], p1440.get("innerHeight", 900))
            if worst > acc["shareCeiling"] * 3:
                add("C07", True, f"viewport {band + 1} is flooded with the accent ({worst:.1%}; the page average is under "
                    f"the ceiling {acc['shareCeiling']:.1%}, but one screen at a time is what the visitor sees)")
    if png.exists():
        m = measure_refs.measure(str(png))
        floor = (at.get("void", {}).get("floors") or {}).get(surface)
        if floor is not None and m["void_share"] < floor:
            add("C08", True, f"void share {m['void_share']:.2f} below the floor {floor:.2f} for {surface}")
        tol = tv.get("tolerance", {})
        for key, mk in (("mean_saturation", "mean_saturation"), ("symmetry", "left_right_symmetry"), ("void_share", "void_share")):
            target = tv.get("surface_overrides", {}).get(surface, {}).get(key, tv.get("numeric", {}).get(key))
            if target is not None and abs(m[mk] - target) > tol.get(key, 0.2):
                add("C09", False, f"{key} {m[mk]:.2f} deviates from target {target:.2f} (tolerance {tol.get(key, 0.2)})")
    for f in findings:
        if f["id"] == "C13":
            f["waived"] = None              # integrity is never waivable
        if f["severity"] == "hard" and f["waived"]:
            f["severity"] = "waived"
    report = {"page": str(page), "surface": surface,
              "hard": sum(f["severity"] == "hard" for f in findings),
              "advisory": sum(f["severity"] == "advisory" for f in findings),
              "waived": sum(f["severity"] == "waived" for f in findings),
              "integrity": sum(f["id"] == "C13" for f in findings), "refused_waivers": refused, "findings": findings}
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{page.stem}.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))
    return report


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--blend", default="design/blend")
    ap.add_argument("--renders", default="design/renders")
    ap.add_argument("--surface", default="persuade")
    ap.add_argument("--out", default="design/conform")
    a = ap.parse_args(argv)
    r = run(a.page, a.blend, a.renders, a.surface, a.out)
    for f in r["findings"]:
        print(f"[{f['severity'].upper():8}] {f['id']} {f['message']}" + (f"  (waived: {f['waived']})" if f["waived"] else ""))
    for rw in r["refused_waivers"]:
        print(f"[REFUSED ] waiver {rw}")
    print(f"conform: {r['hard']} hard, {r['advisory']} advisory, {r['waived']} waived -> {a.out}/{Path(a.page).stem}.json")
    return 2 if r["hard"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

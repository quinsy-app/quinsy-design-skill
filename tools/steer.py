#!/usr/bin/env python3
"""steer.py: owner steering verbs as numeric moves on the blend's dials, then mark the affected screens for rebuild.

Usage: python3 steer.py <bolder|quieter|distill|polish|harden> [--surface persuade] [--screens a,b] [--blend design/blend] [--root .]

bolder   expression +15, assertion +10, dial +15      quieter  expression -15, assertion -10, tempo -10, dial -15
distill  depth -15, structure +5, void floor +0.05, dial -5
polish   no dial change: marks the screens for a floor and critic pass     harden  no dial change: marks them for a state audit
Every move is clamped to 0-100, written to target-vector.json (surface_overrides) and design/blend/steer-log.md, and the
motion budget is recompiled when tempo moves. The owner steers with a word; the numbers stay inspectable.
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codify  # noqa: E402

VERBS = {
    "bolder": {"expression": 15, "assertion": 10, "dial": 15},
    "quieter": {"expression": -15, "assertion": -10, "tempo": -10, "dial": -15},
    "distill": {"depth": -15, "structure": 5, "dial": -5, "voidFloor": 0.05},
    "polish": {},
    "harden": {},
}


def clamp(v):
    return max(0, min(100, round(v)))


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("verb", choices=sorted(VERBS))
    ap.add_argument("--surface", default="persuade")
    ap.add_argument("--screens", default="")
    ap.add_argument("--blend", default="design/blend")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    blend = root / a.blend
    tvp, atp, sp = blend / "target-vector.json", blend / "attributes.json", root / "design" / "state.json"
    tv = json.loads(tvp.read_text())
    at = json.loads(atp.read_text())
    ov = tv.setdefault("surface_overrides", {}).setdefault(a.surface, {})
    ov_persona = ov.setdefault("persona", dict(tv["persona"]))
    dial = ov.get("dial", 50)
    changes = []
    for k, delta in VERBS[a.verb].items():
        if k == "dial":
            new = clamp(dial + delta)
            ov["dial"] = new
            changes.append(f"dial {dial} -> {new}")
        elif k == "voidFloor":
            floors = at.setdefault("void", {}).setdefault("floors", {})
            old = floors.get(a.surface)
            if old is not None:
                floors[a.surface] = round(min(0.9, old + delta), 2)
                changes.append(f"void floor {a.surface} {old} -> {floors[a.surface]}")
        else:
            old = ov_persona.get(k)
            if old is None:
                continue
            ov_persona[k] = clamp(old + delta)
            changes.append(f"{k} {old} -> {ov_persona[k]}")
    if "tempo" in VERBS[a.verb] and ov_persona.get("tempo") is not None:
        m = codify.compile_motion(ov_persona)
        at["motion"] = m
        changes.append(f"motion recompiled: reveal {m['revealMs']} ms")
    tvp.write_text(json.dumps(tv, indent=2, ensure_ascii=False) + "\n")
    atp.write_text(json.dumps(at, indent=2, ensure_ascii=False) + "\n")
    state = json.loads(sp.read_text()) if sp.exists() else {"version": 1, "project": root.name, "approvals": {}, "waivers": {}, "screens": {}, "stale": {}, "log": []}
    names = [s for s in a.screens.split(",") if s] or [n for n, v in state["screens"].items() if v.get("surface") == a.surface]
    now = time.time()
    for n in names:
        state["stale"][n] = {"verb": a.verb, "t": now}
    state["log"].append({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "msg": f"steer {a.verb} on {a.surface}: " + ("; ".join(changes) or "no dial change") + f"; stale: {names}"})
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")
    with open(blend / "steer-log.md", "a") as f:
        f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} {a.verb} ({a.surface}): " + ("; ".join(changes) or "no dial change") + f" -> rebuild {', '.join(names) or 'nothing registered'}\n")
    print(f"{a.verb}: " + ("; ".join(changes) or "no dial change") + f"\nmarked for rebuild: {', '.join(names) or '(no screens registered)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

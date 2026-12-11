#!/usr/bin/env python3
"""lessons.py: the owner's corrections, kept short enough for a small model to hold and free of contradictions.

  check [--file design/blend/lessons.md]   exit 0 when the lessons are usable, 2 with the problems listed
  active                                    print only the active lessons (what a builder reads before a screen)

Format of design/blend/lessons.md, one block per lesson:

  ## L3 accent means "now" only
  status: active            active | merged (now a number in attributes.json or a FLOOR id) | retired
  check: measure            script | measure | rule | sight   (method/learning.md)
  rule: the accent marks only the live state; never a heading, a border or a background
  words: "the yellow should only say: this is happening now"
  overrides: L1             optional: this lesson replaces an older one it contradicts

Rules: at most 7 active lessons. A lesson that can be measured is moved into attributes.json or rules/FLOOR.md and
set to `merged`; the tools then check it on every screen and nobody has to remember it. Two active lessons that pull
in opposite directions on the same subject must be resolved: the owner says which one wins, the later one gets
`overrides:`. Thirteen conflicting lessons were part of why a small model produced slop in an early run.
"""
import argparse
import re
import sys
from pathlib import Path

MAX_ACTIVE = 7
STATUSES = ("active", "merged", "retired")
CHECKS = ("script", "measure", "rule", "sight")
# opposite pulls on one subject; a pair of active lessons using both sides on a shared subject word is a conflict
OPPOSITES = [("dark", "light"), ("bold", "quiet"), ("loud", "calm"), ("dense", "airy"), ("dense", "spacious"),
             ("large", "small"), ("bigger", "smaller"), ("more", "less"), ("more", "fewer"), ("warm", "cool"),
             ("serif", "sans"), ("centred", "asymmetric"), ("centered", "asymmetric"), ("rounded", "sharp"),
             ("colourful", "muted"), ("colorful", "muted"), ("playful", "serious"), ("fast", "slow")]
STOP = {"the", "a", "an", "and", "or", "of", "on", "in", "to", "is", "be", "it", "its", "with", "for", "not", "no",
        "never", "always", "only", "more", "less", "than", "every", "each", "should", "must", "use", "make", "keep",
        "this", "that", "page", "screen", "section", "sections", "design"}


def parse(path):
    txt = Path(path).read_text(encoding="utf-8", errors="replace") if Path(path).exists() else ""
    out = []
    for m in re.finditer(r"^##\s+(L\d+)\b(.*?)\n(.*?)(?=^##\s+L\d+\b|\Z)", txt, re.S | re.M):
        body = m.group(3)
        field = lambda k: (re.search(rf"^\s*{k}\s*:\s*(.+?)\s*$", body, re.M | re.I) or [None, ""])[1].strip()
        out.append({"id": m.group(1), "title": m.group(2).strip(), "status": field("status").lower(),
                    "check": field("check").lower(), "rule": field("rule"), "words": field("words"),
                    "overrides": set(re.findall(r"L\d+", field("overrides")))})
    return out


def words(text):
    return {w for w in re.findall(r"[a-z][a-z-]+", text.lower()) if w not in STOP and len(w) > 2}


def conflicts(lessons):
    act = [l for l in lessons if l["status"] == "active"]
    found = []
    for i, a in enumerate(act):
        for b in act[i + 1:]:
            if a["id"] in b["overrides"] or b["id"] in a["overrides"]:
                continue
            ta, tb = (a["rule"] + " " + a["title"]).lower(), (b["rule"] + " " + b["title"]).lower()
            shared = words(ta) & words(tb)
            for x, y in OPPOSITES:
                hit = (re.search(rf"\b{x}", ta) and re.search(rf"\b{y}", tb)) or (re.search(rf"\b{y}", ta) and re.search(rf"\b{x}", tb))
                if hit and shared - {x, y}:
                    found.append(f"{a['id']} and {b['id']} pull in opposite directions ({x} / {y}) on "
                                 f"{', '.join(sorted(shared - {x, y})[:3])}: ask the owner which one wins, then "
                                 f"'overrides: {a['id']}' in {b['id']} (or the reverse) and retire the loser")
                    break
    return found


def problems(path):
    ls = parse(path)
    out = []
    txt = Path(path).read_text(encoding="utf-8", errors="replace") if Path(path).exists() else ""
    prose = [x for x in txt.splitlines() if x.strip() and not x.lstrip().startswith("#")]
    if prose and not ls:
        out.append("lessons.md has text but no lesson blocks: write each lesson as '## L<n> title' with status, check, "
                   "rule, words (method/learning.md)")
    for l in ls:
        if l["status"] not in STATUSES:
            out.append(f"{l['id']}: status must be one of {', '.join(STATUSES)}")
        if l["status"] == "active":
            if l["check"] not in CHECKS:
                out.append(f"{l['id']}: check must be one of {', '.join(CHECKS)}")
            if len(l["rule"].split()) < 4:
                out.append(f"{l['id']}: the rule must be checkable, in four or more words")
    act = [l for l in ls if l["status"] == "active"]
    if len(act) > MAX_ACTIVE:
        movable = [l["id"] for l in act if l["check"] in ("measure", "rule", "script")]
        out.append(f"{len(act)} active lessons, at most {MAX_ACTIVE}: move the measurable ones into attributes.json or "
                   f"rules/FLOOR.md and set them to merged ({', '.join(movable) or 'none marked measurable'}), "
                   "or merge lessons that say the same thing")
    out.extend(conflicts(ls))
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "active"])
    ap.add_argument("--file", default="design/blend/lessons.md")
    a = ap.parse_args(argv)
    if a.cmd == "active":
        for l in parse(a.file):
            if l["status"] == "active":
                print(f"{l['id']} [{l['check']}] {l['rule']}")
        return 0
    p = problems(a.file)
    for x in p:
        print(x)
    print(f"lessons: {len([l for l in parse(a.file) if l['status'] == 'active'])} active, {len(p)} problem(s)")
    return 2 if p else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

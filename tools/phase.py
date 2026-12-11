#!/usr/bin/env python3
"""phase.py: the process lives on disk, not in the model's memory. Gates read the project's own files.

  status            print every step with its state and ONE line: NEXT: <what to do now, with the exact command>
  next              print only the NEXT line
  check             exit 0 only when every step is done (for scripts and hooks)
  approve board --by <who> --note "<their words>"      record the owner's yes on the board (only the owner may give it)
  approve round3 --target board|<screen> --by <who> --note "<their words>"   the owner opens one more critic round after a
                    non-ship round 2 (rounds stay bounded: there is no round 4)
  approve variant --pick v1|v2|v3 --by <who> --note "<their words>"   record which of the three first-viewport variants
                    the owner picked (method/composition.md); the board grows from that one
  waive <step> --reason "<why>" [--evidence <file>]   a recorded exception, only for world.story, refs.genre (the owner
                    insists on references from the product's own category), screen:<n>.conform
                    (needs --evidence: a measurement that refutes the finding) or screen:<n>.critic2
  screen add <name> [--surface persuade|operate|read|experience]
  steps: preflight intake refs blend codify variants board world chrome screens handover; per screen: contract render conform critic1 revise critic2

Reviews count only with evidence: every critic file carries an <!-- EVIDENCE ... --> block with reviewer-model (a model
that passed preflight.py vision --role critic, not the builder's), context: fresh, and one line per render it looked at,
`saw: <png> sha256:<first 12+ hex>`, matching the current files. Without it the disposition is not accepted.

Run from the project root (the folder that holds design/). Status is computed from the files, so it cannot drift from reality.
state.json only keeps what files cannot say: approvals, waivers, the screen list, steer marks and a log.
"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codify  # noqa: E402
import preflight  # noqa: E402
import recipes  # noqa: E402
import hook  # noqa: E402
import lessons  # noqa: E402

PHASES = ["preflight", "intake", "refs", "blend", "codify", "variants", "board", "world", "chrome", "screens", "handover"]
IMG = {".png", ".jpg", ".jpeg", ".webp"}
CONTRACT_FIELDS = ["JOB", "ARCHETYPE", "THESIS", "FIRST-VIEWPORT", "OBJECT", "BEATS", "RECIPES", "BREAKS", "SPLICE", "DIAL",
                   "STRUCTURE"]
VARIANT_ROLES = ("assigned", "alternative", "default")
DISPOSITIONS = ("ship", "fix", "rebuild", "recapture")


CARDS = Path(__file__).resolve().parent.parent / "cards"


def card_for(nxt):
    """The one short card a builder reads for the step NEXT names (cards/)."""
    if not nxt:
        return None
    m = re.match(r"screen [a-z0-9-]+, step (\w+)", nxt) or re.match(r"(\w+):", nxt)
    step = m.group(1) if m else None
    step = {"critic2": "critic", "critic3": "critic", "critic1": "critic", "blocked": "critic"}.get(step, step)
    f = CARDS / f"{step}.md"
    return f"cards/{step}.md" if step and f.exists() else None


def with_card(nxt):
    c = card_for(nxt)
    return (nxt or "all steps are done. Hand over.") + (f"   [read only: {c}]" if c else "")


def words(p):
    try:
        return len(re.findall(r"\w+", Path(p).read_text(errors="replace")))
    except OSError:
        return 0


class Project:
    def __init__(self, root="."):
        self.root = Path(root).resolve()
        self.d = self.root / "design"
        self.sp = self.d / "state.json"
        self.state = json.loads(self.sp.read_text()) if self.sp.exists() else {
            "version": 1, "project": self.root.name, "approvals": {}, "waivers": {}, "screens": {}, "stale": {}, "log": []}

    def save(self):
        self.d.mkdir(parents=True, exist_ok=True)
        self.sp.write_text(json.dumps(self.state, indent=2, ensure_ascii=False) + "\n")

    def log(self, msg):
        self.state["log"].append({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "msg": msg})

    WAIVABLE = re.compile(r"^(world\.story|refs\.genre|critic\.same-model|screen:[a-z0-9-]+\.(conform|critic2))$")

    def waived(self, step):
        return self.state["waivers"].get(step)

    # ---- gates: each returns (ok, what is missing) ----
    def g_preflight(self):
        p = preflight.problems(self.root)
        return (not p), "; ".join(p)

    def review_problems(self, review, images):
        """A review counts only when it proves who looked at what: fresh context, a vision-checked reviewer that is
        not the builder, and the sha256 of every render it saw, matching the current files."""
        txt = review.read_text(errors="replace")
        b = re.search(r"<!--\s*EVIDENCE(.*?)-->", txt, re.S)
        name = review.name
        if not b:
            return [f"{name} has no <!-- EVIDENCE ... --> block (reviewer-model, context: fresh, saw: <png> sha256:<hash>)"]
        ev, miss = b.group(1), []
        m = re.search(r"^\s*reviewer-model\s*:\s*(.+?)\s*$", ev, re.M)
        model = m.group(1).strip().lower() if m else ""
        if not model:
            miss.append(f"{name}: EVIDENCE lacks reviewer-model")
        elif model not in preflight.models(self.root, "critic"):
            miss.append(f"{name}: reviewer '{model}' has not passed the vision check (python3 tools/preflight.py vision <code> --role critic --model \"{model}\")")
        elif model in preflight.models(self.root, "builder") and not self.waived("critic.same-model"):
            miss.append(f"{name}: the reviewer is the builder's model; a producer never grades its own work (use the critic model of method/models.md; "
                        "if the tool truly offers one model only, the owner decides: phase.py waive critic.same-model --reason \"<owner's words>\")")
        if not re.search(r"^\s*context\s*:\s*fresh\s*$", ev, re.M | re.I):
            miss.append(f"{name}: EVIDENCE must say 'context: fresh' (a new agent or session without the builder's conversation)")
        saw = {Path(p).name: h.lower() for p, h in re.findall(r"^\s*saw\s*:\s*(\S+)\s+sha256:([0-9a-fA-F]{12,64})", ev, re.M)}
        for img in images:
            if not img.exists():
                continue
            h = saw.get(img.name)
            if not h:
                miss.append(f"{name}: no 'saw: {img.name} sha256:...' line (look at every render)")
            elif not hashlib.sha256(img.read_bytes()).hexdigest().startswith(h):
                miss.append(f"{name}: the {img.name} it saw is not the current render (hash differs): review again")
        return miss

    def g_intake(self):
        f = self.d / "product.md"
        if not f.exists():
            return False, "design/product.md missing (method/intake.md: ask the product questions, write the answers)"
        txt = f.read_text(errors="replace")
        miss = []
        for h in ("Users", "Job", "Positioning", "Object"):
            m = re.search(rf"^#+\s*{h}\b.*?\n(.*?)(?=^#+\s|\Z)", txt, re.S | re.M | re.I)
            if not m or len(re.findall(r"\w+", m.group(1))) < 8:
                miss.append(h)
        hint = (" (Object: the tangible thing the product makes, keeps or moves, a receipt, a plan, a jar, a route, with one "
                "real fact about it; the pages are built around it, method/intake.md)") if "Object" in miss else ""
        return (not miss), ("product.md sections too thin or missing: " + ", ".join(miss) + hint) if miss else ""

    def g_refs(self):
        refs = self.d / "refs"
        imgs = [p for p in refs.glob("*") if p.suffix.lower() in IMG] if refs.exists() else []
        if not imgs:
            gp = self.genre_problems([])
            ok = (refs / "mood.md").exists() and words(refs / "mood.md") >= 30
            return ok and not gp, "; ".join((["no reference images: either put 3-5 images into design/refs/ or write "
                                              "design/refs/mood.md (30+ words)"] if not ok else []) + gp)
        miss = []
        if not (refs / "measure.json").exists():
            miss.append("design/refs/measure.json (python3 tools/measure_refs.py design/refs/*.png > design/refs/measure.json)")
        reads = list(refs.glob("*-read.md"))
        if len(reads) < len(imgs):
            miss.append(f"board read per image: {len(reads)} of {len(imgs)} (design/refs/<n>-read.md)")
        miss.extend(self.genre_problems(reads))
        return (not miss), "; ".join(miss)

    def genre_problems(self, reads):
        """References from the product's own category teach its default. At least two of the feel references come from
        outside it (print, objects, rooms, film, another trade), and the category default is written down as the
        counter-example the variants and the board must beat."""
        miss = []
        if words(self.d / "refs" / "category-default.md") < 30:
            miss.append("design/refs/category-default.md (30+ words: what a typical page of this product's category looks "
                        "like, the default this design must beat; method/intake.md)")
        if self.waived("refs.genre") or not reads:
            return miss
        roles = []
        for r in reads:
            t = r.read_text(errors="replace")
            role = re.search(r"^\W*role\s*:\s*(feel|anti)\b", t, re.M | re.I)
            cat = re.search(r"^\W*category\s*:\s*(own|other)\b", t, re.M | re.I)
            if not role or not cat:
                miss.append(f"{r.name} lacks the lines 'role: feel|anti' and 'category: own|other' (method/board-read.md)")
            else:
                roles.append((role.group(1).lower(), cat.group(1).lower()))
        feel_other = sum(1 for ro, c in roles if ro == "feel" and c == "other")
        if roles and feel_other < 2:
            miss.append(f"only {feel_other} feel reference(s) from outside the product's category; ask the owner for two more "
                        "from print, objects, rooms, film or another trade (method/intake.md). If the owner insists: "
                        "phase.py waive refs.genre --reason \"<owner's words>\"")
        return miss

    def g_blend(self):
        b = self.d / "blend"
        miss = [n for n in ("card.md", "definition.md", "designer.md", "splice-plan.md") if words(b / n) < 30]
        if (b / "card.md").exists() and "never" not in (b / "card.md").read_text(errors="replace").lower():
            miss.append("card.md has no never-list")
        return (not miss), "blend files missing or under 30 words: " + ", ".join(miss) if miss else ""

    def g_codify(self):
        p = codify.problems(self.d / "blend")
        return (not p), ("codify.py validate reports: " + "; ".join(p[:4]) + (f" (+{len(p) - 4} more)" if len(p) > 4 else "")) if p else ""

    def g_variants(self):
        """Three first-viewport variants, rendered, and the owner's pick. A small model picks well and invents badly:
        the variants turn the direction from an invention into a choice."""
        vd, ren, miss = self.d / "blend" / "variants", self.d / "renders", []
        roles = {}
        for n in ("v1", "v2", "v3"):
            f = vd / f"{n}.html"
            if not f.exists():
                miss.append(f"design/blend/variants/{n}.html")
                continue
            c = re.search(r"<!--\s*VARIANT(.*?)-->", f.read_text(errors="replace"), re.S)
            if not c:
                miss.append(f"{n}.html has no <!-- VARIANT ... --> comment (ROLE, IDEA, RECIPES)")
                continue
            ro = re.search(r"^\s*ROLE\s*:\s*(\w+)", c.group(1), re.M)
            roles[n] = ro.group(1).lower() if ro else None
            absent = [k for k in ("IDEA", "RECIPES") if not re.search(rf"^\s*{k}\s*:\s*\S+(?:\s+\S+){{2,}}", c.group(1), re.M)]
            if absent:
                miss.append(f"VARIANT comment of {n}.html lacks (3+ words each): " + ", ".join(absent))
            png = ren / f"{n}-1440.png"
            if not png.exists() or png.stat().st_mtime < f.stat().st_mtime:
                miss.append(f"render {n}: python3 tools/render.py design/blend/variants/{n}.html design/renders")
        if len(roles) == 3 and sorted(r or "" for r in roles.values()) != sorted(VARIANT_ROLES):
            miss.append("the three variants take one ROLE each: assigned (the blend as written), alternative (the strongest "
                        "other reading of the references), default (the category default from refs/category-default.md, "
                        "done well, as the control)")
        pick = (self.state["approvals"].get("variant") or {}).get("pick")
        if not pick:
            miss.append("the owner's pick (show them the three renders side by side, then: phase.py approve variant "
                        "--pick v1|v2|v3 --by owner --note \"<their words>\")")
        if len(miss) == 1 and miss[0].startswith("the owner's pick"):
            return False, ("WAITING FOR THE OWNER. Show them design/renders/v1-1440.png, v2-1440.png and v3-1440.png (and the "
                           "390 renders) without saying which is the default; build nothing until they pick. " + miss[0])
        return (not miss), "; ".join(miss)

    BOARD_FIELDS = ["THESIS", "FEELING", "CHAPTERS", "OBJECT", "MOTIF", "VARIANT", "SIGNATURE", "MEMORY"]

    def g_board(self):
        miss = []
        bf = self.d / "blend" / "board.html"
        if not bf.exists():
            miss.append("design/blend/board.html (method/board.md)")
        else:
            src = bf.read_text(errors="replace")
            c = re.search(r"<!--\s*BOARD(.*?)-->", src, re.S)
            if not c:
                miss.append("board.html has no <!-- BOARD ... --> contract comment (method/board.md)")
            else:
                absent = [f for f in self.BOARD_FIELDS if not re.search(rf"^\s*{f}\s*:\s*\S+(?:\s+\S+){{2,}}", c.group(1), re.M)]
                if absent:
                    miss.append("BOARD contract lacks (3+ words each): " + ", ".join(absent))
                pick = (self.state["approvals"].get("variant") or {}).get("pick")
                vl = re.search(r"^\s*VARIANT\s*:(.*)$", c.group(1), re.M)
                if pick and vl and pick not in vl.group(1):
                    miss.append(f"the BOARD contract's VARIANT line must name the owner's pick {pick} and what the board keeps from it")
            fl = (self.attrs().get("board") or {})
            need = {"bytes": fl.get("minBytes", 20000), "sections": fl.get("minSections", 6), "svgs": fl.get("minSvgs", 3)}
            have = {"bytes": len(src.encode()), "sections": len(re.findall(r"<section\b", src, re.I)), "svgs": len(re.findall(r"<svg\b", src, re.I))}
            thin = [f"{k} {have[k]} of {need[k]}" for k in need if have[k] < need[k]]
            if thin:
                miss.append("board is thinner than the depth floors (" + ", ".join(thin) + "); method/board.md says what a board must carry")
        if not (self.d / "renders" / "board-1440.png").exists():
            miss.append("render of the board: python3 tools/render.py design/blend/board.html design/renders")
        else:
            bp = self.d / "renders" / "board-probe.json"
            try:
                secs = json.loads(bp.read_text())["widths"]["1440"].get("sections")
            except Exception:
                secs = None
            import conform   # needs Pillow; imported here so status works without it until a board is rendered
            for fid, hard, msg, ev in (conform.skeleton_findings(secs, "read") if secs else []):
                if hard:
                    miss.append(f"board {fid}: {msg}: {ev}")
        board_imgs = [self.d / "renders" / f"board-{w}.png" for w in (1440, 760, 390)]
        miss.extend(self.board_review_problems(bf, board_imgs))
        miss.extend("lessons: " + x for x in self.lesson_problems()[:3])
        if "board" not in self.state["approvals"]:
            miss.append("the owner's yes (ask them, then: phase.py approve board --by owner --note \"<their words>\")")
        if len(miss) == 1 and miss[0].startswith("the owner's yes"):
            return False, ("WAITING FOR THE OWNER. Show them design/blend/board.html and design/renders/board-1440.png; "
                           "build nothing until they answer. " + miss[0])
        return (not miss), "; ".join(miss)

    def board_review_problems(self, bf, imgs):
        """The latest review round counts. Rounds are bounded: r1, r2, and r3 only with the owner's words
        (phase.py approve round3 --target board). After a non-ship round 2 the owner decides."""
        rounds = [self.d / "critic" / f"board-r{n}.md" for n in (1, 2, 3)]
        have = [r for r in rounds if r.exists()]
        if not have:
            return ["board review by a fresh agent with vision: design/critic/board-r1.md, first line "
                    "'disposition: ship|fix|rebuild|recapture' (method/board.md)"]
        last = have[-1]
        n = rounds.index(last) + 1
        if n == 3 and "round3:board" not in self.state["approvals"]:
            return ["board-r3.md exists but a third round needs the owner's words: phase.py approve round3 --target board "
                    "--by owner --note \"<their words>\""]
        rp = self.review_problems(last, imgs)
        if rp:
            return rp
        owner = "board" in self.state["approvals"]
        stale = bf.exists() and bf.stat().st_mtime > last.stat().st_mtime
        d = self.disposition(last)
        if d == "ship" and not stale:
            return []
        if n == 1:
            if d != "ship" and not stale:
                return [f"board review says '{d}': apply its fixes to board.html, render again, then a fresh review round (board-r2.md)"]
            return ["board.html changed after its review: a fresh review round is needed (board-r2.md, disposition ship)"]
        if n == 2 and "round3:board" in self.state["approvals"]:
            return ["the owner opened a third round: apply the round-2 fixes, render, then a fresh review (board-r3.md)"]
        if owner:
            return []          # bounded rounds: the owner has seen the board and decided
        if stale:
            return [f"board.html changed after review round {n}: rounds are bounded; show the owner the current render "
                    "and let them decide (approve board, or approve round3 --target board for one more review)"]
        return [f"review round {n} says '{d}': rounds are bounded; the owner decides: approve board with their words, or "
                "phase.py approve round3 --target board --by owner --note \"<their words>\" for one more round"]

    def g_world(self):
        miss = []
        if words(self.d / "world.md") < 80:
            miss.append("design/world.md (80+ words: real names, numbers, dates)")
        t = self.d / "tokens.css"
        if not t.exists() or ":root" not in t.read_text(errors="replace"):
            miss.append("design/tokens.css with a :root block")
        n = self.d / "story" / "narratives.json"
        if not self.waived("world.story"):
            try:
                ok = bool(json.loads(n.read_text()).get("narratives"))
            except Exception:
                ok = False
            if not ok:
                miss.append("design/story/narratives.json (skills/storytelling) or: phase.py waive world.story --reason ...")
        return (not miss), "; ".join(miss)

    def g_chrome(self):
        src = self.d / "screens" / "_src"
        ok = (src.exists() and any(src.iterdir())) or any(self.d.glob("chrome.*"))
        return ok, "shared chrome (design/screens/_src/ or design/chrome.html): masthead, nav, footer or app shell"

    def g_handover(self):
        return words(self.d / "handover.md") >= 40, "design/handover.md (screens, tokens, world, lessons, critic reports)"

    # ---- per screen ----
    def screen_status(self, name):
        s = self.state["screens"][name]
        html = self.d / "screens" / f"{name}.html"
        ren = self.d / "renders"
        if not html.exists():
            return "contract", f"write design/screens/{name}.html starting with the CONTRACT comment (method/craft-loop.md)"
        mt = html.stat().st_mtime
        lp = self.lesson_problems()
        if lp:
            return "lessons", "design/blend/lessons.md: " + "; ".join(lp[:3]) + " (python3 tools/lessons.py check)"
        if name in self.state["stale"] and mt <= self.state["stale"][name]["t"]:
            return "revise", f"steer '{self.state['stale'][name]['verb']}' changed the dials: rebuild {name}.html against the new attributes.json"
        head = html.read_text(errors="replace")
        c = re.search(r"<!--\s*CONTRACT(.*?)-->", head, re.S)
        if not c:
            return "contract", f"{name}.html has no <!-- CONTRACT ... --> comment"
        miss = [f for f in CONTRACT_FIELDS if not re.search(rf"^\s*{re.escape(f)}\s*:\s*\S+(?:\s+\S+){{2,}}", c.group(1), re.M)]
        if miss:
            return "contract", f"CONTRACT of {name}.html lacks (3+ words each): " + ", ".join(miss)
        rl = re.search(r"^\s*RECIPES\s*:(.*)$", c.group(1), re.M).group(1)
        named = set(re.findall(r"\br\d\d\b", rl))
        unknown = sorted(named - recipes.ids())
        if unknown:
            return "contract", f"RECIPES names recipe(s) that do not exist: {', '.join(unknown)} (python3 tools/recipes.py list)"
        if self.attrs().get("mode") == "assembler" and re.search(r"\bown\b", rl):
            return "contract", ("assembler mode (attributes.json mode): every section is a recipe from the deck; an 'own' "
                                "composition is the director's call, not the builder's (method/models.md)")
        if not named and not re.search(r"\bown\b", rl):
            return "contract", ("RECIPES: one entry per section, beat -> recipe id -> break (python3 tools/recipes.py list), "
                                "or 'own: <the composition>' for a section the deck does not cover")
        pngs = [ren / f"{name}-{w}.png" for w in (1440, 760, 390)] + [ren / f"{name}-probe.json"]
        if any(not p.exists() or p.stat().st_mtime < mt for p in pngs):
            act = (self.attrs().get("primaryAction", {}) or {}).get(name) or (self.attrs().get("primaryAction", {}) or {}).get("default")
            a = f' --action "{act}"' if act else ""
            return "render", f"python3 tools/render.py design/screens/{name}.html design/renders{a}   (then LOOK at every PNG)"
        cf = self.d / "conform" / f"{name}.json"
        if not cf.exists() or cf.stat().st_mtime < (ren / f"{name}-probe.json").stat().st_mtime:
            return "conform", f"python3 tools/conform.py design/screens/{name}.html --surface {s['surface']}"
        rep = json.loads(cf.read_text())
        hard = rep["hard"]
        if rep.get("integrity", 0):
            return "revise", (f"conform found {rep['integrity']} render-integrity fault(s) (C13: a file, variable or font did not "
                              f"load). The render is not the page: fix {name}.html, render again. Never waivable.")
        if hard and not self.waived(f"screen:{name}.conform"):
            return "revise", f"conform has {hard} hard finding(s): fix them in {name}.html (read design/conform/{name}.json), then render again"
        r1 = self.d / "critic" / f"{name}-r1.md"
        r2 = self.d / "critic" / f"{name}-r2.md"
        if not r1.exists():
            return "critic1", f"fresh agent, other model: review {name} with skills/design-critic; first line of design/critic/{name}-r1.md is 'disposition: ship|fix|rebuild|recapture'"
        d1 = self.disposition(r1)
        if d1 is None:
            return "critic1", f"first line of {r1.name} must be 'disposition: ship|fix|rebuild|recapture'"
        shots = [ren / f"{name}-{w}.png" for w in (1440, 760, 390)]
        if mt <= r1.stat().st_mtime:
            rp = self.review_problems(r1, shots)
            if rp:
                return "critic1", "; ".join(rp)
        if d1 != "ship" and mt <= r1.stat().st_mtime:
            return "revise", f"critic round 1 said '{d1}': apply its material fixes (max 8) to {name}.html, then render and conform again"
        if not r2.exists() or r2.stat().st_mtime < mt:
            return "critic2", f"verdict pass: review the recaptures against the round-1 findings; write design/critic/{name}-r2.md (first line 'disposition: ...')"
        d2 = self.disposition(r2)
        if d2 not in DISPOSITIONS:
            return "critic2", f"first line of {r2.name} must be 'disposition: ship|fix|rebuild|recapture'"
        rp = self.review_problems(r2, shots)
        if rp:
            return "critic2", "; ".join(rp)
        if d2 != "ship" and f"round3:{name}" in self.state["approvals"] and not self.waived(f"screen:{name}.critic2"):
            r3 = self.d / "critic" / f"{name}-r3.md"
            if not r3.exists() or r3.stat().st_mtime < mt:
                return "critic3", (f"the owner opened a third round: apply the round-2 fixes, render and conform, then a fresh "
                                   f"review into design/critic/{name}-r3.md (first line 'disposition: ...')")
            rp = self.review_problems(r3, shots)
            if rp:
                return "critic3", "; ".join(rp)
            if self.disposition(r3) == "ship":
                return "done", ""
            return "blocked", (f"round 3 said '{self.disposition(r3)}': the owner decides, then: phase.py waive "
                               f"screen:{name}.critic2 --reason \"<owner's words>\"")
        if d2 != "ship" and not self.waived(f"screen:{name}.critic2"):
            return "blocked", f"round 2 said '{d2}': rounds are bounded; ask the owner to decide: phase.py waive screen:{name}.critic2 --reason \"<owner's words>\" to accept it, or phase.py approve round3 --target {name} --by owner --note \"<their words>\" for one more round"
        return "done", ""

    @staticmethod
    def disposition(p):
        first = p.read_text(errors="replace").strip().splitlines()[0:1]
        m = re.match(r"disposition:\s*(\w+)", first[0].strip(), re.I) if first else None
        return m.group(1).lower() if m and m.group(1).lower() in DISPOSITIONS else None

    def note_in_files(self, note):
        """The owner's words must not be copied from a project file (a brief or answer file is not a yes)."""
        key = re.sub(r"\s+", " ", note.strip().lower())
        if len(key) < 8:
            return None
        for f in self.root.rglob("*"):
            if f.is_file() and f.suffix.lower() in (".md", ".txt", ".json", ".jsonl", ".html", ".yaml", ".yml") \
                    and "node_modules" not in f.parts and ".owner" not in f.parts and f != self.sp and f.stat().st_size < 2_000_000:
                if key in re.sub(r"\s+", " ", f.read_text(errors="replace").lower()):
                    return str(f.relative_to(self.root))
        return None

    OWNER_WAIVERS = re.compile(r"^(refs\.genre|critic\.same-model|screen:[a-z0-9-]+\.critic2)$")

    def owner_words_problem(self, words):
        """With a hook installed (tools/hook.py), the owner's words must stand in a message the owner really sent."""
        h = self.state.get("hook")
        if h and not hook.owner_said(self.root, words):
            return (f"the hook for {h['tool']} is installed: the owner's words must come from a message the owner sent in "
                    "the chat, quoted exactly (a few words of it are enough). Ask the owner and wait for the answer.")
        return None

    def lesson_problems(self):
        f = self.d / "blend" / "lessons.md"
        return lessons.problems(f) if f.exists() else []

    def attrs(self):
        try:
            return json.loads((self.d / "blend" / "attributes.json").read_text())
        except Exception:
            return {}

    # ---- status ----
    def evaluate(self):
        rows, nxt = [], None
        for ph in PHASES:
            if ph == "screens":
                if not self.state["screens"]:
                    ok, msg = False, "register the first screen: python3 tools/phase.py screen add <name> --surface persuade"
                    rows.append((ph, "open", msg))
                    nxt = nxt or msg
                    continue
                sub, all_done = [], True
                for n in self.state["screens"]:
                    step, msg = self.screen_status(n)
                    sub.append((n, step, msg))
                    if step != "done":
                        all_done = False
                        nxt = nxt or f"screen {n}, step {step}: {msg}"
                rows.append((ph, "done" if all_done else "open", sub))
                continue
            w = self.waived(ph) if self.WAIVABLE.match(ph) else None   # a phase itself is never waived, only named sub-steps
            ok, msg = getattr(self, "g_" + ph)()
            if w:
                rows.append((ph, "waived", w))
            elif ok:
                rows.append((ph, "done", ""))
            else:
                rows.append((ph, "open", msg))
                nxt = nxt or f"{ph}: {msg}"
        return rows, nxt

    def render_status(self):
        rows, nxt = self.evaluate()
        print(f"quinsy-design status, project {self.state['project']}")
        for ph, st, info in rows:
            mark = {"done": "[x]", "open": "[ ]", "waived": "[~]"}[st]
            if ph == "screens" and isinstance(info, list):
                print(f" {mark} screens")
                for n, step, msg in info:
                    print(f"       {'[x]' if step == 'done' else '[ ]'} {n} ({self.state['screens'][n]['surface']}): {step}")
            else:
                print(f" {mark} {ph}" + (f"   (waived: {info})" if st == "waived" else ""))
        for k, v in self.state["approvals"].items():
            print(f" approval {k}" + (f" (pick {v['pick']})" if v.get("pick") else "") + f": {v['by']} at {v['t']}: {v['note']!r}")
        for k, v in self.state["waivers"].items():
            print(f" waiver {k}: {v}")
        print("NEXT: " + with_card(nxt))
        return rows, nxt


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").add_argument("--project")
    sub.add_parser("status")
    sub.add_parser("next")
    sub.add_parser("check")
    ap_ap = sub.add_parser("approve")
    ap_ap.add_argument("what", choices=["board", "variant", "round3"])
    ap_ap.add_argument("--target", help="for round3: board or a screen name")
    ap_ap.add_argument("--pick", choices=["v1", "v2", "v3"])
    ap_ap.add_argument("--by", required=True)
    ap_ap.add_argument("--note", required=True)
    wv = sub.add_parser("waive")
    wv.add_argument("step")
    wv.add_argument("--reason", required=True)
    wv.add_argument("--evidence")
    sc = sub.add_parser("screen")
    sc.add_argument("action", choices=["add"])
    sc.add_argument("name")
    sc.add_argument("--surface", default="persuade", choices=["persuade", "operate", "read", "experience"])
    a = ap.parse_args(argv)
    pr = Project(a.root)
    if a.cmd == "init":
        if a.project:
            pr.state["project"] = a.project
        pr.log("init")
        pr.save()
        pr.render_status()
        return 0
    if a.cmd == "status":
        pr.render_status()
        return 0
    rows, nxt = pr.evaluate()
    if a.cmd == "next":
        print("NEXT: " + with_card(nxt))
        return 0
    if a.cmd == "check":
        return 0 if nxt is None else 1
    if a.cmd == "approve":
        if len(a.note.split()) < 2:
            print("refused: --note must carry the owner's actual words")
            return 2
        hit = pr.note_in_files(a.note)
        if hit:
            print(f"refused: these words are written in {hit}. The owner's yes comes from the owner in the conversation, "
                  "never from a file. Show them the board and wait for their answer.")
            return 2
        if a.what == "round3":
            if not a.target or (a.target != "board" and a.target not in pr.state["screens"]):
                print("refused: approve round3 needs --target board or --target <a registered screen>")
                return 2
            a.what = f"round3:{a.target}"
        if a.what == "variant" and not a.pick:
            print("refused: approve variant needs --pick v1|v2|v3")
            return 2
        prob = pr.owner_words_problem(a.note)
        if prob:
            print("refused: " + prob)
            return 2
        pr.state["approvals"][a.what] = {"by": a.by, "note": a.note, "t": time.strftime("%Y-%m-%d %H:%M:%S")}
        if a.pick:
            pr.state["approvals"][a.what]["pick"] = a.pick
        pr.log(f"approve {a.what} by {a.by}")
        pr.save()
        print(f"recorded approval of {a.what} by {a.by}")
        return 0
    if a.cmd == "waive":
        if not Project.WAIVABLE.match(a.step):
            print("refused: only world.story, refs.genre, critic.same-model, screen:<name>.conform and screen:<name>.critic2 can be waived. The board needs the "
                  "owner's yes (approve); every other gate needs its files.")
            return 2
        if len(a.reason.split()) < 3:
            print("refused: a waiver needs a real reason (3+ words)")
            return 2
        if Project.OWNER_WAIVERS.match(a.step):
            prob = pr.owner_words_problem(a.reason)
            if prob:
                print("refused: " + prob)
                return 2
        if a.step.endswith(".conform"):
            import conform
            ok, why = conform.waiver_ok({"rule": "phase", "reason": a.reason, "evidence": a.evidence}, pr.root / "x")
            if not ok:
                print(f"refused: {why}")
                return 2
        pr.state["waivers"][a.step] = a.reason
        pr.log(f"waive {a.step}: {a.reason}")
        pr.save()
        print(f"recorded waiver {a.step}")
        return 0
    if a.cmd == "screen":
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.name):
            print("refused: screen names are lowercase letters, digits and dashes")
            return 2
        pr.state["screens"][a.name] = {"surface": a.surface}
        pr.log(f"screen add {a.name} ({a.surface})")
        pr.save()
        print(f"screen {a.name} registered ({a.surface})")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

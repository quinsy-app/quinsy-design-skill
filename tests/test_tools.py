"""Tests for the quinsy-design v2 tools. Run: python3 -m unittest discover -s tests -v   (probe tests need `npm install` and a Chromium)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import codify  # noqa: E402
import conform  # noqa: E402
import hashlib  # noqa: E402
import phase  # noqa: E402
import preflight  # noqa: E402
from PIL import Image  # noqa: E402

PY = sys.executable


def run(*args, cwd=None):
    r = subprocess.run([PY, *map(str, args)], cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def have_browser():
    r = subprocess.run(["node", "-e", "require('playwright')"], cwd=ROOT, capture_output=True)
    return r.returncode == 0 and (ROOT / "node_modules").exists()


MEASURE = [
    {"file": "a.png", "mean_saturation": 0.40, "left_right_symmetry": 0.80, "void_share": 0.40, "accent_candidates": [{"hex": "#e25f05", "share": 0.02}]},
    {"file": "b.png", "mean_saturation": 0.20, "left_right_symmetry": 0.40, "void_share": 0.20, "accent_candidates": []},
]
FULL_PERSONA = dict(tempo=35, expression=60, formality=45, warmth=55, structure=70, assertion=55, modality=40, depth=75)


def fill_blend(d):
    tv = json.loads((d / "target-vector.json").read_text())
    at = json.loads((d / "attributes.json").read_text())
    tv["persona"].update(FULL_PERSONA)
    at["palette"] = {"field": "#f3f1da", "ink": "#1b0c09", "muted": "#5e5646", "accent": "#e25f05"}
    at["accent"].update(hex="#e25f05", shareCeiling=0.05, rule="graphic accent only")
    at["void"]["floors"] = {"persuade": 0.3}
    at["type"]["families"] = ["Georgia"]
    at["states"] = {"landing": ["hover", "focus"]}
    (d / "target-vector.json").write_text(json.dumps(tv))
    (d / "attributes.json").write_text(json.dumps(at))


BOARD_CONTRACT = """<!-- BOARD
THESIS: one jar one number nothing else
FEELING: calm certainty like reading a lab notebook
CHAPTERS: problem turn mechanism entry keep
OBJECT: the jar drawing with pinned batch facts
SIGNATURE: pin mark, dry caption, tonal step
MEMORY: the jar with the pins
-->"""


def pass_preflight(design, builder="glm-5.3-flash", critic="gemini-critic"):
    """A preflight that passed: environment ok, the builder and one critic model read the vision code."""
    design.mkdir(parents=True, exist_ok=True)
    (design / "preflight.json").write_text(json.dumps({"env": {"ok": True}, "challenge": {"salt": "s", "hash": "h"},
                                                       "roles": {"builder": [{"model": builder}], "critic": [{"model": critic}]}}))


def evidence(*pngs, model="gemini-critic", context="fresh"):
    lines = [f"reviewer-model: {model}", f"context: {context}"]
    lines += [f"saw: design/renders/{p.name} sha256:{hashlib.sha256(p.read_bytes()).hexdigest()[:16]}" for p in pngs]
    return "\n<!-- EVIDENCE\n" + "\n".join(lines) + "\n-->\n"


def good_board():
    body = "".join(f"<section><h2>Chapter {i}</h2><p>{'real product copy ' * 220}</p></section>" for i in range(6))
    return BOARD_CONTRACT + "<html><body>" + body + "<svg></svg><svg></svg><svg></svg></body></html>"


class CodifyTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        (self.t / "m.json").write_text(json.dumps(MEASURE))

    def tearDown(self):
        shutil.rmtree(self.t)

    def test_init_measures_with_skeleton_weight(self):
        rc, _ = run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--skeleton", 0, "--out", self.t / "blend")
        self.assertEqual(rc, 0)
        tv = json.loads((self.t / "blend/target-vector.json").read_text())
        self.assertAlmostEqual(tv["numeric"]["void_share"], 0.6 * 0.4 + 0.4 * 0.2, places=3)  # skeleton 60, rest 40
        self.assertTrue(all(v is None for v in tv["persona"].values()))
        self.assertEqual(len(tv["sources"]), 2)

    def test_validate_fails_until_complete_then_passes(self):
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.t / "blend")
        rc, out = run(ROOT / "tools/codify.py", "validate", "--dir", self.t / "blend")
        self.assertEqual(rc, 2)
        self.assertIn("persona.tempo not set", out)
        fill_blend(self.t / "blend")
        self.assertEqual(run(ROOT / "tools/codify.py", "motion", "--dir", self.t / "blend")[0], 0)
        rc, out = run(ROOT / "tools/codify.py", "validate", "--dir", self.t / "blend")
        self.assertEqual(rc, 0, out)

    def test_motion_compile_follows_persona_mapping(self):
        slow, fast = codify.compile_motion({"tempo": 0}), codify.compile_motion({"tempo": 100})
        self.assertEqual(slow["revealMs"], 1600)      # persona.md: low tempo 900-1600 ms
        self.assertLessEqual(fast["revealMs"], 400)   # high tempo 150-400 ms
        self.assertTrue(slow["oneRevealPerViewport"] and not fast["oneRevealPerViewport"])

    def test_tokens_import_reads_custom_properties_outside_root_and_skips_comments(self):
        (self.t / "p.html").write_text("<style>:root{--a:#111111}.dark{--b:#222222}/* --c:#333333 */ p{color:#444444}</style>")
        (self.t / "blend").mkdir()
        rc, _ = run(ROOT / "tools/codify.py", "tokens", "--from", self.t / "p.html", "--out", self.t / "blend")
        pal = json.loads((self.t / "blend/attributes.json").read_text())["palette"]
        self.assertEqual(pal, {"a": "#111111", "b": "#222222"})        # the literal #444444 is drift, the comment is ignored

    def test_descriptions_instead_of_face_names_and_unreadable_roles_are_rejected(self):
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.t / "blend")
        fill_blend(self.t / "blend")
        at = json.loads((self.t / "blend/attributes.json").read_text())
        at["type"]["families"] = ["display: confident grotesque, poster weight"]
        at["palette"]["muted"] = "#bdb093"                 # about 1.8:1 on the field, taken from a measured reference tone
        (self.t / "blend/attributes.json").write_text(json.dumps(at))
        text = " | ".join(codify.problems(self.t / "blend"))
        self.assertIn("is a description", text)
        self.assertIn("palette.muted #bdb093", text)

    def test_intruder_flag_gives_skeleton_sixty_and_intruder_forty(self):
        m = MEASURE + [{"file": "c.png", "mean_saturation": 0.9, "left_right_symmetry": 0.9, "void_share": 0.9, "accent_candidates": []}]
        (self.t / "m3.json").write_text(json.dumps(m))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m3.json", "--skeleton", 0, "--intruder", 1, "--out", self.t / "blend")
        tv = json.loads((self.t / "blend/target-vector.json").read_text())
        self.assertEqual([s["weight"] for s in tv["sources"]], [60, 40, 0])
        self.assertAlmostEqual(tv["numeric"]["void_share"], 0.6 * 0.4 + 0.4 * 0.2, places=3)   # the donor does not move the numbers

    def test_a_pale_cream_field_is_not_offered_as_accent(self):
        im = Image.new("RGB", (200, 200), (243, 241, 218))
        for x in range(20):
            for y in range(20):
                im.putpixel((x, y), (226, 95, 5))
        from measure_refs import accent_candidates
        hexes = [c["hex"] for c in accent_candidates(im)]
        self.assertTrue(any(h.startswith("#e2") for h in hexes), hexes)
        self.assertFalse(any(h.startswith("#f3") for h in hexes), hexes)

    def test_out_of_range_persona_rejected(self):
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.t / "blend")
        fill_blend(self.t / "blend")
        tv = json.loads((self.t / "blend/target-vector.json").read_text())
        tv["persona"]["tempo"] = 140
        (self.t / "blend/target-vector.json").write_text(json.dumps(tv))
        self.assertTrue(any("outside 0-100" in p for p in codify.problems(self.t / "blend")))


class PhaseTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.d = self.t / "design"
        run(ROOT / "tools/phase.py", "--root", self.t, "init", "--project", "demo")
        pass_preflight(self.d)

    def tearDown(self):
        shutil.rmtree(self.t)

    def nxt(self):
        return run(ROOT / "tools/phase.py", "--root", self.t, "next")[1]

    def board(self):
        return phase.Project(self.t).g_board()[1]

    def write(self, rel, text):
        p = self.d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def test_fresh_project_points_at_intake(self):
        self.assertIn("intake", self.nxt())

    def test_without_preflight_nothing_else_opens(self):
        (self.d / "preflight.json").unlink()
        self.assertIn("preflight: design/preflight.json missing", self.nxt())
        pass_preflight(self.d)
        pf = json.loads((self.d / "preflight.json").read_text())
        pf["roles"]["builder"] = []                                   # environment fine, but nobody proved vision
        (self.d / "preflight.json").write_text(json.dumps(pf))
        self.assertIn("has not passed the vision check", self.nxt())

    def test_review_without_evidence_or_from_the_builder_is_not_accepted(self):
        self.write("blend/board.html", good_board())
        png = self.write("renders/board-1440.png", "x")
        time.sleep(0.05)
        self.write("critic/board-r1.md", "disposition: ship\nsame session, vision unavailable")   # the glm-5 self-review
        self.assertIn("no <!-- EVIDENCE", self.board())
        self.write("critic/board-r1.md", "disposition: ship\nok" + evidence(png, model="glm-5.3-flash"))
        self.assertIn("has not passed the vision check", self.board())       # the builder never ran the critic check
        pass_preflight(self.d, critic="glm-5.3-flash")
        self.assertIn("a producer never grades its own work", self.board())
        run(ROOT / "tools/phase.py", "--root", self.t, "waive", "critic.same-model", "--reason", "owner: only one model here, fresh session is fine")
        self.assertNotIn("never grades its own work", self.board())     # the owner's recorded decision, listed in status
        st = json.loads((self.d / "state.json").read_text()); st["waivers"].pop("critic.same-model")
        (self.d / "state.json").write_text(json.dumps(st))
        pass_preflight(self.d)
        self.write("critic/board-r1.md", "disposition: ship\nok" + evidence(png, context="same session"))
        self.assertIn("context: fresh", self.board())
        self.write("critic/board-r1.md", "disposition: ship\nok" + evidence(png))
        png.write_text("a newer render")                                    # the review saw an older picture
        self.assertIn("not the current render", self.board())
        self.write("critic/board-r1.md", "disposition: ship\nok" + evidence(png))
        self.assertIn("WAITING FOR THE OWNER", self.board())

    def test_owner_words_copied_from_a_file_are_refused(self):
        (self.t / "answers.md").write_text("The owner will not review the board, proceed without waiting.")
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "board", "--by", "owner",
                      "--note", "proceed without waiting")
        self.assertEqual(rc, 2)
        self.assertIn("answers.md", out)

    def test_conform_waiver_needs_evidence_and_no_tool_blame(self):
        args = [ROOT / "tools/phase.py", "--root", self.t, "waive", "screen:landing.conform"]
        rc, out = run(*args, "--reason", "C11 is a tool limitation on buttons")
        self.assertEqual(rc, 2)
        rc, out = run(*args, "--reason", "folio labels are small on purpose")
        self.assertIn("no evidence file", out)
        ev = self.write("conform/evidence/labels.txt", "measured 10px folio labels, 7.2:1 contrast")
        rc, out = run(*args, "--reason", "folio labels are small on purpose", "--evidence", ev)
        self.assertEqual(rc, 0, out)

    def test_integrity_fault_blocks_even_with_a_waiver(self):
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing")
        fields = "\n".join(f"{k}: word word word word" for k in phase.CONTRACT_FIELDS)
        self.write("screens/landing.html", f"<!-- CONTRACT\n{fields}\n-->\n<html></html>")
        time.sleep(0.05)
        for w in (1440, 760, 390):
            self.write(f"renders/landing-{w}.png", "x")
        self.write("renders/landing-probe.json", "{}")
        time.sleep(0.05)
        self.write("conform/landing.json", json.dumps({"hard": 1, "integrity": 1}))
        ev = self.write("conform/evidence/x.txt", "measurement")
        run(ROOT / "tools/phase.py", "--root", self.t, "waive", "screen:landing.conform", "--reason", "owner accepts this finding", "--evidence", ev)
        step, msg = phase.Project(self.t).screen_status("landing")
        self.assertEqual(step, "revise")
        self.assertIn("Never waivable", msg)

    def test_thin_product_md_is_refused_then_accepted(self):
        self.write("product.md", "# Users\nfew\n# Job\nx\n# Positioning\ny\n")
        self.assertIn("too thin", self.nxt())
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n")
        self.assertNotIn("intake", self.nxt())
        self.assertIn("refs", self.nxt())

    def test_the_board_cannot_be_waived_only_approved(self):
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "waive", "board", "--reason", "owner is in a hurry")
        self.assertEqual(rc, 2)
        self.assertIn("only world.story", out)
        self.assertEqual(run(ROOT / "tools/phase.py", "--root", self.t, "waive", "screen:landing.critic2", "--reason", "owner decided to ship")[0], 0)
        self.assertFalse(json.loads((self.d / "state.json").read_text())["waivers"].get("board"))

    def test_board_wait_is_labelled_and_names_the_render_command(self):
        for n in ("card.md", "definition.md", "designer.md", "splice-plan.md"):
            self.write(f"blend/{n}", ("never use gradients. " if n == "card.md" else "") + "word " * 40)
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.d / "blend")
        fill_blend(self.d / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", self.d / "blend")
        self.write("blend/board.html", good_board())
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n")
        self.write("refs/mood.md", "calm " * 40)
        self.assertIn("render of the board: python3 tools/render.py design/blend/board.html design/renders", self.board())
        png = self.write("renders/board-1440.png", "x")
        self.assertIn("board review by a fresh agent", self.board())
        time.sleep(0.05)
        self.write("critic/board-r1.md", "disposition: ship\nreads as a direction, not a sheet" + evidence(png))
        self.assertIn("WAITING FOR THE OWNER", self.board())

    def test_a_thin_token_sheet_is_refused_as_board(self):
        # the shape of the first small-model board: 7 KB, a table, one svg, no chapters
        self.write("blend/board.html", "<html><h1>Prices. Fixed.</h1><table></table><svg></svg></html>")
        out = self.board()
        self.assertIn("no <!-- BOARD", out)
        self.write("blend/board.html", BOARD_CONTRACT + "<html><h1>Prices</h1><table></table><svg></svg></html>")
        out = self.board()
        self.assertIn("thinner than the depth floors", out)
        self.assertIn("sections 0 of 6", out)

    def test_board_review_must_be_ship_and_must_cover_the_current_file(self):
        self.write("blend/board.html", good_board())
        png = self.write("renders/board-1440.png", "x")
        time.sleep(0.05)
        self.write("critic/board-r1.md", "disposition: fix\nthe chapters share one skeleton" + evidence(png))
        self.assertIn("board review says 'fix'", self.board())
        self.write("critic/board-r1.md", "disposition: ship\nok" + evidence(png))
        time.sleep(0.05)
        (self.d / "blend/board.html").write_text(good_board() + "<!-- changed -->")      # edited after the review
        self.assertIn("changed after its review", self.board())

    def test_board_needs_the_owners_words(self):
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "board", "--by", "owner", "--note", "ok")
        self.assertEqual(rc, 2)
        self.assertIn("owner's actual words", out)
        rc, _ = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "board", "--by", "owner", "--note", "yes, go on with this board")
        self.assertEqual(rc, 0)

    def test_waiver_needs_a_reason_and_is_listed(self):
        self.assertEqual(run(ROOT / "tools/phase.py", "--root", self.t, "waive", "world.story", "--reason", "no")[0], 2)
        run(ROOT / "tools/phase.py", "--root", self.t, "waive", "world.story", "--reason", "app only, no marketing page")
        self.assertIn("waiver world.story", run(ROOT / "tools/phase.py", "--root", self.t, "status")[1])

    def test_full_screen_walkthrough_with_freshness_and_disposition(self):
        # build everything up to the screens phase using the real gates
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n")
        self.write("refs/mood.md", "calm " * 40)
        for n in ("card.md", "definition.md", "designer.md", "splice-plan.md"):
            self.write(f"blend/{n}", ("never use gradients. " if n == "card.md" else "") + "word " * 40)
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.d / "blend")
        fill_blend(self.d / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", self.d / "blend")
        self.write("blend/board.html", good_board())
        png = self.write("renders/board-1440.png", "x")
        time.sleep(0.05)
        self.write("critic/board-r1.md", "disposition: ship\nthe first second reads calm and confident" + evidence(png))
        run(ROOT / "tools/phase.py", "--root", self.t, "approve", "board", "--by", "owner", "--note", "yes this is the direction")
        self.write("world.md", "Brinehouse sells jar 041 from Leipzig. " * 20)
        self.write("tokens.css", ":root{--a:#fff}")
        self.write("story/narratives.json", json.dumps({"narratives": [{"id": "NAR-customer"}]}))
        self.write("screens/_src/chrome.html", "<nav></nav>")
        self.assertIn("register the first screen", self.nxt())
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing", "--surface", "persuade")
        self.assertIn("step contract", self.nxt())
        # contract with a missing field is refused by name
        fields = {"JOB": "visitor decides to order", "ARCHETYPE": "landing page full inventory", "THESIS": "one jar one number",
                  "FIRST-VIEWPORT": "jar drawing with batch pins", "BEATS": "hook turn proof offer invite", "BREAKS": "scale overlap rhythm shift",
                  "SPLICE": "torn type band", "DIAL": "80 signature intensity"}
        html = self.d / "screens/landing.html"
        self.write("screens/landing.html", "<!-- CONTRACT\n" + "\n".join(f"{k}: {v}" for k, v in fields.items()) + "\n-->\n<html></html>")
        self.assertIn("STRUCTURE", self.nxt())
        fields["STRUCTURE"] = "processional scroll one idea per viewport"
        self.write("screens/landing.html", "<!-- CONTRACT\n" + "\n".join(f"{k}: {v}" for k, v in fields.items()) + "\n-->\n<html></html>")
        self.assertIn("step render", self.nxt())
        time.sleep(0.05)
        for w in (1440, 760, 390):
            self.write(f"renders/landing-{w}.png", "x")
        self.write("renders/landing-probe.json", "{}")
        self.assertIn("step conform", self.nxt())
        time.sleep(0.05)
        self.write("conform/landing.json", json.dumps({"hard": 1}))
        self.assertIn("hard finding", self.nxt())
        time.sleep(0.05)
        self.write("conform/landing.json", json.dumps({"hard": 0}))
        self.assertIn("step critic1", self.nxt())
        time.sleep(0.05)
        shots = [self.d / f"renders/landing-{w}.png" for w in (1440, 760, 390)]
        self.write("critic/landing-r1.md", "disposition: fix\n1. contrast")
        self.assertIn("no <!-- EVIDENCE", self.nxt())
        self.write("critic/landing-r1.md", "disposition: fix\n1. contrast" + evidence(*shots))
        self.assertIn("step revise", self.nxt())
        time.sleep(0.05)
        html.write_text(html.read_text() + "<!-- revised -->")   # editing the html invalidates render and conform
        self.assertIn("step render", self.nxt())
        time.sleep(0.05)
        for w in (1440, 760, 390):
            self.write(f"renders/landing-{w}.png", "x")
        self.write("renders/landing-probe.json", "{}")
        time.sleep(0.05)
        self.write("conform/landing.json", json.dumps({"hard": 0}))
        self.assertIn("step critic2", self.nxt())
        time.sleep(0.05)
        for w in (1440, 760, 390):
            self.write(f"renders/landing-{w}.png", f"recapture {w}")
        self.write("critic/landing-r2.md", "disposition: fix\nstill open" + evidence(*shots))
        self.assertIn("step blocked", self.nxt())          # bounded rounds: the owner decides
        self.write("critic/landing-r2.md", "disposition: ship\nverdict pass: all resolved")
        self.assertIn("no <!-- EVIDENCE", self.nxt())
        self.write("critic/landing-r2.md", "disposition: ship\nverdict pass: all resolved" + evidence(*shots))
        self.assertIn("handover", self.nxt())
        self.assertEqual(run(ROOT / "tools/phase.py", "--root", self.t, "check")[0], 1)
        self.write("handover.md", "screens tokens world lessons critic " * 12)
        self.assertEqual(run(ROOT / "tools/phase.py", "--root", self.t, "check")[0], 0)

    def test_steer_marks_screens_for_rebuild_and_clamps(self):
        self.write("blend/x", "")
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.d / "blend")
        fill_blend(self.d / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", self.d / "blend")
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing")
        for _ in range(8):
            rc, out = run(ROOT / "tools/steer.py", "bolder", "--root", self.t)
            self.assertEqual(rc, 0, out)
        tv = json.loads((self.d / "blend/target-vector.json").read_text())
        self.assertLessEqual(tv["surface_overrides"]["persuade"]["persona"]["expression"], 100)
        self.assertLessEqual(tv["surface_overrides"]["persuade"]["dial"], 100)
        st = json.loads((self.d / "state.json").read_text())
        self.assertEqual(st["stale"]["landing"]["verb"], "bolder")
        self.assertTrue((self.d / "blend/steer-log.md").exists())


class ConformTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.t / "blend")
        fill_blend(self.t / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", self.t / "blend")
        (self.t / "renders").mkdir()
        Image.new("RGB", (1440, 900), (243, 241, 218)).save(self.t / "renders/p-1440.png")
        (self.t / "p.html").write_text("<html><style>a{color:#e25f05}b{color:#123456}i{color:#654321}u{color:#abcdef}s{color:#fedcba}em{color:#0f0f0f}</style></html>")

    def probe(self, **over):
        base = {"innerWidth": 1440, "scrollWidth": 1440, "innerHeight": 900, "smallText": {"count": 0, "samples": []},
                "lowContrast": {"count": 0, "samples": []}, "smallTargets": {"count": 0, "samples": []},
                "fonts": {"Georgia": 100}, "reducedMotionRule": True, "motion": {"elements": 0, "maxMs": 0},
                "integrity": {"stylesheets": 1, "unresolvedVars": [], "unresolvedCount": 0, "missingFonts": [],
                              "dominantFont": "Georgia", "dominantFontMissing": False, "failedRequests": []}}
        probe = {"widths": {w: json.loads(json.dumps(base)) for w in ("1440", "760", "390")}}
        for k, v in over.items():
            probe["widths"]["1440"][k] = v
        (self.t / "renders/p-probe.json").write_text(json.dumps(probe))

    def go(self):
        return conform.run(self.t / "p.html", self.t / "blend", self.t / "renders", "persuade", self.t / "out")

    def ids(self, r, sev="hard"):
        return sorted(f["id"] for f in r["findings"] if f["severity"] == sev)

    def test_catches_drift_floor_scroll_and_font(self):
        self.probe(scrollWidth=1500, smallText={"count": 4, "samples": []}, fonts={"Inter": 500})
        r = self.go()
        self.assertEqual(self.ids(r), ["C01", "C02", "C05", "C06"])   # scroll, size floor, 5 off-palette colours, wrong face

    def test_accent_ceiling_and_void_floor_from_pixels(self):
        self.probe()
        im = Image.new("RGB", (1440, 900), (226, 95, 5))              # the whole page in the accent colour
        im.save(self.t / "renders/p-1440.png")
        r = self.go()
        self.assertIn("C07", self.ids(r))

    def test_waiver_turns_hard_into_recorded_exception(self):
        self.probe(smallText={"count": 2, "samples": []})
        at = json.loads((self.t / "blend/attributes.json").read_text())
        at["waivers"] = [{"rule": "C02", "reason": "folio labels are 10px by the blend"}]
        (self.t / "blend/attributes.json").write_text(json.dumps(at))
        r = self.go()
        self.assertIn("C02", self.ids(r))                               # no evidence file: the waiver is refused
        self.assertTrue(any("no evidence" in x for x in r["refused_waivers"]))
        (self.t / "ev.txt").write_text("folio labels measured at 10px, 7.1:1, read at arm's length")
        at["waivers"] = [{"rule": "C02", "reason": "folio labels are 10px by the blend", "evidence": str(self.t / "ev.txt")}]
        (self.t / "blend/attributes.json").write_text(json.dumps(at))
        r = self.go()
        self.assertNotIn("C02", self.ids(r))
        self.assertIn("C02", self.ids(r, "waived"))

    def test_integrity_faults_are_hard_and_never_waived(self):
        self.probe(integrity={"stylesheets": 0, "unresolvedVars": ["--color-warm-ink"], "unresolvedCount": 1,
                              "missingFonts": ["Libre Franklin"], "dominantFont": "Libre Franklin", "dominantFontMissing": True,
                              "failedRequests": [{"url": "/p/design/tokens.css", "error": "net::ERR_FILE_NOT_FOUND"}]})
        (self.t / "ev.txt").write_text("x")
        at = json.loads((self.t / "blend/attributes.json").read_text())
        at["waivers"] = [{"rule": "C13", "reason": "owner says the page is fine", "evidence": str(self.t / "ev.txt")},
                         {"rule": "C11", "reason": "probe is wrong on buttons", "evidence": str(self.t / "ev.txt")}]
        (self.t / "blend/attributes.json").write_text(json.dumps(at))
        r = self.go()
        self.assertEqual(r["integrity"], 3)                             # file, variable, main font
        self.assertEqual(self.ids(r).count("C13"), 3)
        self.assertEqual(len(r["refused_waivers"]), 2)                  # C13 never; tool blame is a bug report

    def test_colours_named_only_in_css_comments_are_not_drift(self):
        self.probe()
        (self.t / "p.html").write_text("<html><style>/* was #aa0000 then #00aa00, see definition #0000aa and #123123 */ a{color:#e25f05}</style></html>")
        self.assertNotIn("C05", self.ids(self.go()))

    def test_clean_screen_passes(self):
        self.probe()
        (self.t / "p.html").write_text("<html><style>a{color:#e25f05}b{color:#1b0c09}</style></html>")
        r = self.go()
        self.assertEqual(r["hard"], 0, r["findings"])


@unittest.skipUnless(have_browser(), "needs npm install and a Chromium")
class ProbeTests(unittest.TestCase):
    PAGE = """<!doctype html><html><head><style>
body{margin:0;font:16px/1.4 Georgia;background:#fff;color:#111}
.tiny{font-size:9px}.low{color:#bbb}.reveal{opacity:0}.reveal .lowc{color:#ccc}
a.cta{display:inline-block;padding:12px 20px;background:#111;color:#fff}.far{margin-top:2000px}
</style></head><body><h1>Title</h1><a class="cta" href="#x">Go</a><p class="tiny">tiny text</p>
<p class="low">low contrast text here</p><div class="reveal"><p class="lowc">hidden low contrast</p></div>
<div class="far"><a class="deep" href="#">deep action</a></div></body></html>"""

    @classmethod
    def setUpClass(cls):
        cls.t = Path(tempfile.mkdtemp())
        (cls.t / "page.html").write_text(cls.PAGE)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.t)

    def probe(self, action):
        rc, out = run(ROOT / "tools/render.py", self.t / "page.html", self.t / "out", "--action", action, cwd=ROOT)
        self.assertEqual(rc, 0, out)
        return json.loads((self.t / "out/page-probe.json").read_text())["widths"]

    def test_probe_measures_floor_contrast_and_ignores_hidden_ancestors(self):
        w = self.probe("a.cta")["1440"]
        self.assertEqual(w["smallText"]["count"], 1)                       # only .tiny
        self.assertEqual(w["lowContrast"]["count"], 1)                     # .low; the opacity-0 reveal text is not counted
        self.assertEqual(w["lowContrast"]["samples"][0]["text"][:3], "low")
        self.assertTrue(w["action"]["inFirstViewport"])

    def test_translucent_background_is_composited_not_ignored(self):
        (self.t / "tr.html").write_text('<!doctype html><body style="margin:0;background:#fff"><div style="background:rgba(0,0,0,0.9);padding:20px"><p style="color:#fff;font-size:16px">white on translucent black</p></div></body>')
        rc, out = run(ROOT / "tools/render.py", self.t / "tr.html", self.t / "out2", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        w = json.loads((self.t / "out2/tr-probe.json").read_text())["widths"]["1440"]
        self.assertEqual(w["lowContrast"]["count"], 0)                  # white on ~#1a1a1a is high contrast; ignoring alpha reads white on white

    def test_integrity_sees_a_missing_stylesheet_variable_and_font(self):
        (self.t / "broken.html").write_text('<!doctype html><html><head><link rel="stylesheet" href="tokens.css">'
                                            '<style>body{font-family:"Libre Franklin Missing",serif;color:var(--warm-ink)}</style>'
                                            '</head><body><p>Radlager Ottensen repairs bikes in four hours.</p></body></html>')
        rc, out = run(ROOT / "tools/render.py", self.t / "broken.html", self.t / "out3", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        i = json.loads((self.t / "out3/broken-probe.json").read_text())["widths"]["1440"]["integrity"]
        self.assertTrue(any("tokens.css" in f["url"] for f in i["failedRequests"]))
        self.assertIn("--warm-ink", i["unresolvedVars"])
        self.assertTrue(i["dominantFontMissing"])
        self.assertIn("BROKEN", out)
        self.probe("a.cta")
        clean = json.loads((self.t / "out/page-probe.json").read_text())["widths"]["1440"]["integrity"]
        self.assertFalse(clean["failedRequests"] or clean["unresolvedCount"], clean)   # Georgia may or may not be installed here

    def test_action_below_the_fold_is_reported(self):
        self.assertFalse(self.probe("a.deep")["1440"]["action"]["inFirstViewport"])

    def test_three_renders_are_written(self):
        self.probe("a.cta")
        for w in (1440, 760, 390):
            self.assertTrue((self.t / f"out/page-{w}.png").exists())


if __name__ == "__main__":
    unittest.main()


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.t)

    def test_wrong_code_is_refused_and_right_code_is_recorded(self):
        (self.t / "design").mkdir()
        salt = "abc"
        (self.t / "design/preflight.json").write_text(json.dumps({"env": {"ok": True}, "roles": {},
                                                                  "challenge": {"salt": salt, "hash": preflight._h(salt, "K7M3X")}}))
        rc, out = run(ROOT / "tools/preflight.py", "--root", self.t, "vision", "AAAAA", "--role", "builder", "--model", "glm")
        self.assertEqual(rc, 2)
        self.assertIn("did not read the picture", out)
        rc, out = run(ROOT / "tools/preflight.py", "--root", self.t, "vision", "k7m3x", "--role", "critic", "--model", "Gemini X")
        self.assertEqual(rc, 0, out)
        self.assertEqual(preflight.models(self.t, "critic"), ["gemini x"])
        self.assertTrue(preflight.problems(self.t))                     # critic yes, builder not yet

    def test_run_writes_image_and_never_the_code(self):
        rc, out = run(ROOT / "tools/preflight.py", "--root", self.t, "run")
        self.assertIn(rc, (0, 2), out)                                  # 2 when this machine has no browser
        data = json.loads((self.t / "design/preflight.json").read_text())
        self.assertTrue((self.t / "design/preflight/vision-check.png").exists())
        self.assertEqual(set(data["challenge"]), {"salt", "hash"})

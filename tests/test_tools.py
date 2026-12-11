"""Tests for the quinsy-design v2 tools. Run: python3 -m unittest discover -s tests -v   (probe tests need `npm install` and a Chromium)."""
import json
import re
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
import lessons  # noqa: E402
import phase  # noqa: E402
import preflight  # noqa: E402
import recipes  # noqa: E402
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
MOTIF: the jar curve carries the batch dates
VARIANT: from v2 the cropped jar and pins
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
        fields = "\n".join(f"{k}: " + ("hook r01 then own ledger" if k == "RECIPES" else "word word word word") for k in phase.CONTRACT_FIELDS)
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

    def make_variants(self, roles=("assigned", "alternative", "default")):
        for n, ro in zip(("v1", "v2", "v3"), roles):
            self.write(f"blend/variants/{n}.html", f"<!-- VARIANT\nROLE: {ro}\nIDEA: a different first viewport idea\n"
                       f"RECIPES: hook r01 then r04\n-->\n<html></html>")
        time.sleep(0.05)
        for n in ("v1", "v2", "v3"):
            self.write(f"renders/{n}-1440.png", "x")

    def test_object_section_is_required(self):
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n")
        self.assertIn("tangible thing", self.nxt())

    def test_reference_genre_gate(self):
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n# Object\n{body}\n")
        for i in range(3):
            self.write(f"refs/{i}.png", "x")
        self.write("refs/measure.json", "[]")
        for i in range(3):
            self.write(f"refs/{i}-read.md", "a read without the lines")
        nxt = self.nxt()
        self.assertIn("category-default.md", nxt)
        self.assertIn("role: feel|anti", nxt)
        self.write("refs/category-default.md", "dark page, glowing gradient, three feature cards " * 5)
        for i, (ro, cat) in enumerate((("feel", "own"), ("feel", "other"), ("anti", "other"))):
            self.write(f"refs/{i}-read.md", f"- role: {ro}\n- category: {cat}\n")
        self.assertIn("only 1 feel reference", self.nxt())         # run E: a set of AI-tool pages teaches the AI-tool page
        self.write("refs/0-read.md", "role: feel\ncategory: other\n")
        self.assertIn("blend", self.nxt())
        self.write("refs/0-read.md", "role: feel\ncategory: own\n")
        run(ROOT / "tools/phase.py", "--root", self.t, "waive", "refs.genre", "--reason", "owner: these are the products we compete with")
        self.assertIn("blend", self.nxt())

    def test_variants_need_three_roles_renders_and_the_owners_pick(self):
        g = lambda: phase.Project(self.t).g_variants()[1]
        self.assertIn("variants/v1.html", g())
        self.make_variants(roles=("assigned", "assigned", "default"))
        self.assertIn("one ROLE each", g())
        self.make_variants()
        self.assertIn("WAITING FOR THE OWNER", g())
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "variant", "--by", "owner", "--note", "the second one please")
        self.assertEqual(rc, 2)
        run(ROOT / "tools/phase.py", "--root", self.t, "approve", "variant", "--pick", "v3", "--by", "owner", "--note", "the third one please")
        ok, _ = phase.Project(self.t).g_variants()
        self.assertTrue(ok)
        self.write("blend/board.html", good_board())                 # the board names v2, the owner picked v3
        self.assertIn("must name the owner's pick v3", self.board())
        self.assertIn("(pick v3)", run(ROOT / "tools/phase.py", "--root", self.t, "status")[1])

    def test_contract_recipes_must_exist(self):
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing")
        base = {k: "word word word word" for k in phase.CONTRACT_FIELDS}
        for rl, expect in (("hook r99 then r01", "do not exist: r99"), ("hook big then small", "one entry per section")):
            base["RECIPES"] = rl
            self.write("screens/landing.html", "<!-- CONTRACT\n" + "\n".join(f"{k}: {v}" for k, v in base.items()) + "\n-->")
            self.assertIn(expect, phase.Project(self.t).screen_status("landing")[1])

    def test_next_names_the_step_card_and_the_card_exists(self):
        m = re.search(r"\[read only: (cards/[a-z0-9-]+\.md)\]", self.nxt())
        self.assertTrue(m, self.nxt())
        self.assertTrue((ROOT / m.group(1)).exists())
        for f in (ROOT / "cards").glob("*.md"):
            self.assertLess(len(f.read_text().split()), 260, f.name)       # a card is short enough for a small model

    def test_too_many_or_contradicting_lessons_hold_the_board(self):
        blocks = "".join(f"## L{i} rule {i}\nstatus: active\ncheck: sight\nrule: the label {i} sits on the margin rail\n\n" for i in range(1, 9))
        self.write("blend/lessons.md", blocks)
        self.assertIn("at most 7", " ".join(phase.Project(self.t).lesson_problems()))
        self.write("blend/lessons.md", "## L1 dark hero\nstatus: active\ncheck: sight\nrule: the hero band stays dark and heavy\n\n"
                   "## L2 light hero\nstatus: active\ncheck: sight\nrule: make the hero band light and open\n")
        self.assertIn("L1 and L2", " ".join(phase.Project(self.t).lesson_problems()))
        self.write("blend/board.html", "<section></section>")
        self.assertIn("lessons: L1 and L2", self.board())

    def test_assembler_mode_refuses_an_own_composition(self):
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing")
        base = {k: "word word word word" for k in phase.CONTRACT_FIELDS}
        base["RECIPES"] = "hook r01 then own"
        self.write("screens/landing.html", "<!-- CONTRACT\n" + "\n".join(f"{k}: {v}" for k, v in base.items()) + "\n-->")
        self.assertNotIn("assembler mode", phase.Project(self.t).screen_status("landing")[1])
        self.write("blend/attributes.json", json.dumps({"mode": "assembler"}))
        self.assertIn("assembler mode", phase.Project(self.t).screen_status("landing")[1])

    def test_board_with_repeated_chapter_skeletons_is_refused(self):
        self.write("blend/board.html", good_board())
        self.write("renders/board-1440.png", "x")
        secs = [{"index": i, "height": 500, "fingerprint": "rows:1-1-3|cols:12|inner:3|head:l|eq:3|media:0", "eqRow": 3,
                 "recipe": None, "beat": None} for i in range(4)]
        self.write("renders/board-probe.json", json.dumps({"widths": {"1440": {"sections": secs}}}))
        out = self.board()
        self.assertIn("board C15", out)
        self.assertIn("board C16", out)

    def test_board_round_two_ship_counts_and_round_three_needs_the_owner(self):
        self.write("blend/board.html", good_board())
        png = self.write("renders/board-1440.png", "x")
        time.sleep(0.05)
        self.write("critic/board-r1.md", "disposition: fix\nobject unfinished" + evidence(png))
        self.assertIn("board review says 'fix'", self.board())
        time.sleep(0.05)
        self.write("critic/board-r2.md", "disposition: ship\nresolved" + evidence(png))
        self.assertIn("WAITING FOR THE OWNER", self.board())            # a fixed board is not stuck on its first verdict
        self.write("critic/board-r2.md", "disposition: fix\n5 partial" + evidence(png))
        self.assertIn("rounds are bounded", self.board())
        time.sleep(0.05)
        self.write("critic/board-r3.md", "disposition: ship\nok" + evidence(png))
        self.assertIn("needs the owner's words", self.board())
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "round3", "--by", "owner", "--note", "one more round please")
        self.assertEqual(rc, 2)
        rc, out = run(ROOT / "tools/phase.py", "--root", self.t, "approve", "round3", "--target", "board", "--by", "owner",
                      "--note", "one more round please")
        self.assertEqual(rc, 0, out)
        self.assertIn("WAITING FOR THE OWNER", self.board())

    def test_screen_round_three_with_the_owners_words(self):
        run(ROOT / "tools/phase.py", "--root", self.t, "screen", "add", "landing")
        fields = "\n".join(f"{k}: " + ("hook r01 then own ledger" if k == "RECIPES" else "word word word word") for k in phase.CONTRACT_FIELDS)
        self.write("screens/landing.html", f"<!-- CONTRACT\n{fields}\n-->\n<html></html>")
        time.sleep(0.05)
        for w in (1440, 760, 390):
            self.write(f"renders/landing-{w}.png", "x")
        self.write("renders/landing-probe.json", "{}")
        time.sleep(0.05)
        self.write("conform/landing.json", json.dumps({"hard": 0}))
        shots = [self.d / f"renders/landing-{w}.png" for w in (1440, 760, 390)]
        time.sleep(0.05)
        self.write("critic/landing-r1.md", "disposition: ship\nok" + evidence(*shots))
        self.write("critic/landing-r2.md", "disposition: fix\nstill open" + evidence(*shots))
        self.assertIn("approve round3 --target landing", phase.Project(self.t).screen_status("landing")[1])
        run(ROOT / "tools/phase.py", "--root", self.t, "approve", "round3", "--target", "landing", "--by", "owner", "--note", "go one more round")
        self.assertEqual(phase.Project(self.t).screen_status("landing")[0], "critic3")
        time.sleep(0.05)
        self.write("critic/landing-r3.md", "disposition: ship\nresolved" + evidence(*shots))
        self.assertEqual(phase.Project(self.t).screen_status("landing")[0], "done")

    def test_thin_product_md_is_refused_then_accepted(self):
        self.write("product.md", "# Users\nfew\n# Job\nx\n# Positioning\ny\n")
        self.assertIn("too thin", self.nxt())
        body = "word " * 12
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n# Object\n{body}\n")
        self.assertTrue(self.nxt().startswith("NEXT: refs"))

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
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n# Object\n{body}\n")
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
        self.write("product.md", f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n# Object\n{body}\n")
        self.write("refs/mood.md", "calm " * 40)
        self.write("refs/category-default.md", "dark page, glowing gradient, three feature cards " * 5)
        for n in ("card.md", "definition.md", "designer.md", "splice-plan.md"):
            self.write(f"blend/{n}", ("never use gradients. " if n == "card.md" else "") + "word " * 40)
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", self.d / "blend")
        fill_blend(self.d / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", self.d / "blend")
        self.assertIn("variants", self.nxt())
        self.make_variants()
        run(ROOT / "tools/phase.py", "--root", self.t, "approve", "variant", "--pick", "v2", "--by", "owner", "--note", "the second one, the cropped jar")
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
                  "FIRST-VIEWPORT": "jar drawing with batch pins", "OBJECT": "jar 041 with batch date",
                  "BEATS": "hook turn proof offer invite", "RECIPES": "hook r01, turn r04, proof r06, invitation r12", "BREAKS": "scale overlap rhythm shift",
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

    def sec(self, i, fp, eq=0, recipe=None, beat="hook", h=500):
        return {"index": i, "height": h, "fingerprint": fp, "eqRow": eq, "recipe": recipe, "beat": beat}

    def test_repeated_skeletons_and_card_stacks(self):
        a, b, c = "rows:2|cols:5:7|inner:0|head:l|eq:0|media:0", "rows:1-1|cols:12|inner:3|head:c|eq:3|media:0", "rows:3|cols:4:4:4|inner:0|head:l|eq:0|media:1"
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, a, recipe="r01"), self.sec(1, a, recipe="r04")])}
        self.assertTrue(res["C15"])                                   # two in a row
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, a, recipe="r01"), self.sec(1, c, recipe="r01")])}
        self.assertTrue(res["C15"])                                   # one recipe twice
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, b, 3, "r01"), self.sec(1, a, 0, "r04"), self.sec(2, b, 3, "r06")])}
        self.assertTrue(res["C16"])
        self.assertNotIn("C15", res)
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, b, 3, "r01"), self.sec(1, a, 0, "r04")])}
        self.assertFalse(res["C16"])                                  # one card row is advisory
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, a), self.sec(1, a)], "operate")}
        self.assertFalse(res["C15"])                                  # app screens: advisory
        res = {f[0]: f[1] for f in conform.skeleton_findings([self.sec(0, a, recipe=None, beat=None), self.sec(1, c, recipe="r02")])}
        self.assertFalse(res["C17"])
        self.assertEqual(conform.skeleton_findings([self.sec(0, a, h=40), self.sec(1, a, h=40)]), [])   # strips are not sections

    def test_section_findings_reach_the_report(self):
        a = "rows:2|cols:5:7|inner:0|head:l|eq:0|media:0"
        self.probe(sections=[self.sec(0, a, recipe="r01"), self.sec(1, a, recipe="r04")])
        self.assertIn("C15", self.ids(self.go()))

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

    def test_placeholder_text_is_hard_and_empty_shape_groups_advisory(self):
        self.probe(placeholders={"text": 2, "textSamples": [{"el": "p", "text": "Lorem ipsum"}], "emptyGroups": 1, "groupSamples": []})
        r = self.go()
        self.assertIn("C18", self.ids(r))
        self.assertIn("C19", self.ids(r, "advisory"))

    def test_accent_flooding_one_viewport_is_caught_under_the_page_ceiling(self):
        self.probe()
        im = Image.new("RGB", (1440, 4500), (243, 241, 218))
        im.paste((226, 95, 5), (0, 0, 1440, 180))                       # 20 % of the first viewport, 4 % of the page
        im.save(self.t / "renders/p-1440.png")
        c07 = [f for f in self.go()["findings"] if f["id"] == "C07"]
        self.assertTrue(c07 and "viewport 1" in c07[0]["message"], c07)

    def test_assembler_mode_makes_a_section_without_recipe_hard(self):
        a, c = "rows:2|cols:5:7|inner:0|head:l|eq:0|media:0", "rows:3|cols:4:4:4|inner:0|head:l|eq:0|media:1"
        secs = [self.sec(0, a, recipe=None, beat=None), self.sec(1, c, recipe="r02")]
        self.assertFalse(dict((f[0], f[1]) for f in conform.skeleton_findings(secs))["C17"])
        self.assertTrue(dict((f[0], f[1]) for f in conform.skeleton_findings(secs, assembler=True))["C17"])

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

    def test_overflow_hidden_on_the_root_does_not_hide_a_too_wide_element(self):
        page = ("<!doctype html><html><head><style>html,body{overflow-x:hidden;margin:0}.wide{width:420px;height:40px;background:#111}"
                ".clip{overflow:hidden;width:100%}.clip .inner{width:900px;height:20px;background:#333}</style></head><body>"
                "<div class='wide'></div><div class='clip'><div class='inner'></div></div><svg viewBox='0 0 1200 200' width='100%'>"
                "<text x='10' y='100' font-size='14'>tiny label</text></svg></body></html>")
        (self.t / "hidden.html").write_text(page)
        rc, out = run(ROOT / "tools/render.py", self.t / "hidden.html", self.t / "out", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        w = json.loads((self.t / "out/hidden-probe.json").read_text())["widths"]
        self.assertEqual(w["390"]["scrollWidth"], 390)                    # the mask works on scrollWidth ...
        self.assertTrue(w["390"]["overflow"]["rootHidden"])
        self.assertEqual(w["390"]["overflow"]["count"], 1)                # ... but the wide block is seen; the clipped one is not counted
        self.assertEqual(w["1440"]["overflow"]["count"], 0)
        self.assertGreaterEqual(w["390"]["svgSmallText"]["count"], 1)     # 14 units in a 1200 viewBox at 390 is about 4.5 px
        self.assertEqual(w["1440"]["svgSmallText"]["count"], 0)

    def test_card_page_is_caught_and_the_recipe_deck_is_not(self):
        card = '<div style="padding:16px;border:1px solid #111"><h3>Fast setup</h3><p>Get going in minutes with our tools.</p></div>'
        sec = ('<section style="padding:60px 40px"><h2 style="text-align:center">Why teams love it</h2><p>Everything you need.</p>'
               '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">' + card * 3 + '</div></section>')
        (self.t / "slop.html").write_text("<!doctype html><html><body style='margin:0;font:16px Georgia'>" + sec * 3 + "</body></html>")
        rc, out = run(ROOT / "tools/render.py", self.t / "slop.html", self.t / "out", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        secs = json.loads((self.t / "out/slop-probe.json").read_text())["widths"]["1440"]["sections"]
        self.assertEqual(len(secs), 3)
        self.assertTrue(all(s["eqRow"] == 3 for s in secs))
        found = {f[0]: f[1] for f in conform.skeleton_findings(secs)}
        self.assertTrue(found["C15"] and found["C16"])
        rc, out = run(ROOT / "tools/recipes.py", "sheet", "--out", self.t / "deck.html")
        self.assertEqual(rc, 0, out)
        rc, out = run(ROOT / "tools/render.py", self.t / "deck.html", self.t / "out", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        p = json.loads((self.t / "out/deck-probe.json").read_text())["widths"]["1440"]
        self.assertEqual(len(p["sections"]), len(recipes.deck()))
        hard = [f for f in conform.skeleton_findings(p["sections"]) if f[1]]
        self.assertEqual(hard, [], hard)                              # twenty recipes, twenty skeletons
        self.assertEqual(p["integrity"]["unresolvedCount"], 0)
        for w in ("1440", "760", "390"):
            pw = json.loads((self.t / "out/deck-probe.json").read_text())["widths"][w]
            self.assertLessEqual(pw["scrollWidth"], pw["innerWidth"], w)
            self.assertEqual(pw["lowContrast"]["count"], 0, (w, pw["lowContrast"]["samples"][:3]))
            self.assertEqual(pw["overflow"]["count"], 0, (w, pw["overflow"]["samples"]))
            self.assertEqual(pw["svgSmallText"]["count"], 0, (w, pw["svgSmallText"]["samples"]))

    def test_placeholders_are_found_and_labelled_ornaments_are_not(self):
        bars = '<div style="height:12px;background:#ccc;margin:4px"></div>' * 3
        (self.t / "ph.html").write_text("<!doctype html><html><body style='font:16px Georgia'><h1>Kiln log</h1>"
                                        "<p>Lorem ipsum dolor sit amet</p><div class='chart'>" + bars + "</div>"
                                        "<div aria-label='glaze stripes'>" + bars + "</div></body></html>")
        rc, out = run(ROOT / "tools/render.py", self.t / "ph.html", self.t / "out", cwd=ROOT)
        self.assertEqual(rc, 0, out)
        ph = json.loads((self.t / "out/ph-probe.json").read_text())["widths"]["1440"]["placeholders"]
        self.assertEqual(ph["text"], 1, ph)
        self.assertEqual(ph["emptyGroups"], 1, ph)

    def test_action_below_the_fold_is_reported(self):
        self.assertFalse(self.probe("a.deep")["1440"]["action"]["inFirstViewport"])

    def test_three_renders_are_written(self):
        self.probe("a.cta")
        for w in (1440, 760, 390):
            self.assertTrue((self.t / f"out/page-{w}.png").exists())


if __name__ == "__main__":
    unittest.main()


class RecipeDeckTests(unittest.TestCase):
    def test_deck_is_complete_and_every_recipe_names_its_slop_twin(self):
        self.assertEqual(recipes.problems(), [])
        d = recipes.deck()
        self.assertGreaterEqual(len(d), 20)
        self.assertEqual(len({r["slop-twin"] for r in d}), len(d))
        beats = {b for r in d for b in r["beats"]}
        for b in ("hook", "situation", "turn", "how", "proof", "offer", "invitation", "app-now", "app-work"):
            self.assertIn(b, beats)

    def test_list_filters_and_unknown_ids_are_refused(self):
        rc, out = run(ROOT / "tools/recipes.py", "list", "--beat", "offer")
        self.assertEqual(rc, 0)
        self.assertIn("r11", out)
        self.assertNotIn("r01", out)
        t = Path(tempfile.mkdtemp())
        rc, out = run(ROOT / "tools/recipes.py", "sheet", "--out", t / "s.html", "--ids", "r01,r77")
        self.assertEqual(rc, 2)
        shutil.rmtree(t)


class HookTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.home = self.t / "_home"
        self.env = dict(os.environ, QUINSY_DESIGN_HOME=str(self.home))
        self.proj = self.t / "proj"
        self.proj.mkdir()
        run(ROOT / "tools/phase.py", "--root", self.proj, "init", "--project", "demo")
        pass_preflight(self.proj / "design")

    def tearDown(self):
        shutil.rmtree(self.t)

    def hook(self, *args, payload=None):
        r = subprocess.run([PY, str(ROOT / "tools/hook.py"), *map(str, args), "--root", str(self.proj)],
                           input=json.dumps(payload or {}), capture_output=True, text=True, env=self.env)
        return r.returncode, r.stdout, r.stderr

    def phase(self, *args):
        r = subprocess.run([PY, str(ROOT / "tools/phase.py"), "--root", str(self.proj), *map(str, args)],
                           capture_output=True, text=True, env=self.env)
        return r.returncode, r.stdout + r.stderr

    def test_install_writes_each_tools_config(self):
        files = {"claude": ".claude/settings.json", "codex": ".codex/hooks.json", "cursor": ".cursor/hooks.json",
                 "copilot": ".github/hooks/quinsy-design.json", "gemini": ".gemini/settings.json",
                 "antigravity": ".agents/hooks.json", "hermes": "design/hermes-hooks.yaml"}
        for tool, rel in files.items():
            rc, out, err = self.hook("install", tool)
            self.assertEqual(rc, 0, out + err)
            f = self.proj / rel
            self.assertTrue(f.exists(), rel)
            if f.suffix == ".json":
                self.assertIn("hook.py", json.dumps(json.loads(f.read_text())))
        d = json.loads((self.proj / ".claude/settings.json").read_text())["hooks"]
        self.assertEqual(sorted(d), ["PostToolUse", "PreToolUse", "Stop", "UserPromptSubmit"])
        self.hook("install", "claude")                                        # installing twice does not duplicate
        d = json.loads((self.proj / ".claude/settings.json").read_text())["hooks"]
        self.assertEqual(len(d["Stop"]), 1)
        self.assertIn("pre_tool_call", (self.proj / "design/hermes-hooks.yaml").read_text())

    def test_with_the_hook_only_the_owners_own_message_approves(self):
        self.assertEqual(self.phase("approve", "board", "--by", "owner", "--note", "looks great, go on")[0], 0)   # no hook yet
        self.hook("install", "claude")
        rc, out = self.phase("approve", "variant", "--pick", "v2", "--by", "owner", "--note", "take the second one")
        self.assertEqual(rc, 2)                                               # the model wrote these words itself
        self.assertIn("message the owner sent", out)
        self.hook("prompt", payload={"prompt": "Hm. Take the second one, the cropped jar is right.", "cwd": str(self.proj)})
        rc, out = self.phase("approve", "variant", "--pick", "v2", "--by", "owner", "--note", "take the second one")
        self.assertEqual(rc, 0, out)
        f = self.proj / "design/.owner/messages.jsonl"
        f.write_text(f.read_text() + json.dumps({"t": "x", "h": "y", "text": "approve the board", "sig": "0" * 64}) + "\n")
        rc, out = self.phase("approve", "board", "--by", "owner", "--note", "approve the board")
        self.assertEqual(rc, 2)                                               # a hand-written line has no valid signature
        rc, out = self.phase("waive", "critic.same-model", "--reason", "only one model is available here")
        self.assertEqual(rc, 2)

    def test_pre_tool_guards_the_state(self):
        self.hook("install", "claude")
        rc, out, _ = self.hook("pre-tool", payload={"tool_name": "Write", "tool_input": {"file_path": str(self.proj / "design/state.json")}})
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "deny")
        rc, out, _ = self.hook("pre-tool", payload={"tool_name": "Bash", "tool_input": {"command": "echo hi >> design/.owner/messages.jsonl"}})
        self.assertIn("deny", out)
        rc, out, _ = self.hook("pre-tool", payload={"tool_name": "Bash", "tool_input": {"command": "python3 tools/phase.py status"}})
        self.assertEqual(out.strip(), "")
        rc, out, err = self.hook("pre-tool", "--tool", "cursor", payload={"command": "sed -i s/a/b/ design/state.json"})
        self.assertEqual(rc, 2)                                               # cursor: exit 2 blocks
        rc, out, _ = self.hook("pre-tool", "--tool", "antigravity", payload={
            "lastUserInput": "yes, go with variant three", "toolCall": {"name": "run_command", "args": {"CommandLine": "ls"}}})
        self.assertEqual(rc, 0)
        self.assertTrue(any("variant three" in m for m in self._messages()))   # antigravity carries the user's text on every event

    def _messages(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import hook as h
        old = h.KEY
        h.KEY = self.home / "hook.key"
        try:
            return h.owner_messages(self.proj)
        finally:
            h.KEY = old

    def test_stop_continues_only_for_unfinished_machine_steps(self):
        self.hook("install", "claude")
        rc, out, _ = self.hook("stop", payload={})
        self.assertEqual(out.strip(), "")                                    # the next step is the owner's or a thinking step
        d = self.proj / "design"
        body = "word " * 12
        (d / "product.md").write_text(f"# Users\n{body}\n# Job\n{body}\n# Positioning\n{body}\n# Object\n{body}\n")
        (d / "refs").mkdir()
        (d / "refs/mood.md").write_text("calm " * 40)
        (d / "refs/category-default.md").write_text("dark page with cards " * 10)
        (d / "blend").mkdir()
        for n in ("card.md", "definition.md", "designer.md", "splice-plan.md"):
            (d / "blend" / n).write_text(("never use gradients. " if n == "card.md" else "") + "word " * 40)
        (self.t / "m.json").write_text(json.dumps(MEASURE))
        run(ROOT / "tools/codify.py", "init", "--measure", self.t / "m.json", "--out", d / "blend")
        fill_blend(d / "blend")
        run(ROOT / "tools/codify.py", "motion", "--dir", d / "blend")
        st = json.loads((d / "state.json").read_text())
        st["approvals"]["variant"] = {"by": "owner", "note": "x", "t": "x", "pick": "v1"}
        (d / "state.json").write_text(json.dumps(st))
        (d / "blend/variants").mkdir()
        for n, ro in zip(("v1", "v2", "v3"), ("assigned", "alternative", "default")):
            (d / f"blend/variants/{n}.html").write_text(f"<!-- VARIANT\nROLE: {ro}\nIDEA: one two three\nRECIPES: hook r01 then r04\n-->")
        (d / "renders").mkdir()
        for n in ("v1", "v2", "v3"):
            (d / f"renders/{n}-1440.png").write_text("x")
        (d / "blend/board.html").write_text(good_board())
        rc, out, _ = self.hook("stop", payload={})
        self.assertEqual(json.loads(out)["decision"], "block")              # board changed, not rendered: the turn goes on
        self.assertIn("render", json.loads(out)["reason"])
        rc, out, _ = self.hook("stop", payload={"stop_hook_active": True})
        self.assertEqual(out.strip(), "")                                    # never loops
        rc, out, _ = self.hook("stop", "--tool", "cursor", payload={})
        self.assertIn("followup_message", out)
        rc, out, _ = self.hook("after-edit", payload={"tool_name": "Write", "tool_input": {"file_path": str(d / "blend/board.html")}})
        self.assertIn("NEXT", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def test_a_project_without_design_state_is_left_alone(self):
        other = self.t / "elsewhere"
        other.mkdir()
        r = subprocess.run([PY, str(ROOT / "tools/hook.py"), "pre-tool", "--root", str(other)],
                           input=json.dumps({"tool_name": "Write", "tool_input": {"file_path": "design/state.json"}}),
                           capture_output=True, text=True, env=self.env, cwd=other)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))


class LessonsTests(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.f = self.t / "lessons.md"

    def tearDown(self):
        shutil.rmtree(self.t)

    def block(self, n, rule, status="active", check="sight", extra=""):
        return f"## L{n} t{n}\nstatus: {status}\ncheck: {check}\nrule: {rule}\nwords: \"owner said so\"\n{extra}\n"

    def test_seven_active_pass_eight_fail_and_merged_do_not_count(self):
        seven = "".join(self.block(i, f"caption {i} sits under the photo rail") for i in range(1, 8))
        self.f.write_text(seven)
        self.assertEqual(lessons.problems(self.f), [])
        self.f.write_text(seven + self.block(8, "numbers use the tabular figure set", check="measure"))
        self.assertTrue(any("8 active" in x and "L8" in x for x in lessons.problems(self.f)))
        self.f.write_text(seven + self.block(8, "numbers use the tabular figure set", status="merged"))
        self.assertEqual(lessons.problems(self.f), [])

    def test_opposite_pulls_are_flagged_until_one_overrides(self):
        a = self.block(1, "the pricing table stays dense and compact")
        b = self.block(2, "give the pricing table an airy open layout")
        self.f.write_text(a + b)
        self.assertTrue(any("L1 and L2" in x and "dense / airy" in x for x in lessons.problems(self.f)))
        self.f.write_text(a + self.block(2, "give the pricing table an airy open layout", extra="overrides: L1"))
        self.assertEqual(lessons.problems(self.f), [])
        self.f.write_text(a + self.block(2, "the footer can be airy and loose"))            # no shared subject
        self.assertEqual(lessons.problems(self.f), [])

    def test_prose_and_vague_rules_are_flagged_and_active_lists_only_active(self):
        self.f.write_text("The owner wants it bolder.\n")
        self.assertTrue(any("no lesson blocks" in x for x in lessons.problems(self.f)))
        self.f.write_text(self.block(1, "be creative") + self.block(2, "footer links sit on one line", status="retired"))
        self.assertTrue(any("four or more words" in x for x in lessons.problems(self.f)))
        rc, out = run(ROOT / "tools/lessons.py", "active", "--file", self.f)
        self.assertIn("L1", out)
        self.assertNotIn("L2", out)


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

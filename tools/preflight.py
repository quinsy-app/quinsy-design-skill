#!/usr/bin/env python3
"""preflight.py: prove the run can see and render before any design work starts.

  run                                   check Python, Pillow, Node, Playwright and a launchable browser; write
                                        design/preflight.json and a vision test image design/preflight/vision-check.png
  vision <code> --role builder|critic --model "<model name>"
                                        read the code in vision-check.png WITH YOUR VISION and type it here. Every agent
                                        that judges pictures (the builder and every critic) does this itself, once.
  status                                print what passed

Why: runs without vision read neither the references nor their own renders and still report success. A run that
cannot see stops here with a clear message instead of writing a self-review. The code is stored only as a salted
hash, so it can only be answered by looking at the picture.

Run from the project root (the folder that holds design/).
"""
import argparse
import hashlib
import json
import random
import shutil
import string
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHABET = "ACDEFHJKLMNPRTUVWXY34679"   # no look-alikes (0/O, 1/I, 5/S, 8/B, 2/Z)


def _h(salt, code):
    return hashlib.sha256((salt + code.strip().upper()).encode()).hexdigest()


def _path(root):
    return Path(root).resolve() / "design" / "preflight.json"


def load(root="."):
    p = _path(root)
    return json.loads(p.read_text()) if p.exists() else None


def _check_env():
    env = {}
    env["python"] = sys.version.split()[0]
    try:
        import PIL  # noqa: F401
        env["pillow"] = True
    except ImportError:
        env["pillow"] = False
    env["node"] = bool(shutil.which("node"))
    if env["node"]:
        r = subprocess.run(["node", "-e", "require('playwright')"], cwd=str(HERE.parent), capture_output=True, text=True)
        env["playwright"] = r.returncode == 0
        if env["playwright"]:
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(process.env.QUINSY_CHROME?"
                  "{executablePath:process.env.QUINSY_CHROME}:{});await b.close();})().catch(e=>{console.error(e.message);process.exit(1)})")
            r = subprocess.run(["node", "-e", js], cwd=str(HERE.parent), capture_output=True, text=True, timeout=120)
            env["browser"] = r.returncode == 0
            if r.returncode:
                env["browser_error"] = (r.stderr or r.stdout).strip()[:300]
        else:
            env["browser"] = False
    else:
        env["playwright"] = env["browser"] = False
    env["ok"] = all(env[k] for k in ("pillow", "node", "playwright", "browser"))
    return env


def _draw(code, out):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (720, 240), (246, 244, 238))
    d = ImageDraw.Draw(im)
    rnd = random.Random(code)
    for _ in range(14):   # light noise: harmless for vision, useless for a guess
        d.line([(rnd.randint(0, 720), rnd.randint(0, 240)), (rnd.randint(0, 720), rnd.randint(0, 240))],
               fill=(rnd.randint(170, 215),) * 3, width=2)
    try:
        font = ImageFont.load_default(size=110)
    except TypeError:          # Pillow < 10.1: no scalable default font
        font = ImageFont.load_default()
    d.text((60, 55), " ".join(code), fill=(24, 24, 28), font=font)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)


def cmd_run(root):
    env = _check_env()
    data = load(root) or {"roles": {}}
    code = "".join(random.SystemRandom().choice(ALPHABET) for _ in range(5))
    salt = "".join(random.SystemRandom().choice(string.ascii_letters) for _ in range(16))
    data.update({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "env": env, "challenge": {"salt": salt, "hash": _h(salt, code)},
                 "roles": {}})   # a new challenge clears earlier vision passes
    img = Path(root).resolve() / "design" / "preflight" / "vision-check.png"
    if env["pillow"]:
        _draw(code, img)
    p = _path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=1) + "\n")
    for k in ("python", "pillow", "node", "playwright", "browser"):
        print(f"  {k:10} {env[k]}")
    if not env["ok"]:
        print("PREFLIGHT FAILED: install what is missing (INSTALL.md: pip install -r requirements.txt, npm install, "
              "npx playwright install chromium) and run preflight again. Do not start design work.")
        return 2
    print(f"environment ok. Now look at {img.relative_to(Path(root).resolve())} with your vision and run:\n"
          "  python3 tools/preflight.py vision <the 5 characters> --role builder --model \"<your model>\"\n"
          "Every critic agent runs the same with --role critic before it reviews.")
    return 0


def cmd_vision(root, code, role, model):
    data = load(root)
    if not data or "challenge" not in data:
        print("no challenge yet: run python3 tools/preflight.py run first")
        return 2
    if _h(data["challenge"]["salt"], code) != data["challenge"]["hash"]:
        print("WRONG CODE: this agent did not read the picture. Without vision the references and renders cannot be "
              "judged. Give the agent a vision model (Hermes: auxiliary.vision in ~/.hermes/config.yaml; other tools: "
              "method/models.md), then try again. Stop here; do not continue blind and do not write reviews.")
        return 2
    entry = {"model": model.strip(), "t": time.strftime("%Y-%m-%d %H:%M:%S")}
    data["roles"].setdefault(role, [])
    if not any(e["model"].lower() == entry["model"].lower() for e in data["roles"][role]):
        data["roles"][role].append(entry)
    _path(root).write_text(json.dumps(data, indent=1) + "\n")
    print(f"vision confirmed for {role} ({model})")
    return 0


def problems(root="."):
    """What the preflight gate still misses (empty list = passed)."""
    data = load(root)
    if not data:
        return ["design/preflight.json missing: python3 tools/preflight.py run"]
    miss = []
    if not data.get("env", {}).get("ok"):
        miss.append("environment check failed: install what preflight.py run lists, then run it again")
    if not data.get("roles", {}).get("builder"):
        miss.append("the builder has not passed the vision check: look at design/preflight/vision-check.png, then "
                    "python3 tools/preflight.py vision <code> --role builder --model \"<model>\"")
    return miss


def models(root, role):
    data = load(root) or {}
    return [e["model"].lower() for e in data.get("roles", {}).get(role, [])]


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("run")
    v = sub.add_parser("vision")
    v.add_argument("code")
    v.add_argument("--role", required=True, choices=["builder", "critic"])
    v.add_argument("--model", required=True)
    sub.add_parser("status")
    a = ap.parse_args(argv)
    if a.cmd == "run":
        return cmd_run(a.root)
    if a.cmd == "vision":
        return cmd_vision(a.root, a.code, a.role, a.model)
    p = problems(a.root)
    data = load(a.root) or {}
    for role, entries in data.get("roles", {}).items():
        print(f"  vision {role}: " + ", ".join(e["model"] for e in entries))
    print("preflight: passed" if not p else "preflight open: " + "; ".join(p))
    return 0 if not p else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

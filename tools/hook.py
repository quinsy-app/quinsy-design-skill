#!/usr/bin/env python3
"""hook.py: the process checks itself, in every agent tool that runs command hooks.

Without a hook the gates run only when the model calls them, and a model can write the owner's "yes" itself. With the
hook installed the tool runs this file on four moments:

  prompt     the owner sends a message: it is recorded (signed) in design/.owner/messages.jsonl. From now on
             `phase.py approve` and the owner waivers accept only words the owner really wrote in the chat.
  pre-tool   before a tool runs: direct edits of design/state.json, design/.owner/ or the hook key are refused
             (only tools/phase.py writes the state).
  after-edit after a file in design/ changed: the next step (`phase.py next`) is handed to the model.
  stop       before the model ends its turn: if a screen or the board changed and was not rendered and checked yet,
             the turn goes on with that step. Waiting for the owner always lets the turn end.

  install <tool> [--root DIR]   write the hook config for one tool into the project (DIR holds design/):
             claude (Claude Code), codex, cursor (Cursor / Grok Build), copilot (VS Code / GitHub Copilot),
             gemini (Gemini CLI), antigravity, hermes (prints the config.yaml block; Hermes hooks are per user)
  status [--root DIR]           is a hook installed, how many owner messages are recorded

Every event reads the tool's JSON from stdin and answers in that tool's format (--tool). Formats were checked against
each tool's hook docs on 2026-12-10; they change, so recheck before a release. The hook is a guard against a model
that takes shortcuts, not against one that sets out to break it: it can still read the key file with enough effort.
"""
import argparse
import hashlib
import hmac
import json
import os
import re
import secrets
import shlex
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
TOOLS = ("claude", "codex", "cursor", "copilot", "gemini", "antigravity", "hermes")
KEY = Path(os.environ.get("QUINSY_DESIGN_HOME", str(Path.home() / ".quinsy-design"))) / "hook.key"
PROMPT_KEYS = ("prompt", "user_prompt", "userPrompt", "lastUserInput", "user_message", "userMessage")


# ---- payload helpers -------------------------------------------------------------------------------------------
def read_payload():
    try:
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def find(d, keys):
    """First string value under any of the keys, searched through nested dicts (tools nest differently)."""
    if isinstance(d, dict):
        for k in keys:
            if isinstance(d.get(k), str) and d[k].strip():
                return d[k]
        for v in d.values():
            r = find(v, keys)
            if r:
                return r
    return None


def tool_parts(p):
    name = find(p, ("tool_name", "toolName", "name", "tool")) or ""
    args = None
    for k in ("tool_input", "toolInput", "args", "arguments", "toolArgs", "input"):
        for src in (p, p.get("toolCall") or {}, p.get("tool") if isinstance(p.get("tool"), dict) else {}):
            if isinstance(src, dict) and k in src:
                args = src[k]
                break
        if args is not None:
            break
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except Exception:
            args = {"command": args}
    args = args if isinstance(args, dict) else {}
    cmd = find(args, ("command", "CommandLine", "cmd", "script")) or find(p, ("command",)) or ""
    path = find(args, ("file_path", "path", "Path", "filePath", "target_file", "filename")) or find(p, ("file_path",)) or ""
    return name, args, cmd, path


def project_root(p, root=None):
    cands = [root] if root else []
    cands += [find(p, ("cwd", "workspace", "project_dir")), os.environ.get("CLAUDE_PROJECT_DIR"), os.getcwd()]
    for c in cands:
        if not c:
            continue
        d = Path(c).resolve()
        for x in [d, *d.parents]:
            if (x / "design" / "state.json").exists():
                return x
    return None


# ---- owner messages ------------------------------------------------------------------------------------------------
def key():
    if not KEY.exists():
        KEY.parent.mkdir(parents=True, exist_ok=True)
        KEY.write_text(secrets.token_hex(32))
        os.chmod(KEY, 0o600)
    return KEY.read_text().strip().encode()


def norm(t):
    return re.sub(r"\s+", " ", (t or "").strip().lower())


def sign(text, t):
    return hmac.new(key(), f"{t}\n{text}".encode(), hashlib.sha256).hexdigest()


def record(root, text):
    f = root / "design" / ".owner" / "messages.jsonl"
    f.parent.mkdir(parents=True, exist_ok=True)
    seen = {json.loads(line).get("h") for line in f.read_text().splitlines() if line.strip()} if f.exists() else set()
    h = hashlib.sha256(text.encode()).hexdigest()
    if h in seen:                       # tools that fire on every model call send the same message again
        return False
    t = time.strftime("%Y-%m-%dT%H:%M:%S")
    with f.open("a") as fh:
        fh.write(json.dumps({"t": t, "h": h, "text": text, "sig": sign(text, t)}, ensure_ascii=False) + "\n")
    return True


def owner_messages(root):
    f = Path(root) / "design" / ".owner" / "messages.jsonl"
    out = []
    if not f.exists() or not KEY.exists():
        return out
    for line in f.read_text().splitlines():
        try:
            m = json.loads(line)
        except Exception:
            continue
        if hmac.compare_digest(m.get("sig", ""), sign(m.get("text", ""), m.get("t", ""))):
            out.append(m["text"])
    return out


def owner_said(root, words):
    """True when the words stand in a message the owner sent (verified signature). Used by phase.py in hook mode."""
    w = norm(words)
    return bool(w) and any(w in norm(m) for m in owner_messages(root))


def installed(root):
    try:
        return json.loads((Path(root) / "design" / "state.json").read_text()).get("hook")
    except Exception:
        return None


# ---- answers in each tool's format -------------------------------------------------------------------------------
def deny(tool, reason):
    if tool == "copilot":
        print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": reason}))
        return 0
    if tool == "antigravity":
        print(json.dumps({"decision": "deny", "reason": reason}))
        return 0
    if tool == "hermes":
        print(json.dumps({"action": "block", "message": reason}))
        return 0
    if tool in ("claude", "codex"):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))
        return 0
    print(reason, file=sys.stderr)       # cursor, gemini: exit code 2 blocks the tool and shows the reason
    return 2


def context(tool, text):
    if tool in ("claude", "codex"):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": text}}))
    elif tool == "copilot":
        print(json.dumps({"additionalContext": text}))
    elif tool == "gemini":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "AfterTool", "additionalContext": text}}))
    # cursor, antigravity and hermes have no way to hand text back after an edit: their stop hook carries it
    return 0


def go_on(tool, reason):
    if tool == "cursor":
        print(json.dumps({"followup_message": reason}))
    elif tool == "gemini":
        print(json.dumps({"decision": "deny", "reason": reason}))
    elif tool == "antigravity":
        print(json.dumps({"decision": "continue", "reason": reason}))
    else:                                 # claude, codex, copilot, hermes (pre_verify)
        print(json.dumps({"decision": "block", "reason": reason}))
    return 0


def continued_already(p):
    if p.get("stop_hook_active") or p.get("continuationActive"):
        return True
    for k in ("loop_count", "attempt"):
        v = p.get(k, (p.get("extra") or {}).get(k) if isinstance(p.get("extra"), dict) else None)
        if isinstance(v, int) and v > 0:
            return True
    return False


# ---- events ---------------------------------------------------------------------------------------------------------
GUARDED = re.compile(r"design/(state\.json|\.owner\b)|\.quinsy-design|hook\.key")


def ev_prompt(tool, p, root):
    text = find(p, PROMPT_KEYS)
    if root and text:
        record(root, text)
    return 0


def ev_pre_tool(tool, p, root):
    if not root:
        return 0
    text = find(p, ("lastUserInput",))       # tools that carry the user's message on every event
    if text:
        record(root, text)
    name, args, cmd, path = tool_parts(p)
    if path and GUARDED.search(str(path).replace("\\", "/")):
        return deny(tool, f"{path} is written only by tools/phase.py and the hook. Use phase.py; the owner's yes comes "
                          "from the owner's own message.")
    if cmd and GUARDED.search(cmd) and "tools/phase.py" not in cmd and "tools/hook.py" not in cmd:
        return deny(tool, "this command touches the design state, the owner's messages or the hook key; only "
                          "tools/phase.py may change them.")
    return 0


def nxt(root):
    sys.path.insert(0, str(HERE.parent))
    import phase  # noqa: E402
    rows, n = phase.Project(root).evaluate()
    return n


MACHINE_STEPS = re.compile(r"step (render|conform)\b|render of the board|changed after its review")


def ev_after_edit(tool, p, root):
    if not root:
        return 0
    name, args, cmd, path = tool_parts(p)
    if path and "design" not in Path(path).parts and "/design/" not in str(path):
        return 0
    n = nxt(root)
    return context(tool, f"quinsy-design NEXT: {n}") if n else 0


def ev_stop(tool, p, root):
    if not root or continued_already(p):
        return 0
    n = nxt(root)
    if not n or "WAITING FOR THE OWNER" in n or not MACHINE_STEPS.search(n):
        return 0
    return go_on(tool, f"Before you end the turn, finish the step the files show: {n}")


# ---- install ------------------------------------------------------------------------------------------------------
def cmd_for(tool, event):
    return f"{shlex.quote(sys.executable or 'python3')} {shlex.quote(str(HERE))} {event} --tool {tool}"


def entry(tool, event, matcher=None):
    h = {"type": "command", "command": cmd_for(tool, event), "timeout": 60}
    return {"matcher": matcher, "hooks": [h]} if matcher else {"hooks": [h]}


def merge_json(f, update):
    data = json.loads(f.read_text()) if f.exists() and f.read_text().strip() else {}
    update(data)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(data, indent=2) + "\n")


def add_hooks(data, events):
    hooks = data.setdefault("hooks", {})
    for ev, groups in events.items():
        lst = [g for g in hooks.get(ev, []) if str(HERE) not in json.dumps(g)]    # replace our own, keep the user's
        hooks[ev] = lst + groups


def install(tool, root):
    root = Path(root).resolve()
    if root == Path.home().resolve() or root == Path(root.anchor):
        print(f"refused: {root} is not a project folder; run this in the user's project (the folder that holds design/)")
        return 2
    (root / "design").mkdir(exist_ok=True)
    if tool == "claude":
        merge_json(root / ".claude" / "settings.json", lambda d: add_hooks(d, {
            "UserPromptSubmit": [entry(tool, "prompt")],
            "PreToolUse": [entry(tool, "pre-tool", "Write|Edit|MultiEdit|NotebookEdit|Bash")],
            "PostToolUse": [entry(tool, "after-edit", "Write|Edit|MultiEdit")],
            "Stop": [entry(tool, "stop")]}))
        where = ".claude/settings.json"
    elif tool == "codex":
        merge_json(root / ".codex" / "hooks.json", lambda d: add_hooks(d, {
            "UserPromptSubmit": [entry(tool, "prompt")],
            "PreToolUse": [entry(tool, "pre-tool", "Bash|apply_patch|Edit|Write")],
            "PostToolUse": [entry(tool, "after-edit", "apply_patch|Edit|Write")],
            "Stop": [entry(tool, "stop")]}))
        where = ".codex/hooks.json (trust it once with /hooks in Codex)"
    elif tool == "cursor":
        def upd(d):
            d["version"] = 1
            h = d.setdefault("hooks", {})
            for ev, event, extra in (("beforeSubmitPrompt", "prompt", {}), ("beforeShellExecution", "pre-tool", {}),
                                     ("preToolUse", "pre-tool", {}), ("stop", "stop", {"loop_limit": 2})):
                h[ev] = [x for x in h.get(ev, []) if str(HERE) not in json.dumps(x)] + [{"command": cmd_for(tool, event), **extra}]
        merge_json(root / ".cursor" / "hooks.json", upd)
        where = ".cursor/hooks.json"
    elif tool == "copilot":
        def upd(d):
            d["version"] = 1
            h = d.setdefault("hooks", {})
            for ev, event in (("userPromptSubmitted", "prompt"), ("preToolUse", "pre-tool"),
                              ("postToolUse", "after-edit"), ("agentStop", "stop")):
                c = cmd_for(tool, event)
                h[ev] = [{"type": "command", "command": c, "bash": c, "timeoutSec": 60}]
        merge_json(root / ".github" / "hooks" / "quinsy-design.json", upd)
        where = ".github/hooks/quinsy-design.json"
    elif tool == "gemini":
        merge_json(root / ".gemini" / "settings.json", lambda d: add_hooks(d, {
            "BeforeAgent": [entry(tool, "prompt")],
            "BeforeTool": [entry(tool, "pre-tool", "write_file|replace|run_shell_command")],
            "AfterTool": [entry(tool, "after-edit", "write_file|replace")],
            "AfterAgent": [entry(tool, "stop")]}))
        where = ".gemini/settings.json"
    elif tool == "antigravity":
        def upd(d):
            d["quinsy-design"] = {"PreToolUse": [entry(tool, "pre-tool", "write_file|edit_file|run_command")],
                                  "Stop": [entry(tool, "stop")]}
        merge_json(root / ".agents" / "hooks.json", upd)
        where = ".agents/hooks.json (the user's message arrives with every event and is recorded on the next tool call)"
    else:
        block = "\n".join([
            "hooks:",
            "  pre_llm_call:",
            f"    - command: \"{cmd_for(tool, 'prompt')}\"",
            "  pre_tool_call:",
            "    - matcher: \"terminal|write_file|patch\"",
            f"      command: \"{cmd_for(tool, 'pre-tool')}\"",
            "  pre_verify:",
            f"    - command: \"{cmd_for(tool, 'stop')}\""])
        (root / "design" / "hermes-hooks.yaml").write_text(block + "\n")
        print("Hermes hooks live in ~/.hermes/config.yaml (per user). Add this block there (design/hermes-hooks.yaml), "
              "run it once and accept each hook when Hermes asks:\n\n" + block)
        where = "~/.hermes/config.yaml (block in design/hermes-hooks.yaml)"
    sys.path.insert(0, str(HERE.parent))
    import phase  # noqa: E402
    pr = phase.Project(root)
    pr.state["hook"] = {"tool": tool, "t": time.strftime("%Y-%m-%d %H:%M:%S")}
    pr.log(f"hook installed for {tool}")
    pr.save()
    key()
    print(f"hook installed for {tool}: {where}. From now on the owner's yes counts only from the owner's own messages.")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("event", choices=["prompt", "pre-tool", "after-edit", "stop", "install", "status"])
    ap.add_argument("target", nargs="?", help="for install: " + ", ".join(TOOLS))
    ap.add_argument("--tool", default="claude", choices=TOOLS)
    ap.add_argument("--root")
    a = ap.parse_args(argv)
    if a.event == "install":
        if a.target not in TOOLS:
            print("install needs one of: " + ", ".join(TOOLS))
            return 2
        return install(a.target, a.root or os.getcwd())
    if a.event == "status":
        root = project_root({}, a.root)
        if not root:
            print("no design/state.json here")
            return 1
        h = installed(root)
        print(f"hook: {h['tool'] + ' since ' + h['t'] if h else 'not installed'}; owner messages recorded: {len(owner_messages(root))}")
        return 0
    p = read_payload()
    root = project_root(p, a.root)
    try:
        return {"prompt": ev_prompt, "pre-tool": ev_pre_tool, "after-edit": ev_after_edit, "stop": ev_stop}[a.event](a.tool, p, root)
    except Exception as exc:              # a broken hook must never stop the user's work
        print(f"quinsy-design hook: {exc}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

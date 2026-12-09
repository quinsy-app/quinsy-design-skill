#!/usr/bin/env python3
"""slop_scan.py — mechanical scanner for AI code/UI slop (emojis, banned hype copy, empty catches)."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List, Tuple

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
BANNED_COPY_RE = re.compile(
    r"\b(supercharge|unleash|delve\s+into|game-changer|seamlessly\s+elevate|unlock\s+the\s+power|"
    r"unlock\s+your\s+potential|revolutioniz\w+|cutting-edge|world-class|"
    r"best-in-class|next-level)\b|trusted\s+by\s+\d+",
    re.I,
)
EMPTY_CATCH_RE = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")
GENERIC_ERROR_COPY_RE = re.compile(r">\s*Oops!?\b|\bSomething\s+went\s+wrong\b", re.I)
CLICKABLE_DIV_RE = re.compile(r"<div\b(?![^>]*\brole=)[^>]*\bon(?:Click|KeyDown|KeyUp)=", re.I)
MISSING_ALT_RE = re.compile(r"<img\b(?![^>]*\balt=)[^>]*/?>", re.I)
DISABLED_ZOOM_RE = re.compile(r"(?:maximum-scale\s*=\s*1(?:\.0)?\b|user-scalable\s*=\s*no)", re.I)
DECOR_BORDER_LEFT_RE = re.compile(r"border-left\s*:\s*[234]px\s+solid\b", re.I)
DECOR_STATUS_DOT_RE = re.compile(r'class=["\'][^"\']*\bstatus-dot\b', re.I)

SCAN_EXTS = {".ts", ".tsx", ".js", ".jsx", ".py", ".html", ".md"}
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "__pycache__", "vendor"}


def scan_target(target: Path) -> List[Tuple[str, int, str, str]]:
    files = [target] if target.is_file() else sorted(target.rglob("*"))
    findings: List[Tuple[str, int, str, str]] = []
    for f in files:
        if not f.is_file() or f.suffix.lower() not in SCAN_EXTS:
            continue
        if any(part in SKIP_DIRS for part in f.parts):
            continue
        txt = f.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(txt.splitlines(), 1):
            if EMOJI_RE.search(line):
                findings.append((str(f), lineno, "P1-emoji", "Emoji prohibited by no-emojis rule"))
            # Skip methodology content (skill docs/references/rules/examples/tests discussing the
            # banned words themselves, not shipping them as application copy) — only scan shipped
            # application/content files.
            _p = f.as_posix()
            is_methodology_doc = (
                "/skills/" in _p
                or "/docs/knowledge/" in _p
                or "/docs/rules/" in _p
                or "/docs/reference/" in _p
                or "/examples/" in _p
                or "/tests/" in _p
                or "brand-guide.html" in f.name
            )
            m_copy = BANNED_COPY_RE.search(line)
            if m_copy and not is_methodology_doc:
                findings.append((str(f), lineno, "P2-banned-copy", f"Banned AI hype phrase {m_copy.group(0)!r}"))
            if f.suffix.lower() in {".tsx", ".jsx", ".html"}:
                if GENERIC_ERROR_COPY_RE.search(line) and not is_methodology_doc:
                    findings.append((str(f), lineno, "P2-generic-error", "Generic error copy gives the user no next step"))
                if not is_methodology_doc and CLICKABLE_DIV_RE.search(line):
                    findings.append((str(f), lineno, "P1-clickable-div", "Clickable <div> with no role/keyboard semantics; use <button>"))
                if not is_methodology_doc and MISSING_ALT_RE.search(line):
                    findings.append((str(f), lineno, "P1-missing-alt", "<img> missing an alt attribute"))
                if DISABLED_ZOOM_RE.search(line):
                    findings.append((str(f), lineno, "P1-disabled-zoom", "Viewport disables pinch-zoom; a WCAG 2.2 AA violation"))
                if not is_methodology_doc and DECOR_BORDER_LEFT_RE.search(line):
                    findings.append((str(f), lineno, "P2-border-left-accent", "Decorative left border strip on card/box (slop tell)"))
                if not is_methodology_doc and DECOR_STATUS_DOT_RE.search(line):
                    findings.append((str(f), lineno, "P2-status-dot", "Decorative status-dot span (slop tell; use explicit label/icon)"))
        if f.suffix.lower() in {".ts", ".tsx", ".js", ".jsx"} and EMPTY_CATCH_RE.search(txt):
            findings.append((str(f), 1, "P1-empty-catch", "Empty catch {} block swallows errors silently"))
    return findings


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: slop_scan.py <file-or-dir>")
        return 2
    target = Path(sys.argv[1]).resolve()
    if not target.exists():
        print(f"slop_scan: target not found: {target}")
        return 2
    findings = scan_target(target)
    if findings:
        print(f"slop_scan: FAIL — {len(findings)} finding(s)")
        for path, ln, code, detail in findings:
            print(f"  [{code}] {path}:{ln} — {detail}")
        return 1
    print("slop_scan: PASS — 0 findings")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Render an HTML page at 1440, 760 and 390 px to full-page PNGs. Needs Node with Playwright.

Usage: python3 render.py <page.html> <outdir> [--motion]
Default captures with reduced motion (settled, every reveal shown). --motion keeps animations on.
"""
import subprocess
import sys
from pathlib import Path

JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [page_, out, motion] = process.argv.slice(1);
  const b = await chromium.launch();
  for (const w of [1440, 760, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: w === 390 ? 844 : 900 }, deviceScaleFactor: 1,
      reducedMotion: motion === '1' ? 'no-preference' : 'reduce' });
    await p.goto('file://' + page_);
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 300) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 250)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(1200);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    if (sw > w) console.log(`WARNING ${w}px: page is ${sw}px wide (horizontal scroll)`);
    await p.screenshot({ path: `${out}/${require('path').basename(page_, '.html')}-${w}.png`, fullPage: true });
    await p.close();
  }
  await b.close();
})();
"""

args = [a for a in sys.argv[1:] if a != "--motion"]
page, out = Path(args[0]).resolve(), Path(args[1]).resolve()
out.mkdir(parents=True, exist_ok=True)
subprocess.run(["node", "-e", JS, str(page), str(out), "1" if "--motion" in sys.argv else "0"], check=True)
print(f"rendered {page.name} -> {out}")

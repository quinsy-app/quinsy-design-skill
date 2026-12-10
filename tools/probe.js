// Render a page at 1440, 760 and 390 and probe the live DOM. Output: <out>/<name>-<w>.png and <out>/<name>-probe.json
// Usage: node probe.js <abs page.html> <outdir> '<json options>'
// Options: {"action": "css selector of the primary action", "minPx": 11, "motion": false}
const fs = require('fs');
const os = require('os');
const path = require('path');
const { chromium } = require('playwright');

function findChrome() {
  if (process.env.QUINSY_CHROME && fs.existsSync(process.env.QUINSY_CHROME)) return process.env.QUINSY_CHROME;
  try { if (fs.existsSync(chromium.executablePath())) return null; } catch (e) { /* fall through */ }
  const cache = path.join(os.homedir(), 'Library/Caches/ms-playwright');
  const linuxCache = path.join(os.homedir(), '.cache/ms-playwright');
  for (const root of [cache, linuxCache]) {
    if (!fs.existsSync(root)) continue;
    const dirs = fs.readdirSync(root).filter(d => /^chromium-\d+$/.test(d)).sort((a, b) => parseInt(b.split('-')[1]) - parseInt(a.split('-')[1]));
    for (const d of dirs) {
      const base = path.join(root, d);
      const candidates = [
        'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing',
        'chrome-mac/Chromium.app/Contents/MacOS/Chromium',
        'chrome-linux/chrome',
      ];
      for (const c of candidates) { const full = path.join(base, c); if (fs.existsSync(full)) return full; }
    }
  }
  const system = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium'];
  for (const s of system) if (fs.existsSync(s)) return s;
  return null;
}

const PROBE = (opts) => {
  const parse = (c) => {
    const m = /rgba?\(([^)]+)\)/.exec(c || '');
    if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    if (p.length < 3 || p.slice(0, 3).some(Number.isNaN)) return null;
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const lum = (c) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  };
  const ratio = (a, b) => { const la = lum(a), lb = lum(b); return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05); };
  const bgOf = (el) => {
    const layers = [];
    let n = el, base = { r: 255, g: 255, b: 255, a: 1 };
    while (n && n.nodeType === 1) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return null; // image or gradient: unknown
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0) { if (c.a > 0.99) { base = c; break; } layers.push(c); }
      n = n.parentElement;
    }
    let out = { r: base.r, g: base.g, b: base.b, a: 1 };
    for (let i = layers.length - 1; i >= 0; i--) {      // paint from the outermost translucent layer inward
      const l = layers[i];
      out = { r: l.r * l.a + out.r * (1 - l.a), g: l.g * l.a + out.g * (1 - l.a), b: l.b * l.a + out.b * (1 - l.a), a: 1 };
    }
    return out;
  };
  const label = (el) => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '');
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    let n = el;
    while (n && n.nodeType === 1) {            // effective opacity: any transparent ancestor hides the element
      const cs = getComputedStyle(n);
      if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.05) return false;
      n = n.parentElement;
    }
    return true;
  };

  const out = { innerWidth: innerWidth, innerHeight: innerHeight, scrollWidth: document.documentElement.scrollWidth, docHeight: document.documentElement.scrollHeight };
  const small = [], low = [], fonts = {}, texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT);
  let n;
  while ((n = walker.nextNode())) {
    if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'SVG', 'PATH'].includes(n.tagName.toUpperCase())) continue;
    if (n.closest && n.closest('svg')) continue;
    let own = '';
    for (const c of n.childNodes) if (c.nodeType === 3) own += c.textContent;
    own = own.trim();
    if (!own || !visible(n)) continue;
    const cs = getComputedStyle(n);
    const fs = parseFloat(cs.fontSize);
    const fam = (cs.fontFamily || '').split(',')[0].replace(/["']/g, '').trim();
    fonts[fam] = (fonts[fam] || 0) + own.length;
    texts.push(own.length);
    if (fs < opts.minPx) small.push({ el: label(n), px: Math.round(fs * 10) / 10, text: own.slice(0, 30) });
    const fg = parse(cs.color), bg = bgOf(n);
    if (fg && bg) {
      const eff = fg.a < 1 ? { r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a) } : fg;
      const cr = ratio(eff, bg);
      const large = fs >= 24 || (fs >= 18.66 && parseInt(cs.fontWeight) >= 700);
      if (cr < (large ? 3 : 4.5)) low.push({ el: label(n), ratio: Math.round(cr * 100) / 100, px: Math.round(fs), text: own.slice(0, 30) });
    }
  }
  out.textElements = texts.length;
  out.smallText = { count: small.length, samples: small.slice(0, 8) };
  out.lowContrast = { count: low.length, samples: low.slice(0, 8) };
  out.fonts = fonts;

  const taps = [];
  for (const el of document.querySelectorAll('a[href], button, input, select, textarea, summary, [role=button]')) {
    if (!visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (Math.min(r.width, r.height) < 44) taps.push({ el: label(el), w: Math.round(r.width), h: Math.round(r.height) });
  }
  out.smallTargets = { count: taps.length, samples: taps.slice(0, 6) };

  let reducedRule = false;
  for (const ss of document.styleSheets) {
    try { for (const r of ss.cssRules) if (r.media && /prefers-reduced-motion/.test(r.media.mediaText)) reducedRule = true; } catch (e) { /* cross-origin */ }
  }
  out.reducedMotionRule = reducedRule;
  let moving = 0, maxMs = 0;
  for (const el of document.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    const dur = (s) => Math.max(0, ...String(s).split(',').map(x => parseFloat(x) * (/ms/.test(x) ? 1 : 1000) || 0));
    const a = cs.animationName !== 'none' ? dur(cs.animationDuration) : 0;
    const t = dur(cs.transitionDuration);
    if (a > 0 || t > 0) { moving++; maxMs = Math.max(maxMs, a, t); }
  }
  out.motion = { elements: moving, maxMs: Math.round(maxMs) };

  // render integrity: a page whose own stylesheet, variables or fonts did not load can pass every other check
  const used = new Set(), defined = new Set();
  const scan = (txt) => {
    for (const m of txt.matchAll(/var\(\s*(--[\w-]+)\s*([,)])/g)) if (m[2] === ')') used.add(m[1]);
    for (const m of txt.matchAll(/(--[\w-]+)\s*:/g)) defined.add(m[1]);
  };
  let sheets = 0;
  for (const ss of document.styleSheets) {
    try { sheets++; for (const r of ss.cssRules) scan(r.cssText); } catch (e) { /* cross-origin */ }
  }
  for (const el of document.querySelectorAll('[style]')) scan(el.getAttribute('style'));
  const unresolved = [...used].filter(v => !defined.has(v));
  const generic = new Set(['serif', 'sans-serif', 'monospace', 'cursive', 'fantasy', 'system-ui', 'ui-sans-serif', 'ui-serif', 'ui-monospace', '-apple-system', 'blinkmacsystemfont', 'emoji', 'math']);
  const cv = document.createElement('canvas').getContext('2d');
  const sample = 'Hamburgefonstiv 0123 WMQ';
  const avail = (fam) => ['monospace', 'serif'].some(g => {
    cv.font = `40px ${g}`; const base = cv.measureText(sample).width;
    cv.font = `40px "${fam}", ${g}`; return cv.measureText(sample).width !== base;
  });
  const missingFonts = Object.keys(fonts).filter(f => f && !generic.has(f.toLowerCase()) && !avail(f));
  const dominant = Object.entries(fonts).sort((a, b) => b[1] - a[1])[0];
  out.integrity = { stylesheets: sheets, unresolvedVars: unresolved.slice(0, 12), unresolvedCount: unresolved.length,
                    missingFonts, dominantFont: dominant ? dominant[0] : null,
                    dominantFontMissing: !!(dominant && missingFonts.includes(dominant[0])) };

  if (opts.action) {
    const el = document.querySelector(opts.action);
    if (!el) out.action = { found: false };
    else {
      const r = el.getBoundingClientRect();
      out.action = { found: true, visible: visible(el), inFirstViewport: r.top >= 0 && r.bottom <= innerHeight && visible(el), top: Math.round(r.top), bottom: Math.round(r.bottom) };
    }
  }
  return out;
};

(async () => {
  const [page_, outdir, optsJson] = process.argv.slice(2);
  const opts = Object.assign({ minPx: 11, action: null, motion: false }, JSON.parse(optsJson || '{}'));
  fs.mkdirSync(outdir, { recursive: true });
  const exe = findChrome();
  const browser = await chromium.launch(exe ? { executablePath: exe } : {});
  const name = path.basename(page_, '.html');
  const report = { page: page_, chrome: exe || 'playwright-default', options: opts, widths: {} };
  for (const w of [1440, 760, 390]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, deviceScaleFactor: 1, reducedMotion: opts.motion ? 'no-preference' : 'reduce' });
    const p = await ctx.newPage();
    const failed = [];
    p.on('requestfailed', r => failed.push({ url: r.url().replace('file://', ''), error: (r.failure() || {}).errorText || 'failed' }));
    p.on('response', r => { if (r.status() >= 400) failed.push({ url: r.url(), error: 'HTTP ' + r.status() }); });
    await p.goto('file://' + page_);
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 300) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(800);
    await p.evaluate(() => document.fonts.ready);
    report.widths[w] = await p.evaluate(PROBE, opts);
    report.widths[w].integrity.failedRequests = failed.slice(0, 12);
    await p.screenshot({ path: path.join(outdir, `${name}-${w}.png`), fullPage: true });
    await ctx.close();
  }
  fs.writeFileSync(path.join(outdir, `${name}-probe.json`), JSON.stringify(report, null, 1));
  await browser.close();
})().catch(e => { console.error('probe failed:', e.message); process.exit(1); });

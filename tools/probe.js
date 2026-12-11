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
  // text inside drawings: the user unit is scaled with the drawing, so a 14-unit label in a wide viewBox can be 5 px at 390
  const svgSmall = [];
  for (const t of document.querySelectorAll('svg text')) {
    if (!visible(t) || !(t.textContent || '').trim()) continue;
    let k = 1;
    try { const m = t.getScreenCTM(); k = Math.sqrt(m.a * m.a + m.b * m.b); } catch (e) { /* not rendered */ }
    const px = parseFloat(getComputedStyle(t).fontSize) * k;
    if (px < opts.minSvgPx) svgSmall.push({ el: 'svg text', px: Math.round(px * 10) / 10, text: t.textContent.trim().slice(0, 30) });
  }
  out.svgSmallText = { count: svgSmall.length, samples: svgSmall.slice(0, 8) };

  // overflow that the page hides: html/body overflow-x:hidden makes scrollWidth look clean while an element still runs
  // past the viewport and is cut off. An element counts unless an ancestor below body clips it inside the viewport.
  const rootHidden = ['hidden', 'clip'].includes(getComputedStyle(document.documentElement).overflowX)
    || ['hidden', 'clip'].includes(getComputedStyle(document.body).overflowX);
  const over = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || (r.right <= innerWidth + 1 && r.left >= -1)) continue;
    if (!visible(el)) continue;
    let clipped = false;
    for (let a = el.parentElement; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
      const ox = getComputedStyle(a).overflowX;
      if (ox !== 'visible') { const ar = a.getBoundingClientRect(); if (ar.right <= innerWidth + 1 && ar.left >= -1) { clipped = true; break; } }
    }
    if (!clipped) over.push({ el: label(el), left: Math.round(r.left), right: Math.round(r.right) });
  }
  out.overflow = { rootHidden, count: over.length, samples: over.slice(0, 6) };
  // placeholders: words that stand in for content, and groups of empty unlabelled shapes where an artefact should be
  const PH = /\b(lorem|ipsum|placeholder|image here|screenshot here|your (logo|text|name) here|todo|tbd|xxx+|dolor sit)\b|^\[.*\]$/i;
  const phText = [];
  for (const el of document.body.querySelectorAll('*')) {
    let own = '';
    for (const c of el.childNodes) if (c.nodeType === 3) own += c.textContent;
    own = own.trim();
    if (own && PH.test(own) && visible(el)) phText.push({ el: label(el), text: own.slice(0, 40) });
  }
  const empties = [];
  for (const parent of document.body.querySelectorAll('*')) {
    if (parent.closest('svg')) continue;
    const kids = [...parent.children].filter(c => {
      if (!visible(c) || (c.innerText || '').trim() || c.querySelector('svg, img, canvas, video, picture, input, button')) return false;
      const r = c.getBoundingClientRect(), cs = getComputedStyle(c);
      const filled = (parse(cs.backgroundColor) || { a: 0 }).a > 0.05 || parseFloat(cs.borderTopWidth) > 0;
      return filled && r.width >= 6 && r.height >= 6 && !['svg', 'img', 'hr', 'br'].includes(c.tagName.toLowerCase());
    });
    const named = (e) => e.getAttribute('aria-label') || e.getAttribute('role') === 'img' || e.getAttribute('title');
    if (kids.length >= 3 && !(parent.innerText || '').trim() && !named(parent) && !kids.some(named)) empties.push({ el: label(parent), shapes: kids.length });
  }
  out.placeholders = { text: phText.length, textSamples: phText.slice(0, 6), emptyGroups: empties.length, groupSamples: empties.slice(0, 4) };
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

  // section skeletons: one grid fingerprint per top-level section. Two sections with the same skeleton in a row, or a
  // stack of equal cards, is the generic page even when every colour and face is right (conform C15/C16).
  const blockKids = (el) => el instanceof SVGElement ? [] : [...el.children].filter(c => !['SCRIPT', 'STYLE', 'TEMPLATE', 'LINK'].includes(c.tagName)
    && visible(c) && c.getBoundingClientRect().height >= 8);
  const rowsOf = (els) => {
    const rs = [];
    for (const e of [...els].sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top)) {
      const r = e.getBoundingClientRect(), last = rs[rs.length - 1];
      if (last && r.top < last.bottom - 4) { last.items.push(e); last.bottom = Math.max(last.bottom, r.bottom); }
      else rs.push({ items: [e], bottom: r.bottom });
    }
    return rs.map(x => x.items);
  };
  const tops = [...document.querySelectorAll('section, [data-recipe]')].filter(s => visible(s)
    && !(s.parentElement && s.parentElement.closest('section, [data-recipe]')));
  out.sections = tops.map((s, i) => {
    const sr = s.getBoundingClientRect();
    let box = s, ch = blockKids(s), guard = 0;
    while (ch.length === 1 && guard++ < 6) { box = ch[0]; ch = blockKids(box); }
    const rows = rowsOf(ch);
    const shape = rows.map(r => r.length).slice(0, 6).join('-') || '0';
    // the column proportions of the first row with two or more blocks, in twelfths of the section width
    const multi = rows.find(r => r.length >= 2);
    const cols = multi ? multi.slice().sort((a, b) => a.getBoundingClientRect().left - b.getBoundingClientRect().left)
      .map(e => Math.max(1, Math.round(e.getBoundingClientRect().width / sr.width * 12))).join(':') : '12';
    const tall = ch.slice().sort((a, b) => b.getBoundingClientRect().height - a.getBoundingClientRect().height)[0];
    const inner = tall ? (rowsOf(blockKids(tall)).map(r => r.length).slice(0, 4).join('-') || '0') : '0';
    let eq = 0;
    const card = (e) => { const r = e.getBoundingClientRect(); return r.width >= 120 && r.height >= 80 && (e.innerText || '').trim().length >= 20; };
    const walk = (el, depth) => {
      const k = blockKids(el);
      if (k.length >= 3) for (const row of rowsOf(k)) {
        const cs = row.filter(card).sort((a, b) => a.getBoundingClientRect().left - b.getBoundingClientRect().left);
        if (cs.length < 3) continue;
        const rs = cs.map(e => e.getBoundingClientRect());
        const apart = rs.every((r, j) => j === 0 || (r.left >= rs[j - 1].right - 2 && Math.abs(r.top - rs[0].top) < 12));   // side by side, tops aligned
        const wmax = Math.max(...rs.map(r => r.width)), hmax = Math.max(...rs.map(r => r.height));
        if (apart && rs.every(r => r.width >= wmax * 0.96 && r.height >= hmax * 0.85)) eq = Math.max(eq, cs.length);
      }
      if (depth < 4) for (const c of k) walk(c, depth + 1);
    };
    walk(s, 0);
    const h = s.querySelector('h1, h2, h3');
    let align = '-';
    if (h && visible(h)) {
      const rg = document.createRange(); rg.selectNodeContents(h);
      const hr = rg.getBoundingClientRect(), mid = hr.left + hr.width / 2 - sr.left;   // the text, not the block
      const ta = getComputedStyle(h).textAlign;
      align = ta === 'center' || Math.abs(mid - sr.width / 2) < sr.width * 0.05 ? 'c' : (mid > sr.width * 0.6 ? 'r' : 'l');
    }
    let media = 0;
    for (const m of s.querySelectorAll('svg, img, canvas, video, picture')) {
      if (m.parentElement && m.parentElement.closest('svg')) continue;
      const r = m.getBoundingClientRect();
      media += Math.max(0, r.width) * Math.max(0, r.height);
    }
    const mediaShare = media / Math.max(1, sr.width * sr.height);
    let breaks = 0;
    for (const c of s.querySelectorAll('*')) {
      if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') continue;
      const r = c.getBoundingClientRect();
      if (r.width > 4 && visible(c) && (r.left < sr.left - 2 || r.right > sr.right + 2 || r.top < sr.top - 2 || r.bottom > sr.bottom + 2)) breaks++;
    }
    return { index: i, tag: label(s), recipe: s.getAttribute('data-recipe'), beat: s.getAttribute('data-beat'),
             height: Math.round(sr.height), shape, eqRow: eq, headAlign: align, mediaShare: Math.round(mediaShare * 100) / 100,
             breaks, cols, fingerprint: `rows:${shape}|cols:${cols}|inner:${inner}|head:${align}|eq:${eq >= 3 ? eq : 0}|media:${mediaShare >= 0.2 ? 1 : 0}` };
  });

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
  const opts = Object.assign({ minPx: 11, minSvgPx: 9, action: null, motion: false }, JSON.parse(optsJson || '{}'));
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
    report.widths[w].screenshotWidth = await p.evaluate(() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth));
    await ctx.close();
  }
  fs.writeFileSync(path.join(outdir, `${name}-probe.json`), JSON.stringify(report, null, 1));
  await browser.close();
})().catch(e => { console.error('probe failed:', e.message); process.exit(1); });

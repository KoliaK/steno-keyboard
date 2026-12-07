#!/usr/bin/env node
'use strict';
// Scripted screenshots with red outlines for pdf-builder's report mode. It drives the installed
// Chrome over the DevTools protocol (no packages: Node 22+ has a WebSocket client) and does what
// the "Capturing the screenshots (Claude in Chrome)" steps in SKILL.md do by hand: open a page,
// outline the text or table cells to check with overlay boxes (the site is not changed), and save
// a screenshot already cropped around them. Works for live pages (https://...) and for local
// files (the Base HTML export).
//
//   node capture-shots.js plan.json [--only=id1,id2] [--chrome=PATH]
//
// plan.json:
//   { "out": "shots",              folder for the images, relative to the plan
//     "dsf": 1.5,                  device scale factor (sharpness); 1.5 makes a ~700 px wide crop fill the report column
//     "viewport": { "web": 1280, "file": 1000 },   viewport width for https:// and for file:// pages
//     "viewportHeight": 40000,   tall on purpose: sites that scroll inside a window-sized container (100vh) would otherwise clip everything below the first screen
//     "maxHeight": 900,            outlines that do not fit one crop of this height (CSS px) get one image each group
//     "shots": [ { "id": "p03-2", "url": "https://...", "finds": [ ... ] } ] }
//
// A find outlines one thing:
//   { "text": "exact words", "nth": 0 }          the nth occurrence of that text (whitespace and quote style are ignored)
//   { "text": "words", "fuzzy": true }           if the exact words are not on the page, the longest run of them that is
//   { "row": "Partial Cancellation", "cols": ["ARG", "MEX"], "label": true, "nth": 0 }
//        a table row whose first cell starts with "row": outlines the row label cell (unless "label": false) and
//        the cell under each header named in "cols" (header text equal to, or a prefix of, the name)
//   { "all": "Partial Cancellation" }            every row whose first cell starts with it (e.g. one per table)
//   { "table": "Card brand" }                    the whole table whose header row contains that text
// Any text or table find with "ctx": true is not outlined but kept inside the crop (a heading that explains an outlined row).
// A shot with "collapse": true hides the table rows that are not the header, an outlined row or its neighbour (a marker
// row says so), for tables too long to show the header and the outlined row in one crop.
// Row finds also take "after": "heading text" (only rows below that text), "inTable": "header text" (only tables
// whose header row has it) and "any": true (the label may be in any cell of the row, not just the first).
// Add "scope": "block" to a text find to outline its whole paragraph/list item/table cell.
// A shot may also set "maxHeight", "above" and "below" (extra CSS px around the outlines).
//
// Output: <out>/<id>.jpg (or <id>-1.jpg, <id>-2.jpg when the outlines need several crops) and
// <out>/capture-results.json (status, size and, for each box, the text inside it, so a person can
// audit the result without opening every image).
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn } = require('child_process');
const { pathToFileURL } = require('url');

const args = process.argv.slice(2);
const planPath = args.find(a => !a.startsWith('--'));
const opt = n => (args.find(a => a.startsWith('--' + n + '=')) || '').split('=').slice(1).join('=');
if (!planPath) { console.error('usage: node capture-shots.js plan.json [--only=id1,id2] [--chrome=PATH]'); process.exit(2); }

function findChrome() {
  const c = opt('chrome') || process.env.CHROME_PATH;
  if (c) return c;
  const cands = [
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  ];
  return cands.find(p => fs.existsSync(p));
}
const sleep = ms => new Promise(r => setTimeout(r, ms));

// ---------------------------------------------------------------- DevTools connection
async function launch(chrome) {
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'capture-shots-'));
  const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=0',
    `--user-data-dir=${profile}`, '--window-size=1280,1000', 'about:blank'], { stdio: 'ignore' });
  const f = path.join(profile, 'DevToolsActivePort');
  for (let i = 0; i < 150 && !fs.existsSync(f); i++) await sleep(100);
  if (!fs.existsSync(f)) throw new Error('Chrome did not start');
  const port = fs.readFileSync(f, 'utf8').split('\n')[0].trim();
  const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let id = 0;
  const pending = new Map();
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const i = ++id;
    pending.set(i, m => (m.error ? rej(new Error(method + ': ' + m.error.message)) : res(m.result)));
    ws.send(JSON.stringify({ id: i, method, params }));
  });
  const close = () => { try { ws.close(); } catch (e) { /* gone */ } proc.kill(); try { fs.rmSync(profile, { recursive: true, force: true }); } catch (e) { /* in use */ } };
  return { send, close };
}

// ---------------------------------------------------------------- code that runs inside the page
const PAGE_CODE = String.raw`(() => {
  const norm = s => s.replace(/[\u00a0\u2007\u202f]/g, ' ').replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\s+/g, ' ').trim().toLowerCase();
  const visible = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const H = window.__H = { boxes: [] };
  H.prep = () => {
    let st = document.getElementById('__cs'); if (!st) { st = document.createElement('style'); st.id = '__cs'; document.head.appendChild(st); }
    st.textContent = '*{scroll-behavior:auto !important}';
    // some sites make <body> itself the scroll container (position: fixed); make the document scroll normally instead
    for (const e of [document.documentElement, document.body]) for (const [k, v] of [['position', 'static'], ['overflow', 'visible'], ['height', 'auto'], ['max-height', 'none']]) e.style.setProperty(k, v, 'important');
    document.querySelectorAll('body *').forEach(e => { const p = getComputedStyle(e).position; if (p === 'fixed') e.style.setProperty('display', 'none', 'important'); else if (p === 'sticky') e.style.setProperty('position', 'static', 'important'); });
    // a wide table inside a scrolling wrapper would be cut at the wrapper's edge in the screenshot
    document.querySelectorAll('table').forEach(t => { for (let e = t.parentElement; e && e !== document.body; e = e.parentElement) { const o = getComputedStyle(e); if (o.overflowX !== 'visible') e.style.setProperty('overflow-x', 'visible', 'important'); } });
    // an on-page table of contents (sidebar) would show as a fragment at the edge of a crop
    document.querySelectorAll('[class*="sidebar"]').forEach(e => { if (e.closest('main') && !e.querySelector('table')) e.style.setProperty('display', 'none', 'important'); });
    // images that did not load (the Base export has no attachments) would show their file name as text
    document.querySelectorAll('img').forEach(i => { if (i.complete && i.naturalWidth === 0) i.style.setProperty('display', 'none', 'important'); });
    return document.body.innerText.length;
  };
  H.targets = []; H.hidden = [];
  H.uncollapse = () => { H.hidden.forEach(r => r.style.removeProperty('display')); H.hidden = []; document.querySelectorAll('.__omit').forEach(e => e.remove()); };
  H.clear = (keepCollapse) => { document.querySelectorAll('.__hlbox').forEach(e => e.remove()); H.boxes = []; H.targets = []; if (!keepCollapse) H.uncollapse(); };
  // Long tables: hide the rows that are not the header, not an outlined row and not its neighbour, leaving a marker row.
  H.collapse = () => {
    const tables = new Set(H.targets.map(tr => tr.closest('table')));
    tables.forEach(t => {
      const keep = new Set([t.rows[0]]);
      [...t.rows].forEach((r, i) => { if (H.targets.includes(r)) { keep.add(r); if (t.rows[i - 1]) keep.add(t.rows[i - 1]); if (t.rows[i + 1]) keep.add(t.rows[i + 1]); } });
      let run = [];
      const flush = (before) => {
        if (!run.length) return;
        run.forEach(r => { r.style.setProperty('display', 'none', 'important'); H.hidden.push(r); });
        const cols = [...run[0].children].reduce((n, c) => n + (c.colSpan || 1), 0);
        const m = document.createElement('tr'); m.className = '__omit';
        m.innerHTML = '<td colspan="' + cols + '" style="text-align:center;color:#777;font:12px sans-serif;padding:3px;border:1px dashed #bbb;background:#fafafa">\u22ee linhas omitidas \u22ee</td>';
        run[0].parentNode.insertBefore(m, before);
        run = [];
      };
      [...t.rows].forEach(r => { if (keep.has(r)) { flush(r); } else run.push(r); });
      if (run.length) { const last = run[run.length - 1]; flush(last.nextSibling || null); }
    });
    return H.hidden.length;
  };
  const docRect = r => ({ left: r.left + scrollX, top: r.top + scrollY, right: r.right + scrollX, bottom: r.bottom + scrollY });
  const addCtx = (r, info) => { H.boxes.push(Object.assign({ left: r.left, top: r.top, right: r.right, bottom: r.bottom, kind: 'ctx', text: '' }, info, { kind: 'ctx' })); };
  const addBox = (r, info) => {
    const pad = 3;
    const d = document.createElement('div'); d.className = '__hlbox';
    d.style.cssText = 'position:absolute;z-index:2147483647;pointer-events:none;border:3px solid #e60000;border-radius:3px;box-sizing:border-box;' +
      'left:' + (r.left - pad) + 'px;top:' + (r.top - pad) + 'px;width:' + (r.right - r.left + 2 * pad) + 'px;height:' + (r.bottom - r.top + 2 * pad) + 'px;';
    document.body.appendChild(d);
    H.boxes.push(Object.assign({ left: r.left - pad, top: r.top - pad, right: r.right + pad, bottom: r.bottom + pad }, info, { text: String(info.text || '').replace(/\s+/g, ' ').trim().slice(0, 200) }));
  };
  // normalized text of the page with a map back to the text nodes
  const index = () => {
    const chars = []; let out = '';
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      const el = n.parentElement;
      if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(el.tagName) || !visible(el)) continue;
      const t = n.nodeValue.replace(/[\u00a0\u2007\u202f]/g, ' ').replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"');
      for (let i = 0; i < t.length; i++) {
        const c = t[i];
        if (/\s/.test(c)) { if (out.length && out[out.length - 1] !== ' ') { out += ' '; chars.push([n, i]); } }
        else { out += c.toLowerCase(); chars.push([n, i]); }
      }
    }
    return { out, chars };
  };
  const lineRects = (range) => {
    const rects = [...range.getClientRects()].filter(q => q.width > 1 && q.height > 1);
    const lines = [];
    for (const q of rects) {
      const l = lines.find(l => Math.abs(l.top - q.top) < 6 && Math.abs(l.bottom - q.bottom) < 8);
      if (l) { l.left = Math.min(l.left, q.left); l.right = Math.max(l.right, q.right); } else lines.push({ left: q.left, right: q.right, top: q.top, bottom: q.bottom });
    }
    return lines.map(l => docRect(l));
  };
  const outlineRange = (idx, len, ix, scope, shown, ctx) => {
    const a = ix.chars[idx], b = ix.chars[idx + len - 1];
    const add = ctx ? addCtx : addBox;
    let cont = a[0].parentElement; while (cont && !['BLOCKQUOTE', 'LI', 'TD', 'TH', 'P'].includes(cont.tagName)) cont = cont.parentElement;
    const cr = cont ? docRect(cont.getBoundingClientRect()) : null;
    const ext = cr && cr.right - cr.left < 1300 ? { cl: cr.left, cr: cr.right } : {};
    const range = document.createRange();
    range.setStart(a[0], a[1]); range.setEnd(b[0], b[1] + 1);
    if (scope === 'block') {
      let el = a[0].parentElement;
      while (el && !['P', 'LI', 'TD', 'TH', 'DIV', 'H1', 'H2', 'H3', 'H4', 'PRE', 'BLOCKQUOTE'].includes(el.tagName)) el = el.parentElement;
      if (el) { add(docRect(el.getBoundingClientRect()), Object.assign({ kind: 'text', text: el.innerText, table: el.closest('table') }, ext)); return; }
    }
    const t = a[0].parentElement.closest('table');
    lineRects(range).forEach(r => add(r, Object.assign({ kind: 'text', text: shown, table: t }, ext)));
  };
  H.text = (phrase, nth, scope, fuzzy, ctx) => {
    const p = norm(phrase); if (!p) return 'EMPTY';
    const ix = index();
    let idx = -1, from = 0;
    for (let k = 0; k <= (nth || 0); k++) { idx = ix.out.indexOf(p, from); if (idx < 0) break; from = idx + 1; }
    if (idx >= 0) { outlineRange(idx, p.length, ix, scope, phrase, ctx); return 'ok'; }
    if (!fuzzy) return 'NOT FOUND';
    // the longest run of the phrase's words (at least 3) that the page contains
    const words = p.split(' ');
    for (let len = words.length - 1; len >= 3; len--) for (let st = 0; st + len <= words.length; st++) {
      const q = words.slice(st, st + len).join(' ');
      const at = ix.out.indexOf(q);
      if (at >= 0) { outlineRange(at, q.length, ix, scope, q, ctx); return 'partial: ' + q; }
    }
    return 'NOT FOUND';
  };
  const cellsOf = tr => [...tr.children].filter(c => c.tagName === 'TD' || c.tagName === 'TH');
  const colStart = (tr, cell) => { let s = 0; for (const c of cellsOf(tr)) { if (c === cell) return s; s += c.colSpan || 1; } return -1; };
  const cellAt = (tr, col) => { let s = 0; for (const c of cellsOf(tr)) { const e = s + (c.colSpan || 1); if (col >= s && col < e) return c; s = e; } return null; };
  // o: { after: text (only rows after that text), inTable: text (only tables whose header row has it), any: true (the label may be in any cell) }
  const labelCell = (tr, l, any) => {
    const cs = cellsOf(tr);
    if (!any) return cs[0] && norm(cs[0].innerText).startsWith(l) ? cs[0] : null;
    return cs.find(c => norm(c.innerText) === l) || null;
  };
  H.rows = (label, o) => {
    o = o || {};
    const l = norm(label); const hits = [];
    let after = null;
    if (o.after) { const ix = index(); const at = ix.out.indexOf(norm(o.after)); if (at < 0) return []; after = ix.chars[at][0]; }
    document.querySelectorAll('tr').forEach(tr => {
      if (!visible(tr) || !labelCell(tr, l, o.any)) return;
      if (after && !(after.compareDocumentPosition(tr) & Node.DOCUMENT_POSITION_FOLLOWING)) return;
      if (o.inTable) { const t = tr.closest('table'); if (!t || !norm(t.rows[0].innerText).includes(norm(o.inTable))) return; }
      hits.push(tr);
    });
    return hits;
  };
  H.table = (headerText, nth, ctx) => {
    const h = norm(headerText); const hits = [...document.querySelectorAll('table')].filter(t => visible(t) && norm(t.rows[0].innerText).includes(h));
    const t = hits[nth || 0]; if (!t) return 'NOT FOUND: table ' + headerText;
    (ctx ? addCtx : addBox)(docRect(t.getBoundingClientRect()), { kind: 'table', text: [...t.rows[0].children].map(c => c.innerText.trim()).join(' | '), table: t });
    return 'ok';
  };
  H.row = (label, cols, showLabel, nth, o) => {
    const tr = H.rows(label, o)[nth || 0]; if (!tr) return 'NOT FOUND: row ' + label;
    const table = tr.closest('table'); const msgs = []; H.targets.push(tr);
    if (showLabel !== false) { const c = labelCell(tr, norm(label), (o || {}).any); addBox(docRect(c.getBoundingClientRect()), { kind: 'label', text: c.innerText, table }); }
    for (const name of cols || []) {
      const n = norm(name); let cell = null, head = '';
      for (const exact of [true, false]) {
        for (const hr of [...table.rows].slice(0, 4)) {
          if (hr === tr) continue;
          const hc = cellsOf(hr).find(c => { const t = norm(c.innerText); return exact ? t === n : (t.startsWith(n + ' ') || (t.length > 1 && n.startsWith(t + ' '))); });
          if (hc) { cell = cellAt(tr, colStart(hr, hc)); head = hc.innerText; if (cell) break; }
        }
        if (cell) break;
      }
      if (!cell) msgs.push('column not found: ' + name);
      else addBox(docRect(cell.getBoundingClientRect()), { kind: 'cell', head, text: cell.innerText, table });
    }
    return msgs.length ? msgs.join('; ') : 'ok';
  };
  // Moves a crop edge so it does not cut through a line of text: to the nearer side of that line, never past the outlines.
  const snap = (y, isTop, limit) => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n, best = y;
    while ((n = w.nextNode())) {
      const el = n.parentElement;
      if (!el || !n.nodeValue.trim() || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(el.tagName) || el.closest('.__hlbox')) continue;
      const r = document.createRange(); r.selectNodeContents(n);
      const bb = r.getBoundingClientRect();
      if (bb.bottom + scrollY < y - 40 || bb.top + scrollY > y + 40) continue;
      for (const q of r.getClientRects()) {
        const t = q.top + scrollY, b = q.bottom + scrollY;
        if (t < y && b > y) {
          const cut = isTop ? (y - t < b - y ? t - 3 : b + 3) : (b - y < y - t ? b + 3 : t - 3);
          best = isTop ? Math.min(cut, limit - 8) : Math.max(cut, limit + 8);
        }
      }
    }
    return best;
  };
  // Groups the boxes into crops: boxes that fit one crop of at most maxH px stay together.
  // Each crop is widened to the page's text column and gets the header row of a table it touches.
  H.clips = (above, below, maxH) => {
    const bs = H.boxes.slice().sort((a, b) => a.top - b.top);
    if (!bs.length) return [];
    const groups = [];
    for (const b of bs.filter(b => b.kind !== 'ctx')) {
      const g = groups[groups.length - 1];
      if (g && b.bottom - g.top + above + below <= maxH) { g.boxes.push(b); g.bottom = Math.max(g.bottom, b.bottom); }
      else groups.push({ boxes: [b], top: b.top, bottom: b.bottom });
    }
    // context-only finds never make a crop of their own: they join the nearest crop if it still fits
    for (const c of bs.filter(b => b.kind === 'ctx')) {
      let best = null, bd = Infinity;
      for (const g of groups) { const d = c.bottom < g.top ? g.top - c.bottom : (c.top > g.bottom ? c.top - g.bottom : 0); if (d < bd) { bd = d; best = g; } }
      if (!best) continue;
      const top = Math.min(best.top, c.top), bottom = Math.max(best.bottom, c.bottom);
      if (bottom - top + above + below <= maxH) { best.boxes.push(c); best.top = top; best.bottom = bottom; }
    }
    return groups.map(g => {
      let top = g.top, bottom = g.bottom, left = Math.min(...g.boxes.map(b => b.left)), right = Math.max(...g.boxes.map(b => b.right));
      g.boxes.forEach(b => { if (b.cl !== undefined) { left = Math.min(left, b.cl); right = Math.max(right, b.cr); } });
      const tables = [...new Set(g.boxes.map(b => b.table).filter(Boolean))];
      for (const t of tables) {
        const hr = t.rows[0], hrr = hr && docRect(hr.getBoundingClientRect());
        if (hrr && hrr.top < top && bottom - hrr.top + above + below <= maxH) top = hrr.top;
        const tr = docRect(t.getBoundingClientRect()); left = Math.min(left, tr.left); right = Math.max(right, tr.right);
      }
      const y0 = snap(top - above, true, top), y1 = snap(bottom + below, false, bottom);
      document.querySelectorAll('p,li,h1,h2,h3,h4,h5,pre,blockquote').forEach(e => {
        if (e.closest('aside,nav,header,footer,table,[class*="sidebar"]') || !visible(e)) return;
        const q = document.createRange(); q.selectNodeContents(e); const r = docRect(q.getBoundingClientRect());
        if (r.bottom < y0 || r.top > y1 || r.right <= r.left) return;
        left = Math.min(left, r.left); right = Math.max(right, r.right);
      });
      return { x: Math.max(0, left - 14), y: Math.max(0, y0), w: right - left + 28, h: y1 - y0, boxes: g.boxes.filter(b => b.kind !== 'ctx').map(b => ({ kind: b.kind, head: b.head, text: b.text })) };
    });
  };
  return 'ready';
})()`;

// ---------------------------------------------------------------- main
(async () => {
  const chrome = findChrome();
  if (!chrome) { console.error('capture-shots: no Chrome found. Pass --chrome=PATH or set CHROME_PATH.'); process.exit(1); }
  const planDir = path.dirname(path.resolve(planPath));
  const plan = JSON.parse(fs.readFileSync(planPath, 'utf8').replace(/^\uFEFF/, ''));
  const outDir = path.resolve(planDir, plan.out || 'shots');
  fs.mkdirSync(outDir, { recursive: true });
  const dsf = plan.dsf || 1.5;
  const vw = Object.assign({ web: 1280, file: 1000 }, plan.viewport || {});
  const only = opt('only') ? new Set(opt('only').split(',')) : null;
  const shots = plan.shots.filter(s => !only || only.has(s.id));
  const byUrl = new Map();
  for (const s of shots) { if (!byUrl.has(s.url)) byUrl.set(s.url, []); byUrl.get(s.url).push(s); }

  const c = await launch(chrome);
  const results = [];
  try {
    await c.send('Page.enable');
    for (const [url, group] of byUrl) {
      const isRemote = /^https?:/i.test(url);
      const target = isRemote ? url : (/^file:/i.test(url) ? url : pathToFileURL(path.resolve(planDir, url)).href);
      await c.send('Emulation.setDeviceMetricsOverride', { width: isRemote ? vw.web : vw.file, height: plan.viewportHeight || 40000, deviceScaleFactor: dsf, mobile: false });
      await c.send('Page.navigate', { url: target });
      const want = new URL(target);
      let last = -1;
      for (let i = 0; i < 60; i++) {   // wait for the new page, then until its text stops growing
        await sleep(500);
        const r = await c.send('Runtime.evaluate', { returnByValue: true,
          expression: 'location.href + "|" + document.readyState + "|" + (document.body ? document.body.innerText.length : 0)' });
        const [href, state, len] = String(r.result.value).split('|');
        let there = false;
        try { const h = new URL(href); there = h.pathname === want.pathname && h.search === want.search; } catch (e) { /* about:blank */ }
        if (there && state === 'complete' && +len > 200 && +len === last) break;
        last = there ? +len : -1;
      }
      const ev = async expr => {
        const r = await c.send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
        if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception ? r.exceptionDetails.exception.description : 'page script failed');
        return r.result.value;
      };
      await ev(PAGE_CODE);
      await ev('__H.prep()');
      await sleep(300);
      for (const s of group) {
        const res = { id: s.id, url, status: 'ok', notes: [], files: [] };
        try {
          await ev('__H.clear()');
          for (let pass = 0; pass < (s.collapse ? 2 : 1); pass++) {
          if (pass === 1) { res.omitted = await ev('__H.collapse()'); await ev('__H.clear(true)'); res.notes.length = 0; res.status = 'ok'; }
          for (const f of s.finds || []) {
            let r;
            if (f.text !== undefined) r = await ev(`__H.text(${JSON.stringify(f.text)}, ${f.nth || 0}, ${JSON.stringify(f.scope || '')}, ${f.fuzzy ? 'true' : 'false'}, ${f.ctx ? 'true' : 'false'})`);
            else if (f.row !== undefined) r = await ev(`__H.row(${JSON.stringify(f.row)}, ${JSON.stringify(f.cols || [])}, ${f.label === false ? 'false' : 'true'}, ${f.nth || 0}, ${JSON.stringify({ after: f.after, inTable: f.inTable, any: f.any })})`);
            else if (f.table !== undefined) r = await ev(`__H.table(${JSON.stringify(f.table)}, ${f.nth || 0}, ${f.ctx ? 'true' : 'false'})`);
            else if (f.all !== undefined) {
              const o = JSON.stringify({ after: f.after, inTable: f.inTable, any: f.any });
              const n = await ev(`__H.rows(${JSON.stringify(f.all)}, ${o}).length`);
              r = n ? 'ok' : 'NOT FOUND: row ' + f.all;
              for (let k = 0; k < n; k++) await ev(`__H.row(${JSON.stringify(f.all)}, ${JSON.stringify(f.cols || [])}, true, ${k}, ${o})`);
            } else r = 'bad find';
            if (r !== 'ok') { res.status = 'problem'; res.notes.push(`${r} (${JSON.stringify(f).slice(0, 90)})`); }
          }
          }
          const maxH = s.maxHeight || plan.maxHeight || 900;
          const clips = await ev(`__H.clips(${s.above ?? 70}, ${s.below ?? 50}, ${maxH})`);
          if (!clips.length) { res.status = 'problem'; res.notes.push('nothing outlined'); }
          for (let k = 0; k < clips.length; k++) {
            const clip = clips[k];
            if (clip.h > maxH) { res.status = 'problem'; res.notes.push(`crop ${k + 1} is ${Math.round(clip.h)} px tall (max ${maxH}): outline less, or raise maxHeight`); }
            const shot = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 92, captureBeyondViewport: true,
              clip: { x: clip.x, y: clip.y, width: clip.w, height: Math.min(clip.h, 4000), scale: 1 } });
            const name = s.id + (clips.length > 1 ? '-' + (k + 1) : '') + '.jpg';
            fs.writeFileSync(path.join(outDir, name), Buffer.from(shot.data, 'base64'));
            res.files.push({ file: name, y: Math.round(clip.y), width: Math.round(clip.w * dsf), height: Math.round(Math.min(clip.h, 4000) * dsf), boxes: clip.boxes });
          }
        } catch (e) { res.status = 'problem'; res.notes.push(String(e.message || e)); }
        results.push(res);
        console.log(`${res.status === 'ok' ? 'ok     ' : 'PROBLEM'} ${s.id}  ${res.files.length} image(s)${res.notes.length ? '  ' + res.notes.join(' | ') : ''}`);
      }
    }
  } finally { c.close(); }
  const resFile = path.join(outDir, 'capture-results.json');
  const prev = only && fs.existsSync(resFile) ? JSON.parse(fs.readFileSync(resFile, 'utf8')) : [];
  fs.writeFileSync(resFile, JSON.stringify([...prev.filter(p => !results.some(r => r.id === p.id)), ...results], null, 1));
  const bad = results.filter(r => r.status !== 'ok').length;
  console.log(`capture-shots: ${results.length - bad} ok, ${bad} with problems. Results in ${resFile}`);
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error('capture-shots: ' + (e.stack || e)); process.exit(1); });

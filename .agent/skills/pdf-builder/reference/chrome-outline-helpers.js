// Paste-in snippets for taking red-outlined screenshots with Claude in Chrome (the
// mcp__claude-in-chrome__javascript_tool). pdf-builder never runs this file; it is a reference
// for the "Capturing screenshots" steps in SKILL.md, kept as real JavaScript so it can be syntax-checked.
//
// A page load wipes everything injected before it, so run INSTALL after every navigation, in the same
// batch as the navigate and wait. Each snippet is one expression; the last line of each is its result.

// ------------------------------------------------------------------ 1. INSTALL
// Does two things:
//  - hides the extension's own pointer overlay (#claude-phantom-cursor), which would otherwise be
//    drawn into the screenshot;
//  - defines window.hl(phrase, opts), window.hlEl(element, opts) and window.clearHl().
//
// hl(phrase, { nth = 0, pad = 3, scroll = true, block = 'center' })
//    Outlines the nth occurrence of an exact text phrase (matched across inline tags, so a phrase that
//    runs through <code> or <b> still works). One box per line of text. Returns 'ok <lines>' or
//    'NOT FOUND: <phrase>'. It scrolls the phrase into view first; pass scroll:false for a second
//    outline in the same view, or the view moves.
// hlEl(element, { pad = 4, scroll = true })
//    Outlines a whole element: a table, a row, a sidebar list.
// clearHl()
//    Removes every outline. Call it before outlining for the next screenshot.
//
// The boxes are fixed-position overlay divs (3px #e60000, pointer-events:none), so they never change
// the page layout and are not part of the site. They are gone after a reload.
(() => {
  let st = document.getElementById('__nocursor');
  if (!st) { st = document.createElement('style'); st.id = '__nocursor'; document.head.appendChild(st); }
  st.textContent = '[id^="claude-"],[id*="phantom-cursor"]{display:none !important;visibility:hidden !important;opacity:0 !important}';

  const SKIP = ['SCRIPT', 'STYLE', 'NOSCRIPT'];
  window.clearHl = () => document.querySelectorAll('.__hlbox').forEach(e => e.remove());
  const box = (r, pad) => {
    const d = document.createElement('div');
    d.className = '__hlbox';
    d.style.cssText = `position:fixed;z-index:2147483647;pointer-events:none;border:3px solid #e60000;border-radius:3px;box-sizing:border-box;left:${r.left - pad}px;top:${r.top - pad}px;width:${r.width + 2 * pad}px;height:${r.height + 2 * pad}px;`;
    document.body.appendChild(d);
  };
  window.hl = async (phrase, o = {}) => {
    const nth = o.nth || 0, pad = o.pad ?? 3;
    const nodes = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n, tot = 0;
    while ((n = w.nextNode())) {
      if (SKIP.includes(n.parentElement.tagName)) continue;
      nodes.push({ n, s: tot });
      tot += n.nodeValue.length;
    }
    const all = nodes.map(x => x.n.nodeValue).join('').replace(/ /g, ' ');
    let idx = -1, from = 0;
    for (let k = 0; k <= nth; k++) {
      idx = all.indexOf(phrase, from);
      if (idx < 0) return 'NOT FOUND: ' + phrase;
      from = idx + 1;
    }
    const end = idx + phrase.length;
    const loc = (off, isEnd) => {
      for (const x of nodes) {
        const L = x.n.nodeValue.length;
        if (isEnd ? (off > x.s && off <= x.s + L) : (off >= x.s && off < x.s + L)) return [x.n, off - x.s];
      }
    };
    const a = loc(idx, false), b = loc(end, true);
    const r = document.createRange();
    r.setStart(a[0], a[1]);
    r.setEnd(b[0], b[1]);
    if (o.scroll !== false) {
      a[0].parentElement.scrollIntoView({ block: o.block || 'center', behavior: 'instant' });
      await new Promise(res => setTimeout(res, 350));
    }
    const rects = [...r.getClientRects()].filter(q => q.width > 1 && q.height > 1);
    const lines = [];
    for (const q of rects) {
      const l = lines.find(l => Math.abs(l.top - q.top) < 6 && Math.abs(l.bottom - q.bottom) < 8);
      if (l) { l.left = Math.min(l.left, q.left); l.right = Math.max(l.right, q.right); }
      else lines.push({ left: q.left, right: q.right, top: q.top, bottom: q.bottom });
    }
    lines.forEach(l => box({ left: l.left, top: l.top, width: l.right - l.left, height: l.bottom - l.top }, pad));
    return 'ok ' + lines.length;
  };
  window.hlEl = async (el, o = {}) => {
    if (o.scroll !== false) {
      el.scrollIntoView({ block: o.block || 'center', behavior: 'instant' });
      await new Promise(res => setTimeout(res, 350));
    }
    box(el.getBoundingClientRect(), o.pad ?? 4);
    return 'ok';
  };
  return 'installed';
})()

// ------------------------------------------------------------------ 2. OUTLINE, then screenshot
// One javascript_tool call per screenshot, then the screenshot action with save_to_disk: true.
// Never use the zoom, click or scroll actions of the computer tool: each draws a pointer. Scrolling is
// done by hl / hlEl themselves (scrollIntoView).
//
//   clearHl(); const a = await hl('exact sentence to outline'); const b = await hl('second phrase', { scroll: false }); a + ' | ' + b
//   clearHl(); await hlEl(document.querySelector('table'))
//   clearHl(); await hlEl([...document.querySelectorAll('tr')].find(r => r.textContent.includes('Bizum')), { pad: 2 })
//
// Check every result string: 'NOT FOUND' means the phrase differs from the page text (a typographic
// quote, a non-breaking space, a line break inside the sentence). Fix the phrase before screenshotting.

// ------------------------------------------------------------------ 3. CLEAN UP when the page is done
// Closing the tab is enough for the injected helpers. Use this only if you keep the tab open.
//   clearHl(); document.getElementById('__nocursor')?.remove(); delete window.hl; delete window.hlEl; delete window.clearHl;

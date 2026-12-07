'use strict';
// Report mode for pdf-builder: builds an evidence report (index, one section per point, linked
// page table, numbered red-outlined screenshots) from a JSON spec. Loaded by build-pdf.js when
// the input is a .json file. Layout, colors and rules are documented in SKILL.md.
const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');
const { spawnSync } = require('child_process');

const HELPER = path.join(__dirname, 'report-helpers.py');
// Fixed wording of the report. A spec can translate it with "labels" (see SKILL.md); "tableHeader" is the header
// of every point's table, which the page lookup searches for, so it must not be a word used elsewhere.
const DEFAULT_LABELS = {
  tableHeader: 'Page and link', says: 'What it says', issue: 'Issue.', flag: 'Flag:', flagTag: 'Flag', outlined: 'Outlined:',
  type: 'Type', point: 'Point', page: 'Page',
  legend: 'A red outline marks the text or element to check. Blue underlined text is a link: page names and URLs open the live pages.',
  screenshotDate: 'Screenshots taken on {date}.',
};
const FIGURE_FULL_WIDTH_PX = 1060;    // a crop this wide fills the figure column; narrower crops scale down

function fail(msg) {
  console.error('build-pdf (report): ' + msg);
  process.exit(1);
}

// ---------------------------------------------------------------- text helpers
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function attr(s) {
  return esc(s).replace(/"/g, '&quot;');
}
function cssString(s) {
  return String(s).replace(/\\/g, '\\\\').replace(/"/g, '\\"');
}
// Inline formatting for spec text: `code`, **bold**, [text](https://url).
function rich(s) {
  s = esc(s);
  s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, (m, t, u) => `<a href="${u}">${t}</a>`);
  s = s.replace(/`([^`]+)`/g, (m, c) => `<code>${c}</code>`);
  s = s.replace(/\*\*([^*]+)\*\*/g, (m, b) => `<strong>${b}</strong>`);
  return s;
}

// ---------------------------------------------------------------- spec
function loadSpec(specPath) {
  let spec;
  try {
    spec = JSON.parse(fs.readFileSync(specPath, 'utf8').replace(/^﻿/, ''));
  } catch (e) {
    fail(`${specPath} is not valid JSON: ${e.message}`);
  }
  const errs = [];
  const need = (ok, msg) => { if (!ok) errs.push(msg); };
  need(typeof spec.title === 'string' && spec.title.trim(), '"title" is required');
  need(Array.isArray(spec.points) && spec.points.length > 0, '"points" must be a non-empty array');
  const sections = spec.sections || {};
  const points = (spec.points || []).map((pt, i) => {
    const w = `points[${i}]`;
    need(pt.title, `${w}: "title" is required`);
    need(pt.tag, `${w}: "tag" is required (the Type chip, e.g. "Contradiction")`);
    need(pt.issue, `${w}: "issue" is required (one or two sentences that say what the problem is)`);
    need(Array.isArray(pt.sources) && pt.sources.length > 0, `${w}: "sources" must be a non-empty array`);
    need(pt.section === undefined || pt.section in sections || Object.keys(sections).length === 0,
      `${w}: section "${pt.section}" is not listed in "sections"`);
    const sources = pt.sources || [];
    sources.forEach((s, k) => need(s.name, `${w}.sources[${k}]: "name" is required`));
    if (sources.length) need(sources[0].says !== undefined, `${w}.sources[0]: the first row needs "says"`);
    const n = pt.n !== undefined ? pt.n : i + 1;
    const figures = (pt.figures || []).map((f, k) => {
      const fw = `${w}.figures[${k}]`;
      const src = f.source ? sources.find(s => s.name === f.source) : null;
      need(!f.source || src, `${fw}: source "${f.source}" is not a "name" in this point's sources`);
      need(f.image, `${fw}: "image" is required`);
      need(f.outlined, `${fw}: "outlined" is required (what the red outline marks)`);
      const name = f.name || (src && src.name);
      const url = f.url || (src && src.url);
      need(name && url, `${fw}: give "source" (a sources name that has a url) or both "name" and "url"`);
      need(!f.crop || (Array.isArray(f.crop) && f.crop.length === 4), `${fw}: "crop" must be [x0, y0, x1, y1]`);
      return { label: f.label || `${n}.${k + 1}`, image: f.image, crop: f.crop || null, name, url, outlined: f.outlined };
    });
    return { n, section: pt.section, tag: pt.tag, title: pt.title, issue: pt.issue, flag: pt.flag || '', flow: !!pt.flow, sources, figures };
  });
  const ns = points.map(p => p.n);
  need(new Set(ns).size === ns.length, 'point numbers ("n") must be unique');
  if (errs.length) fail(`invalid spec ${specPath}:\n  - ` + errs.join('\n  - '));
  return { spec, points, sections };
}

// Visible text only (not urls or file paths), for the --forbid check.
function visibleText(spec, points) {
  const t = [spec.title, spec.footer, spec.legend, spec.screenshotDate, ...Object.values(spec.sections || {})];
  for (const p of points) {
    t.push(p.title, p.tag, p.issue, p.flag);
    for (const s of p.sources) t.push(s.name, s.small, s.says);
    for (const f of p.figures) t.push(f.label, f.name, f.outlined);
  }
  return t.filter(x => typeof x === 'string');
}

// ---------------------------------------------------------------- python helper
function findPython() {
  for (const cmd of [['python'], ['python3'], ['py', '-3']]) {
    const r = spawnSync(cmd[0], [...cmd.slice(1), '--version'], { encoding: 'utf8' });
    if (r.status === 0) return cmd;
  }
  return null;
}
function helper(py, argv, input) {
  const r = spawnSync(py[0], [...py.slice(1), HELPER, ...argv], { encoding: 'utf8', input, maxBuffer: 256 * 1024 * 1024 });
  if (r.status !== 0) fail(`report-helpers.py ${argv[0]} failed:\n${(r.stderr || r.error || '').toString().trim()}`);
  return r.stdout;
}

// PNG and JPEG dimensions, used only when Pillow is not installed and a figure has no crop.
function imageSize(file) {
  const b = fs.readFileSync(file);
  if (b.length > 24 && b.slice(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))) {
    return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
  }
  if (b[0] === 0xff && b[1] === 0xd8) {
    let i = 2;
    while (i + 9 < b.length) {
      if (b[i] !== 0xff) { i++; continue; }
      const m = b[i + 1];
      if (m === 0xff) { i++; continue; }
      if (m === 0xd8 || m === 0x01 || (m >= 0xd0 && m <= 0xd7)) { i += 2; continue; }
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
        return { height: b.readUInt16BE(i + 5), width: b.readUInt16BE(i + 7) };
      }
      i += 2 + b.readUInt16BE(i + 2);
    }
  }
  return null;
}

// ---------------------------------------------------------------- html
function tagClass(label, spec) {
  const style = (spec.tags && spec.tags[label]) ||
    (/^contradiction/i.test(label) ? 'red' : /^gap/i.test(label) ? 'amber' : /question/i.test(label) ? 'blue' : 'grey');
  return 't-' + (['red', 'amber', 'grey', 'blue'].includes(style) ? style : 'grey');
}

function css(spec) {
  const accent = spec.accent || '#17304f';
  const footer = cssString(spec.footer || spec.title);
  return `
:root { --a: ${accent}; --link: #0b5ed7; --red: #e60000; }
@page { size: A4; margin: 13mm 13mm 16mm 13mm;
  @bottom-left { content: "${footer}"; font: 7.5pt 'Segoe UI', Arial, sans-serif; color: #888; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 7.5pt 'Segoe UI', Arial, sans-serif; color: #888; } }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.5pt; line-height: 1.4; color: #1c1c1c; margin: 0; }
a { color: var(--link); text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px; }
table.says td.c1 > a, table.idx td a { font-weight: 600; }
.url a { color: var(--link); }
code { font-family: Consolas, 'Courier New', monospace; font-size: 0.9em; background: #f1f2f4; border: 1px solid #dcdfe4; border-radius: 3px; padding: 0 3px; overflow-wrap: anywhere; word-break: normal; }
h1 { font-size: 17pt; margin: 0 0 2mm 0; color: var(--a); }
.legend { font-size: 8.5pt; color: #555; margin: 0 0 5mm 0; }
.legend .swatch { display: inline-block; width: 14px; height: 9px; border: 2px solid var(--red); border-radius: 2px; vertical-align: -1px; margin-right: 4px; }
table.idx { width: 100%; border-collapse: collapse; font-size: 9pt; margin-bottom: 4mm; }
table.idx th { text-align: left; background: var(--a); color: #fff; padding: 4px 8px; font-weight: 600; }
table.idx td { padding: 4px 8px; border-bottom: 1px solid #e3e5e9; vertical-align: top; }
table.idx tr.sec td { background: #eef1f5; font-weight: 700; color: var(--a); border-bottom: 1px solid #cfd5de; padding: 4px 8px; }
table.idx td.n { width: 8mm; font-weight: 700; color: var(--a); }
table.idx td.t { width: 38mm; }
table.idx td.p { width: 14mm; text-align: right; color: #555; }
.tag { display: inline-block; font-size: 7.5pt; font-weight: 600; padding: 1px 7px; border-radius: 9px; white-space: nowrap; }
.t-red { background: #fde7e7; color: #9b1c1c; } .t-amber { background: #fff1cf; color: #835400; }
.t-grey { background: #e9ecf0; color: #3d4654; } .t-blue { background: #e1edfc; color: #164a8a; }
section.pt { break-before: page; }
section.flow { break-before: auto; margin-top: 7mm; }
.head { break-inside: avoid; }
h2 { display: flex; align-items: center; gap: 8px; font-size: 12.5pt; margin: 0 0 2.5mm 0; padding: 3px 0 3px 0; border-bottom: 2px solid var(--a); color: var(--a); break-after: avoid; }
h2 .num { background: var(--a); color: #fff; border-radius: 4px; min-width: 22px; height: 22px; display: inline-flex; align-items: center; justify-content: center; font-size: 11pt; padding: 0 5px; }
h2 .ttl { flex: 1; }
.issue { margin: 0 0 3mm 0; font-size: 9.2pt; line-height: 1.4; break-after: avoid; }
.issue b { color: var(--a); }
.flag { margin: 0 0 3mm 0; padding: 1.6mm 2.6mm; font-size: 9pt; line-height: 1.4; background: #fff7e0; border-left: 3px solid #d89b00; break-after: avoid; }
.flag b { color: #8a5a00; }
.flag code { font: 8.4pt Consolas, monospace; background: #f3ecd3; border-radius: 3px; padding: 0 3px; }
.issue code { font: 8.4pt Consolas, monospace; background: #eef1f5; border-radius: 3px; padding: 0 3px; }
.secbar { font-size: 9pt; font-weight: 700; color: #6b7a90; letter-spacing: .06em; text-transform: uppercase; margin: 0 0 2mm 0; break-after: avoid; }
table.says { width: 100%; border-collapse: collapse; font-size: 8.8pt; margin-bottom: 3mm; break-inside: avoid; }
table.says th { text-align: left; background: #eef1f5; color: var(--a); padding: 3px 8px; font-size: 8pt; border: 1px solid #d5dae1; }
table.says td { padding: 4px 8px; border: 1px solid #d5dae1; vertical-align: top; }
table.says td.c1 { width: 62%; }
.url { font: 7pt Consolas, monospace; color: #6b7280; word-break: break-all; line-height: 1.25; margin-top: 1px; }
.sub { font-size: 8pt; margin-top: 1px; } .sub2 { font-size: 8.3pt; color: #555; }
figure { margin: 0 0 3.5mm 0; break-inside: avoid; }
figcaption { font-size: 8.3pt; margin-bottom: 1mm; line-height: 1.3; }
figcaption .fn { display: inline-block; background: var(--a); color: #fff; font-weight: 700; font-size: 7.5pt; padding: 0 5px; border-radius: 3px; margin-right: 3px; }
figcaption a { font-weight: 600; }
figcaption .outl { color: #444; }
figure img { display: block; border: 1px solid #bfc5ce; }
`;
}

function renderSources(pt, L) {
  const out = [`<table class="says"><thead><tr><th class="c1">${esc(L.tableHeader)}</th><th>${esc(L.says)}</th></tr></thead><tbody>`];
  for (const s of pt.sources) {
    let first;
    if (s.url) {
      first = `<a href="${attr(s.url)}">${esc(s.name)}</a>` +
        (s.small ? `<div class="sub">${rich(s.small)}</div>` : '') +
        `<div class="url"><a href="${attr(s.url)}">${esc(s.url.replace(/^https?:\/\//, ''))}</a></div>`;
    } else {
      first = `<div class="sub2">${rich(s.name)}</div>`;
    }
    if (s.says === undefined) {
      out.push(`<tr><td class="c1">${first}</td></tr>`); // continuation: the cell above spans this row
    } else {
      const rs = s.span > 1 ? ` rowspan="${s.span}"` : '';
      out.push(`<tr><td class="c1">${first}</td><td${rs}>${rich(s.says)}</td></tr>`);
    }
  }
  out.push('</tbody></table>');
  return out.join('\n');
}

function renderFigure(f, img, L) {
  const pct = Math.min(100, img.width / FIGURE_FULL_WIDTH_PX * 100).toFixed(1);
  return `<figure>
<figcaption><span class="fn">${esc(f.label)}</span> <a href="${attr(f.url)}">${esc(f.name)}</a>.<span class="outl"> ${esc(L.outlined)} ${rich(f.outlined)}</span></figcaption>
<img src="${pathToFileURL(img.out).href}" style="width:${pct}%" alt="${attr(f.name)}">
</figure>`;
}

function buildHtml(ctx, pageMap, usePages) {
  const { spec, points, sections, images, lang, labels: L } = ctx;
  const sectionName = k => sections[k] || k;
  const legend = spec.legend ||
    (L.legend + (spec.screenshotDate ? ' ' + L.screenshotDate.replace('{date}', spec.screenshotDate) : ''));
  const cols = usePages ? 4 : 3;
  const parts = [`<!doctype html><html lang="${attr(lang)}"><head><meta charset="utf-8"><title>${esc(spec.title)}</title><style>${css(spec)}</style></head><body>`];
  parts.push(`<h1>${esc(spec.title)}</h1>`);
  parts.push(`<p class="legend"><span class="swatch"></span>${rich(legend)}</p>`);
  parts.push(`<table class="idx"><thead><tr><th>#</th><th>${esc(L.type)}</th><th>${esc(L.point)}</th>${usePages ? `<th style="text-align:right">${esc(L.page)}</th>` : ''}</tr></thead><tbody>`);
  let cur;
  for (const p of points) {
    if (p.section !== cur) {
      cur = p.section;
      if (cur !== undefined) parts.push(`<tr class="sec"><td colspan="${cols}">${esc(sectionName(cur))}</td></tr>`);
    }
    parts.push(`<tr><td class="n">${p.n}</td><td class="t"><span class="tag ${tagClass(p.tag, spec)}">${esc(p.tag)}</span></td>` +
      `<td><a href="#p${p.n}">${esc(p.title)}</a>${p.flag ? ` <span class="tag t-amber">${esc(L.flagTag)}</span>` : ''}</td>${usePages ? `<td class="p">${pageMap[p.n] || ''}</td>` : ''}</tr>`);
  }
  parts.push('</tbody></table>');
  cur = undefined;
  for (const p of points) {
    let bar = '';
    if (p.section !== cur) {
      cur = p.section;
      if (cur !== undefined) bar = `<div class="secbar">${esc(sectionName(cur))}</div>`;
    }
    parts.push(`<section class="${p.flow ? 'pt flow' : 'pt'}" id="p${p.n}"><div class="head">${bar}` +
      `<h2><span class="num">${p.n}</span><span class="ttl">${esc(p.title)}</span><span class="tag ${tagClass(p.tag, spec)}">${esc(p.tag)}</span></h2>`);
    parts.push(`<p class="issue"><b>${esc(L.issue)}</b> ${rich(p.issue)}</p>`);
    if (p.flag) parts.push(`<p class="flag"><b>${esc(L.flag)}</b> ${rich(p.flag)}</p>`);
    parts.push(renderSources(p, L));
    // heading, issue, table and the first figure stay together; later figures flow on
    p.figures.forEach((f, k) => {
      parts.push(renderFigure(f, images.get(f), L));
      if (k === 0) parts.push('</div>');
    });
    if (p.figures.length === 0) parts.push('</div>');
    parts.push('</section>');
  }
  parts.push('</body></html>');
  return parts.join('\n');
}

// ---------------------------------------------------------------- render
function printPdf(chrome, htmlPath, pdfPath) {
  try { fs.unlinkSync(pdfPath); } catch (e) { /* none yet */ }
  // A throwaway profile keeps headless Chrome from attaching to (and opening a window in) a running browser.
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'pdf-builder-chrome-'));
  try {
    const r = spawnSync(chrome, [
      '--headless', '--disable-gpu', '--no-pdf-header-footer',
      `--user-data-dir=${profile}`, `--print-to-pdf=${pdfPath}`, pathToFileURL(htmlPath).href,
    ], { encoding: 'utf8', timeout: 180000 });
    if (!fs.existsSync(pdfPath)) fail('Chrome ran but no PDF was produced.\n' + (r.stderr || '').slice(-500));
  } finally {
    try { fs.rmSync(profile, { recursive: true, force: true }); } catch (e) { /* best effort */ }
  }
}

function findPages(py, pdfPath, points, header) {
  const r = JSON.parse(helper(py, ['pagemap', pdfPath, header]));
  if (r.pages.length !== points.length) return null;
  const map = {};
  points.forEach((p, i) => { map[p.n] = r.pages[i]; });
  return map;
}
const sameMap = (a, b) => JSON.stringify(a) === JSON.stringify(b);

// ---------------------------------------------------------------- entry point
function run({ inputPath, outputPath, srcDir, args, chrome }) {
  if (!chrome) fail('could not locate a Chrome/Chromium executable. Pass --chrome=<path> or set CHROME_PATH.');
  const { spec, points, sections } = loadSpec(inputPath);
  const labels = Object.assign({}, DEFAULT_LABELS, spec.labels || {});
  if (!spec.accent && args.accentGiven) spec.accent = args.accent;

  const forbid = [...(spec.forbid || []), ...(args.forbid || [])].filter(Boolean);
  if (forbid.length) {
    const text = visibleText(spec, points).join('\n').toLowerCase();
    const hits = forbid.filter(w => text.includes(w.toLowerCase()));
    if (hits.length) fail(`the spec's visible text contains forbidden term(s): ${hits.map(h => `"${h}"`).join(', ')}. Reword them, or drop the --forbid / "forbid" entry.`);
  }

  const py = findPython();
  let caps = { pillow: false, pymupdf: false };
  if (py) caps = JSON.parse(helper(py, ['check']));
  if (!caps.pymupdf) console.error('build-pdf (report): PyMuPDF not found, so the Page column is left out and the result is not audited. Install it with: python -m pip install pymupdf');

  const keep = args.keepHtml;
  const workDir = keep ? outputPath.replace(/\.pdf$/i, '') + '-work' : fs.mkdtempSync(path.join(os.tmpdir(), 'pdf-builder-report-'));
  fs.mkdirSync(workDir, { recursive: true });

  // Resolve each figure's image: a real crop (pixels outside the box are not kept in the file), or the original.
  const imageDir = path.resolve(srcDir, spec.imageDir || '');
  const figures = points.flatMap(p => p.figures.map(f => ({ p, f })));
  const jobs = figures.map(({ p, f }, i) => {
    const src = path.resolve(imageDir, f.image);
    if (!fs.existsSync(src)) fail(`image not found for figure ${f.label}: ${src}`);
    const ext = /\.png$/i.test(src) ? 'png' : 'jpg';
    return { src, box: f.crop, out: path.join(workDir, `fig-${String(i + 1).padStart(2, '0')}.${ext}`) };
  });
  const images = new Map();
  if (caps.pillow && jobs.length) {
    const res = JSON.parse(helper(py, ['crop'], JSON.stringify(jobs)));
    figures.forEach(({ f }, i) => images.set(f, res[i]));
  } else {
    figures.forEach(({ f }, i) => {
      if (jobs[i].box) fail(`figure ${f.label} has a crop box, which needs Pillow. Install it with: python -m pip install pillow`);
      const size = imageSize(jobs[i].src);
      if (!size) fail(`cannot read the size of ${jobs[i].src} without Pillow. Install it with: python -m pip install pillow`);
      images.set(f, { out: jobs[i].src, width: size.width, height: size.height });
    });
  }

  const ctx = { spec, points, sections, images, lang: spec.lang || args.lang, labels };
  const htmlPath = path.join(workDir, 'report.html');
  const render = (map, usePages) => {
    fs.writeFileSync(htmlPath, buildHtml(ctx, map, usePages), 'utf8');
    printPdf(chrome, htmlPath, outputPath);
  };

  // The index holds each point's page number, which is only known after printing: print, read the
  // pages back, print again with them, and repeat until they stop moving.
  if (caps.pymupdf) {
    let map = {};
    render(map, true);
    let found = findPages(py, outputPath, points, labels.tableHeader);
    if (!found) {
      console.error('build-pdf (report): could not match every point to a page, so the Page column is left out.');
      render({}, false);
    } else {
      for (let pass = 0; pass < 3; pass++) {
        map = found;
        render(map, true);
        found = findPages(py, outputPath, points, labels.tableHeader);
        if (found && sameMap(found, map)) break;
        if (!found) fail('a point could not be located on the printed pages.');
      }
    }
  } else {
    render({}, false);
  }

  let summary = '';
  let failed = false;
  if (caps.pymupdf) {
    const a = JSON.parse(helper(py, ['audit', outputPath], JSON.stringify({ forbid })));
    summary = `, ${a.pages} page(s), ${a.links} link(s)`;
    if (a.hits.length) {
      failed = true;
      console.error('build-pdf (report): forbidden term(s) found in the printed text: ' + a.hits.map(h => `"${h.term}" x${h.count}`).join(', '));
    }
    if (args.rasterize) helper(py, ['rasterize', outputPath, path.resolve(args.rasterize)]);
  }
  if (!keep) { try { fs.rmSync(workDir, { recursive: true, force: true }); } catch (e) { /* best effort */ } }

  console.log(`build-pdf: wrote ${outputPath} (${fs.statSync(outputPath).size} bytes), report mode: ${points.length} point(s), ${figures.length} figure(s)${summary}.`);
  return failed ? 1 : 0;
}

module.exports = { run };

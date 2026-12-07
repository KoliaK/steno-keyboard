#!/usr/bin/env node
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

function parseArgs(argv) {
  const args = { images: null, chrome: null, title: null, accent: '#2c3e50', accentGiven: false, theme: null, lang: 'en', keepHtml: false, force: false, forbid: [], rasterize: null };
  const positional = [];
  for (const a of argv) {
    if (a.startsWith('--images=')) args.images = a.slice('--images='.length);
    else if (a.startsWith('--chrome=')) args.chrome = a.slice('--chrome='.length);
    else if (a.startsWith('--title=')) args.title = a.slice('--title='.length);
    else if (a.startsWith('--accent=')) { args.accent = a.slice('--accent='.length); args.accentGiven = true; }
    else if (a.startsWith('--theme=')) args.theme = a.slice('--theme='.length);
    else if (a.startsWith('--lang=')) args.lang = a.slice('--lang='.length);
    else if (a.startsWith('--forbid=')) args.forbid = a.slice('--forbid='.length).split(',').map(s => s.trim()).filter(Boolean);
    else if (a.startsWith('--rasterize=')) args.rasterize = a.slice('--rasterize='.length);
    else if (a === '--keep-html') args.keepHtml = true;
    else if (a === '--force') args.force = true;
    else positional.push(a);
  }
  args.input = positional[0];
  args.output = positional[1];
  return args;
}

function fail(msg) {
  console.error('build-pdf: ' + msg);
  process.exit(1);
}

const args = parseArgs(process.argv.slice(2));

// ---- Default-folder mode: with no positional input, look for a single input file (.md, or a
// report spec named *.report.json) in 001-origin-files/ (relative to cwd) and write the PDF into
// 002-mounted-pdf/. Any explicit positional args bypass this entirely and behave exactly as before. ----
const DEFAULT_INPUT_DIR = path.join(process.cwd(), '001-origin-files');
const DEFAULT_OUTPUT_DIR = path.join(process.cwd(), '002-mounted-pdf');
let usingDefaultFolders = false;

if (!args.input) {
  usingDefaultFolders = true;
  if (!fs.existsSync(DEFAULT_INPUT_DIR) || !fs.statSync(DEFAULT_INPUT_DIR).isDirectory()) {
    fail(`no input given and default folder not found: ${DEFAULT_INPUT_DIR}\n\n` +
      `Run from a directory containing 001-origin-files/ and 002-mounted-pdf/, or pass an explicit path.\n\n` +
      `Usage: pdf-builder [<input.md | spec.json> [output.pdf]] [--images=DIR] [--chrome=PATH] [--title=TEXT] [--accent=#RRGGBB] [--lang=pt-BR] [--keep-html] [--force]\n` +
      `       report mode (spec.json only): [--forbid=word,word] [--rasterize=DIR]`);
  }
  const inputFiles = fs.readdirSync(DEFAULT_INPUT_DIR)
    .filter(f => /(\.md|\.report\.json)$/i.test(f) && fs.statSync(path.join(DEFAULT_INPUT_DIR, f)).isFile());
  if (inputFiles.length === 0) {
    fail(`no markdown file or report spec found in ${DEFAULT_INPUT_DIR}\n\n` +
      `Drop a .md file or a *.report.json spec (plus any referenced images) into 001-origin-files/, or pass an explicit input path.`);
  }
  if (inputFiles.length > 1) {
    fail(`multiple input files found in ${DEFAULT_INPUT_DIR}, ambiguous:\n  ${inputFiles.join('\n  ')}\n\n` +
      `Keep only one .md or .report.json file in 001-origin-files/, or specify explicitly: pdf-builder <input.md | spec.json>`);
  }
  args.input = path.join(DEFAULT_INPUT_DIR, inputFiles[0]);
}

const inputPath = path.resolve(args.input);
if (!fs.existsSync(inputPath)) fail(`input file not found: ${inputPath}`);
const srcDir = args.images ? path.resolve(args.images) : path.dirname(inputPath);

let outputPath;
if (args.output) {
  outputPath = path.resolve(args.output);
} else if (usingDefaultFolders) {
  fs.mkdirSync(DEFAULT_OUTPUT_DIR, { recursive: true });
  outputPath = path.join(DEFAULT_OUTPUT_DIR, path.basename(inputPath).replace(/(\.report)?\.(md|json)$/i, '') + '.pdf');
} else {
  outputPath = path.resolve(inputPath.replace(/(\.report)?\.(md|json)$/i, '') + '.pdf');
}

// ---- Report mode: a .json input is an evidence-report spec (see SKILL.md, "Report mode"),
// handled entirely by report-mode.js. Everything below this block is markdown mode. ----
if (/\.json$/i.test(inputPath)) {
  process.exit(require('./report-mode').run({ inputPath, outputPath, srcDir, args, chrome: findChrome() }));
}

const md = fs.readFileSync(inputPath, 'utf8');

// ---- Pre-flight: detect the nested-backtick escape idiom this parser can't render ----
// (`` `word` `` — double-backtick delimiters wrapping content that itself contains a
// backtick) renders as garbled, unbalanced <code> tags. Simplify the source to a plain
// single-backtick span instead (e.g. `word`) before running, or pass --force to proceed anyway.
function lintNestedBackticks(rawMd) {
  const withoutFences = rawMd.replace(/```[\s\S]*?```/g, m => ' '.repeat(m.length));
  const warnings = [];
  const re = /``([\s\S]*?)``/g;
  let m;
  while ((m = re.exec(withoutFences))) {
    if (m[1].includes('`') && !/^ ?`+ ?$/.test(m[1])) {
      const line = withoutFences.slice(0, m.index).split('\n').length;
      warnings.push({ line, snippet: m[0].replace(/\n/g, ' ').slice(0, 60) });
    }
  }
  return warnings;
}
const backtickWarnings = lintNestedBackticks(md);
if (backtickWarnings.length && !args.force) {
  console.error('build-pdf: found ' + backtickWarnings.length + ' unsupported nested-backtick escape(s):');
  backtickWarnings.forEach(w => console.error(`  line ${w.line}: ${w.snippet}`));
  console.error('These render as broken, garbled code spans (see pdf-builder SKILL.md, Known Limitations).');
  console.error('Simplify to a plain single-backtick span, or rerun with --force to ignore.');
  process.exit(1);
}

const rawLines = md.split('\n').map(l => l.replace(/\r$/, ''));

// ---- GFM table row helpers ----
// Splits a "| a | b |" row into ['a', 'b'], honoring \| as a literal escaped pipe and
// dropping the empty strings produced by the leading/trailing pipe delimiters.
function splitTableRow(line) {
  const trimmed = line.trim();
  const raw = trimmed.split(/(?<!\\)\|/);
  if (raw.length && raw[0].trim() === '') raw.shift();
  if (raw.length && raw[raw.length - 1].trim() === '') raw.pop();
  return raw.map(c => c.trim().replace(/\\\|/g, '|'));
}
// The second row of a table (e.g. "|---|:---:|---:|") — every cell must be dashes with
// optional leading/trailing colons for alignment, and nothing else.
function isSeparatorRow(line) {
  if (!line || !line.trim().startsWith('|')) return false;
  const cells = splitTableRow(line);
  if (cells.length === 0) return false;
  return cells.every(c => /^:?-{1,}:?$/.test(c));
}
function cellAlign(c) {
  const left = c.startsWith(':');
  const right = c.endsWith(':');
  if (left && right) return 'center';
  if (right) return 'right';
  if (left) return 'left';
  return null;
}

// ---- Phase 1: split into logical blocks, joining wrapped lines ----
const blocks = [];
let i = 0;
while (i < rawLines.length) {
  let line = rawLines[i];
  if (line.trim() === '') { i++; continue; }

  if (line.trim().startsWith('```')) {
    i++;
    const buf = [];
    while (i < rawLines.length && !rawLines[i].trim().startsWith('```')) { buf.push(rawLines[i]); i++; }
    i++;
    blocks.push({ type: 'code', text: buf.join('\n') });
    continue;
  }

  let m;
  if ((m = line.match(/^####\s+(.*)/))) { blocks.push({ type: 'h4', text: m[1] }); i++; continue; }
  if ((m = line.match(/^###\s+(.*)/))) { blocks.push({ type: 'h3', text: m[1] }); i++; continue; }
  if ((m = line.match(/^##\s+(.*)/))) { blocks.push({ type: 'h2', text: m[1] }); i++; continue; }
  if ((m = line.match(/^#\s+(.*)/))) { blocks.push({ type: 'h1', text: m[1] }); i++; continue; }

  if ((m = line.match(/^(-|\d+\.)\s+(.*)/))) {
    const ordered = /^\d+\.\s/.test(line);
    const items = [];
    let curItem = m[2];
    i++;
    while (i < rawLines.length) {
      const next = rawLines[i];
      if (next.trim() === '') break;
      const nextBullet = next.match(/^(-|\d+\.)\s+(.*)/);
      const nextIndentedBullet = next.match(/^\s{2,}(-|\d+\.)\s+(.*)/);
      if (nextBullet) { items.push(curItem); curItem = nextBullet[2]; i++; }
      else if (nextIndentedBullet) { curItem += ' ' + nextIndentedBullet[2]; i++; }
      else if (/^\s+\S/.test(next) || /^\S/.test(next)) { curItem += ' ' + next.trim(); i++; }
      else break;
    }
    items.push(curItem);
    blocks.push({ type: 'list', ordered, items });
    continue;
  }

  // A table: a "| ... |" row immediately followed by a valid "|---|---|" separator row.
  // A lone line that merely starts with "|" but isn't followed by a real separator falls
  // through to the generic paragraph handling below, so a stray pipe in prose is safe.
  if (line.trim().startsWith('|') && isSeparatorRow(rawLines[i + 1])) {
    const header = splitTableRow(line);
    const align = splitTableRow(rawLines[i + 1]).map(cellAlign);
    i += 2;
    const rows = [];
    while (i < rawLines.length && rawLines[i].trim().startsWith('|') && rawLines[i].trim() !== '') {
      rows.push(splitTableRow(rawLines[i]));
      i++;
    }
    blocks.push({ type: 'table', header, align, rows });
    continue;
  }

  const buf = [line];
  i++;
  while (i < rawLines.length) {
    const next = rawLines[i];
    if (next.trim() === '') break;
    if (/^#{1,4}\s/.test(next)) break;
    if (/^(-|\d+\.)\s/.test(next)) break;
    if (next.trim().startsWith('```')) break;
    buf.push(next);
    i++;
  }
  // Two or more "Label: value" lines with no blank line between them are kept as
  // distinct visual lines (via <br>) instead of merged into one flowing paragraph.
  const startsLabelLine = (l) => /^[^:]{3,30}:\s/.test(l.trim());
  const labelStarts = buf.filter(startsLabelLine).length;
  if (labelStarts >= 2) {
    const segments = [];
    for (const l of buf) {
      if (startsLabelLine(l) || segments.length === 0) segments.push(l.trim());
      else segments[segments.length - 1] += ' ' + l.trim();
    }
    blocks.push({ type: 'p', text: segments.join('@@BR@@') });
  } else {
    blocks.push({ type: 'p', text: buf.join(' ') });
  }
}

// ---- Phase 2: render blocks to HTML ----
function escapeHtml(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function inline(s) {
  // Code spans are stashed first so link/bold rules never touch their content. A double-backtick
  // span (`` ` ``) shows a literal backtick; the single-backtick span is the usual one.
  const stash = [];
  const keep = (code) => { stash.push(`<code>${escapeHtml(code)}</code>`); return ` ${stash.length - 1} `; };
  s = s.replace(/``\s?(.+?)\s?``/g, (m, code) => keep(code));
  s = s.replace(/`([^`]+)`/g, (m, code) => keep(code));
  s = escapeHtml(s);
  s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, (m, text, url) => `<a href="${url}">${text}</a>`);
  s = s.replace(/(?<!href=")(https?:\/\/[^\s<>"')]+)/g, (m) => {
    let url = m;
    let trail = '';
    while (/[.,;:!?]$/.test(url)) { trail = url.slice(-1) + trail; url = url.slice(0, -1); }
    // Allow the browser to wrap at URL segment boundaries (/ and +) instead of either
    // pushing the whole URL onto the next line (which starves the previous justified
    // line down to a few words stretched across the full width) or breaking mid-word.
    const display = url.replace(/([/+])/g, '$1<wbr>');
    return `<a href="${url}">${display}</a>${trail}`;
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, (m, b) => `<strong>${b}</strong>`);
  s = s.replace(/ (\d+) /g, (m, i) => stash[+i]);
  return s;
}
const IMAGE_EXT = '(?:png|jpe?g|gif|webp)';
const seenImages = new Set();
function imagesFor(rawText) {
  const out = [];
  const re = new RegExp(`([a-zA-Z0-9_\\-./]+\\.${IMAGE_EXT})`, 'g');
  let m;
  while ((m = re.exec(rawText))) {
    const base = path.basename(m[1]);
    if (!seenImages.has(base)) { seenImages.add(base); out.push(base); }
  }
  return out;
}
function imgTag(fname) {
  const abs = path.join(srcDir, fname).replace(/\\/g, '/');
  if (!fs.existsSync(path.join(srcDir, fname))) {
    console.error(`build-pdf: warning, referenced image not found: ${fname} (looked in ${srcDir})`);
  }
  return `<figure class="shot"><img src="file:///${abs}" alt="${fname}"><figcaption>${fname}</figcaption></figure>`;
}

const out = [];
for (const b of blocks) {
  if (b.type === 'h1' || b.type === 'h2' || b.type === 'h3' || b.type === 'h4') {
    out.push(`<${b.type}>${inline(b.text)}</${b.type}>`);
    imagesFor(b.text).forEach(f => out.push(imgTag(f)));
    continue;
  }
  if (b.type === 'code') { out.push(`<pre><code>${escapeHtml(b.text)}</code></pre>`); continue; }
  if (b.type === 'p') {
    // A paragraph that is nothing but a bare image filename (optionally backticked) is an
    // image-embed cue, not real body text: render only the figure, not a redundant text line
    // that would repeat the filename right above its own figcaption.
    const soloImage = b.text.trim().match(new RegExp(`^\`?([a-zA-Z0-9_\\-./]+\\.${IMAGE_EXT})\`?$`));
    if (soloImage) { imagesFor(b.text).forEach(f => out.push(imgTag(f))); continue; }
    const rendered = inline(b.text).split('@@BR@@').join('<br>');
    out.push(`<p>${rendered}</p>`);
    imagesFor(b.text).forEach(f => out.push(imgTag(f)));
    continue;
  }
  if (b.type === 'list') {
    const tag = b.ordered ? 'ol' : 'ul';
    out.push(`<${tag}>`);
    for (const item of b.items) {
      out.push(`<li>${inline(item)}</li>`);
      imagesFor(item).forEach(f => out.push(imgTag(f)));
    }
    out.push(`</${tag}>`);
    continue;
  }
  if (b.type === 'table') {
    const colCount = b.header.length;
    const alignAttr = (idx) => {
      const a = b.align[idx];
      return a ? ` style="text-align:${a}"` : '';
    };
    out.push('<table><thead><tr>');
    for (let c = 0; c < colCount; c++) out.push(`<th${alignAttr(c)}>${inline(b.header[c] || '')}</th>`);
    out.push('</tr></thead><tbody>');
    for (const row of b.rows) {
      out.push('<tr>');
      for (let c = 0; c < colCount; c++) out.push(`<td${alignAttr(c)}>${inline(row[c] || '')}</td>`);
      out.push('</tr>');
    }
    out.push('</tbody></table>');
    continue;
  }
}

const GRUVBOX_CSS = (title) => `
  @page { size: A4; margin: 15mm 14mm 16mm 14mm; background: #282828;
    @bottom-left { content: "${title.split('"').join('').split(String.fromCharCode(92)).join('')}"; font: 8pt "Segoe UI", Arial, sans-serif; color: #928374; }
    @bottom-right { content: counter(page) " / " counter(pages); font: 8pt "Segoe UI", Arial, sans-serif; color: #928374; } }
  * { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  html { background: #282828; }
  body { font-family: "Segoe UI", Arial, sans-serif; color: #ebdbb2; background: #282828; line-height: 1.45; font-size: 10pt; overflow-wrap: break-word; margin: 0; }
  a { color: #83a598; }
  h1 { font-size: 20pt; color: #fe8019; border-bottom: 2px solid #504945; padding-bottom: 6px; margin: 0 0 8px 0; }
  h2 { font-size: 13.5pt; color: #fabd2f; margin: 20px 0 6px 0; border-bottom: 1px solid #504945; padding-bottom: 3px; page-break-after: avoid; }
  h3 { font-size: 11.5pt; color: #8ec07c; margin-top: 14px; page-break-after: avoid; }
  h4 { font-size: 10.5pt; color: #83a598; margin-top: 12px; page-break-after: avoid; }
  p { margin: 7px 0; }
  ul, ol { margin: 6px 0; padding-left: 22px; }
  li { margin: 4px 0; }
  code { background: #3c3836; border: 1px solid #504945; border-radius: 3px; padding: 0 4px; font-family: "Consolas", "Cascadia Mono", monospace; font-size: 0.93em; color: #fabd2f; word-break: break-word; }
  pre { background: #1d2021; color: #ebdbb2; border: 1px solid #504945; padding: 8px 10px; border-radius: 5px; font-size: 9pt; page-break-inside: avoid; white-space: pre-wrap; }
  pre code { background: none; border: none; color: inherit; padding: 0; }
  strong { color: #fe8019; }
  table { border-collapse: collapse; width: 100%; margin: 8px 0 12px 0; font-size: 9pt; background: #32302f; }
  thead { display: table-header-group; }
  tr { page-break-inside: avoid; }
  th, td { border: 1px solid #504945; padding: 3px 7px; text-align: left; vertical-align: top; }
  th { background: #3c3836; color: #b8bb26; font-weight: 600; border-bottom: 2px solid #fe8019; }
  tbody tr:nth-child(even) { background: #2c2a29; }
  td code, th code { font-size: 0.95em; }
  figure.shot { margin: 10px 0 18px 0; text-align: center; page-break-inside: avoid; }
  figure.shot img { max-width: 100%; border: 1px solid #504945; border-radius: 4px; }
  figure.shot figcaption { font-size: 8.5pt; color: #a89984; margin-top: 4px; font-family: Consolas, monospace; }
`;

const title = args.title || path.basename(inputPath, path.extname(inputPath));
const page = `<!doctype html>
<html lang="${args.lang}">
<head>
<meta charset="utf-8">
<title>${escapeHtml(title)}</title>
<style>
${args.theme === 'gruvbox' ? GRUVBOX_CSS(title) : `
  @page { size: A4; margin: 18mm 16mm; }
  * { box-sizing: border-box; }
  body { font-family: -apple-system, "Segoe UI", Arial, sans-serif; color: #1a1a1a; line-height: 1.55; font-size: 11.5pt; overflow-wrap: break-word; }
  a { color: ${args.accent}; }
  h1 { font-size: 18pt; border-bottom: 3px solid ${args.accent}; padding-bottom: 8px; margin-top: 0; }
  h2 { font-size: 14.5pt; color: ${args.accent}; margin-top: 26px; border-bottom: 1px solid #ddd; padding-bottom: 4px; page-break-after: avoid; }
  h3 { font-size: 12.5pt; margin-top: 18px; page-break-after: avoid; }
  h4 { font-size: 11.5pt; margin-top: 14px; page-break-after: avoid; }
  p { margin: 10px 0; text-align: justify; }
  ul, ol { margin: 8px 0; padding-left: 22px; }
  li { margin: 8px 0; text-align: justify; }
  code { background: #f2f2f2; border: 1px solid #ddd; border-radius: 3px; padding: 1px 4px; font-family: "Consolas", "SFMono-Regular", monospace; font-size: 0.92em; word-break: break-word; }
  pre { background: #1e1e1e; color: #d4d4d4; padding: 10px 12px; border-radius: 5px; overflow-x: auto; font-size: 9.5pt; page-break-inside: avoid; white-space: pre-wrap; }
  pre code { background: none; border: none; color: inherit; padding: 0; }
  strong { color: #111; }
  table { border-collapse: collapse; width: 100%; margin: 12px 0 18px 0; font-size: 10pt; }
  thead { display: table-header-group; }
  tr { page-break-inside: avoid; }
  th, td { border: 1px solid #ccc; padding: 6px 8px; text-align: left; vertical-align: top; }
  th { background: ${args.accent}; color: #fff; font-weight: 600; }
  tbody tr:nth-child(even) { background: #f7f7f7; }
  td code, th code { font-size: 0.88em; }
  figure.shot { margin: 10px 0 18px 0; text-align: center; page-break-inside: avoid; }
  figure.shot img { max-width: 100%; border: 1px solid #ccc; border-radius: 4px; box-shadow: 0 1px 4px rgba(0,0,0,0.15); }
  figure.shot figcaption { font-size: 8.5pt; color: #666; margin-top: 4px; font-family: Consolas, monospace; }
`}
</style>
</head>
<body>
${out.join('\n')}
</body>
</html>`;

const htmlPath = args.keepHtml
  ? outputPath.replace(/\.pdf$/i, '.html')
  : path.join(os.tmpdir(), `build-pdf-${process.pid}.html`);
fs.writeFileSync(htmlPath, page, 'utf8');

function findChrome() {
  if (args.chrome) return args.chrome;
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  const candidates = [
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ];
  return candidates.find(p => fs.existsSync(p)) || null;
}
const chrome = findChrome();
if (!chrome) {
  fail('could not locate a Chrome/Chromium executable. Pass --chrome=<path> or set CHROME_PATH.');
}

const result = spawnSync(chrome, [
  '--headless',
  '--disable-gpu',
  '--no-pdf-header-footer',
  `--print-to-pdf=${outputPath}`,
  `file:///${htmlPath.replace(/\\/g, '/')}`,
], { stdio: 'inherit' });

if (!args.keepHtml) { try { fs.unlinkSync(htmlPath); } catch (e) {} }

if (result.status !== 0) fail(`Chrome exited with status ${result.status}`);
if (!fs.existsSync(outputPath)) fail('Chrome ran but no PDF was produced.');

console.log(`build-pdf: wrote ${outputPath} (${fs.statSync(outputPath).size} bytes), ${seenImages.size} image(s) embedded, ${blocks.length} block(s).${usingDefaultFolders ? ' (default 001-origin-files/002-mounted-pdf mode)' : ''}`);

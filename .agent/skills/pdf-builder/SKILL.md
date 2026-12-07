---
name: pdf-builder
display-name: "PDF Builder"
description: >
  Builds a single formatted PDF with a bundled Node.js script (build-pdf.js) plus headless
  Chrome, in one of two modes. Markdown mode converts a markdown file (headings, paragraphs,
  lists, tables, code blocks, links, and image-filename references) into a PDF with embedded
  screenshots. Report mode builds an evidence report from a JSON spec: an index with page
  numbers, one section per point with an issue statement, a linked "page and what it says"
  table, and numbered red-outlined screenshots of live pages. Use when the user asks to "make
  this a PDF", "export this as a PDF", "create a PDF of this report", wants a shareable
  single-file version of a markdown document, or wants a PDF that lists points to verify with
  a screenshot of each (red outline on the element to check) and links to each page.
metadata:
  version: "1.7"
  updated: "2026-10-14"
  author: "KoliaK"
---

# PDF Builder

## Role

The PDF Builder produces a single, polished PDF in one of two modes. It prints styled HTML to
PDF with headless Chrome, so it needs no pandoc, wkhtmltopdf, or similar external tool.

- **Markdown mode** (input: a `.md` file): converts markdown to HTML with a small bundled
  parser, with any screenshots the markdown references embedded inline at the point they're
  mentioned. Documented from "What the parser supports" down to "Examples".
- **Report mode** (input: a `.json` spec, conventionally `*.report.json`): builds an evidence
  report in a fixed layout, the one used for the Global Docs points-to-verify report of
  2026-10-13. Documented in "Report mode" below, which also covers how to take the screenshots.

**Out of scope: content style.** This skill only handles document mechanics. It does
not check or enforce any writing-style rules your source document might be subject to (word
choice, spelling conventions, attribution formats, and so on). If your project has its own
content rules, apply them to the *source* markdown (or spec) by hand before converting — this
skill has no opinion on them and a clean PDF output doesn't mean the source content was
reviewed. The one exception is opt-in: report mode can refuse to build, or flag the finished
PDF, when a list of terms you give it (`--forbid=`) appears in the text. It checks only the
terms you name.

## When to use

- The user wants a markdown file (a report, a write-up, a question list, any document) turned
  into a single PDF to share
- The document references screenshots by filename (e.g. inside backticks, like
  `01-example.png`) that live alongside it and should appear embedded in the PDF, not just
  named
- The user asks "can we make this a PDF" or similar
- The user wants a list of points to verify, each with the links to its pages and a screenshot
  with the relevant element outlined in red: use report mode

## When NOT to use

- The source document uses markdown features this parser doesn't support (blockquotes, italics,
  colspan/rowspan or nested lists inside table cells) in a way that matters for the output — see
  Known Limitations below before running, or the PDF will silently drop or mis-render that
  formatting

## Inputs required

Before starting, confirm you have:
- [ ] The markdown file, either already dropped into `001-origin-files/` (default mode) or an
  explicit path
- [ ] Confirmation that any screenshots it references live in the same folder as the markdown
  (or know the folder to pass via `--images`)
- [ ] The desired output path, if you're not using the default `002-mounted-pdf/` folder

If anything is missing, ask the user before proceeding.

---

## What the parser supports

- Headings `#` through `####`
- Paragraphs, including hard-wrapped lines in the source (lines with no blank line between them
  are joined into one flowing, justified paragraph)
- Consecutive short `Label: value` lines with no blank line between them (2 or more in a row) are
  kept as distinct visual lines instead of merged into flowing prose
- Ordered and unordered lists, including wrapped continuation lines within an item
- Fenced code blocks (rendered as a dark, monospace block)
- Inline code (single backtick pairs, e.g. `` `like this` ``)
- Bold (`**text**`)
- Links: both `[text](url)` markdown link syntax and bare URLs (`https://...` or `http://...`)
  render as clickable PDF links. For bare URLs, wrapping punctuation (a trailing `.`, `,`, `;`,
  `:`, `!`, `?`, or a surrounding `(...)`/`"..."`) is left outside the link.
- Image embedding by filename: any bare filename ending in `.png`, `.jpg`, `.jpeg`, `.gif`, or
  `.webp` mentioned anywhere in the text (typically inside inline code, e.g.
  `` `01-screenshot.png` ``) gets embedded as a captioned figure right after the block that
  mentions it. Each image is embedded only once (at its first mention), even if the filename is
  referenced again later. If a whole paragraph is nothing but that one filename (a lead-in
  sentence ending in a colon, then the bare/backticked filename alone on its own line), only the
  figure renders, not a redundant text line repeating the name right above its own figcaption.
  Mentioning the filename mid-sentence (as in the Basic use example below) still prints that
  sentence normally, with the figure inserted right after it.
- GFM tables: a `| cell | cell |` header row immediately followed by a valid `|---|---|`
  separator row starts a table; every following `| ... |` row (no blank line in between) is a
  body row, ending at the first blank line. Alignment colons in the separator (`:---`, `:---:`,
  `---:`) are honored per column. Cell content runs through the same inline rendering as
  paragraphs/list items (bold, inline code, links) — but not image embedding, and a cell
  containing a literal `|` must escape it as `\|`. Rendered with a bordered, full-width table:
  an accent-colored header row, alternating body-row shading, and each row kept on one page
  (`page-break-inside: avoid`) with the header repeating if the table itself spans pages.
  Colspan/rowspan and nested markdown inside cells beyond the above are not supported.

## Known Limitations

- **Nested backtick escapes are not supported and will fail the pre-flight check.** The
  CommonMark idiom of wrapping content that itself contains a backtick in a double-backtick
  delimiter (e.g. `` `` `1[...]` `` `` to literally display `` `1[...] ``) renders as broken,
  unbalanced `<code>` tags with this parser. `build-pdf.js` scans for this pattern before
  rendering and exits with the offending line numbers rather than silently producing a garbled
  PDF. Fix by rewording the source to avoid needing to display a literal backtick (say it in
  words, or use a plain single-backtick span like `` `1[...]` `` instead), or pass `--force` to
  render anyway and accept the corruption.
- No blockquotes or italics. Blockquotes are silently treated as plain paragraph text (losing
  their structure); italic markers (`_text_`, `*text*` single-asterisk) are left as literal
  underscores/asterisks, not stripped or rendered.
- Nested/indented sub-bullets are flattened into the parent bullet's text rather than rendered as
  a nested `<ul>`. The same applies inside table cells — there's no list support within a cell.

If the source document needs any of the unsupported features to read correctly, either simplify
it first or extend `build-pdf.js` (it's a single, short, uncommented-by-design script — read it
before editing, don't guess at its block-parsing logic).

---

## Steps

1. Confirm the inputs above.
2. Skim the source markdown for the nested-backtick idiom described in Known Limitations
   (`` `` `...` `` `` where the inner content has its own backtick) and for tables/blockquotes/
   links that would be silently mishandled. Flag and fix these in the source first, rather than
   discovering the problem after generating the PDF.
3. Run the tool. If installed globally (`npm link` or `npm install -g .` from this repo, done
   once):

   ```
   pdf-builder
   ```

   Run from the directory containing your `001-origin-files/` and `002-mounted-pdf/` folders —
   this default mode auto-locates the single `.md` file in `001-origin-files/`, resolves any
   images it references from that same folder, and writes the PDF to
   `002-mounted-pdf/<name>.pdf`.

   **In the Getnet Content Sync Tool repo, do not use the default mode.** Those two folders do
   not exist here. Always pass explicit paths inside the report's own dated folder, for example
   `pdf-builder 003-reports/02-getnet/2026-11-05-sep-updates/spec.report.json 003-reports/02-getnet/2026-11-05-sep-updates/2026-11-05-sep-updates-getnet-report.pdf`.

   For explicit paths (works installed or via `node build-pdf.js` from this skill's own
   directory):

   ```
   pdf-builder <input.md> [output.pdf] [options]
   ```

   Options:
   - `--images=DIR` — folder to look for referenced screenshots in (defaults to the input
     file's own folder)
   - `--chrome=PATH` — explicit Chrome/Chromium executable (auto-detected on common Windows/
     Mac/Linux install paths, or via the `CHROME_PATH` env var, if omitted)
   - `--title=TEXT` — HTML `<title>` / PDF metadata title (defaults to the input filename)
   - `--accent=#RRGGBB` — heading accent color (default `#2c3e50`, a neutral slate)
   - `--theme=gruvbox` — dark Gruvbox page (background `#282828`, text `#ebdbb2`, orange h1, yellow h2, yellow code chips, page footer "title, n / total"); ignores `--accent`. Added 2026-12-07 for the steno cheat sheets
   - `--lang=xx-XX` — HTML `lang` attribute (default `en`)
   - `--keep-html` — write the intermediate HTML next to the output PDF instead of discarding it
     from the temp directory (useful for debugging a rendering issue)
   - `--force` — skip the nested-backtick pre-flight check and render anyway
   - `--forbid=a,b` and `--rasterize=DIR` — report mode only, see below
4. The tool prints the output path, file size, image count, and block count on success, or a
   clear error (missing Chrome, missing input, nested-backtick warning, ambiguous/missing
   default-folder input) on failure.
5. **Visually verify the result before calling it done.** Rasterize each page and read it back
   with PyMuPDF, since it needs no external system binary (`python -m pip install --quiet
   pymupdf` once if not already installed):
   ```python
   import fitz
   doc = fitz.open("output.pdf")
   for i in range(len(doc)):
       doc[i].get_pixmap(dpi=110).save(f"page-{i+1:02d}.png")
   ```
   Then read each `page-NN.png` and check: paragraphs flow correctly (no fragmentation), images
   land near their caption text and are legible, code blocks aren't cut off, and no stray
   backticks or broken `<code>` tags are visible anywhere. Do not skip pages — fragmentation and
   nested-backtick bugs are only reliably caught by reading every page, not by assuming the
   pipeline worked.
6. Report the final PDF path to the user. Do not commit or move it anywhere beyond what was
   asked without confirming first — treat it like any other deliverable.

### Driving this for a non-technical user

- Check whether the user has already dropped their markdown + images into
  `001-origin-files/`; if not, ask them to (or place the files there yourself, if you already
  have them) rather than asking them to type a file path.
- Prefer running with no arguments (default mode) unless the user wants specific formatting
  (accent color, language) — apply those as flags but still let the tool auto-locate the file.
- If the tool reports the "multiple markdown files found" error, ask the user which file they
  meant rather than guessing.
- After a successful run, tell the user the plain output location — the file that landed in
  `002-mounted-pdf/` — rather than just echoing the raw CLI success line.
- Still perform the visual PyMuPDF page-by-page verification step (Step 5) before declaring the
  PDF done.

---

## Examples

**Basic use**, default-folder mode: drop `report.md` and its screenshots into
`001-origin-files/`, then:
```
pdf-builder --lang=pt-BR --accent=#c0392b
```
Output: `002-mounted-pdf/report.pdf`.

**Explicit-path use**, matching how this tool works from any directory:
```
pdf-builder path/to/report.md path/to/report.pdf --lang=pt-BR --accent=#c0392b
```

**Pre-flight catch**: running the tool against a draft that still has a nested-backtick escape
in it (`` `` `...` `` ``) exits immediately with `line 142: `` `...`` ``, rather than producing
a PDF where that sentence renders as broken, unbalanced code tags. Reword the sentence in the
source, then rerun.

---

## Report mode

Builds the evidence report format first used for the 2026-10-13 Global Docs points-to-verify report:
a list of points to verify, each with its pages linked and a red-outlined screenshot per page.
The text is meant to be scanned, not read: the reader already knows the background.

### What it produces

- **Page 1:** the title, a one-line legend (what the red outline and blue underlined text
  mean, plus the screenshot date if given) and an index table: number, type chip, point title
  (linked to its section), page number. Sections (for example "A. Contradictions") get a
  header row.
- **One section per point**, starting on a new page unless the point has `"flow": true`:
  1. a numbered heading with the type chip on the right;
  2. **Issue.** one or two sentences saying what the problem is;
  3. a "Page and link | What it says" table: each page's name (linked), an optional second
     line, its URL (also linked), and what that page says;
  4. numbered figures (`1.1`, `1.2`, ...). Each caption has the page name (linked) and
     "Outlined: ..." naming what the red box marks, then the cropped screenshot.
- Footer on every page: the title and "n / total". Links are bold, blue and underlined.
- The heading, issue, table and first figure always stay on one page. A figure never splits
  across pages. Page numbers in the index come from a two-pass print (print, read where each
  table landed, print again, repeat until stable).

### Requirements

- Chrome 131 or later (the footer uses CSS page margin boxes; older Chrome prints without it).
- Python 3 with Pillow and PyMuPDF: `python -m pip install pillow pymupdf`. Pillow does the
  crops. PyMuPDF fills the Page column, audits the result and rasterizes pages. Without
  PyMuPDF the build still works, with no Page column and no audit. Without Pillow, figures
  without a `crop` still work and figures with one stop the build.

### The spec

A JSON file, for example `003-reports/02-getnet/<date>-<slug>/spec.report.json`, with the screenshots next to it
(or in `imageDir`). A complete small example is in `examples/example.report.json`.

| Where | Field | Meaning |
|---|---|---|
| top | `title` (required) | Page 1 heading, `<title>`, and the default footer text |
| top | `footer`, `lang`, `accent` | Footer text, HTML language (default `en`), accent color (default `#17304f`) |
| top | `legend` | Replaces the default legend sentence. Default: what the red outline and blue underlined text mean |
| top | `labels` | Translates the fixed wording: `tableHeader` (default "Page and link"; the page lookup searches the PDF for it, so it must not appear elsewhere), `says`, `issue`, `outlined`, `type`, `point`, `page`, `legend`, `screenshotDate` (with `{date}`). Any key left out keeps its English default. Set `lang` too |
| top | `screenshotDate` | Text such as `13 October 2026`. Appends "Screenshots taken on ..." to the default legend |
| top | `imageDir` | Folder for the `image` files, relative to the spec (or to `--images`) |
| top | `sections` | `{ "A": "A. Contradictions", ... }`. Names for the `section` keys |
| top | `tags` | `{ "Gap": "amber" }`. Chip color per type label: `red`, `amber`, `grey`, `blue`. Defaults: `Contradiction...` red, `Gap...` amber, `...question` blue, anything else grey |
| top | `forbid` | Terms that must not appear in the visible text. The build stops if one does (see Verify) |
| point | `title`, `tag`, `issue` (all required) | Heading, type chip text, and the issue sentence(s) |
| point | `flag` | Optional. A short callout under the issue (amber bar), for a caveat the reader must see before judging the point. Its label is `labels.flag` (default "Flag:"); the index row gets a small amber chip, `labels.flagTag` (default "Flag") |
| point | `n`, `section`, `flow` | Number (default: position), section key, `true` to start without a page break |
| point | `sources` (required) | The table rows, below |
| point | `figures` | The screenshots, below |
| source | `name` (required), `url` | Page name. With a `url` it is linked and the URL is printed under it. Without one the row is a plain label such as "Same page, request table" |
| source | `small` | Second line under the name, for example a route in backticks |
| source | `says`, `span` | What the page says. `span: 4` makes this cell cover this row and the next three, whose rows then omit `says`. The first row must have `says` |
| figure | `image` (required), `crop` | File name, and `[x0, y0, x1, y1]` in source pixels. The crop is real: pixels outside it are not kept in the PDF |
| figure | `source` or `name` + `url` | `source` is the `name` of a row in this point's `sources` and supplies the page name and link. Use `name` + `url` when the figure links elsewhere |
| figure | `label`, `outlined` (required) | Label (default `<point>.<k>`) and what the red box marks |

Text fields accept `` `code` ``, `**bold**` and `[text](https://url)`.

Figure width: a crop 1060 px wide fills the column and narrower crops are scaled down in
proportion, so every figure in the report has the same scale.

### Writing the points

- Every point states its issue. The table lists what each page says, but on its own it does not
  say what the conflict is, and a row that omits a caveat hides the problem. Name the pages in
  the issue sentence: "The API Reference says X. Y and Z say W, with no exception."
- Quote each page at the strength the page uses. If a page says "must" and gives no exception,
  say that, because that gap is often the whole issue.
- Say only what the pages show. If the explanation for a behavior comes from the author and not
  from the docs, leave it out or mark it as the author's.
- A screenshot cannot show that something is absent (a missing row, a route that does not
  exist). Say so in the table or caption and check it directly on the live page: search it, or
  count the entries. Re-count any number you quote ("14 links", "62 operations") instead of
  copying it from notes.
- If one screenshot serves two points, give each figure its own crop, tight on what that point
  needs.

### Capturing the screenshots (script, no browser session)

`capture-shots.js` does the same job from a plan file, headless, with the installed Chrome and no
packages (Node 22 or later). Use it when a report has many figures, or when the pages are local
files (the Base HTML export). It opens each page once, outlines what each shot asks for with overlay
boxes (the site is not changed), crops around the outlines to the page's text column (adding a
table's header row and never cutting through a line of text), and writes one JPEG per crop plus
`capture-results.json`, which lists the text inside every red box so the result can be audited
without opening each image.

```
node capture-shots.js plan.json [--only=id1,id2] [--chrome=PATH]
```

The plan, the finds (`text`, `row` + `cols`, `all`, `table`, with `after`, `inTable`, `any`, `fuzzy`,
`scope`) and the options are documented at the top of `capture-shots.js`. Table cells are found by row
label and column header, so a point that says "Partial Cancellation, ARG" outlines that cell and the
row label, not the whole table. Check the report: a `NOT FOUND` in the output is a phrase that is not on
the page; compare the cell values in `capture-results.json` with the values the point quotes (a Base
export older or newer than the point's text shows up there). Then build the PDF as usual: the shots
are already cropped, so the figures need no `crop`.

Pages that scroll inside a window-sized container (Global Docs does) are captured with a tall viewport
(`viewportHeight`, default 40000) so nothing below the first screen is clipped.

### Capturing the screenshots (Claude in Chrome)

Load the `claude-in-chrome` skill first. The code for steps 2 and 3 is in
`reference/chrome-outline-helpers.js`.

1. Open a new tab (do not reuse the user's tabs).
2. After every navigation, run the INSTALL snippet in the same batch as the navigate and wait. A
   page load wipes it. It hides the extension's own pointer overlay (`#claude-phantom-cursor`)
   and defines `hl(phrase)`, `hlEl(element)` and `clearHl()`.
3. Per screenshot: `clearHl()`, outline with `hl` (an exact text phrase) or `hlEl` (an element),
   read the result string (`NOT FOUND` means the phrase differs from the page text), then take
   the screenshot with `save_to_disk: true`. The red boxes are overlay divs, so the site is not
   changed.
4. Never use the `computer` tool's zoom, click or scroll actions: each draws a pointer into the
   screenshot. `hl` and `hlEl` scroll by themselves.
5. The window cannot be resized (the viewport was about 1920 x 900), so take the screenshot as
   it comes and crop afterwards.
6. Look at every screenshot before using it: no pointer, the outline on the right thing, and no
   account name, avatar, email or token. If the page is signed in, set the crop box to leave the
   header's user area out.
7. The tool saves screenshots in the OS temp folder (`claude-chrome-screenshots-*`). Copy the
   ones you use into the spec's image folder, named after what they show, and keep them until
   the PDF is approved, because every rebuild crops from them. Close the tab when done.

### Build

```
pdf-builder                                   # one *.report.json in 001-origin-files/
pdf-builder spec.report.json out.pdf --forbid=word1,word2 --rasterize=pages
```

The tool prints the output path, size, point and figure counts, and (with PyMuPDF) the page and
link counts. `--rasterize=DIR` writes `page-01.png`, `page-02.png`, ... for the visual check.
`--keep-html` keeps `<output>-work/` with the HTML and the cropped images.

### Verify (do not skip)

1. Read every rasterized page. Check: no pointer anywhere; each red box is on what its caption
   says; no crop cuts through a table row or a sentence (a deliberate truncation, such as a code
   block that ends where the screenshot ends, is acceptable); nothing sensitive is visible; the
   index page numbers match.
2. Fix layout by cropping tighter, not by shrinking a figure: a figure that does not fit moves
   alone to the next page and wastes it, and a smaller scale breaks the one-scale rule. Re-check
   the page count after every change.
3. If the project forbids certain wording in text the recipient reads, pass it as `--forbid`. The
   build checks the spec's visible text before printing and the finished PDF's text afterwards,
   and exits with an error if a term is found. In this repo, rule 1 of `CLAUDE.md` forbids
   mentioning Claude, external repositories or internal files in anything not directed to
   WriteChoice only. For every report in `003-reports/02-getnet/` pass the list in
   `005-docs/report-rules.md` (`claude,anthropic,repo,github,export,markdown,000-mastermind,01-base-pages,02-global-docs-pages,.md,.html`)
   and add any internal file or tool name that must not leak.
4. Compare each claim in the table with its screenshot, and each quoted number with a direct
   check of the live page.

### Report mode limits

- JSON has no comments or trailing commas. Image files must be PNG or JPEG.
- The page lookup finds each point by its "Page and link" table header. Every point needs at
  least one source row, and the header text is fixed.
- Fonts are Segoe UI on Windows and Arial elsewhere.
- There is no nesting: one level of points, with sources and figures inside each.
- A long index may run onto a second page. The page numbers come from the finished print, so
  they stay right (checked with 48 points and a two-page index).

---

## Changelog

- **v1.9** (2026-12-07, steno-keyboard): `--theme=gruvbox` for markdown mode. Code spans with double backticks (`` ` ``) now render (the nested-backtick pre-flight no longer rejects a span that only shows a backtick), and code content is protected from the bold/link rules.

- **v1.8** (2026-11-24): Report mode can be translated: `labels` in the spec replaces the fixed wording (table
  header, column title, "Issue.", "Outlined:", index headers, default legend). New `capture-shots.js`: scripted
  red-outlined screenshots of live pages and local HTML files, driven by a plan file (see "Capturing the
  screenshots (script, no browser session)"). First used for the Portuguese (pt-BR) owners' report of
  2026-11-23.

- **v1.7.1** (2026-10-29): Moved into the Getnet Content Sync Tool repo. Documentation only:
  explicit `003-reports/` paths instead of the default folders, and the `--forbid` guidance now
  follows this repo's rule 1. The other project's sample reports were not carried over.
- **v1.7** (2026-10-14): Added report mode. A `.json` input (default-folder mode also picks up a
  single `*.report.json`) builds the evidence report format of the 2026-10-13 Global Docs
  points-to-verify report: index with page numbers, per-point issue statement, linked page
  table, numbered red-outlined figures, footer, bold underlined blue links. New files:
  `report-mode.js`, `report-helpers.py` (real crops with Pillow, page lookup, audit and
  rasterize with PyMuPDF), `reference/chrome-outline-helpers.js` (pointer hiding and outline
  helpers for the screenshots), `examples/example.report.json`. New flags `--forbid` and
  `--rasterize` (report mode only). Markdown mode is unchanged.
- **v1.6** (2026-09-03): Added GFM table support — a `| ... |` header row followed by a valid
  `|---|---|` separator row now renders as a real, bordered, full-width HTML table (accent-colored
  header, alternating row shading, per-row page-break avoidance, repeating header across page
  breaks), with alignment colons honored per column and cell content run through the same inline
  rendering as paragraphs (bold, inline code, links). Previously tables were silently flattened
  into plain paragraph text, losing all structure — this was the last major CommonMark block type
  the parser didn't handle. See What the parser supports and Known Limitations.
- **v1.5** (2026-08-27): Added support for `[text](url)` markdown link syntax, rendered as a
  clickable PDF link with the given display text (previously only bare URLs were auto-linked, so
  the only way to get a clickable link was to show the raw URL). Useful for turning a page or
  document name into the clickable text instead of a long, visible URL.
- **v1.4** (2026-08-27): Fixed two rendering bugs found while visually verifying a generated
  PDF: (1) a justified paragraph or list item ending in a long URL would push the whole URL to
  the next line, leaving very few words on the line before it to stretch across the full width,
  producing huge unnatural gaps; bare URLs now wrap at `/` and `+` boundaries instead of being
  treated as one unbreakable token. (2) Bare URLs were plain text, not clickable in the PDF; they
  are now auto-linked to real clickable links (see What the parser supports and Known
  Limitations).
- **v1.3** (2026-08-27): Generalized into a standalone tool, distributable both as an installed
  npm CLI (`pdf-builder`, via `package.json`) and as this Claude Code Skill. Added a
  zero-argument default mode that reads the markdown file from `001-origin-files/` and writes
  the PDF to `002-mounted-pdf/`, so non-technical users (or Claude Code acting on their behalf)
  don't need to specify paths. Removed references specific to the project this tool was
  originally built in.
- **v1.2** (2026-08-20): Fixed a duplicate-filename rendering defect found while visually
  verifying a generated PDF: a paragraph consisting of nothing but a bare/backticked image
  filename on its own line was rendered as its own visible text line *and* then again as the
  figure's figcaption right below it. Now that pattern renders only the figure.
- **v1.1** (2026-08-07): Added an explicit "Out of scope: content style" note (Role section)
  clarifying that this skill doesn't enforce any project's content rules (e.g. word-choice or
  spelling conventions) — it hadn't said so, which could read as an oversight rather than a
  deliberate scope boundary.
- **v1.0** (2026-08-07): Initial version, extracted and generalized from an ad hoc script built
  to produce a specific diagnosis PDF. Added a pre-flight check for the nested-backtick escape
  idiom after that exact bug was found (during PDF-page-by-page visual verification) corrupting
  several paragraphs of the source document.

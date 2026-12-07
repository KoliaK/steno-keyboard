# pdf-builder

Builds a single styled PDF with headless Chrome, from either a markdown file (with embedded
screenshots) or a JSON spec for an evidence report (see "Report mode" below). Markdown mode has
no dependencies.

## Install

```sh
npm link
# or: npm install -g .
```

## Usage

```sh
pdf-builder                          # default mode (see below)
pdf-builder <input.md> [output.pdf] [options]
```

**Default mode** (no arguments): reads the single `.md` file in `001-origin-files/` in
the current directory, and writes the PDF to `002-mounted-pdf/<name>.pdf`.

**Images:** dropping an image file into `001-origin-files/` isn't enough by itself —
the tool only embeds an image when its exact filename is mentioned somewhere in the
markdown text (typically inside backticks, e.g. `` `01-screenshot.png` ``). A filename
that's never mentioned in the text is silently skipped. See
[SKILL.md](./SKILL.md#what-the-parser-supports) for the full embedding rules.

Options: `--images=DIR` `--chrome=PATH` `--title=TEXT` `--accent=#RRGGBB`
`--lang=xx-XX` `--keep-html` `--force`

## Report mode

```sh
pdf-builder <spec.report.json> [output.pdf] [--forbid=word,word] [--rasterize=DIR]
```

A `.json` input builds an evidence report: an index with page numbers, then one section per
point with an issue statement, a table of the pages and what each says (all linked), and
numbered screenshots with a red outline on the element to check. The spec format, how to take
the screenshots with Claude in Chrome, and the verification steps are in
[SKILL.md](./SKILL.md#report-mode). A small spec to start from is in
[examples/example.report.json](./examples/example.report.json).

Extra requirements for report mode: Chrome 131 or later, and Python 3 with
`python -m pip install pillow pymupdf` (Pillow crops the screenshots, PyMuPDF fills the Page
column and audits the result).

## Requirements

A locally installed Chrome or Chromium (auto-detected on common install paths, or set
via `--chrome=PATH` / `CHROME_PATH` env var).

## Supported markdown / known limitations / Claude Code Skill usage

See [SKILL.md](./SKILL.md) for the full list of supported markdown features, known
parser limitations, and instructions for using this as a Claude Code Skill.

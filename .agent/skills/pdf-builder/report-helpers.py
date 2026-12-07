#!/usr/bin/env python3
"""Imaging and PDF-inspection helpers for pdf-builder's report mode (report-mode.js).

Called by report-mode.js; can also be run by hand:

  report-helpers.py check                       -> which optional libraries are installed
  report-helpers.py crop        < jobs.json     -> crop screenshots (real crop, pixels outside the box are dropped)
  report-helpers.py pagemap PDF MARKER          -> page of every occurrence of MARKER, in order
  report-helpers.py audit PDF   < {"forbid":[]} -> page count, link count, figure labels per page, forbidden-word hits
  report-helpers.py rasterize PDF OUTDIR [DPI]  -> page-01.png, page-02.png ... for visual review

Needs Pillow (crop) and PyMuPDF (pagemap, audit, rasterize):
  python -m pip install pillow pymupdf

Every command prints one JSON document on stdout, except rasterize, which prints the written paths.
"""
import json
import os
import re
import sys


def _pymupdf():
    try:
        import pymupdf
        return pymupdf
    except ImportError:
        import fitz
        return fitz


def cmd_check():
    out = {}
    try:
        import PIL  # noqa: F401
        out["pillow"] = True
    except ImportError:
        out["pillow"] = False
    try:
        _pymupdf()
        out["pymupdf"] = True
    except ImportError:
        out["pymupdf"] = False
    print(json.dumps(out))


def cmd_crop():
    """stdin: [{"src": path, "box": [x0, y0, x1, y1] | null, "out": path}, ...]

    A job with no box returns the source untouched (its size only). A job with a box writes a
    new file that holds only the cropped pixels: JPEG q93 / 4:4:4 for photos and screenshots
    saved as JPEG, PNG stays PNG. Boxes are clamped to the image, so an over-long bottom edge
    is safe.
    """
    from PIL import Image

    jobs = json.load(sys.stdin)
    results = []
    for j in jobs:
        im = Image.open(j["src"])
        box = j.get("box")
        if not box:
            results.append({"out": j["src"], "width": im.width, "height": im.height})
            continue
        x0, y0, x1, y1 = box
        x0, y0 = max(0, int(x0)), max(0, int(y0))
        x1, y1 = min(im.width, int(x1)), min(im.height, int(y1))
        if x1 - x0 < 2 or y1 - y0 < 2:
            sys.exit("crop box %s is empty for %s (image is %dx%d)" % (box, j["src"], im.width, im.height))
        cropped = im.crop((x0, y0, x1, y1))
        out = j["out"]
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        if out.lower().endswith(".png"):
            cropped.save(out)
        else:
            cropped.convert("RGB").save(out, quality=93, subsampling=0)
        results.append({"out": out, "width": cropped.width, "height": cropped.height})
    print(json.dumps(results))


def cmd_pagemap(pdf, marker):
    doc = _pymupdf().open(pdf)
    pages = []
    for i in range(len(doc)):
        for _ in doc[i].search_for(marker):
            pages.append(i + 1)
    print(json.dumps({"pages": pages, "total": len(doc)}))


def cmd_audit(pdf):
    req = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    forbid = req.get("forbid", [])
    doc = _pymupdf().open(pdf)
    text = ""
    figs = {}
    links = 0
    for i, page in enumerate(doc):
        t = page.get_text()
        text += t
        links += len(page.get_links())
        labels = re.findall(r"^(\d+\.\d+) ", t, re.M)
        if labels:
            figs[i + 1] = labels
    hits = []
    low = text.lower()
    for term in forbid:
        n = low.count(term.lower())
        if n:
            hits.append({"term": term, "count": n})
    print(json.dumps({"pages": len(doc), "links": links, "figures": figs, "hits": hits}))


def cmd_rasterize(pdf, outdir, dpi=90):
    os.makedirs(outdir, exist_ok=True)
    doc = _pymupdf().open(pdf)
    for i in range(len(doc)):
        path = os.path.join(outdir, "page-%02d.png" % (i + 1))
        doc[i].get_pixmap(dpi=int(dpi)).save(path)
        print(path)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd, rest = argv[1], argv[2:]
    if cmd == "check":
        cmd_check()
    elif cmd == "crop":
        cmd_crop()
    elif cmd == "pagemap" and len(rest) == 2:
        cmd_pagemap(*rest)
    elif cmd == "audit" and len(rest) == 1:
        cmd_audit(*rest)
    elif cmd == "rasterize" and len(rest) >= 2:
        cmd_rasterize(*rest)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)

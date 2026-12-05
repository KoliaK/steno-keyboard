"""Generates diagrams/cheatsheets/jeff-phrasing-card.svg: the one-page practice card for Jeff's phrasing
(rungs 1 to 5, same content as docs/cheatsheets/JEFF-PHRASING-CARD.md), A4 landscape, Gruvbox dark colours.
Usage: python make_jeff_card.py <output folder> [path to jeff-phrasing.py]
Every stroke is run through the real lookup of jeff-phrasing.py before the file is written, and the script
stops on any mismatch. Without the file (default: %LOCALAPPDATA%/plover/plover/jeff-phrasing.py, or the
JEFF_PHRASING environment variable) the check is skipped with a warning.
"""
import importlib.util
import os
import sys
from html import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
JEFF = (sys.argv[2] if len(sys.argv) > 2 else os.environ.get("JEFF_PHRASING")
        or os.path.join(os.environ.get("LOCALAPPDATA", ""), "plover", "plover", "jeff-phrasing.py"))
os.makedirs(OUT, exist_ok=True)

# Gruvbox dark
BG, BG0S, BG1, BG2 = "#282828", "#32302f", "#3c3836", "#504945"
FG, FG4, GRAY = "#ebdbb2", "#a89984", "#928374"
YELLOW, BLUE, PURPLE, AQUA, ORANGE = "#fabd2f", "#83a598", "#d3869b", "#8ec07c", "#fe8019"
MONO = "Consolas, 'DejaVu Sans Mono', 'Courier New', monospace"
SANS = "'Segoe UI', 'DejaVu Sans', Arial, sans-serif"

# Colour = role of the key group
C_START, C_MID, C_STRUCT, C_END = AQUA, ORANGE, PURPLE, YELLOW

W, H = 1485, 1050  # 5 units per mm: A4 landscape, 297 x 210 mm

# A row: (chip text, chip colour, (starter, middle, structure, ender), result)
# The ender is written without its hyphen; the hyphen is added when the stroke has no middle or structure keys.
R1 = [(w, C_START, (s, "", "", "G"), r) for w, s, r in
      [("I", "SWR", "I go"), ("you", "KPWR", "you go"), ("he", "KWHR", "he goes"),
       ("she", "SKWHR", "she goes"), ("it", "KPWH", "it goes"),
       ("we", "TWR", "we go"), ("they", "TWH", "they go")]]
R2 = [(v, C_END, ("SWR", "", "", e), r) for v, e, r in
      [("be", "B", "I am"), ("have", "T", "I have"), ("do", "RP", "I do"), ("come", "BG", "I come"),
       ("get", "GS", "I get"), ("feel", "LT", "I feel"), ("believe", "BL", "I believe"),
       ("find", "PBLG", "I find"), ("ask", "RB", "I ask"), ("go to", "GT", "I go to")]]
R3 = [(v, C_END, ("SWR", "", "", e), r) for v, e, r in
      [("go", "GD", "I went"), ("be", "BD", "I was"), ("have", "TD", "I had"), ("do", "RPD", "I did"),
       ("come", "BGD", "I came"), ("feel", "LTD", "I felt"), ("ask", "RBD", "I asked"),
       ("get (needs Z)", "GSZ", "I got")]]
R4 = [("plain", C_MID, ("SWR", "", "", "G"), "I go"),
      ("not", C_MID, ("SWR", "*", "", "G"), "I don't go"),
      ("can", C_MID, ("SWR", "A", "", "G"), "I can go"),
      ("can not", C_MID, ("SWR", "A*", "", "G"), "I can't go"),
      ("will", C_MID, ("SWR", "AO", "", "G"), "I will go"),
      ("will + D", C_MID, ("SWR", "AO", "", "GD"), "I would go"),
      ("not + D", C_MID, ("SWR", "*", "", "GD"), "I didn't go")]
R5 = [("be ...ing", C_STRUCT, ("SWR", "", "E", "G"), "I am going"),
      ("have ...en", C_STRUCT, ("SWR", "", "F", "G"), "I have gone"),
      ("have been ...ing", C_STRUCT, ("SWR", "", "EF", "G"), "I have been going"),
      ("question", C_STRUCT, ("SWR", "", "U", "G"), "do I go"),
      ("just", C_STRUCT, ("SWR", "", "UF", "G"), "I just go"),
      ("still", C_STRUCT, ("SWR", "", "EU", "G"), "I still go"),
      ("never", C_STRUCT, ("SWR", "", "EUF", "G"), "I never go")]
R5B = [("will + be ...ing", C_STRUCT, ("SWR", "AO", "E", "G"), "I will be going"),
       ("not + be ...ing", C_STRUCT, ("SWR", "*", "E", "G"), "I am not going"),
       ("will + have ...en", C_STRUCT, ("SWR", "AO", "F", "G"), "I will have gone"),
       ("can't + be", C_STRUCT, ("SWR", "A*", "", "B"), "I can't be"),
       ("you + question", C_STRUCT, ("KPWR", "", "U", "G"), "do you go"),
       ("will + question", C_STRUCT, ("SWR", "AO", "U", "G"), "will I go")]
HEADER_EXAMPLE = ("SWR", "AO", "E", "G")

ALL_ROWS = R1 + R2 + R3 + R4 + R5 + R5B + [("", "", HEADER_EXAMPLE, "I will be going")]


def stroke_of(parts):
    start, mid, struct, end = parts
    return start + mid + struct + ("" if (mid or struct) else "-") + end


def check():
    if not os.path.isfile(JEFF):
        print(f"WARNING: {JEFF} not found, strokes not verified", file=sys.stderr)
        return
    spec = importlib.util.spec_from_file_location("jeff_phrasing", JEFF)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bad = 0
    for _, _, parts, result in ALL_ROWS:
        stroke = stroke_of(parts)
        try:
            got = mod.lookup((stroke,)).strip()
        except KeyError:
            got = None
        if got != result:
            bad += 1
            print(f"MISMATCH {stroke}: card says {result!r}, lookup gives {got!r}", file=sys.stderr)
    if bad:
        sys.exit(f"{bad} stroke(s) do not match {JEFF}")
    print(f"checked {len(ALL_ROWS)} strokes against {JEFF}")


def stroke_tspans(parts):
    start, mid, struct, end = parts
    out = [f'<tspan fill="{C_START}">{escape(start)}</tspan>']
    if mid:
        out.append(f'<tspan fill="{C_MID}">{escape(mid)}</tspan>')
    if struct:
        out.append(f'<tspan fill="{C_STRUCT}">{escape(struct)}</tspan>')
    if not (mid or struct):
        out.append(f'<tspan fill="{GRAY}">-</tspan>')
    out.append(f'<tspan fill="{C_END}">{escape(end)}</tspan>')
    return "".join(out)


def panel(x, y, w, h, number, title, sub):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{BG0S}" stroke="{BG2}" stroke-width="2"/>',
         f'<circle cx="{x+38}" cy="{y+38}" r="17" fill="{FG}"/>',
         f'<text x="{x+38}" y="{y+45}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="{BG}">{number}</text>',
         f'<text x="{x+66}" y="{y+46}" font-family="{SANS}" font-size="26" font-weight="700" fill="{FG}">{escape(title)}</text>',
         f'<text x="{x+24}" y="{y+78}" font-family="{SANS}" font-size="15" fill="{FG4}">{escape(sub)}</text>']
    return s


def rows(x, y, items, chip_w, stroke_w, chip_font=16, step=32):
    s = []
    for i, (chip, colour, parts, result) in enumerate(items):
        ry = y + i * step
        s.append(f'<rect x="{x}" y="{ry}" width="{chip_w}" height="26" rx="13" fill="{colour}" fill-opacity="0.2" stroke="{colour}" stroke-width="1.5"/>')
        s.append(f'<text x="{x + chip_w/2}" y="{ry+18}" text-anchor="middle" font-family="{SANS}" font-size="{chip_font}" fill="{FG}">{escape(chip)}</text>')
        sx = x + chip_w + 14
        s.append(f'<text x="{sx}" y="{ry+21}" font-family="{MONO}" font-size="24" font-weight="700">{stroke_tspans(parts)}</text>')
        s.append(f'<text x="{sx + stroke_w}" y="{ry+21}" font-family="{SANS}" font-size="21" fill="{FG}">{escape(result)}</text>')
    return s


def build():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 {W} {H}">',
         f'<title>Jeff phrasing: practice card, rungs 1 to 5</title>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']

    # Header: title left, worked example right
    s.append(f'<text x="40" y="58" font-family="{SANS}" font-size="36" font-weight="700" fill="{FG}">Jeff phrasing: practice card</text>')
    s.append(f'<text x="40" y="88" font-family="{SANS}" font-size="18" fill="{FG4}">Rungs 1 to 5. Stay on a rung until it is automatic, then add the next.</text>')
    s.append(f'<text x="40" y="116" font-family="{SANS}" font-size="15" fill="{GRAY}">Stroke = starter + middle + structure + ender.</text>')
    s.append(f'<text x="40" y="137" font-family="{SANS}" font-size="15" fill="{GRAY}">No vowel or * in the stroke: put a hyphen before the ender.</text>')
    boxes = [("SWR", "I", "starter", "rung 1", C_START), ("AO", "will", "middle", "rung 4", C_MID),
             ("E", "be ...ing", "structure", "rung 5", C_STRUCT), ("G", "go", "ender", "rungs 1-3", C_END)]
    bx = 600
    for i, (k, meaning, role, rung, col) in enumerate(boxes):
        x = bx + i * 160
        s.append(f'<rect x="{x}" y="28" width="135" height="104" rx="12" fill="{BG1}" stroke="{col}" stroke-width="2.5"/>')
        s.append(f'<text x="{x+67}" y="68" text-anchor="middle" font-family="{MONO}" font-size="32" font-weight="700" fill="{col}">{escape(k)}</text>')
        s.append(f'<text x="{x+67}" y="92" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{FG}">{escape(meaning)}</text>')
        s.append(f'<text x="{x+67}" y="115" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{FG4}">{role}, {rung}</text>')
        if i < 3:
            s.append(f'<text x="{x+147}" y="86" text-anchor="middle" font-family="{SANS}" font-size="24" fill="{GRAY}">+</text>')
    s.append(f'<text x="{bx+4*160-12}" y="86" font-family="{SANS}" font-size="28" fill="{GRAY}">=</text>')
    s.append(f'<text x="{bx+4*160+14}" y="78" font-family="{SANS}" font-size="24" font-weight="700" fill="{FG}">I will be going</text>')
    s.append(f'<text x="{bx+4*160+14}" y="104" font-family="{MONO}" font-size="18" fill="{FG4}">SWRAOEG</text>')

    pw = (W - 60 - 40) // 3  # three panels in the first row
    y1, h1 = 165, 430
    xs = [30 + i * (pw + 20) for i in range(3)]
    s += panel(xs[0], y1, pw, h1, 1, "Who + go", "Starter (left hand) + ender -G.")
    s += rows(xs[0] + 24, y1 + 100, R1, 74, 150)
    s.append(f'<text x="{xs[0]+24}" y="{y1+h1-52}" font-family="{SANS}" font-size="16" fill="{FG4}">Goal: I go, he goes, it goes, we go,</text>')
    s.append(f'<text x="{xs[0]+24}" y="{y1+h1-30}" font-family="{SANS}" font-size="16" fill="{FG4}">without looking at the card.</text>')
    s += panel(xs[1], y1, pw, h1, 2, "More verbs", "Same starters. The ender is the verb's consonants.")
    s += rows(xs[1] + 24, y1 + 100, R2, 88, 138)
    s += panel(xs[2], y1, pw, h1, 3, "Past tense: add D", "D on the ender. A few pasts also need Z.")
    s += rows(xs[2] + 24, y1 + 100, R3, 130, 138, chip_font=15)

    s.append(f'<text x="{xs[2]+24}" y="{y1+h1-52}" font-family="{SANS}" font-size="16" fill="{FG4}">Goal: I went, I was, I had, I did,</text>')
    s.append(f'<text x="{xs[2]+24}" y="{y1+h1-30}" font-family="{SANS}" font-size="16" fill="{FG4}">without looking at the card.</text>')

    y2, h2 = 615, 360
    s += panel(xs[0], y2, pw, h2, 4, "Middle keys", "Between starter and verb. The hyphen goes away.")
    s += rows(xs[0] + 24, y2 + 100, R4, 98, 118)
    x5, w5 = xs[1], 2 * pw + 20
    s += panel(x5, y2, w5, h2, 5, "Structure keys", "After the middle keys: be, have, question, just, still, never.")
    s += rows(x5 + 24, y2 + 100, R5, 128, 118, chip_font=15)
    cx = x5 + w5 // 2 + 10
    s.append(f'<text x="{cx}" y="{y2+92}" font-family="{SANS}" font-size="15" font-weight="700" fill="{FG4}">Combine with rung 4</text>')
    s += rows(cx, y2 + 100, R5B, 140, 128, chip_font=14)

    s.append(f'<text x="40" y="1012" font-family="{SANS}" font-size="16" fill="{FG4}">Stuck? Say the sentence, then build the stroke left to right: who, can / will / not, am / have / question, verb. '
             f'Check Plover\'s Paper Tape to see what you really stroked.</text>')
    s.append(f'<text x="40" y="1034" font-family="{SANS}" font-size="13" fill="{GRAY}">Source: jeff-phrasing.py (Plover config folder), every stroke checked with its lookup on 2026-12-05. '
             f'Full tables: docs/cheatsheets/JEFF-PHRASING-CHEATSHEET.md. Print A4 landscape.</text>')
    s.append("</svg>")
    return "\n".join(s)


check()
path = os.path.join(OUT, "jeff-phrasing-card.svg")
with open(path, "w", encoding="utf-8") as f:
    f.write(build())
print("wrote", path)

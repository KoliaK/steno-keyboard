"""Generates diagrams/cheatsheets/stroke-anatomy.svg: how a stroke is built in the three cheat sheets
(docs/cheatsheets/), drawn on the keyboard's own layout, in Gruvbox dark colours.
Usage: python make_stroke_anatomy.py <output folder>
Strokes and results were checked against the Python dictionaries (jeff-phrasing.py, emily-symbols.py,
emily-modifiers.py) on 2026-12-05.
"""
import os
import sys
from html import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)

# Gruvbox dark
BG, BG0S, BG1, BG2, BG3 = "#282828", "#32302f", "#3c3836", "#504945", "#665c54"
FG, FG4, GRAY = "#ebdbb2", "#a89984", "#928374"
RED, GREEN, YELLOW, BLUE, PURPLE, AQUA, ORANGE = "#fb4934", "#b8bb26", "#fabd2f", "#83a598", "#d3869b", "#8ec07c", "#fe8019"
MONO = "Consolas, 'DejaVu Sans Mono', 'Courier New', monospace"
SANS = "'Segoe UI', 'DejaVu Sans', Arial, sans-serif"

TOP = ["S", "T", "P", "H", "*", "F", "P", "L", "T", "D"]
BOT = ["S", "K", "W", "R", "*", "R", "B", "G", "S", "Z"]
THUMBS = {3: "A", 4: "O", 5: "#", 6: "E", 7: "U"}  # column index (1-based) -> key
PITCH, KEY = 58, 50

W, PANEL_H, GAP, HEAD = 1700, 330, 20, 120


def kid(row, col):
    return (row, col)


def keys_of(row_letters, letters_by_col):
    return None


def build_panel(py, number, title, source, formula, legend, roles, pressed, examples, caption, labels=None):
    """roles: dict key id -> colour; pressed: set of key ids; labels: dict key id -> small second label."""
    labels = labels or {}
    s = []
    s.append(f'<rect x="30" y="{py}" width="{W-60}" height="{PANEL_H}" rx="14" fill="{BG0S}" stroke="{BG2}" stroke-width="2"/>')
    s.append(f'<circle cx="68" cy="{py+38}" r="17" fill="{YELLOW}"/>')
    s.append(f'<text x="68" y="{py+45}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="{BG}">{number}</text>')
    s.append(f'<text x="96" y="{py+46}" font-family="{SANS}" font-size="26" font-weight="700" fill="{FG}">{escape(title)}</text>')
    s.append(f'<text x="{W-60}" y="{py+45}" text-anchor="end" font-family="{MONO}" font-size="15" fill="{GRAY}">{escape(source)}</text>')
    x0, y0 = 60, py + 90
    # keyboard
    def key(row, col, label, rid):
        x = x0 + (col - 1) * PITCH
        y = y0 + row * PITCH + (12 if row == 2 else 0)
        colour = roles.get(rid)
        if colour is None:
            fill, stroke, tcol, sw = BG1, BG2, FG4, 2
        elif rid in pressed:
            fill, stroke, tcol, sw = colour, FG, BG, 3
        else:
            fill, stroke, tcol, sw = colour, colour, FG, 2
        op = ' fill-opacity="0.22"' if (colour is not None and rid not in pressed) else ""
        s.append(f'<rect x="{x}" y="{y}" width="{KEY}" height="{KEY}" rx="9" fill="{fill}"{op} stroke="{stroke}" stroke-width="{sw}"/>')
        ty = y + (27 if rid in labels else 33)
        s.append(f'<text x="{x+KEY/2}" y="{ty}" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="700" fill="{tcol}">{escape(label)}</text>')
        if rid in labels:
            s.append(f'<text x="{x+KEY/2}" y="{y+43}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="{tcol}">{escape(labels[rid])}</text>')
    for c, L in enumerate(TOP, 1):
        key(0, c, L, ("top", c))
    for c, L in enumerate(BOT, 1):
        key(1, c, L, ("bot", c))
    for c, L in THUMBS.items():
        key(2, c, L, ("thumb", c))
    key(2, 1, "MOD", ("mod", 1))
    # hand captions
    s.append(f'<text x="{x0}" y="{y0-12}" font-family="{SANS}" font-size="13" fill="{GRAY}">left hand</text>')
    s.append(f'<text x="{x0+5*PITCH}" y="{y0-12}" font-family="{SANS}" font-size="13" fill="{GRAY}">right hand</text>')
    s.append(f'<text x="{x0+7*PITCH+6}" y="{y0+2*PITCH+12+31}" font-family="{SANS}" font-size="13" fill="{GRAY}">thumbs</text>')
    # caption (example) under the keyboard
    s.append(f'<text x="{x0}" y="{py+PANEL_H-22}" font-family="{SANS}" font-size="15" fill="{FG4}">{caption}</text>')
    # formula
    fx = 690
    parts = []
    for text, colour in formula:
        parts.append(f'<tspan fill="{colour}">{escape(text)}</tspan>')
        parts.append(f'<tspan fill="{GRAY}"> + </tspan>')
    parts.pop()
    s.append(f'<text x="{fx}" y="{py+88}" font-family="{MONO}" font-size="21" font-weight="700">{"".join(parts)}</text>')
    # legend
    ly = py + 128
    for colour, text in legend:
        s.append(f'<rect x="{fx}" y="{ly-13}" width="16" height="16" rx="4" fill="{colour}"/>')
        s.append(f'<text x="{fx+28}" y="{ly}" font-family="{SANS}" font-size="15" fill="{FG}">{escape(text)}</text>')
        ly += 29
    # examples
    ex = 1140
    s.append(f'<text x="{ex}" y="{py+128}" font-family="{SANS}" font-size="15" font-weight="700" fill="{YELLOW}">Examples</text>')
    ey = py + 158
    for stroke, result in examples:
        s.append(f'<text x="{ex}" y="{ey}" font-family="{MONO}" font-size="16" fill="{FG}">{escape(stroke)}</text>')
        s.append(f'<text x="{ex+190}" y="{ey}" font-family="{MONO}" font-size="16" fill="{GRAY}">&#8594;</text>')
        s.append(f'<text x="{ex+215}" y="{ey}" font-family="{SANS}" font-size="16" fill="{AQUA}">{escape(result)}</text>')
        ey += 29
    return "\n".join(s)


T = lambda c: ("top", c)
B = lambda c: ("bot", c)
H = lambda c: ("thumb", c)

LEFT_ALL = {T(1), T(2), T(3), T(4), B(1), B(2), B(3), B(4)}

# ---- panel 1: Emily's symbols
roles1 = {}
for k in (B(1), T(1), B(2), B(3), T(4)):  # S K W H (either S key works)
    roles1[k] = AQUA
roles1[H(3)] = YELLOW
roles1[H(4)] = YELLOW
roles1[T(5)] = PURPLE
roles1[B(5)] = PURPLE
roles1[H(6)] = ORANGE
roles1[H(7)] = ORANGE
for k in (T(6), B(6), T(7), B(7), T(8), B(8)):  # F R P B L G
    roles1[k] = BLUE
for k in (T(9), B(9)):  # T S repeat
    roles1[k] = GREEN
pressed1 = {B(1), B(2), B(3), T(4), H(6), H(7), T(6), T(7), T(8)}  # SKWHEUFPL = {
panel1 = build_panel(
    HEAD, "1", "Symbols (Emily's symbols)", "docs/cheatsheets/SYMBOLS-CHEATSHEET.md",
    [("SKWH", AQUA), ("A / O", YELLOW), ("*", PURPLE), ("E / U", ORANGE), ("pattern", BLUE), ("T / S", GREEN)],
    [(AQUA, "SKWH: always the starter (either S key)"),
     (YELLOW, "A = space on the left, O = space on the right"),
     (PURPLE, "* = capitalise the next word"),
     (ORANGE, "E, U, EU = 2nd, 3rd, 4th symbol of the row"),
     (BLUE, "F R P B L G pick the symbol (right hand)"),
     (GREEN, "S = repeat once more, T = repeat twice more")],
    roles1, pressed1,
    [("SKWHEUFPL", "{"), ("SKWHEURBG", "}"), ("SKWH-PB", "|"), ("SKWH-RP", "/"), ("SKWH-FB", "\\"), ("SKWHAO-PB", "  |  (spaces both sides)")],
    "Bright keys: <tspan font-family=\"" + MONO + "\" fill=\"" + FG + "\">SKWHEUFPL</tspan> = { (no A or O: attached to both neighbours, right for code)",
)

# ---- panel 2: Jeff's phrasing
roles2 = {k: AQUA for k in LEFT_ALL}
roles2[H(3)] = YELLOW
roles2[H(4)] = YELLOW
roles2[T(5)] = PURPLE
roles2[B(5)] = PURPLE
roles2[H(6)] = ORANGE
roles2[H(7)] = ORANGE
roles2[T(6)] = ORANGE  # F
for k in (B(6), T(7), B(7), T(8), B(8), T(9), B(9), T(10), B(10)):  # R P B L G T S D Z
    roles2[k] = BLUE
pressed2 = {B(1), B(3), B(4), H(3), H(4), B(8)}  # SWRAOG
panel2 = build_panel(
    HEAD + (PANEL_H + GAP), "2", "Phrasing (Jeff's)", "docs/cheatsheets/JEFF-PHRASING-CHEATSHEET.md",
    [("starter", AQUA), ("A / O", YELLOW), ("*", PURPLE), ("E / U / F", ORANGE), ("verb ender", BLUE)],
    [(AQUA, "starter: SWR I, KPWR you, KWHR he, KPWH it ..."),
     (YELLOW, "A can, O shall, AO will"),
     (PURPLE, "* = negative (don't, can't, won't)"),
     (ORANGE, "E be, F have, U question, EU still, EUF never"),
     (BLUE, "ender: the verb; D = past, T = extra word")],
    roles2, pressed2,
    [("SWRAOG", "I will go"), ("SWR-GD", "I went"), ("SWR*G", "I don't go"), ("SWREG", "I am going"), ("SWR-FG", "I have gone"), ("STPAEG", "if he goes")],
    "Bright keys: <tspan font-family=\"" + MONO + "\" fill=\"" + FG + "\">SWRAOG</tspan> = S W R (I) + A O (will) + G (go)",
)

# ---- panel 3: Emily's modifiers
roles3 = {k: GREEN for k in LEFT_ALL}
roles3[H(3)] = GREEN
roles3[H(4)] = GREEN
roles3[H(6)] = GREEN
roles3[H(7)] = GREEN
roles3[T(5)] = PURPLE
roles3[B(5)] = PURPLE
for k in (T(6), B(6), T(7), B(7)):  # F R P B
    roles3[k] = RED
for k in (T(8), B(8), T(9), B(9)):  # L G T S
    roles3[k] = FG4
pressed3 = {B(2), B(4), T(6), T(8), B(8), T(9), B(9)}  # KR-FLGTS
labels3 = {T(6): "Ctrl", B(6): "Shift", T(7): "Super", B(7): "Alt"}
panel3 = build_panel(
    HEAD + 2 * (PANEL_H + GAP), "3", "Modifiers (Emily's)", "docs/cheatsheets/EMILY-MODIFIERS-CHEATSHEET.md",
    [("key", GREEN), ("*", PURPLE), ("F R P B", RED), ("LGTS", FG4)],
    [(GREEN, "key: a letter, digit or F-key from the left hand"),
     (PURPLE, "* = symbol, arrow or editing key instead"),
     (RED, "F Ctrl, R Shift, P Super, B Alt (any mix)"),
     (FG4, "L G T S: always pressed, ends every stroke")],
    roles3, pressed3,
    [("KR-FLGTS", "Ctrl+C"), ("SR-FLGTS", "Ctrl+V"), ("KR-FRLGTS", "Ctrl+Shift+C"), ("WAOFLGTS", "Ctrl+2"), ("TPRAOBLGTS", "Alt+F1"), ("TR*FLGTS", "Ctrl+Tab")],
    "Bright keys: <tspan font-family=\"" + MONO + "\" fill=\"" + FG + "\">KR-FLGTS</tspan> = K R (c) + F (Ctrl) + L G T S = Ctrl+C",
    labels3,
)

H_TOTAL = HEAD + 3 * PANEL_H + 2 * GAP + 56
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H_TOTAL}" width="{W}" height="{H_TOTAL}" role="img" aria-label="How a stroke is built in the three steno cheat sheets">
<rect width="{W}" height="{H_TOTAL}" fill="{BG}"/>
<text x="40" y="52" font-family="{SANS}" font-size="34" font-weight="700" fill="{FG}">How a stroke is built</text>
<text x="40" y="84" font-family="{SANS}" font-size="17" fill="{FG4}">The three cheat sheets on the 26-key layout. Colour = role of the key; bright keys with a light outline = pressed in the example.</text>
<text x="40" y="106" font-family="{SANS}" font-size="13" fill="{GRAY}">Both left S keys send S (STN_S2). Grey keys are not used by that dictionary.</text>
{panel1}
{panel2}
{panel3}
<text x="40" y="{H_TOTAL-20}" font-family="{SANS}" font-size="13" fill="{GRAY}">Strokes and results checked against jeff-phrasing.py, emily-symbols.py and emily-modifiers.py (2026-12-05). Full tables: docs/cheatsheets/.</text>
</svg>
'''
open(os.path.join(OUT, "stroke-anatomy.svg"), "w", encoding="utf-8", newline="\n").write(svg)
print("wrote", os.path.join(OUT, "stroke-anatomy.svg"))

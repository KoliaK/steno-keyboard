"""Regenerates diagrams/wiring/wiring-overview.svg for the final 26-key layout.
Usage: python make_wiring_overview.py <output folder>
Key positions come from ../plate/make_plate_21mm_rows.py (geometry block); the pin map matches firmware/steno25/keyboard.json.
Pad order of the RP2040 board read from reference_files/building-process-photos/RP2040.png (USB-C up).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "plate", "make_plate_21mm_rows.py"), encoding="utf-8").read()
ns = {}
exec(src.split("# ---------------- output ----------------")[0], ns)
keys, W, H = ns["keys"], ns["W"], ns["H"]
BOARD, HOLE = ns["BOARD"], ns["HOLE"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)

# ---- pin map (same as keyboard.json) ----
GP = {
    ("Left top", "S"): 0, ("Left second", "S"): 1, ("Left top", "T"): 2, ("Left second", "K"): 3,
    ("Left top", "P"): 4, ("Left second", "W"): 5, ("Left top", "H"): 6, ("Left second", "R"): 7,
    ("Star top", "*"): 8, ("Star bottom", "*"): 9,
    ("Thumb", "A"): 10, ("Thumb", "O"): 11, ("Thumb", "#"): 12, ("Thumb", "E"): 13, ("Thumb", "U"): 14,
    ("Left end", "26th"): 15,
    ("Right top", "F"): 17, ("Right top", "P"): 19, ("Right top", "L"): 21, ("Right top", "T"): 26, ("Right top", "D"): 28,
    ("Right second", "R"): 16, ("Right second", "B"): 18, ("Right second", "G"): 20, ("Right second", "S"): 22, ("Right second", "Z"): 27,
}
NAME = {  # description of each GP, for the pad labels
    0: "left S, top row", 1: "left S, second row", 2: "left T", 3: "left K", 4: "left P", 5: "left W", 6: "left H", 7: "left R",
    8: "top *", 9: "bottom *", 10: "thumb A", 11: "thumb O", 12: "thumb #", 13: "thumb E", 14: "thumb U", 15: "MOD (26th key)",
    16: "right R", 17: "right F", 18: "right B", 19: "right P", 20: "right G", 21: "right L", 22: "right S", 26: "right T", 27: "right Z", 28: "right D",
}
LEFT_PADS = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7", "GP8", "GP9", "GND", "GP10", "GP11", "GP12", "GP13", "GND", "GP14", "GP15"]
RIGHT_PADS = ["Vout", "Vin", "GND", "GP23", "3V3", "GP29", "GP28", "GND", "GP27", "GP26", "RUN", "GP22", "GND", "GP21", "GP20", "GP19", "GP18", "GND", "GP17", "GP16"]
# GND chains: list of (group, label) paths; the first key of each is wired to a GND pad (pad row, pad index)
CHAINS = [
    ([("Left top", "H"), ("Left top", "P"), ("Left top", "T"), ("Left top", "S"), ("Left second", "S"),
      ("Left second", "K"), ("Left second", "W"), ("Left second", "R")], ("L", 7)),
    ([("Star top", "*"), ("Star bottom", "*"), ("Thumb", "#"), ("Thumb", "O"), ("Thumb", "A"), ("Left end", "26th")], ("L", 17)),
    ([("Thumb", "#"), ("Thumb", "E"), ("Thumb", "U")], None),
    ([("Right top", "F"), ("Right top", "P"), ("Right top", "L"), ("Right top", "T"), ("Right top", "D"), ("Right second", "Z"),
      ("Right second", "S"), ("Right second", "G"), ("Right second", "B"), ("Right second", "R")], ("R", 12)),
]
BLUE, ORANGE, RED, GREY = "#2a6fdb", "#e07b00", "#d62828", "#9aa5b1"

CW = 1100
o = []
a = o.append
a('<?xml version="1.0" encoding="UTF-8"?>')
a("@@HEAD@@")
a('<title>How the switches are wired</title>')
a('''<style>
    text { font-family: "Segoe UI", Arial, sans-serif; fill: #1f2933; }
    .title { font-size: 26px; font-weight: 700; }
    .sub   { font-size: 15px; fill: #52606d; }
    .sec   { font-size: 18px; font-weight: 700; }
    .lbl   { font-size: 13px; }
    .cap   { font-size: 13px; fill: #52606d; }
    .body  { font-size: 14px; }
    .panel { fill: #f4f6f8; stroke: #cbd2d9; stroke-width: 1; }
  </style>''')
a('<rect width="@@W@@" height="@@H@@" fill="#ffffff"/>')
a('<text x="30" y="46" class="title">How the switches are wired</text>')
a('<text x="30" y="74" class="sub">No PCB: every switch has two legs. One goes to its own GPIO pad, the other to a shared ground (GND) wire. 26 switches.</text>')

# ---------------- section 1: one switch (unchanged idea) ----------------
a('<text x="30" y="118" class="sec">One switch, seen from below</text>')
a('<rect x="30" y="130" width="1040" height="236" rx="10" class="panel"/>')
a('<rect x="130" y="190" width="130" height="130" rx="10" fill="#e4e9ee" stroke="#9aa5b1" stroke-width="2"/>')
a('<text x="195" y="338" class="cap" text-anchor="middle">MX switch, bottom view</text>')
a('<circle cx="165" cy="225" r="9" fill="#c9a227" stroke="#7a6310" stroke-width="2"/>')
a('<circle cx="230" cy="275" r="9" fill="#c9a227" stroke="#7a6310" stroke-width="2"/>')
a('<path d="M165 225 L165 160" stroke="#7b8794" stroke-width="5" fill="none" stroke-linecap="round"/>')
a('<text x="177" y="156" class="lbl">signal wire to its own GPIO pad (for example GP0)</text>')
a('<circle cx="165" cy="225" r="4" fill="#1f2933"/>')
a('<path d="M62 275 L230 275 L400 275" stroke="#d62828" stroke-width="5" fill="none" stroke-linecap="round"/>')
a('<circle cx="230" cy="275" r="4" fill="#1f2933"/>')
a('<circle cx="62" cy="275" r="11" fill="#e4e9ee" stroke="#9aa5b1" stroke-width="2"/>')
a('<circle cx="400" cy="275" r="11" fill="#e4e9ee" stroke="#9aa5b1" stroke-width="2"/>')
a('<text x="62" y="304" class="cap" text-anchor="middle">previous</text><text x="62" y="319" class="cap" text-anchor="middle">switch</text>')
a('<text x="400" y="304" class="cap" text-anchor="middle">next</text><text x="400" y="319" class="cap" text-anchor="middle">switch</text>')
a('<text x="318" y="262" class="lbl" style="fill:#d62828" text-anchor="middle">GND wire passes through</text>')
a('<text x="500" y="168" class="sec">What each switch needs</text>')
for i, t in enumerate([
        "1.  One leg goes by its own wire to one GPIO pad of the RP2040.",
        "2.  The other leg joins the GND wire. The GND wire runs from switch to",
        "     switch (a daisy chain) and ends on one GND pad of the board.",
        "3.  Pressing the key connects the two legs. The GPIO is pulled to ground",
        "     and the firmware sees a key press. No diodes are needed.",
        "4.  The two legs are interchangeable, so you cannot get it backwards."]):
    a(f'<text x="500" y="{198+22*i}" class="body">{t}</text>')

# ---------------- section 2: the board and its pads ----------------
y2 = 414
a(f'<text x="30" y="{y2}" class="sec">The RP2040 board: which key goes to which pad (seen from above, USB-C up; the plate map below is mirrored)</text>')
ph = 540
a(f'<rect x="30" y="{y2+12}" width="1040" height="{ph}" rx="10" class="panel"/>')
S2 = 8.0                       # px per mm
bx, by = 255, y2 + 52          # board top-left in px
bw, bh = 23 * S2, 53.5 * S2
a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#1f2933" stroke="#000" stroke-width="2"/>')
a(f'<rect x="{bx+bw/2-4.5*S2}" y="{by-6}" width="{9*S2}" height="{7*S2}" rx="6" fill="#c9cfd6" stroke="#52606d" stroke-width="2"/>')
a(f'<text x="{bx+bw/2}" y="{by+26}" font-size="13" text-anchor="middle" style="fill:#1f2933;font-weight:700">USB-C</text>')
a(f'<text x="{bx+bw/2}" y="{by+bh/2}" font-size="14" text-anchor="middle" style="fill:#ffffff;font-weight:700">RP2040</text>')
a(f'<text x="{bx+bw/2}" y="{by+bh/2+18}" font-size="12" text-anchor="middle" style="fill:#cbd2d9">23 x 53.5 mm</text>')
pitch = 2.54 * S2
USED_GND = {("L", 7): "GND, left-hand chain", ("L", 17): "GND, stars and thumbs", ("R", 12): "GND, right-hand chain"}


def pad_y(k):
    return by + (4.0 - 1.0 + 0.0) * S2 + k * pitch  # first pad 3 mm from the USB-C edge of the board


for row, pads, px, colour, side in (("L", LEFT_PADS, bx + (11.5 - 8.9) * S2, BLUE, -1), ("R", RIGHT_PADS, bx + (11.5 + 8.9) * S2, ORANGE, 1)):
    for k, name in enumerate(pads):
        y = pad_y(k)
        used = name.startswith("GP") and int(name[2:]) in NAME
        gnd = name == "GND"
        fill = colour if used else (RED if gnd and (row, k) in USED_GND else "#ffffff")
        stroke = colour if used else (RED if gnd and (row, k) in USED_GND else GREY)
        a(f'<circle cx="{px}" cy="{y}" r="6" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        edge = bx if side < 0 else bx + bw
        tx = edge + side * 8
        anc = "end" if side < 0 else "start"
        if used:
            gpn = int(name[2:])
            a(f'<text x="{tx}" y="{y+4}" font-size="12" text-anchor="{anc}" style="fill:{colour};font-weight:700">{name}</text>')
            a(f'<text x="{edge + side*50}" y="{y+4}" font-size="12" text-anchor="{anc}">{NAME[gpn]}</text>')
        elif gnd and (row, k) in USED_GND:
            a(f'<text x="{tx}" y="{y+4}" font-size="12" text-anchor="{anc}" style="fill:{RED};font-weight:700">GND</text>')
            a(f'<text x="{edge + side*50}" y="{y+4}" font-size="12" text-anchor="{anc}" style="fill:{RED}">{USED_GND[(row, k)]}</text>')
        else:
            a(f'<text x="{tx}" y="{y+4}" font-size="11" text-anchor="{anc}" style="fill:#9aa5b1">{name}</text>')
# explanation text on the right
tx0 = 640
a(f'<text x="{tx0}" y="{y2+60}" class="sec">How to read it</text>')
notes = [
    ("Blue pads: the left pad row. GP0 to GP15 take the left hand,", BLUE),
    ("the two * keys, the thumbs and the MOD key.", BLUE),
    ("Orange pads: the right pad row. They take the right hand only.", ORANGE),
    ("Red pads: GND. Every GND pad on the board is the same wire, so", RED),
    ("any of them works; these three are suggestions near each group.", RED),
    ("Grey pads are not used (Vout, Vin, GP23, 3V3, GP29, RUN, other GND).", GREY),
    ("", None),
    ("The order down each row is the order of the keys on the plate,", None),
    ("outer left hand first, so the wires stay in order under the plate.", None),
    ("", None),
    ("Pad order was read from the board photo: check the labels printed", None),
    ("next to the pads before soldering. Only the firmware table has to", None),
    ("match what you wire (firmware/steno25/keyboard.json).", None),
]
for i, (t, c) in enumerate(notes):
    st = f' style="fill:{c}"' if c else ""
    a(f'<text x="{tx0}" y="{y2+90+20*i}" class="body"{st}>{t}</text>')

# ---------------- section 3: plate map ----------------
y3 = y2 + 12 + ph + 50
a(f'<text x="30" y="{y3}" class="sec">All 26 switches, seen from BELOW (the way you solder: the plate turned over, left and right mirrored)</text>')
S3 = 3.7
px0, py0 = 106, y3 + 40
ph3 = H * S3 + 170
a(f'<rect x="30" y="{y3+12}" width="1040" height="{ph3}" rx="10" class="panel"/>')


def X(x):
    return px0 + (W / 2 - x) * S3     # mirrored: the plate is turned over, so left and right swap (top stays top)


def Y(y):
    return py0 + y * S3


a(f'<rect x="{X(W/2)}" y="{Y(0)}" width="{W*S3}" height="{H*S3}" rx="12" fill="#ffffff" stroke="#9aa5b1" stroke-width="2"/>')
# pad positions on the plate
bxm, bym, bwm, bhm = BOARD
pads_xy = {}
for k, name in enumerate(LEFT_PADS):
    pads_xy[name if name != "GND" else ("L", k)] = (bxm + 11.5 - 8.9, bym + 3.0 + 2.54 * k)
for k, name in enumerate(RIGHT_PADS):
    pads_xy[name if name != "GND" else ("R", k)] = (bxm + 11.5 + 8.9, bym + 3.0 + 2.54 * k)
# wires from keys to pads (underneath)
for k in keys:
    gp = GP[(k['group'], k['label'])]
    tx, ty = pads_xy[f"GP{gp}"]
    colour = BLUE if gp <= 15 else ORANGE
    a(f'<path d="M{X(k["cx"]):.1f} {Y(k["cy"]):.1f} L{X(tx):.1f} {Y(ty):.1f}" stroke="{colour}" stroke-width="1.4" opacity="0.5" fill="none"/>')
# board on top of the wires
a(f'<rect x="{X(bxm+bwm)}" y="{Y(bym)}" width="{bwm*S3}" height="{bhm*S3}" rx="4" fill="#1f2933" stroke="#000" stroke-width="1.5"/>')
a(f'<rect x="{X(bxm + 11.5 + 4.5)}" y="{Y(bym)-4}" width="{9*S3}" height="{6*S3}" rx="3" fill="#c9cfd6" stroke="#52606d" stroke-width="1.5"/>')
a(f'<text x="{X(bxm + 11.5)}" y="{Y(bym)+bhm*S3/2}" font-size="12" text-anchor="middle" style="fill:#ffffff;font-weight:700">RP2040</text>')
a(f'<text x="{X(bxm + 11.5)}" y="{Y(bym)+bhm*S3/2+15}" font-size="11" text-anchor="middle" style="fill:#cbd2d9">USB-C up</text>')
for name, (x, y) in pads_xy.items():
    if isinstance(name, tuple):
        used = (name[0], name[1]) in USED_GND
        colour = RED if used else GREY
    else:
        gp = int(name[2:]) if name.startswith("GP") else None
        colour = (BLUE if x < 0 else ORANGE) if (gp in NAME) else GREY
    a(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.6" fill="{colour}"/>')
# GND chains
padref = {("L", 7): pads_xy[("L", 7)], ("L", 17): pads_xy[("L", 17)], ("R", 12): pads_xy[("R", 12)]}
kd = {(k['group'], k['label']): k for k in keys}


def up5(v):
    return int(math.ceil(round(v, 6) / 5.0) * 5)


def sig_len(k):   # straight line key -> pad, +30 mm (stripping, 2 mm plate, run to the pad, slack); cut long, trim at the pad
    tx, ty = pads_xy[f"GP{GP[(k['group'], k['label'])]}"]
    return up5(math.hypot(k['cx'] - tx, k['cy'] - ty) + 30)


def link_len(a, b):   # GND link between two neighbouring keys: centre distance + 14 mm
    return up5(math.hypot(a['cx'] - b['cx'], a['cy'] - b['cy']) + 14)


def pad_len(k, pad):  # first key of a chain -> its GND pad: straight line + 16 mm
    gx, gy = padref[pad]
    return up5(math.hypot(k['cx'] - gx, k['cy'] - gy) + 16)


for chain, pad in CHAINS:
    pts = [(X(kd[c]['cx']), Y(kd[c]['cy'])) for c in chain]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    a(f'<path d="{d}" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if pad:
        gx, gy = padref[pad]
        a(f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} L{X(gx):.1f} {Y(gy):.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4" fill="none"/>')
        mx, my = (pts[0][0] + X(gx)) / 2, (pts[0][1] + Y(gy)) / 2
        a(f'<text x="{mx+6:.1f}" y="{my:.1f}" font-size="12" font-weight="700" style="fill:{RED}">{pad_len(kd[chain[0]], pad)}</text>')
    for c0, c1 in zip(chain, chain[1:]):
        (x0, y0), (x1, y1) = (X(kd[c0]['cx']), Y(kd[c0]['cy'])), (X(kd[c1]['cx']), Y(kd[c1]['cy']))
        a(f'<text x="{(x0+x1)/2:.1f}" y="{(y0+y1)/2-6:.1f}" font-size="12" font-weight="700" text-anchor="middle" style="fill:{RED};paint-order:stroke;stroke:#fff;stroke-width:3px">{link_len(kd[c0], kd[c1])}</text>')
# keys
R = HOLE * S3 / 2
for k in keys:
    gp = GP[(k['group'], k['label'])]
    colour = BLUE if gp <= 15 else ORANGE
    pts = " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in k['poly'])
    a(f'<polygon points="{pts}" fill="#ffffff" stroke="{colour}" stroke-width="3"/>')
    lab = "MOD" if k['label'] == "26th" else k['label']
    fs = 14 if lab == "MOD" else 19
    a(f'<text x="{X(k["cx"]):.1f}" y="{Y(k["cy"])-9:.1f}" font-size="{fs}" font-weight="700" text-anchor="middle" dominant-baseline="central">{lab}</text>')
    a(f'<text x="{X(k["cx"]):.1f}" y="{Y(k["cy"])+7:.1f}" font-size="10" text-anchor="middle" style="fill:#52606d">GP{gp}</text>')
    a(f'<text x="{X(k["cx"]):.1f}" y="{Y(k["cy"])+19:.1f}" font-size="11" font-weight="700" text-anchor="middle" style="fill:{colour}">{sig_len(k)} mm</text>')
# legend
ly = py0 + H * S3 + 30
a(f'<text x="{px0}" y="{ly}" font-size="13" style="fill:{BLUE}">blue: wire to the left pad row (GP0-GP15, now on the RIGHT of the picture)</text>')
a(f'<text x="{px0}" y="{ly+20}" font-size="13" style="fill:{ORANGE}">orange: wire to the right pad row (GP16-GP28, now on the LEFT of the picture)</text>')
a(f'<text x="{px0}" y="{ly+40}" font-size="13" style="fill:{RED}">red: GND chains (three), each ending on a GND pad</text>')
a('<text x="%d" y="%d" font-size="12" style="fill:#52606d">The thin lines show which pad each key goes to; in real life the wires run under the plate, up through the two slots to the pads.</text>' % (px0, ly + 62))
a('<text x="%d" y="%d" font-size="12" style="fill:#52606d">Numbers on the picture are the length to cut, in mm: under each key its signal wire (coloured), on the red lines the GND links and the GND runs to the pads.</text>' % (px0, ly + 82))

# ---------------- section 4: cut list ----------------
y4 = y3 + 12 + ph3 + 50
a(f'<text x="30" y="{y4}" class="sec">Cut list: wire lengths in mm (26 AWG)</text>')
sig = sorted(((GP[(k['group'], k['label'])], k) for k in keys), key=lambda t: t[0])
rows_per = 13
ph4 = 40 + rows_per * 22 + 20
a(f'<rect x="30" y="{y4+12}" width="1040" height="{ph4}" rx="10" class="panel"/>')
for i, (gp, k) in enumerate(sig):
    col, rw = divmod(i, rows_per)
    xx, yy = 56 + col * 250, y4 + 52 + rw * 22
    lab = "MOD" if k['label'] == "26th" else k['label']
    where = {"Left top": "left top", "Left second": "left 2nd", "Star top": "top", "Star bottom": "bottom", "Thumb": "thumb", "Left end": "",
             "Right top": "right top", "Right second": "right 2nd"}[k['group']]
    colour = BLUE if gp <= 15 else ORANGE
    a(f'<text x="{xx}" y="{yy}" font-size="14" style="fill:{colour};font-weight:700">GP{gp}</text>')
    a(f'<text x="{xx+52}" y="{yy}" font-size="14">{where} {lab}</text>')
    a(f'<text x="{xx+190}" y="{yy}" font-size="14" font-weight="700" text-anchor="end">{sig_len(k)}</text>')
gx0 = 56 + 3 * 250 + 30
a(f'<text x="{gx0-20}" y="{y4+52}" font-size="14" style="fill:{RED};font-weight:700">GND</text>')
names = ["left hand", "stars + thumbs", "thumb branch (# E U)", "right hand"]
for i, (chain, pad) in enumerate(CHAINS):
    links = [link_len(kd[c0], kd[c1]) for c0, c1 in zip(chain, chain[1:])]
    cnt = {}
    for v in links:
        cnt[v] = cnt.get(v, 0) + 1
    txt = " + ".join(f"{n} x {v}" for v, n in cnt.items())
    yy = y4 + 52 + 22 * (1 + 2 * i)
    a(f'<text x="{gx0-20}" y="{yy}" font-size="13" font-weight="700">{names[i]}</text>')
    a(f'<text x="{gx0-20}" y="{yy+18}" font-size="13">links: {txt}' + (f'; pad run: {pad_len(kd[chain[0]], pad)}' if pad else '') + '</text>')
a(f'<text x="30" y="{y4+12+ph4+24}" font-size="12" style="fill:#52606d">Signal wire = straight line key to pad + 30 mm. GND link = centre distance + 14 mm. GND pad run = straight line + 16 mm. All rounded up to 5 mm: cut long and trim at the pad.</text>')

total = int(y4 + 12 + ph4 + 50)
text = "\n".join(o).replace("@@HEAD@@", f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{total}" viewBox="0 0 {CW} {total}">') \
    .replace("@@W@@", str(CW)).replace("@@H@@", str(total))
text += "\n</svg>\n"
open(os.path.join(OUT, "wiring-overview.svg"), "w", encoding="utf-8").write(text)
print("done", total)

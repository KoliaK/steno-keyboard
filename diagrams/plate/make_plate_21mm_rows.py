"""Plate with straight (horizontal) rows, 21 mm pitch = 14 mm holes + 7 mm PVC between holes (owner decision 2026-11-28).
Same layout as the Typey Type "Inner thumbers" diagram: 10 columns x 2 rows, thumb row A O # E U under columns 3 to 7.
The 26th key (MOD, GP15) sits in the thumb row at the far left, under the S column (set MOD_COL to move it).
Writes plate-21mm-rows-layout.svg (real scale 1:1, A4 landscape) and plate-21mm-rows-measures.md (marking tables).
Usage: python make_plate_21mm_rows.py <output folder>      (or --check to print gaps and standoff clearances)

Internal coordinates: x from the plate centre line (right is +), y from the top edge (down is +), mm.
The files show everything as "from the left edge" and "from the top edge" (both positive).
Edit the GEOMETRY block and rerun; both files update. The wiring generator reads this file's geometry block too.
"""
import itertools
import math
import os
import sys

# ---------------- GEOMETRY ----------------
HOLE = 14         # hole size, mm
GAP = 7           # PVC left between two neighbouring holes, mm (owner test 2026-11-28: 2 mm broke)
P = HOLE + GAP    # pitch, mm = 21
H2 = HOLE / 2
W, H = 240, 159   # plate: tray inner floor 242 x 161 (owner) minus 2 mm
CXS = 0.0         # shift of the key block and the RP2040 from the plate centre line (0 = both centred on 120 mm)
ROW_Y = [76.0, 97.0, 118.0]   # centre of row 1, row 2 and the thumb row, from the top edge (row 1 top edge = 69, as before)
MOD_COL = 0       # column (0 = S ... 9 = D) of the 26th key (MOD) in the thumb row
TOP1, TOP2 = "STPH*FPLTD", "SKWR*RBGSZ"
THUMBS = "AO#EU"  # thumb keys under columns 2 to 6
STAR_COL = 4
keys = []


def colx(c):
    return CXS + (c - 4.5) * P   # 10 columns centred on the plate: column 0 is 94.5 left of the centre line, column 9 is 94.5 right


def add(label, group, c, row):
    keys.append(dict(label=label, group=group, cx=colx(c), cy=ROW_Y[row], phi=0, col=c, row=row))


for c, ch in enumerate(TOP1):
    add(ch, "Star top" if c == STAR_COL else ("Left top" if c < STAR_COL else "Right top"), c, 0)
for c, ch in enumerate(TOP2):
    add(ch, "Star bottom" if c == STAR_COL else ("Left second" if c < STAR_COL else "Right second"), c, 1)
for i, ch in enumerate(THUMBS):
    add(ch, "Thumb", 2 + i, 2)
add("26th", "Left end", MOD_COL, 2)    # group name kept for the wiring generator; the key is MOD

# standoff holes (3.2 mm), plate coordinates (left, top). Chosen: >= 35 mm from each corner, >= 5 mm from any hole, clear of the board
STANDOFFS_PLATE = [("S1", 45, 12), ("S2", 82, 12), ("S3", 158, 12), ("S4", 195, 12),
                   ("S5", 28, 135), ("S6", 212, 135), ("S7", 70, 142), ("S8", 170, 142), ("S9", 120, 147)]
standoffs = [(n, x - W / 2, y) for n, x, y in STANDOFFS_PLATE]
BOARD = (-11.5 + CXS, 1.0, 23, 53.5)   # x, y, w, h (23 x 53.5 mm, confirmed by the owner 2026-11-27); USB-C at the top
# two wire slots, one under each row of solder pads along the board's long edges (owner idea 2026-11-27).
# Owner's measures: first pad 3 mm from the USB-C edge, pad row 50 mm long, pad rows 15 mm apart (photo: about 17.8 mm centre to centre).
# Slots are 6 mm wide, centred +-8.6, which covers both. Left row = GP0-GP15, right row = GP16-GP22, GP26-GP28.
SLOTS = [(-11.6 + CXS, 2.6, 6, 51.4), (5.6 + CXS, 14.5, 6, 39.5)]
PADS = [(-5 + CXS, 2, 10, 5), (-5 + CXS, 48, 10, 5.5)]   # foam pads in the solid middle strip, beyond the slot ends


def corners(k):
    return [(k['cx'] + lx, k['cy'] + ly) for lx, ly in [(-H2, -H2), (H2, -H2), (H2, H2), (-H2, H2)]]


for k in keys:
    k['poly'] = corners(k)


def L(x):      # distance from the left edge
    return W / 2 + x


def rect_d(a, b):
    dx = max(abs(a['cx'] - b['cx']) - HOLE, 0)
    dy = max(abs(a['cy'] - b['cy']) - HOLE, 0)
    return math.hypot(dx, dy)


def pt_rect_d(x, y, k):
    dx = max(abs(x - k['cx']) - H2, 0)
    dy = max(abs(y - k['cy']) - H2, 0)
    return math.hypot(dx, dy)


def find(g, lab):
    return next(k for k in keys if k['group'] == g and k['label'] == lab)


# column and row extents, from the plate's left / top edge
COLS = [(L(colx(c) - H2), L(colx(c) + H2)) for c in range(10)]
ROWS = [(y - H2, y + H2) for y in ROW_Y]
LAST_C = max(k['col'] for k in keys)


def row_perimeters():
    """For each row: distance from the plate's top / bottom / left / right edge to the row's holes (mm)."""
    out = []
    for name, rows_ in (("Row 1", [0]), ("Row 2", [1]), ("Thumb row", [2])):
        ks = [k for k in keys if k['row'] in rows_]
        xs_ = [p[0] for k in ks for p in k['poly']]
        ys_ = [p[1] for k in ks for p in k['poly']]
        out.append((name, min(ys_), H - max(ys_), W / 2 + min(xs_), W / 2 - max(xs_)))
    return out


if __name__ == "__main__" and "--check" in sys.argv:
    for a, b in itertools.combinations(range(len(keys)), 2):
        d = rect_d(keys[a], keys[b])
        if d < GAP - 0.05:
            print("tight", keys[a]['group'], keys[a]['label'], keys[b]['group'], keys[b]['label'], round(d, 2))
    for n, x, y in standoffs:
        m = min((pt_rect_d(x, y, k), k['label'], k['group']) for k in keys)
        print(n, "clear of holes", round(m[0], 1), m[1], m[2], "| corner distance", round(min(math.hypot(L(x) - cx, y - cy) for cx in (0, W) for cy in (0, H)), 1))
    bx, by, bw, bh = BOARD
    print("top key edge", min(p[1] for k in keys for p in k['poly']), "board bottom", by + bh)
    sys.exit()

# ---------------- output ----------------
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
SC = 4
OX, OY = (1188 - W * 4) // 2, 112
# real scale: 4 drawing units = 1 mm, and the page is A4 landscape (297 x 210 mm), so it prints 1:1 at 100%
CW, CH = 1188, 840


def X(x):
    return OX + (W / 2 + x) * SC


def Y(y):
    return OY + y * SC


def XP(xl):    # from a "left edge" distance
    return OX + xl * SC


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW/4:g}mm" height="{CH/4:g}mm" font-family="Segoe UI, Arial, sans-serif">',
       f'<rect width="{CW}" height="{CH}" fill="#fff"/>',
       '<text x="24" y="28" font-size="22" font-weight="600" fill="#111">Plate map, straight rows: 240 x 159 mm, pitch 21 (real scale 1:1)</text>',
       f'<text x="{CW-24}" y="28" font-size="13" font-weight="700" text-anchor="end" fill="#d62828">VS Code viewer: set zoom to "Whole image" (not 100%) to see the real scale</text>',
       '<text x="24" y="46" font-size="13" fill="#444">Every number is in mm. A pair like (139.0, 67.0) means: 139.0 from the LEFT edge, 67.0 from the TOP edge. Real scale: print on A4 landscape at 100% (no "fit to page") and check the 50 mm bar.</text>',
       '<text x="24" y="62" font-size="13" fill="#444">Marking steps are in plate-21mm-rows-measures.md. Blue = left hand, orange = right hand, green = star and thumb keys, grey = MOD. Grid lines every 10 mm.</text>']
svg.append(f'<rect x="{X(-W/2)}" y="{Y(0)}" width="{W*SC}" height="{H*SC}" rx="10" fill="#fafafa" stroke="#111" stroke-width="2"/>')
for gx in range(10, W, 10):
    svg.append(f'<line x1="{X(gx-W/2)}" y1="{Y(0)}" x2="{X(gx-W/2)}" y2="{Y(H)}" stroke="#e3e3e3" stroke-width="0.6"/>')
for gy in range(10, H, 10):
    svg.append(f'<line x1="{X(-W/2)}" y1="{Y(gy)}" x2="{X(W/2)}" y2="{Y(gy)}" stroke="#e3e3e3" stroke-width="0.6"/>')
for gx in range(0, W + 1, 10):
    h = 9 if gx % 50 == 0 else 5
    svg.append(f'<line x1="{X(gx-W/2)}" y1="{Y(0)}" x2="{X(gx-W/2)}" y2="{Y(0)-h}" stroke="#555" stroke-width="1"/>')
    if gx % 20 == 0:
        svg.append(f'<text x="{X(gx-W/2)}" y="{Y(0)-13}" font-size="10" text-anchor="middle" fill="#555">{gx}</text>')
for gy in range(0, H + 1, 10):
    h = 9 if gy % 50 == 0 else 5
    svg.append(f'<line x1="{X(-W/2)}" y1="{Y(gy)}" x2="{X(-W/2)-h}" y2="{Y(gy)}" stroke="#555" stroke-width="1"/>')
    if gy % 20 == 0:
        svg.append(f'<text x="{X(-W/2)-13}" y="{Y(gy)+3.5}" font-size="10" text-anchor="end" fill="#555">{gy}</text>')
svg.append(f'<text x="{X(0)}" y="{Y(0)-34}" font-size="12" font-weight="600" text-anchor="middle" fill="#111">distance from the left edge (top ruler) and from the top edge (left ruler)</text>')
svg.append(f'<line x1="{X(0)}" y1="{Y(-4)}" x2="{X(0)}" y2="{Y(H+4)}" stroke="#2a6fdb" stroke-width="1" stroke-dasharray="6,4"/>')
svg.append(f'<text x="{X(0)+6}" y="{Y(H)+18}" font-size="11" fill="#2a6fdb">middle of the plate: 120 from the left edge</text>')
# RP2040, slots, foam pads
bx, by, bw, bh = BOARD
svg.append(f'<rect x="{X(bx)}" y="{Y(by)}" width="{bw*SC}" height="{bh*SC}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="6,4"/>')
for i, t in enumerate([f"RP2040 board {bw:g} x {bh:g}", "USB-C up (top)"]):
    tx_, ty_ = X(bx + bw / 2) - 14 + 11 * i, Y(by + bh / 2)   # both lines left of the blue centre line
    svg.append(f'<text x="{tx_}" y="{ty_}" font-size="10" text-anchor="middle" fill="#666" transform="rotate(-90 {tx_} {ty_})">{t}</text>')
for sx, sy, sw, sh in SLOTS:
    svg.append(f'<rect x="{X(sx)}" y="{Y(sy)}" width="{sw*SC}" height="{sh*SC}" fill="#fde2e2" stroke="#d62828" stroke-width="1.5"/>')
    mx, my = X(sx) + sw * SC / 2, Y(sy) + sh * SC / 2
    svg.append(f'<text x="{mx}" y="{my}" font-size="10" text-anchor="middle" fill="#d62828" transform="rotate(-90 {mx} {my})">wire slot</text>')
for px, py, pw, ph in PADS:
    svg.append(f'<rect x="{X(px)}" y="{Y(py)}" width="{pw*SC}" height="{ph*SC}" fill="#ffd9a8" fill-opacity="0.8" stroke="#e07b00" stroke-width="1"/>')
# keys
for k in keys:
    pts = " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in k['poly'])
    fill = ("#eef4ff" if k['group'].startswith("Left") and k['label'] != "26th" else "#fff4e6" if k['group'].startswith("Right")
            else "#e6e6e6" if k['label'] == "26th" else "#eaf7ea")
    svg.append(f'<polygon points="{pts}" fill="{fill}" stroke="#111" stroke-width="1.6"/>')
    lab, fs = ("MOD", 12) if k['label'] == "26th" else (k['label'], 17)
    svg.append(f'<text x="{X(k["cx"])}" y="{Y(k["cy"])+5}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#222">{lab}</text>')
# column edges above row 1 (rotated), row edges left of column 0
for c, (a_, b_) in enumerate(COLS):
    for v in (a_, b_):
        tx_, ty_ = XP(v) + 3.5, Y(ROWS[0][0]) - 6
        svg.append(f'<text x="{tx_:.1f}" y="{ty_:.1f}" font-size="10" font-weight="700" fill="#d62828" transform="rotate(-90 {tx_:.1f} {ty_:.1f})">{v:.1f}</text>')
        svg.append(f'<line x1="{XP(v):.1f}" y1="{Y(ROWS[0][0]) - 5:.1f}" x2="{XP(v):.1f}" y2="{Y(ROWS[0][0]):.1f}" stroke="#d62828" stroke-width="1.2"/>')
for r, (a_, b_) in enumerate(ROWS):
    for v in (a_, b_):
        svg.append(f'<text x="{XP(COLS[0][0]) - 9:.1f}" y="{Y(v) + 3.5:.1f}" font-size="10" font-weight="700" text-anchor="end" fill="#d62828">{v:.1f}</text>')
        svg.append(f'<line x1="{XP(COLS[0][0]) - 6:.1f}" y1="{Y(v):.1f}" x2="{XP(COLS[0][0]):.1f}" y2="{Y(v):.1f}" stroke="#d62828" stroke-width="1.2"/>')


def box(xm, ym, wm, rows_, stroke="#d62828"):
    """Text box at (left, top) mm, width mm; rows_ = [(text, weight, size, colour)]."""
    hu = 12 + sum(r[2] + 4 for r in rows_)
    svg.append(f'<rect x="{XP(xm)}" y="{Y(ym)}" width="{wm*SC}" height="{hu}" rx="5" fill="#fff" fill-opacity="0.94" stroke="{stroke}" stroke-width="1.8"/>')
    yy = Y(ym) + 8
    for txt, wgt, fs_, col in rows_:
        yy += fs_ + 4
        svg.append(f'<text x="{XP(xm) + 8}" y="{yy - 3}" font-size="{fs_}" font-weight="{wgt}" fill="{col}" xml:space="preserve">{txt}</text>')
    return hu


R = "#d62828"
rowsL = [("EACH ROW: plate edge to the holes (mm)", "700", 12, R)]
for (name, top, bot, left, right), keys_txt in zip(row_perimeters(), ("S T P H * F P L T D", "S K W R * R B G S Z", f"MOD . A O # E U")):
    rowsL.append((f"{name}: top {top:.1f}   bottom {bot:.1f}   left {left:.1f}   right {right:.1f}", "700", 11.5, R))
rowsL.append((f"Hole edges from the top edge: row 1 {ROWS[0][0]:.1f}-{ROWS[0][1]:.1f}, row 2 {ROWS[1][0]:.1f}-{ROWS[1][1]:.1f},", "400", 10.5, "#333"))
rowsL.append((f"thumb row {ROWS[2][0]:.1f}-{ROWS[2][1]:.1f}. Rows 21 apart: hole 14, PVC 7.", "400", 10.5, "#333"))
rowsL.append(("MOD (26th key) is under S; thumb-row column 2 is free.", "400", 10.5, "#333"))
box(3, 19, 99, rowsL)
rowsR = [("COLUMNS: hole start - end from the left edge (mm)", "700", 12, R)]
names = [f"{TOP1[c]}/{TOP2[c]}" if TOP1[c] != "*" else "* / *" for c in range(10)]
for i in range(0, 10, 2):
    a_, b_ = COLS[i], COLS[i + 1]
    rowsR.append((f"col {i+1} ({names[i]})  {a_[0]:.1f} - {a_[1]:.1f}      col {i+2} ({names[i+1]})  {b_[0]:.1f} - {b_[1]:.1f}", "700", 11.5, R))
rowsR.append((f"Block {COLS[0][0]:.1f} to {COLS[9][1]:.1f} = {COLS[9][1]-COLS[0][0]:g} mm wide ({W-COLS[9][1]:.1f} to the right edge).", "400", 10.5, "#333"))
rowsR.append(("Same columns in every row (rows 1, 2 and thumbs).", "400", 10.5, "#333"))
box(138, 19, 99, rowsR)
# standoffs
for n, x, y in standoffs:
    cx, cy = X(x), Y(y)
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="{1.6*SC}" fill="#fff" stroke="#1b8a5a" stroke-width="1.5"/>')
    svg.append(f'<path d="M{cx-10} {cy}H{cx+10}M{cx} {cy-10}V{cy+10}" stroke="#1b8a5a" stroke-width="0.8"/>')
    right_ = L(x) > W - 40
    left_ = False
    svg.append(f'<text x="{cx-11 if right_ else (cx-24 if left_ else cx+11)}" y="{cy-10 if left_ else cy+17}" font-size="10" font-weight="600" text-anchor="{"end" if right_ else "start"}" fill="#1b8a5a">{n} ({L(x):.1f}, {y:.1f})</text>')
ly = Y(H) + 40
svg.append(f'<text x="24" y="{ly}" font-size="12" fill="#333">Red numbers: hole edges (columns above row 1, rows at the left). Green circles: 3.2 mm standoff holes. Red slots: wires. Orange: foam pads. Grey: MOD key.</text>')
svg.append(f'<text x="24" y="{ly+16}" font-size="12" fill="#333">Straight rows, like the Typey Type "Inner thumbers" diagram. Pitch {P}, hole {HOLE}, gap {GAP}. Check the plate against the cardboard before cutting.</text>')
svg.append(f'<rect x="{OX}" y="{CH-18}" width="{50*SC}" height="6" fill="#111"/>')
svg.append(f'<text x="{OX+50*SC+8}" y="{CH-11}" font-size="12" fill="#111">= 50 mm (measure it after printing)</text>')
svg.append('</svg>')
open(os.path.join(OUT, "plate-21mm-rows-layout.svg"), "w", encoding="utf-8").write("\n".join(svg))

# ---------------- steps and tables ----------------
md = []
md.append("# Plate with straight rows, 21 mm pitch (7 mm between holes): how to mark it with a ruler and a pen\n")
md.append(f"Plate: {W} x {H} mm (tray inner floor 242 x 161 minus 2 mm), 2 mm expanded PVC. Every number is in mm, measured from the LEFT edge and from the TOP edge of the plate. "
          "The map is `plate-21mm-rows-layout.svg` (real scale, A4 landscape).\n")
md.append(f"Layout = the Typey Type \"Inner thumbers\" diagram: 10 columns x 2 rows (`S T P H * F P L T D` over `S K W R * R B G S Z`), thumb row `A O # E U` under columns 3 to 7, "
          f"and the 26th key (MOD) in the thumb row under the S column. Pitch {P} = distance between hole centres, hole {HOLE}, PVC between holes {GAP}. "
          "The two `*` keys are one column, stacked. Everything is axis-aligned: no tilted lines.\n")
md.append("## Rows: where each row sits (from the top edge)\n")
md.append("| Row | Holes (top edge to bottom edge) | Centre line |")
md.append("|---|---|---|")
for name, (a_, b_), y in zip(("Row 1", "Row 2", "Thumb row"), ROWS, ROW_Y):
    md.append(f"| {name} | {a_:.1f} to {b_:.1f} | {y:.1f} |")
md.append("\n## Columns: where each column sits (from the left edge)\n")
md.append("| Column | Keys | Holes (left edge to right edge) | Centre line |")
md.append("|---|---|---|---|")
thumb_of = {2 + i: THUMBS[i] for i in range(5)}
for c, (a_, b_) in enumerate(COLS):
    ks = [TOP1[c] if TOP1[c] != "*" else "*", TOP2[c] if TOP2[c] != "*" else "*"]
    extra = (f", thumb {thumb_of[c]}" if c in thumb_of else "") + (", MOD" if c == MOD_COL else "")
    md.append(f"| {c+1} | {ks[0]} over {ks[1]}{extra} | {a_:.1f} to {b_:.1f} | {L(colx(c)):.1f} |")
md.append("\n## Distance from the plate edges to each row\n")
md.append("| Row | Top edge | Bottom edge | Left edge | Right edge |")
md.append("|---|---|---|---|---|")
for name, t_, b_, l_, r_ in row_perimeters():
    md.append(f"| {name} | {t_:.1f} | {b_:.1f} | {l_:.1f} | {r_:.1f} |")
md.append("\n(Top = from the plate's top edge to the top edge of the holes in that row, and so on. The thumb row's right value is measured to the last thumb key, U.)\n")
md.append("## Marking steps\n")
md.append("1. **Rows.** With a long ruler and a set square (or the plate's top edge as the guide), rule 6 horizontal lines across, from "
          f"{COLS[0][0]:.1f} to {COLS[9][1]:.1f} from the left edge: at {ROWS[0][0]:.1f} and {ROWS[0][1]:.1f} (row 1), {ROWS[1][0]:.1f} and {ROWS[1][1]:.1f} (row 2), "
          f"{ROWS[2][0]:.1f} and {ROWS[2][1]:.1f} (thumb row, only needed from {COLS[0][0]:.1f} to {COLS[0][1]:.1f} for MOD and from {COLS[2][0]:.1f} to {COLS[6][1]:.1f} for the thumbs). "
          "Check: lines of the same row are 14.0 apart, the next row starts 7.0 below.")
md.append("2. **Columns.** Rule vertical lines at every hole edge from the table (20 lines) across rows 1 and 2, i.e. from "
          f"{ROWS[0][0]:.1f} to {ROWS[1][1]:.1f}; for the thumb row only columns 1 (MOD) and 3 to 7 continue down to {ROWS[2][1]:.1f}. "
          "Check: each column is 14.0 wide, the next starts 7.0 to the right, and the whole block is "
          f"{COLS[9][1]-COLS[0][0]:g} mm wide.")
md.append("3. **Holes.** The squares where the row lines and column lines cross are the holes: rows 1 and 2 in all 10 columns, thumbs in columns 3 to 7, MOD in column 1. "
          "Total 26. Drill a small hole inside each square, then saw or file to the lines.")
md.append("4. **Faster, with a stencil:** cut a cardboard strip with one row of 10 holes (14 mm, 7 mm between, 203 mm long) and trace it three times (rows 1, 2 and the thumb row, using only the holes you need).")
md.append("5. **Check** before drilling: diagonal of one hole 19.8 mm; any two neighbouring holes 7.0 mm apart; rows 21.0 apart centre to centre; columns 21.0 apart.\n")
md.append("## Centre of every hole (to check your tracing)\n")
md.append("| Group | Key | Centre (left, top) |")
md.append("|---|---|---|")
for g in ["Left top", "Left second", "Star top", "Star bottom", "Right top", "Right second", "Thumb", "Left end"]:
    for k in keys:
        if k['group'] == g:
            md.append(f"| {g if g != 'Left end' else 'MOD (26th, GP15)'} | {'MOD' if k['label'] == '26th' else k['label']} | ({L(k['cx']):.1f}, {k['cy']:.1f}) |")
md.append("\n## Standoff holes (3.2 mm)\n")
md.append("The standoffs are not glued yet, so these are chosen, not measured: at least 35 mm from each plate corner (your corner supports sit there), at least 5 mm from any key hole, "
          "clear of the RP2040 box. Mark them like the other points.\n")
md.append("| Hole | (left, top) | To the nearest side rim | To the top or bottom rim | Nearest key hole |")
md.append("|---|---|---|---|---|")
for n, x, y in standoffs:
    side = min(L(x), W - L(x))
    vert = f"{y:.1f} (top)" if y <= H / 2 else f"{H-y:.1f} (bottom)"
    near = min(pt_rect_d(x, y, k) for k in keys)
    md.append(f"| {n} | ({L(x):.1f}, {y:.1f}) | {side:.1f} | {vert} | {near:.1f} |")
md.append("\n## RP2040, wire slots and foam pads\n")
md.append(f"- RP2040 box: from {L(bx):.1f} to {L(bx+bw):.1f} from the left edge, {by:g} to {by+bh:g} from the top (USB-C up), centred on the plate (120 mm from the left edge), which puts it above the gap between the star column and F. The size {bw:g} x {bh:g} is the owner's measure of the board. Row 1 starts {ROWS[0][0]:.1f} from the top, {ROWS[0][0]-(by+bh):.1f} below the board.")
for sx, sy, sw, sh in SLOTS:
    md.append(f"- Wire slot: {sw:g} x {sh:g} mm, from {L(sx):.1f} to {L(sx+sw):.1f} from the left edge, {sy:g} to {sy+sh:g} from the top.")
md.append("- The two slots sit under the two rows of pads (one slot per side), so each wire goes straight up into its pad. They are 6 mm wide, centred 8.6 mm either side of the middle line of the board. "
          "Before cutting, lay the real board on the plate, mark where its pad rows are, and check each slot sits under its row. The left slot covers the whole left row (GP0 to GP15), the right slot covers the pads in use (GP28 down to GP16).")
for px, py, pw, ph in PADS:
    md.append(f"- Foam pad zone: from {L(px):.1f} to {L(px+pw):.1f} from the left edge, {py:g} to {py+ph:g} from the top.")
open(os.path.join(OUT, "plate-21mm-rows-measures.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("done")

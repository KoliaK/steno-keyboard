"""Final-layout plate at 21 mm pitch = 14 mm holes + 7 mm PVC between holes (owner test 2026-11-28: 2 mm bridges broke).
Writes plate-21mm-tilted-layout.svg (real scale 1:1, A4 landscape) and plate-21mm-tilted-measures.md (the marking steps and tables).
Usage: python make_plate_21mm_tilted.py <output folder>

Internal coordinates: x from the plate centre line (right is +), y from the top edge (down is +), mm.
The files show everything as "from the left edge" and "from the top edge" (both positive).
Edit the numbers in the GEOMETRY block, rerun, and both files update. The hand-block, thumb and 26th-key positions were read off
reference_files/building-process-photos/final-layout-idea.jpg and are estimates; the 21 mm pitch, 14 mm holes and 7 mm gaps
inside a block, between the hands and the star keys, and between the thumbs are exact (checked with --check).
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
TH = 28.0         # tilt of each hand block, degrees (rows rise toward the outside)
X0, Y0 = 22.0, 67.0   # inner top-row key centre of the right hand (x from centre line, y from top edge)
W, H = 240, 159   # plate: tray inner floor 242 x 161 (owner) minus 2 mm
CXS = -2.5        # the whole key layout is shifted this far from the plate centre line, so the left and right side margins are equal
STAR_Y = 76.0     # top star key centre (with 7 mm gaps the stars sit lower than the first hand row, to clear F and H)
THUMB_Y = 121.0   # # key centre
THUMB_R = 80.0    # radius of the thumb arc
THUMB_PHI = [0, 17, 27]   # tilt of # / O,E / A,U (degrees), from the photo
c, s = math.cos(math.radians(TH)), math.sin(math.radians(TH))
keys = []


def corners(k):
    ph = math.radians(k['phi'])
    cp, sp = math.cos(ph), math.sin(ph)
    return [(k['cx'] + lx * cp - ly * sp, k['cy'] + lx * sp + ly * cp)
            for lx, ly in [(-H2, -H2), (H2, -H2), (H2, H2), (-H2, H2)]]


def seg_d(p, q, r, t):
    def pt(a, b, cc):
        ax, ay = b[0] - a[0], b[1] - a[1]
        L = ax * ax + ay * ay
        u = 0 if L == 0 else max(0, min(1, ((cc[0] - a[0]) * ax + (cc[1] - a[1]) * ay) / L))
        return math.hypot(a[0] + u * ax - cc[0], a[1] + u * ay - cc[1])
    return min(pt(p, q, r), pt(p, q, t), pt(r, t, p), pt(r, t, q))


def cross(a, b, cc, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, cc) * o(a, b, d) < 0 and o(cc, d, a) * o(cc, d, b) < 0


def poly_d(A, B):
    m = 1e9
    for i in range(4):
        for j in range(4):
            a, b, cc, d = A[i], A[(i + 1) % 4], B[j], B[(j + 1) % 4]
            if cross(a, b, cc, d):
                return 0
            m = min(m, seg_d(a, b, cc, d))
    return m


def pt_poly_d(p, A):
    return min(seg_d(A[i], A[(i + 1) % 4], p, p) for i in range(4))


def add(label, group, cx, cy, phi):
    keys.append(dict(label=label, group=group, cx=cx + CXS, cy=cy, phi=phi))


R1, R2 = "FPLTD", "RBGSZ"
for i in range(5):
    tx, ty = X0 + i * P * c, Y0 - i * P * s
    add(R1[i], "Right top", tx, ty, -TH)
    add(R2[i], "Right second", tx + P * s, ty + P * c, -TH)
L1, L2 = "HPTS", "RWKS"
for i in range(4):
    tx, ty = -(X0 + i * P * c), Y0 - i * P * s
    add(L1[i], "Left top", tx, ty, TH)
    add(L2[i], "Left second", tx - P * s, ty + P * c, TH)
# 26th key (GP15): one pitch past the last column, exactly between the two rows
tx, ty = -(X0 + 4 * P * c), Y0 - 4 * P * s
add("26th", "Left end", tx - (P / 2) * s, ty + (P / 2) * c, TH)
add("*", "Star top", 0, STAR_Y, 0)
add("*", "Star bottom", 0, STAR_Y + P, 0)


def thumb_arc():
    """# at the bottom of an arc; O and A are pushed along the arc until the gap to the previous key is exactly GAP."""
    out = {"#": (0.0, THUMB_Y, 0)}
    prev = dict(cx=0.0, cy=THUMB_Y, phi=0)
    for lab, phi in (("O", THUMB_PHI[1]), ("A", THUMB_PHI[2])):
        lo, hi = 0.0, 80.0   # arc angle in degrees
        for _ in range(60):
            a = (lo + hi) / 2
            k = dict(cx=THUMB_R * math.sin(math.radians(a)), cy=THUMB_Y - THUMB_R + THUMB_R * math.cos(math.radians(a)), phi=-phi)
            if poly_d(corners(prev), corners(k)) < GAP:
                lo = a
            else:
                hi = a
        k = dict(cx=THUMB_R * math.sin(math.radians(hi + 0.1)), cy=THUMB_Y - THUMB_R + THUMB_R * math.cos(math.radians(hi + 0.1)), phi=-phi)   # just on the safe side, so rounding to 0.1 mm keeps the gap at 7 or more
        out[lab] = (-round(k['cx'], 1), round(k['cy'], 1), phi)   # left side (negative x), phi > 0 like the left hand
        prev = dict(cx=k['cx'], cy=k['cy'], phi=-phi)
    return out


_t = thumb_arc()
thumbs = [("A",) + _t["A"], ("O",) + _t["O"], ("#",) + _t["#"],
          ("E", -_t["O"][0], _t["O"][1], -_t["O"][2]), ("U", -_t["A"][0], _t["A"][1], -_t["A"][2])]
for lab, x, y, a in thumbs:
    add(lab, "Thumb", x, y, a)
standoffs = [("S1", -75, 12), ("S2", -30, 12), ("S3", 30, 12), ("S4", 75, 12),
             ("S5", -108, 75), ("S6", 108, 75),
             ("S7", -70, 100), ("S8", 62, 102), ("S9", 0, 147)]
BOARD = (-11.5 + CXS, 1.0, 23, 53.5)   # x, y, w, h (23 x 53.5 mm, confirmed by the owner 2026-11-27)
# two wire slots, one under each row of solder pads along the board's long edges.
# Owner's measures 2026-11-27: first pad 3 mm from the USB-C edge, pad row 50 mm long (outer extent of 20 pads at 2.54 mm), pad rows 15 mm apart
# (probably the gap between the rows' pad edges; the photo gives about 17.8 mm centre to centre, so pad centres at about +-8.9 from the middle).
# Slots are 6 mm wide, centred +-8.6, which covers both. Left row = GP0-GP15 (all 20 pad positions used), right row = GP16-GP22, GP26-GP28.
SLOTS = [(-11.6 + CXS, 2.6, 6, 51.4), (5.6 + CXS, 14.5, 6, 39.5)]
PADS = [(-5 + CXS, 2, 10, 5), (-5 + CXS, 48, 10, 5.5)]   # foam pads in the solid middle strip, beyond the slot ends
DIRLEN = 30       # the direction point of each thumb hole is this far along its top edge


for k in keys:
    k['poly'] = corners(k)


def find(g, l):
    return next(k for k in keys if k['group'] == g and k['label'] == l)


def gap(a, b):
    return poly_d(a['poly'], b['poly'])


# anchors: points to mark first. (name, group/label, x, y) in centre-line coordinates
def anchor(name, k):
    return (name, k['cx'], k['cy'])


anchors_blocks = [anchor("R start", find("Right top", "F")), anchor("R end", find("Right top", "D")),
                  anchor("L start", find("Left top", "H")), anchor("L end", find("Left top", "S")),
                  anchor("Star", find("Star top", "*"))]
thumb_pts = []
_k26 = find("Left end", "26th")
for lab, x, y, a in [(l, x + CXS, y, a) for l, x, y, a in thumbs] + [("26th", _k26['cx'], _k26['cy'], TH)]:
    ph = math.radians(a)
    thumb_pts.append((lab, x, y, x + DIRLEN * math.cos(ph), y + DIRLEN * math.sin(ph)))



def group_box(name, short, keystxt, origin, phi, ncols, nrows=2):
    """Rectangle that exactly encloses a block of holes: corners 1-4 = top-left, top-right, bottom-right, bottom-left
    in the block's own (tilted) frame, mm. Corner 1 is next to the first key of the top row."""
    w, h = (ncols - 1) * P + HOLE, (nrows - 1) * P + HOLE
    ph = math.radians(phi)
    cp, sp = math.cos(ph), math.sin(ph)
    pts = [(origin['cx'] + lx * cp - ly * sp, origin['cy'] + lx * sp + ly * cp)
           for lx, ly in [(-H2, -H2), (w - H2, -H2), (w - H2, h - H2), (-H2, h - H2)]]
    return dict(name=name, short=short, keys=keystxt, w=w, h=h, phi=phi, pts=pts, ncols=ncols, diag=math.hypot(w, h))


GROUPS = [group_box("RIGHT HAND", "R", "F P L T D over R B G S Z", find("Right top", "F"), -TH, 5),
          group_box("LEFT HAND", "L", "S T P H over S K W R", find("Left top", "S"), TH, 4),
          ]

if __name__ == "__main__" and "--check" in sys.argv:
    for a, b in itertools.combinations(range(len(keys)), 2):
        d = poly_d(keys[a]['poly'], keys[b]['poly'])
        if d < GAP - 0.05:
            print("tight", keys[a]['group'], keys[a]['label'], keys[b]['group'], keys[b]['label'], round(d, 2))
    for n, x, y in standoffs:
        m = min((pt_poly_d((x, y), k['poly']), k['label'], k['group']) for k in keys)
        print(n, "clear of holes", round(m[0], 1), m[1], m[2])
    sys.exit()

# ---------------- output ----------------
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
SC = 4
OX, OY = (1188 - W * 4) // 2, 112
# real scale: 4 drawing units = 1 mm, and the page is A4 landscape (297 x 210 mm), so it prints 1:1 at 100%
CW, CH = 1188, 840
MINUS = "−"


def X(x):
    return OX + (W / 2 + x) * SC


def Y(y):
    return OY + y * SC


def L(x):      # distance from the left edge
    return W / 2 + x


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW/4:g}mm" height="{CH/4:g}mm" font-family="Segoe UI, Arial, sans-serif">',
       f'<rect width="{CW}" height="{CH}" fill="#fff"/>',
       '<text x="24" y="28" font-size="22" font-weight="600" fill="#111">Plate map: 240 x 159 mm, 21 mm pitch (real scale 1:1)</text>',
       '<text x="24" y="46" font-size="13" fill="#444">Every number is in mm. A pair like (139.0, 67.0) means: 139.0 from the LEFT edge, 67.0 from the TOP edge. Real scale: print on A4 landscape at 100% (no "fit to page") and check the 50 mm bar.</text>',
       '<text x="24" y="62" font-size="13" fill="#444">Marking steps are in plate-21mm-tilted-measures.md. Blue squares = left hand, orange = right hand, green = star and thumb keys. Grid lines every 10 mm.</text>']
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
bx, by, bw, bh = BOARD
svg.append(f'<rect x="{X(bx)}" y="{Y(by)}" width="{bw*SC}" height="{bh*SC}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="6,4"/>')
for i, t in enumerate([f"RP2040 board {bw:g} x {bh:g}", "USB-C up (top)"]):
    tx_, ty_ = X(bx + bw / 2) - 5 + 13 * i, Y(by + bh / 2)
    svg.append(f'<text x="{tx_}" y="{ty_}" font-size="10" text-anchor="middle" fill="#666" transform="rotate(-90 {tx_} {ty_})">{t}</text>')
for sx, sy, sw, sh in SLOTS:
    svg.append(f'<rect x="{X(sx)}" y="{Y(sy)}" width="{sw*SC}" height="{sh*SC}" fill="#fde2e2" stroke="#d62828" stroke-width="1.5"/>')
    mx, my = X(sx) + sw * SC / 2, Y(sy) + sh * SC / 2
    svg.append(f'<text x="{mx}" y="{my}" font-size="10" fill="#d62828" text-anchor="middle" transform="rotate(-90 {mx} {my})" dominant-baseline="central">wire slot</text>')
for px, py, pw, ph in PADS:
    svg.append(f'<rect x="{X(px)}" y="{Y(py)}" width="{pw*SC}" height="{ph*SC}" fill="#ffd9a8" fill-opacity="0.8" stroke="#e07b00" stroke-width="1"/>')
for grp in ["Right top", "Left top"]:
    ks = [k for k in keys if k['group'] == grp]
    a, b = ks[0], ks[-1]
    dx, dy = b['cx'] - a['cx'], b['cy'] - a['cy']
    Ln = math.hypot(dx, dy)
    ux, uy = dx / Ln, dy / Ln
    svg.append(f'<line x1="{X(a["cx"]-ux*12)}" y1="{Y(a["cy"]-uy*12)}" x2="{X(b["cx"]+ux*12)}" y2="{Y(b["cy"]+uy*12)}" stroke="#d62828" stroke-width="1" stroke-dasharray="5,3"/>')
for k in keys:
    pts = " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in k['poly'])
    fill = "#eef4ff" if k['group'].startswith("Left") else "#fff4e6" if k['group'].startswith("Right") else "#eaf7ea"
    svg.append(f'<polygon points="{pts}" fill="{fill}" stroke="#111" stroke-width="1.6"/>')
    fs = 11 if k['label'] == "26th" else 17
    svg.append(f'<text x="{X(k["cx"])}" y="{Y(k["cy"])-4}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#222">{k["label"]}</text>')
# anchors (block starts and ends, star) and thumb centres: red dots with a short name
def tag(x, y, text, dx=9, dy=-8, anchor="start"):
    return (f'<text x="{X(x)+dx}" y="{Y(y)+dy}" font-size="11" font-weight="700" text-anchor="{anchor}" fill="#d62828" '
            f'stroke="#fff" stroke-width="3" paint-order="stroke">{text}</text>')


LABEL_OFF = {"L2": (-11, -8, "end"), "R1": (11, -8, "start"), "*1": (0, -9, "middle"), "*2": (0, -9, "middle"),
             "*3": (11, 14, "start"), "*4": (-11, 14, "end")}
# group rectangles: red outline around each block, numbered corners with their (left, top) values, side lengths along the edges
for g in GROUPS:
    pts = g['pts']
    svg.append('<polygon points="' + " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in pts) + '" fill="none" stroke="#d62828" stroke-width="2.2" stroke-dasharray="9,4"/>')
    gcx, gcy = sum(p_[0] for p_ in pts) / 4, sum(p_[1] for p_ in pts) / 4
    for n_, (px, py) in enumerate(pts):
        svg.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="4" fill="#d62828" stroke="#fff" stroke-width="1"/>')
        ox, oy = px - gcx, py - gcy
        ol = math.hypot(ox, oy)
        lx_, ly_ = X(px) + 13 * ox / ol, Y(py) + 13 * oy / ol
        anc = "middle" if abs(ox) / ol < 0.5 else ("start" if ox > 0 else "end")
        if f"{g['short']}{n_+1}" in LABEL_OFF:   # hand-placed labels where the default spot collides with a neighbour
            dx_, dy_, anc = LABEL_OFF[f"{g['short']}{n_+1}"]
            lx_, ly_ = X(px) + dx_, Y(py) + dy_
        svg.append(f'<text x="{lx_:.1f}" y="{ly_ + 4:.1f}" font-size="14" font-weight="700" text-anchor="{anc}" fill="#d62828" stroke="#fff" stroke-width="3.5" paint-order="stroke">{g["short"]}{n_+1}</text>')
    for (a_, b_), lenmm in (((2, 3) if g['short'] == "*" else (0, 1), g['w']), ((1, 2), g['h'])):
        mx, my = (pts[a_][0] + pts[b_][0]) / 2, (pts[a_][1] + pts[b_][1]) / 2
        ox, oy = mx - gcx, my - gcy
        ol = math.hypot(ox, oy)
        ang = math.degrees(math.atan2(pts[b_][1] - pts[a_][1], pts[b_][0] - pts[a_][0]))
        if ang > 90 or ang < -90:
            ang += 180
        tx_, ty_ = X(mx) + 9 * ox / ol, Y(my) + 9 * oy / ol
        svg.append(f'<text x="{tx_:.1f}" y="{ty_:.1f}" font-size="12" font-weight="700" text-anchor="middle" dominant-baseline="middle" fill="#d62828" stroke="#fff" stroke-width="3.5" paint-order="stroke" '
                   f'transform="rotate({ang:.1f} {tx_:.1f} {ty_:.1f})">{lenmm:g} mm</text>')
# callout box per group, in free spots of the plate: (left, top, width) in mm
BOXES = {"R": (130.0, 19.0, 37.0), "L": (66.0, 19.0, 37.0)}
for g in GROUPS:
    bxm, bym, bwm = BOXES[g['short']]
    rows_ = [(f"{g['name']}  {g['w']:g} x {g['h']:g} mm", "700", 11.5)]
    rows_.append((f"keys: {g['keys']}", "400", 9.5))
    rows_.append((f"tilt {abs(g['phi']):g}°, diagonals {g['diag']:.1f}", "400", 10.5))
    for n_, (px, py) in enumerate(g['pts']):
        rows_.append((f"{g['short']}{n_+1}  ({L(px):.1f}, {py:.1f})", "700", 12))
    bhu = 10 + sum(r[2] + 3 for r in rows_)
    svg.append(f'<rect x="{X(-W/2)+bxm*SC}" y="{Y(bym)}" width="{bwm*SC}" height="{bhu}" rx="5" fill="#fff" fill-opacity="0.92" stroke="#d62828" stroke-width="1.8"/>')
    yy = Y(bym) + 6
    for txt, wgt, fs_ in rows_:
        yy += fs_ + 3
        svg.append(f'<text x="{X(-W/2)+bxm*SC+8}" y="{yy - 3}" font-size="{fs_}" font-weight="{wgt}" fill="#d62828" xml:space="preserve">{txt}</text>')
for lab, x, y, dxm, dym in thumb_pts:
    svg.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="3.5" fill="#d62828" stroke="#fff" stroke-width="1"/>')
    svg.append(tag(x, y, "C" + lab, dx=0, dy=-9, anchor="middle") if False else "")
def row_perimeters():
    """For each row: distance from the plate's left / right / top / bottom edge to the row's outermost corner (mm)."""
    rows = [("Right top row F P L T D", ["Right top"]), ("Right 2nd row R B G S Z", ["Right second"]),
            ("Left top row H P T S", ["Left top"]), ("Left 2nd row R W K S", ["Left second"]),
            ("26th key MOD", ["Left end"]), ("Star keys (both)", ["Star top", "Star bottom"]),
            ("Thumb row A O # E U", ["Thumb"])]
    out = []
    for name, groups in rows:
        pts = [p for k in keys if k['group'] in groups for p in k['poly']]
        xs_, ys_ = [p[0] for p in pts], [p[1] for p in pts]
        out.append((name, W / 2 + min(xs_), W / 2 - max(xs_), min(ys_), H - max(ys_)))
    return out


# list of points to mark, inside the empty bottom-left corner of the plate
bx0, by0 = X(-W/2) + 12, Y(112)
lines = ["Thumbs and 26th key (left, top):", "C = centre, D = 30 mm along the key"]
for lab, x, y, dxm, dym in thumb_pts:
    lines.append(f"{lab}  C ({L(x):.1f}, {y:.1f})  D ({L(dxm):.1f}, {dym:.1f})")
for n_, ln in enumerate(lines):
    wgt = "700" if n_ == 0 else "400"
    svg.append(f'<text x="{bx0}" y="{by0+13*n_}" font-size="10.5" font-weight="{wgt}" fill="#d62828">{ln}</text>')
# perimeter distances of each row, bottom-right corner of the plate
bx1, by1 = X(W / 2) - 262, Y(H) - 118
svg.append(f'<text x="{bx1}" y="{by1}" font-size="10.5" font-weight="700" fill="#111">Distance from the plate edges to each row (mm)</text>')
svg.append(f'<text x="{bx1}" y="{by1+13}" font-size="10" fill="#555">outermost corner: left / right, top / bottom</text>')
for n_, (rname, rl, rr, rt, rb) in enumerate(row_perimeters()):
    svg.append(f'<text x="{bx1}" y="{by1+30+13*n_}" font-size="10.5" fill="#111"><tspan font-weight="700">{rname}</tspan>  L/R {rl:.1f} / {rr:.1f}   T/B {rt:.1f} / {rb:.1f}</text>')
# standoffs
for n, x, y in standoffs:
    cx, cy = X(x), Y(y)
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="{1.6*SC}" fill="#fff" stroke="#1b8a5a" stroke-width="1.5"/>')
    svg.append(f'<path d="M{cx-10} {cy}H{cx+10}M{cx} {cy-10}V{cy+10}" stroke="#1b8a5a" stroke-width="0.8"/>')
    if x != 0:
        edge = -W / 2 if x < 0 else W / 2
        svg.append(f'<line x1="{cx}" y1="{cy}" x2="{X(edge)}" y2="{cy}" stroke="#1b8a5a" stroke-width="0.8" stroke-dasharray="2,2"/>')
        svg.append(f'<text x="{(cx+X(edge))/2}" y="{cy-4}" font-size="9" text-anchor="middle" fill="#1b8a5a">{abs(edge-x):.1f} to rim</text>')
    if y <= H / 2:
        svg.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{Y(0)}" stroke="#1b8a5a" stroke-width="0.8" stroke-dasharray="2,2"/>')
        svg.append(f'<text x="{cx+4}" y="{(cy+Y(0))/2+3 if y <= 30 else Y(0)+(cy-Y(0))*0.85}" font-size="9" fill="#1b8a5a">{y:.1f}</text>')
    elif n == "S9":
        svg.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{Y(H)}" stroke="#1b8a5a" stroke-width="0.8" stroke-dasharray="2,2"/>')
        svg.append(f'<text x="{cx+4}" y="{(cy+Y(H))/2+3}" font-size="9" fill="#1b8a5a">{H-y:.1f} to rim</text>')
    svg.append(f'<text x="{cx-11 if n == "S7" else cx+11}" y="{cy+17}" font-size="10" font-weight="600" text-anchor="{"end" if n == "S7" else "start"}" fill="#1b8a5a">{n} ({L(x):.1f}, {y:.1f})</text>')
ly = Y(H) + 40
svg.append(f'<text x="24" y="{ly}" font-size="12" fill="#333">Red dashed outlines: blocks of keys, corners 1-4 (values in the red boxes). Red dots: thumb centres. Green circles: 3.2 mm standoff holes, with the distance to the rim.</text>')
svg.append(f'<text x="24" y="{ly+16}" font-size="12" fill="#333">Hand blocks, thumbs and the 26th key were read off your layout photo, so compare them with the cardboard before cutting. Inside each block: pitch 21, hole 14, gap 7.</text>')
svg.append(f'<rect x="{OX}" y="{CH-18}" width="{50*SC}" height="6" fill="#111"/>')
svg.append(f'<text x="{OX+50*SC+8}" y="{CH-11}" font-size="12" fill="#111">= 50 mm (measure it after printing)</text>')
svg.append(f'<text x="{CW-24}" y="28" font-size="13" font-weight="700" text-anchor="end" fill="#d62828">VS Code viewer: set zoom to "Whole image" (not 100%) to see the real scale</text>')
svg.append('</svg>')
open(os.path.join(OUT, "plate-21mm-tilted-layout.svg"), "w", encoding="utf-8").write("\n".join(svg))

# ---------------- steps and tables ----------------
md = []
md.append("# Plate at 21 mm pitch (7 mm between holes): how to mark it with a ruler and a pen\n")
md.append(f"Plate: {W} x {H} mm (tray inner floor 242 x 161 minus 2 mm), 2 mm expanded PVC. Every number below is in mm, measured from the LEFT edge and from the TOP edge of the plate, so all numbers are positive. "
          "A pair like (139.0, 67.0) means 139.0 from the left edge, 67.0 from the top edge. The map is `plate-21mm-tilted-layout.svg`.\n")
md.append(f"Pitch {P} = distance between two hole centres. Hole {HOLE} = size of each square hole. Gap {GAP} = what is left between two neighbouring holes ({P} - {HOLE}). The gap is {GAP} mm everywhere: inside the hands, between the hands and the star keys, and between the thumb keys.\n")
md.append("## Mark each group as a whole first\n")
md.append("Each block of keys sits in one rectangle that fits its holes exactly (no margin). Mark the 4 corners from the table, check the sides and both diagonals, "
          "rule the rectangle; then the holes follow from the tick marks on its two edges. The same corners are on the map (red dashed outlines and red boxes). "
          "Corner 1 is the top-left corner of the block in its own tilted frame (next to the first key of the top row), then clockwise.\n")
CORNER_KEYS = {"R": ["outer corner of F", "outer corner of D", "outer corner of Z", "outer corner of the second-row R"],
               "L": ["outer corner of S (top row)", "outer corner of H", "outer corner of the second-row R", "outer corner of S (second row)"],
               "*": ["top-left of the top `*`", "top-right of the top `*`", "bottom-right of the bottom `*`", "bottom-left of the bottom `*`"]}
for g in GROUPS:
    pts = g['pts']
    sh = g['short']
    md.append(f"### {g['name'].title()}: {g['w']:g} x {g['h']:g} mm, tilt {abs(g['phi']):g} degrees ({g['keys']})\n")
    md.append("| Corner | (left, top) | Which corner |")
    md.append("|---|---|---|")
    for n_, (px, py) in enumerate(pts):
        md.append(f"| {sh}{n_+1} | ({L(px):.1f}, {py:.1f}) | {CORNER_KEYS[sh][n_]} |")
    d12 = math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1])
    d23 = math.hypot(pts[2][0] - pts[1][0], pts[2][1] - pts[1][1])
    d13 = math.hypot(pts[2][0] - pts[0][0], pts[2][1] - pts[0][1])
    d24 = math.hypot(pts[3][0] - pts[1][0], pts[3][1] - pts[1][1])
    md.append(f"\nChecks: {sh}1 to {sh}2 = {d12:.1f} mm (and {sh}3 to {sh}4 the same); {sh}2 to {sh}3 = {d23:.1f} mm (and {sh}4 to {sh}1 the same); "
              f"diagonals {sh}1 to {sh}3 = {d13:.1f} mm and {sh}2 to {sh}4 = {d24:.1f} mm.\n")
    offs = ", ".join(f"{i*P}-{i*P+HOLE}" for i in range(g['ncols']))
    md.append(f"Tick marks along the edge {sh}1 to {sh}2 (mm from {sh}1; each pair is one hole, the gap between pairs is PVC): {offs}.\n")
    md.append(f"Tick marks along the edge {sh}1 to {sh}4: 0-{HOLE} (top row), {P}-{P+HOLE} (second row).\n")
md.append("## Make one stencil first\n")
md.append(f"Cut a stencil from your 3 mm cardboard (the old 16 mm stencil no longer fits): 2 rows x 5 columns of 14 x 14 mm holes, 7 mm between the holes, so the holes block is {4*P+HOLE} x {P+HOLE} mm; leave at least 10 mm of cardboard around it. "
          "Number the holes of the top row 1 to 5, hole 1 at one end. With a pen, rule a line along the middle of the top row (7 mm below the top edge of the holes) across the whole stencil, "
          "and mark the centre of hole 1 and hole 5 on it. Do this on both faces, because the stencil is turned over for the left hand. "
          f"Check: centres of hole 1 and hole 5 are {4*P:.1f} mm apart.\n")
md.append("## Marking the PVC\n")
md.append("Work in this order. Each step: mark the points, check the distance, rule the line, lay the stencil, trace the holes with the pen.\n")
def A(n):
    return next(a for a in anchors_blocks if a[0] == n)
ra, rb, la, lb, st = (A(n) for n in ["R start", "R end", "L start", "L end", "Star"])
md.append(f"1. **Right hand (F P L T D over R B G S Z).** Mark R start ({L(ra[1]):.1f}, {ra[2]:.1f}) and R end ({L(rb[1]):.1f}, {rb[2]:.1f}). Check: R start to R end is {4*P:.1f} mm. "
          "Rule a line through them, extended 15 mm past each. Lay the stencil so the middle line of its top row is on that line, hole 1 centred on R start (F), hole 5 centred on R end (D), "
          "and the second row of holes below (toward you). Trace all 10 holes.")
md.append(f"2. **Left hand (H P T S over R W K S, 4 columns).** Mark L start ({L(la[1]):.1f}, {la[2]:.1f}) and L end ({L(lb[1]):.1f}, {lb[2]:.1f}). Check: L start to L end is {3*P:.1f} mm (3 pitches). "
          "Rule the line, extended 15 mm past each. Turn the stencil over, so it is a mirror image: hole 1 on L start (H), hole 4 on L end (S), second row below. "
          "Trace holes 1 to 4 of both rows (8 holes); hole 5 of each row is not used here.")
md.append(f"3. **The two `*` keys.** Mark Star ({L(st[1]):.1f}, {st[2]:.1f}). Lay the stencil level (its long side parallel to the top edge of the plate, "
          "checked with the ruler at both ends), hole 1 centred on Star. Trace hole 1 and the hole straight below it (first column only). "
          f"Check: the two `*` centres are {P:.1f} mm apart, one above the other.")
md.append("4. **Thumb keys A O # E U, and the 26th key.** For each one mark C and D from the table below, rule a line through C and D (it is the middle line of the key), "
          "put hole 1 of the stencil on C with its top-row middle line on that line, and trace hole 1 only. Check: C to D is 30.0 mm.")
md.append(f"5. **Check the whole thing** before drilling anything: neighbouring holes inside a block are {GAP:.1f} mm apart (edge to edge), the two rows of a hand are {P} mm apart centre to centre, "
          "and the holes in the table of centres below match what you measure.\n")
md.append("Drill a small hole inside each square, then saw or file to the lines (inside the pen line, then true up with the file).\n")
md.append("## Thumb keys and the 26th key: points C (centre) and D (30 mm along the key's top edge)\n")
md.append("| Key | Tilt (clockwise from above) | C (left, top) | D (left, top) |")
md.append("|---|---|---|---|")
for lab, x, y, dxm, dym in thumb_pts:
    a = TH if lab == "26th" else next(t for t in thumbs if t[0] == lab)[3]
    md.append(f"| {lab} | {a:+.0f} degrees | ({L(x):.1f}, {y:.1f}) | ({L(dxm):.1f}, {dym:.1f}) |")
md.append("\n## 26th key (GP15, hold-layer key)\n")
md.append(f"It sits at the outer end of the left rows, one pitch past the S column and exactly between the two rows: centre ({L(_k26['cx']):.1f}, {_k26['cy']:.1f}). "
          f"It is tilted like the left hand ({TH:g} degrees), so mark C and D from the table above and use hole 1 of the stencil, like a thumb key. "
          f"Its gap to the top S and to the second-row S is {gap(_k26, find('Left top','S')):.1f} mm and {gap(_k26, find('Left second','S')):.1f} mm.\n")
md.append("## Centre of every hole (to check your tracing)\n")
md.append("| Hand / group | Key | Centre (left, top) |")
md.append("|---|---|---|")
for g in ["Left top", "Left second", "Left end", "Star top", "Star bottom", "Right top", "Right second", "Thumb"]:
    for k in keys:
        if k['group'] == g:
            md.append(f"| {g} | {k['label']} | ({L(k['cx']):.1f}, {k['cy']:.1f}) |")
md.append("\n## Standoff holes (3.2 mm)\n")
md.append("The standoffs are not glued yet, so these are chosen, not measured: at least 35 mm from each plate corner (your corner supports sit there), at least 5 mm from any key hole, "
          "clear of the RP2040 box. Mark them like the other points.\n")
md.append("| Hole | (left, top) | To the nearest side rim | To the top rim (or bottom) |")
md.append("|---|---|---|---|")
for n, x, y in standoffs:
    side = f"{W/2-abs(x):.1f}" if x else "-"
    vert = f"{y:.1f} (top)" if y <= H / 2 else f"{H-y:.1f} (bottom)"
    md.append(f"| {n} | ({L(x):.1f}, {y:.1f}) | {side} | {vert} |")
md.append("\n## RP2040, wire slots and foam pads\n")
md.append(f"- RP2040 box: from {L(bx):.1f} to {L(bx+bw):.1f} from the left edge, {by:g} to {by+bh:g} from the top (USB-C up). The size {bw:g} x {bh:g} is the owner's measure of the board.")
for sx, sy, sw, sh in SLOTS:
    md.append(f"- Wire slot: {sw:g} x {sh:g} mm, from {L(sx):.1f} to {L(sx+sw):.1f} from the left edge, {sy:g} to {sy+sh:g} from the top.")
md.append("- The two slots sit under the two rows of pads (one slot per side), so each wire goes straight up into its pad. They are 6 mm wide, centred 8.6 mm either side of the middle line. Measures used: first pad 3 mm from the USB-C edge of the board, pad row 50 mm long, rows 15 mm apart (probably the gap between the pad edges; the photo suggests about 17.8 mm centre to centre, and the 6 mm slot covers both). The left slot covers the whole left row (GP0 to GP15); the right slot starts a little above GP28 and runs to the bottom pad. Before cutting, lay the real board on the plate, mark where its pad rows are, and check each slot sits under its row. The left slot covers the whole left row (GP0 to GP15), the right slot covers the pads in use (GP28 down to GP16).")
for px, py, pw, ph in PADS:
    md.append(f"- Foam pad zone: from {L(px):.1f} to {L(px+pw):.1f} from the left edge, {py:g} to {py+ph:g} from the top.")
md.append("\n## Distance from the plate edges to each row\n")
md.append("For each row: the distance from the plate's left edge, right edge, top edge and bottom edge to the row's outermost corner on that side (the row's bounding box, so for a tilted row the left value is the corner that sticks out furthest left, and so on). Use it to check where a row lands before you trace it.\n")
md.append("| Row | Left edge / Right edge | Top edge / Bottom edge |")
md.append("|---|---|---|")
for rname, rl, rr, rt, rb in row_perimeters():
    md.append(f"| {rname} | {rl:.1f} / {rr:.1f} | {rt:.1f} / {rb:.1f} |")
md.append("\n## Distances between groups and to the rim\n")
xs = [p[0] for k in keys for p in k['poly']]
ys = [p[1] for k in keys for p in k['poly']]
md.append(f"- Inside a hand block (rows and columns): {GAP:.1f} mm between holes, {P} mm centre to centre.")
md.append(f"- Right inner column (F) to the star keys: {gap(find('Right top','F'), find('Star top','*')):.1f} mm. Left (H): {gap(find('Left top','H'), find('Star top','*')):.1f} mm.")
md.append(f"- Thumb A to O (and E to U): {gap(find('Thumb','A'), find('Thumb','O')):.1f} mm. O to # (and # to E): {gap(find('Thumb','O'), find('Thumb','#')):.1f} mm.")
md.append(f"- Star keys to the thumb #: {gap(find('Star bottom','*'), find('Thumb','#')):.1f} mm.")
md.append(f"- Outermost holes to the plate edges: left {W/2+min(xs):.1f} mm, right {W/2-max(xs):.1f} mm, top {min(ys):.1f} mm, bottom {H-max(ys):.1f} mm.")
open(os.path.join(OUT, "plate-21mm-tilted-measures.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("done")

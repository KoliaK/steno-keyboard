"""Regenerates the plate templates diagrams/outdated/plate-tray-25x15.svg and diagrams/outdated/plate-tray-28x11.svg.
Usage: python make_plates.py <output folder>
To change the row pitch, edit the y_rows values and plate heights in the two build(...) calls at the bottom.
"""
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

PITCH = 19
BAY = 14
TAB_W = 5
X0 = 10  # left margin of the key block inside the plate
ROW1 = list("STPH*FPLTD")
ROW2 = list("SKWR*RBGSZ")
ROW3 = list("AO#EU")

STYLE = """
  <style>
    .plate-outline { fill: none; stroke: #000000; stroke-width: 0.45; }
    .cut-slot      { fill: none; stroke: #d62828; stroke-width: 0.35; }
    .divider-zone  { fill: #cceeff; fill-opacity: 0.65; stroke: #0077b6; stroke-width: 0.25; stroke-dasharray: 1.5,1; }
    .rp2040-box    { fill: none; stroke: #555555; stroke-width: 0.3; stroke-dasharray: 2,1.5; }
    .pad-zone      { fill: #ffd9a8; fill-opacity: 0.8; stroke: #e07b00; stroke-width: 0.25; stroke-dasharray: 1,0.8; }
    .tray-outline  { fill: none; stroke: #999999; stroke-width: 0.3; stroke-dasharray: 4,2; }
    .drill-hole    { fill: none; stroke: #1b8a5a; stroke-width: 0.3; }
    .crosshair     { stroke: #1b8a5a; stroke-width: 0.2; }
    .key-label     { font-family: Arial, sans-serif; font-size: 4.5px; font-weight: bold; fill: #333333; text-anchor: middle; dominant-baseline: central; }
    .note-text     { font-family: Arial, sans-serif; font-size: 3.2px; fill: #444444; }
    .small-text    { font-family: Arial, sans-serif; font-size: 2.6px; fill: #666666; }
    .ruler-line    { stroke: #000000; stroke-width: 0.35; }
  </style>
"""


def rect(cls, x, y, w, h, extra=""):
    return f'<rect class="{cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" {extra}/>'


def hole(x, y):
    return (
        f'<circle class="drill-hole" cx="{x:g}" cy="{y:g}" r="1.6"/>'
        f'<line class="crosshair" x1="{x - 2.5:g}" y1="{y:g}" x2="{x + 2.5:g}" y2="{y:g}"/>'
        f'<line class="crosshair" x1="{x:g}" y1="{y - 2.5:g}" x2="{x:g}" y2="{y + 2.5:g}"/>'
    )


def build(name, tray_name, plate_w, plate_h, y_rows, board, holes, tray, tx, ty, notes, layout_note):
    y1, y2, y3 = y_rows
    bx, by = board
    parts = []
    parts.append('<?xml version="1.0" encoding="UTF-8"?>')
    parts.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 297 210">'
    )
    parts.append(f"<title>{name}</title>")
    parts.append(STYLE)
    parts.append(
        f'<text x="10" y="8" class="note-text" font-weight="bold">{name}</text>'
    )

    # tray outline (reference only), centred on the plate
    tw, th = tray
    ox, oy = (tw - plate_w) / 2, (th - plate_h) / 2
    parts.append(rect("tray-outline", tx - ox, ty - oy, tw, th, 'rx="6" ry="6"'))
    parts.append(
        f'<text x="{tx - ox + 3:g}" y="{ty - oy - 2:g}" class="small-text">'
        f"{tray_name} outer {tw:g} x {th:g} mm (reference only; inner floor size not in the listing)</text>"
    )

    parts.append(f'<g transform="translate({tx:g}, {ty:g})">')
    parts.append(rect("plate-outline", 0, 0, plate_w, plate_h, 'rx="3" ry="3"'))

    # RP2040 box, wire slot, foam pad zones
    parts.append(rect("rp2040-box", bx, by, 53.5, 23))
    parts.append(
        f'<text x="{bx + 26.75:g}" y="{by - 1.5:g}" class="small-text" text-anchor="middle">'
        "RP2040 16MB, USB-C to the right</text>"
    )
    parts.append(rect("cut-slot", bx + 6.5, by + 8.5, 36, 6))
    parts.append(
        f'<text x="{bx + 24.5:g}" y="{by + 12.4:g}" class="small-text" text-anchor="middle">WIRE SLOT 36x6</text>'
    )
    parts.append(rect("pad-zone", bx + 0.5, by + 5.5, 5, 12))
    parts.append(rect("pad-zone", bx + 44, by + 5.5, 9, 12))

    # slots
    parts.append(rect("cut-slot", X0, y1, 185, BAY))
    parts.append(rect("cut-slot", X0, y2, 185, BAY))
    parts.append(rect("cut-slot", X0 + 38, y3, 90, BAY))

    # divider tabs (22)
    for k in range(9):
        x = X0 + BAY + PITCH * k
        parts.append(rect("divider-zone", x, y1, TAB_W, BAY))
        parts.append(rect("divider-zone", x, y2, TAB_W, BAY))
    for k in range(4):
        parts.append(rect("divider-zone", X0 + 38 + BAY + PITCH * k, y3, TAB_W, BAY))

    # key labels
    for i, ch in enumerate(ROW1):
        parts.append(f'<text class="key-label" x="{X0 + 7 + PITCH * i:g}" y="{y1 + 7:g}">{ch}</text>')
    for i, ch in enumerate(ROW2):
        parts.append(f'<text class="key-label" x="{X0 + 7 + PITCH * i:g}" y="{y2 + 7:g}">{ch}</text>')
    for i, ch in enumerate(ROW3):
        parts.append(f'<text class="key-label" x="{X0 + 38 + 7 + PITCH * i:g}" y="{y3 + 7:g}">{ch}</text>')

    # mounting holes
    for (hx, hy) in holes:
        parts.append(hole(hx, hy))

    # dimension notes
    parts.append(
        f'<text x="{plate_w / 2:g}" y="{plate_h + 5:g}" class="small-text" text-anchor="middle">'
        f"plate {plate_w:g} x {plate_h:g} mm, 2 mm expanded PVC</text>"
    )
    parts.append("</g>")

    # notes under the tray outline
    ny = ty - oy + th + 8
    parts.append(f'<text x="10" y="{ny:g}" class="note-text" font-weight="bold">{layout_note}</text>')
    for i, line in enumerate(notes):
        parts.append(f'<text x="10" y="{ny + 5 * (i + 1):g}" class="note-text">{line}</text>')

    # ruler
    parts.append('<g transform="translate(15, 198)">')
    parts.append('<line class="ruler-line" x1="0" y1="0" x2="100" y2="0"/>')
    for m in range(0, 101, 10):
        h = 3 if m % 50 == 0 else 2
        parts.append(f'<line class="ruler-line" x1="{m}" y1="{-h}" x2="{m}" y2="{h}"/>')
    parts.append('<text x="0" y="7" class="note-text">0 mm</text>')
    parts.append('<text x="46" y="7" class="note-text">50 mm</text>')
    parts.append('<text x="93" y="7" class="note-text">100 mm</text>')
    parts.append(
        '<text x="108" y="1" class="note-text" font-weight="bold">&#9668; CHECK WITH RULER BEFORE CUTTING (PRINT AT 100%)</text>'
    )
    parts.append("</g>")
    parts.append("</svg>")

    path = os.path.join(OUT, name + ".svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n")
    print(path)


common_notes = [
    "Cut: plate outline, 3 slots (red), 22 tabs 5 x 14 mm (blue), 8 holes dia 3.2 (green), wire slot 36 x 6.",
    "Same key geometry as the 240 x 135 template: 19 mm pitch, 14 mm bays, thumb row 22 mm below row 2.",
    "Hole centres sit 5-6 mm from the plate edge, at least 3 mm from any slot. Standoffs: 10 mm M3, screws M3x6.",
    "Orange = foam pad zones under the RP2040 (about 5 x 12 mm left, 9 x 12 mm right), clear of the wire slot. Stack two pads if wires bind.",
]

# Plate for the 25 x 15 cm tray: RP2040 stays above the keys.
build(
    name="plate-tray-25x15",
    tray_name="Tray 25 x 15 cm",
    plate_w=205,
    plate_h=108,
    y_rows=(41, 60, 82),
    board=(151.5, 8),
    holes=[(6, 6), (102.5, 6), (143, 6), (5, 57.5), (200, 57.5), (6, 102), (102.5, 102), (199, 102)],
    tray=(250, 150),
    tx=46,
    ty=35,
    notes=common_notes,
    layout_note="Plate for the 25 x 15 cm tray: 205 x 108 mm, RP2040 above the keys.",
)

# Plate for the 28 x 11 cm tray: RP2040 moves beside the thumb row.
build(
    name="plate-tray-28x11",
    tray_name="Tray 28 x 11 cm",
    plate_w=205,
    plate_h=80,
    y_rows=(10, 29, 51),
    board=(151.5, 47),
    holes=[(6, 5), (102.5, 5), (199, 5), (5, 26.5), (200, 26.5), (6, 74), (102.5, 74), (199, 75)],
    tray=(280, 110),
    tx=46,
    ty=40,
    notes=common_notes,
    layout_note="Plate for the 28 x 11 cm tray: 205 x 80 mm, RP2040 beside the thumb row.",
)

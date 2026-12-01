# Plate with straight rows, 21 mm pitch (7 mm between holes): how to mark it with a ruler and a pen

Plate: 240 x 159 mm (tray inner floor 242 x 161 minus 2 mm), 2 mm expanded PVC. Every number is in mm, measured from the LEFT edge and from the TOP edge of the plate. The map is `plate-21mm-rows-layout.svg` (real scale, A4 landscape).

Layout = the Typey Type "Inner thumbers" diagram: 10 columns x 2 rows (`S T P H * F P L T D` over `S K W R * R B G S Z`), thumb row `A O # E U` under columns 3 to 7, and the 26th key (MOD) in the thumb row under the S column. Pitch 21 = distance between hole centres, hole 14, PVC between holes 7. The two `*` keys are one column, stacked. Everything is axis-aligned: no tilted lines.

## Rows: where each row sits (from the top edge)

| Row | Holes (top edge to bottom edge) | Centre line |
|---|---|---|
| Row 1 | 69.0 to 83.0 | 76.0 |
| Row 2 | 90.0 to 104.0 | 97.0 |
| Thumb row | 111.0 to 125.0 | 118.0 |

## Columns: where each column sits (from the left edge)

| Column | Keys | Holes (left edge to right edge) | Centre line |
|---|---|---|---|
| 1 | S over S, MOD | 18.5 to 32.5 | 25.5 |
| 2 | T over K | 39.5 to 53.5 | 46.5 |
| 3 | P over W, thumb A | 60.5 to 74.5 | 67.5 |
| 4 | H over R, thumb O | 81.5 to 95.5 | 88.5 |
| 5 | * over *, thumb # | 102.5 to 116.5 | 109.5 |
| 6 | F over R, thumb E | 123.5 to 137.5 | 130.5 |
| 7 | P over B, thumb U | 144.5 to 158.5 | 151.5 |
| 8 | L over G | 165.5 to 179.5 | 172.5 |
| 9 | T over S | 186.5 to 200.5 | 193.5 |
| 10 | D over Z | 207.5 to 221.5 | 214.5 |

## Distance from the plate edges to each row

| Row | Top edge | Bottom edge | Left edge | Right edge |
|---|---|---|---|---|
| Row 1 | 69.0 | 76.0 | 18.5 | 18.5 |
| Row 2 | 90.0 | 55.0 | 18.5 | 18.5 |
| Thumb row | 111.0 | 34.0 | 18.5 | 81.5 |

(Top = from the plate's top edge to the top edge of the holes in that row, and so on. The thumb row's right value is measured to the last thumb key, U.)

## Marking steps

1. **Rows.** With a long ruler and a set square (or the plate's top edge as the guide), rule 6 horizontal lines across, from 18.5 to 221.5 from the left edge: at 69.0 and 83.0 (row 1), 90.0 and 104.0 (row 2), 111.0 and 125.0 (thumb row, only needed from 18.5 to 32.5 for MOD and from 60.5 to 158.5 for the thumbs). Check: lines of the same row are 14.0 apart, the next row starts 7.0 below.
2. **Columns.** Rule vertical lines at every hole edge from the table (20 lines) across rows 1 and 2, i.e. from 69.0 to 104.0; for the thumb row only columns 1 (MOD) and 3 to 7 continue down to 125.0. Check: each column is 14.0 wide, the next starts 7.0 to the right, and the whole block is 203 mm wide.
3. **Holes.** The squares where the row lines and column lines cross are the holes: rows 1 and 2 in all 10 columns, thumbs in columns 3 to 7, MOD in column 1. Total 26. Drill a small hole inside each square, then saw or file to the lines.
4. **Faster, with a stencil:** cut a cardboard strip with one row of 10 holes (14 mm, 7 mm between, 203 mm long) and trace it three times (rows 1, 2 and the thumb row, using only the holes you need).
5. **Check** before drilling: diagonal of one hole 19.8 mm; any two neighbouring holes 7.0 mm apart; rows 21.0 apart centre to centre; columns 21.0 apart.

## Centre of every hole (to check your tracing)

| Group | Key | Centre (left, top) |
|---|---|---|
| Left top | S | (25.5, 76.0) |
| Left top | T | (46.5, 76.0) |
| Left top | P | (67.5, 76.0) |
| Left top | H | (88.5, 76.0) |
| Left second | S | (25.5, 97.0) |
| Left second | K | (46.5, 97.0) |
| Left second | W | (67.5, 97.0) |
| Left second | R | (88.5, 97.0) |
| Star top | * | (109.5, 76.0) |
| Star bottom | * | (109.5, 97.0) |
| Right top | F | (130.5, 76.0) |
| Right top | P | (151.5, 76.0) |
| Right top | L | (172.5, 76.0) |
| Right top | T | (193.5, 76.0) |
| Right top | D | (214.5, 76.0) |
| Right second | R | (130.5, 97.0) |
| Right second | B | (151.5, 97.0) |
| Right second | G | (172.5, 97.0) |
| Right second | S | (193.5, 97.0) |
| Right second | Z | (214.5, 97.0) |
| Thumb | A | (67.5, 118.0) |
| Thumb | O | (88.5, 118.0) |
| Thumb | # | (109.5, 118.0) |
| Thumb | E | (130.5, 118.0) |
| Thumb | U | (151.5, 118.0) |
| MOD (26th, GP15) | MOD | (25.5, 118.0) |

## Standoff holes (3.2 mm)

The standoffs are not glued yet, so these are chosen, not measured: at least 35 mm from each plate corner (your corner supports sit there), at least 5 mm from any key hole, clear of the RP2040 box. Mark them like the other points.

| Hole | (left, top) | To the nearest side rim | To the top or bottom rim | Nearest key hole |
|---|---|---|---|---|
| S1 | (45.0, 12.0) | 45.0 | 12.0 (top) | 57.0 |
| S2 | (82.0, 12.0) | 82.0 | 12.0 (top) | 57.0 |
| S3 | (158.0, 12.0) | 82.0 | 12.0 (top) | 57.0 |
| S4 | (195.0, 12.0) | 45.0 | 12.0 (top) | 57.0 |
| S5 | (28.0, 135.0) | 28.0 | 24.0 (bottom) | 10.0 |
| S6 | (212.0, 135.0) | 28.0 | 24.0 (bottom) | 31.0 |
| S7 | (70.0, 142.0) | 70.0 | 17.0 (bottom) | 17.0 |
| S8 | (170.0, 142.0) | 70.0 | 17.0 (bottom) | 20.5 |
| S9 | (120.0, 147.0) | 120.0 | 12.0 (bottom) | 22.3 |

## RP2040, wire slots and foam pads

- RP2040 box: from 108.5 to 131.5 from the left edge, 1 to 54.5 from the top (USB-C up), centred on the plate (120 mm from the left edge), which puts it above the gap between the star column and F. The size 23 x 53.5 is the owner's measure of the board. Row 1 starts 69.0 from the top, 14.5 below the board.
- Wire slot: 6 x 51.4 mm, from 108.4 to 114.4 from the left edge, 2.6 to 54 from the top.
- Wire slot: 6 x 39.5 mm, from 125.6 to 131.6 from the left edge, 14.5 to 54 from the top.
- The two slots sit under the two rows of pads (one slot per side), so each wire goes straight up into its pad. They are 6 mm wide, centred 8.6 mm either side of the middle line of the board. Before cutting, lay the real board on the plate, mark where its pad rows are, and check each slot sits under its row. The left slot covers the whole left row (GP0 to GP15), the right slot covers the pads in use (GP28 down to GP16).
- Foam pad zone: from 115.0 to 125.0 from the left edge, 2 to 7 from the top.
- Foam pad zone: from 115.0 to 125.0 from the left edge, 48 to 53.5 from the top.

# Plate at 16 mm pitch: how to mark it with a ruler and a pen

Plate: 240 x 159 mm (tray inner floor 242 x 161 minus 2 mm), 2 mm expanded PVC. Every number below is in mm, measured from the LEFT edge and from the TOP edge of the plate, so all numbers are positive. A pair like (139.0, 67.0) means 139.0 from the left edge, 67.0 from the top edge. The map is `plate-16mm-final-layout.svg`.

Pitch 16 = distance between two hole centres. Hole 14 = size of each square hole. Gap 2 = what is left between two neighbouring holes (16 - 14).

## Make one stencil first

Cut a stencil from your 3 mm cardboard (you already made one like it for the spacing test): 2 rows x 5 columns of 14 x 14 mm holes, 2 mm between the holes, so the holes block is 78 x 30 mm; leave at least 10 mm of cardboard around it. Number the holes of the top row 1 to 5, hole 1 at one end. With a pen, rule a line along the middle of the top row (7 mm below the top edge of the holes) across the whole stencil, and mark the centre of hole 1 and hole 5 on it. Do this on both faces, because the stencil is turned over for the left hand. Check: centres of hole 1 and hole 5 are 64.0 mm apart.

## Marking the PVC

Work in this order. Each step: mark the points, check the distance, rule the line, lay the stencil, trace the holes with the pen.

1. **Right hand (F P L T D over R B G S Z).** Mark R start (139.0, 67.0) and R end (195.5, 37.0). Check: R start to R end is 64.0 mm. Rule a line through them, extended 15 mm past each. Lay the stencil so the middle line of its top row is on that line, hole 1 centred on R start (F), hole 5 centred on R end (D), and the second row of holes below (toward you). Trace all 10 holes.
2. **Left hand (H P T S over R W K S, 4 columns).** Mark L start (101.0, 67.0) and L end (58.6, 44.5). Check: L start to L end is 48.0 mm (3 pitches). Rule the line, extended 15 mm past each. Turn the stencil over, so it is a mirror image: hole 1 on L start (H), hole 4 on L end (S), second row below. Trace holes 1 to 4 of both rows (8 holes); hole 5 of each row is not used here.
3. **The two `*` keys.** Mark Star (120.0, 70.0). Lay the stencil level (its long side parallel to the top edge of the plate, checked with the ruler at both ends), hole 1 centred on Star. Trace hole 1 and the hole straight below it (first column only). Check: the two `*` centres are 16.0 mm apart, one above the other.
4. **Thumb keys A O # E U, and the 26th key.** For each one mark C and D from the table below, rule a line through C and D (it is the middle line of the key), put hole 1 of the stencil on C with its top-row middle line on that line, and trace hole 1 only. Check: C to D is 30.0 mm.
5. **Check the whole thing** before drilling anything: neighbouring holes inside a block are 2.0 mm apart (edge to edge), the two rows of a hand are 16 mm apart centre to centre, and the holes in the table of centres below match what you measure.

Drill a small hole inside each square, then saw or file to the lines (inside the pen line, then true up with the file).

## Thumb keys and the 26th key: points C (centre) and D (30 mm along the key's top edge)

| Key | Tilt (clockwise from above) | C (left, top) | D (left, top) |
|---|---|---|---|
| A | +27 degrees | (84.8, 115.5) | (111.5, 129.1) |
| O | +17 degrees | (100.9, 122.5) | (129.6, 131.3) |
| # | +0 degrees | (120.0, 126.0) | (150.0, 126.0) |
| E | -17 degrees | (139.1, 122.5) | (167.8, 113.7) |
| U | -27 degrees | (155.2, 115.5) | (181.9, 101.9) |
| 26th | +28 degrees | (40.7, 44.0) | (67.2, 58.1) |

## 26th key (GP15, hold-layer key)

It sits at the outer end of the left rows, one pitch past the S column and exactly between the two rows: centre (40.7, 44.0). It is tilted like the left hand (28 degrees), so mark C and D from the table above and use hole 1 of the stencil, like a thumb key. Its gap to the top S and to the second-row S is 2.0 mm and 2.0 mm.

## Centre of every hole (to check your tracing)

| Hand / group | Key | Centre (left, top) |
|---|---|---|
| Left top | H | (101.0, 67.0) |
| Left top | P | (86.9, 59.5) |
| Left top | T | (72.7, 52.0) |
| Left top | S | (58.6, 44.5) |
| Left second | R | (93.5, 81.1) |
| Left second | W | (79.4, 73.6) |
| Left second | K | (65.2, 66.1) |
| Left second | S | (51.1, 58.6) |
| Left end | 26th | (40.7, 44.0) |
| Star top | * | (120.0, 70.0) |
| Star bottom | * | (120.0, 86.0) |
| Right top | F | (139.0, 67.0) |
| Right top | P | (153.1, 59.5) |
| Right top | L | (167.3, 52.0) |
| Right top | T | (181.4, 44.5) |
| Right top | D | (195.5, 37.0) |
| Right second | R | (146.5, 81.1) |
| Right second | B | (160.6, 73.6) |
| Right second | G | (174.8, 66.1) |
| Right second | S | (188.9, 58.6) |
| Right second | Z | (203.0, 51.1) |
| Thumb | A | (84.8, 115.5) |
| Thumb | O | (100.9, 122.5) |
| Thumb | # | (120.0, 126.0) |
| Thumb | E | (139.1, 122.5) |
| Thumb | U | (155.2, 115.5) |

## Standoff holes (3.2 mm)

The standoffs are not glued yet, so these are chosen, not measured: at least 35 mm from each plate corner (your corner supports sit there), at least 5 mm from any key hole, clear of the RP2040 box. Mark them like the other points.

| Hole | (left, top) | To the nearest side rim | To the top rim (or bottom) |
|---|---|---|---|
| S1 | (45.0, 12.0) | 45.0 | 12.0 (top) |
| S2 | (90.0, 12.0) | 90.0 | 12.0 (top) |
| S3 | (150.0, 12.0) | 90.0 | 12.0 (top) |
| S4 | (195.0, 12.0) | 45.0 | 12.0 (top) |
| S5 | (12.0, 75.0) | 12.0 | 75.0 (top) |
| S6 | (228.0, 75.0) | 12.0 | 75.0 (top) |
| S7 | (58.0, 102.0) | 58.0 | 57.0 (bottom) |
| S8 | (182.0, 102.0) | 58.0 | 57.0 (bottom) |
| S9 | (120.0, 105.0) | - | 54.0 (bottom) |
| S10 | (120.0, 147.0) | - | 12.0 (bottom) |

## RP2040, wire slots and foam pads

- RP2040 box: from 108.5 to 131.5 from the left edge, 1 to 54.5 from the top (USB-C up). The size 23 x 53.5 is the owner's measure of the board.
- Wire slot: 6 x 51.4 mm, from 108.4 to 114.4 from the left edge, 2.6 to 54 from the top.
- Wire slot: 6 x 39.5 mm, from 125.6 to 131.6 from the left edge, 14.5 to 54 from the top.
- The two slots sit under the two rows of pads (one slot per side), so each wire goes straight up into its pad. They are 6 mm wide, centred 8.6 mm either side of the middle line. Measures used: first pad 3 mm from the USB-C edge of the board, pad row 50 mm long, rows 15 mm apart (probably the gap between the pad edges; the photo suggests about 17.8 mm centre to centre, and the 6 mm slot covers both). The left slot covers the whole left row (GP0 to GP15); the right slot starts a little above GP28 and runs to the bottom pad. Before cutting, lay the real board on the plate, mark where its pad rows are, and check each slot sits under its row. The left slot covers the whole left row (GP0 to GP15), the right slot covers the pads in use (GP28 down to GP16).
- Foam pad zone: from 115.0 to 125.0 from the left edge, 2 to 7 from the top.
- Foam pad zone: from 115.0 to 125.0 from the left edge, 48 to 53.5 from the top.

## Distances between groups and to the rim

- Inside a hand block (rows and columns): 2.0 mm between holes, 16 mm centre to centre.
- Right inner column (F) to the star keys: 2.5 mm. Left (H): 2.5 mm.
- Thumb A to O (and E to U): 2.4 mm. O to # (and # to E): 3.5 mm.
- Star keys to the thumb #: 26.0 mm.
- Outermost holes to the plate edges: left 31.3 mm, right 27.5 mm, top 27.5 mm, bottom 26.0 mm.

# Diagrams

Every diagram and generator script of the project lives here, one folder per topic.

## `plate/` — cutting the PVC plate

| File | What it is |
|---|---|
| `plate-21mm-rows-layout.svg` | Map of the current layout: straight rows like the Typey Type "Inner thumbers" diagram, 21 mm pitch (7 mm between holes). Real scale 1:1 on A4 landscape (print at 100%, check the 50 mm bar). Red hole-edge numbers, boxes with the plate-edge distance of each row and the start-end of each column, standoffs, RP2040 box, wire slots. |
| `plate-21mm-rows-measures.md` | The same layout as step-by-step marking tables |
| `make_plate_21mm_rows.py` | Generates both files above (`python make_plate_21mm_rows.py <output folder>`) |

## `wiring/` — soldering and wiring

| File | What it is |
|---|---|
| `wiring-overview.svg` | One switch, the RP2040 pad rows with the key on each pad, and the plate seen from below (mirrored, as you solder) with signal and GND wires |
| `make_wiring_overview.py` | Generates it (`python make_wiring_overview.py <output folder>`); reads the key positions from `plate/make_plate_21mm_rows.py` |
| `soldering-switch-leg.svg` | How to solder a wire to a switch leg: strip and twist, tin, join, good vs cold joint |
| `soldering-gnd-branch.svg` | Two ways to join the three GND wires at the `#` switch: all on the leg, or a branch on the star wire |
| `heat-shrink-rp2040.svg` | Soldering and sleeving the wires at the RP2040 end |

## `cardboard-test/` — spacing tests and print sheets

| File | What it is |
|---|---|
| `spacing-test-explained.svg` | Enlarged diagram of the cardboard spacing test |
| `spacing-test-sheet.svg` | The same test at 1:1 on A4 (print at 100%) |
| `layout-pieces-sheet.svg` | 1:1 A4 cut-out pieces (16 mm pitch, outdated since the 21 mm layout) to arrange the layout |

## `cheatsheets/` — steno cheat sheet diagram

| File | What it is |
|---|---|
| `stroke-anatomy.svg` | Dark (Gruvbox) diagram, 1700 x 1206: how a stroke is built in the three cheat sheets (`docs/cheatsheets/`), drawn on the 26-key layout. Key colour = role (starter, `A`/`O`, `*`, `E`/`U`, pattern or ender, modifiers); bright keys with a light outline = the keys pressed in the example; six verified examples per dictionary |
| `make_stroke_anatomy.py` | Generates it (`python make_stroke_anatomy.py <output folder>`); strokes and results were checked against the Python dictionaries on 2026-12-05 |
| `jeff-phrasing-card.svg` | Dark (Gruvbox) one-page practice card for Jeff's phrasing, A4 landscape (297 x 210 mm, viewBox 1485 x 1050): rungs 1 to 5 (who + go, more verbs, past with `D`, middle keys, structure keys). Stroke colour = role (starter aqua, middle orange, structure purple, ender yellow); 44 strokes. Same content as `docs/cheatsheets/JEFF-PHRASING-CARD.md` |
| `make_jeff_card.py` | Generates it (`python make_jeff_card.py <output folder> [path to jeff-phrasing.py]`); runs every stroke through the real `lookup` first and stops on a mismatch (default path `%LOCALAPPDATA%/plover/plover/jeff-phrasing.py`) |

## `outdated/` — superseded, kept for history

| File | What it is |
|---|---|
| `plate-tray-25x15.svg` | Old plate template, 19 mm pitch, slots with tabs |
| `plate-tray-28x11.svg` | Spare template for the rejected 28 x 11 tray |
| `make_plates.py` | Generates the two files above |
| `plate-21mm-tilted-layout.svg`, `plate-21mm-tilted-measures.md`, `make_plate_21mm_tilted.py` | The 21 mm layout with two hands tilted 28 degrees, superseded 2026-11-28 (too hard to measure and mark) |
| `plate-16mm-final-layout.svg`, `plate-16mm-measures.md`, `make_plate_16mm.py` | The 16 mm pitch layout (2 mm between holes), superseded 2026-11-28 by the 21 mm layout: 2 mm of PVC broke |

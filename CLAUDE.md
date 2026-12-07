# Steno Keyboard

Instructions for agents working in this repo. The reply-format rules come first;
the rest is project knowledge from setting the keyboard up.

## Reply format

- Lead with the deliverable or the answer. Nothing before it.
- One question per reply, at most. Say what you recommend.
- Flags only if they block the work or change a decision. Max 3, one line each.
  Everything else goes into the files, not the reply.
- Report file edits in one line ("Updated X and Y"), never as a list.
- Step-by-step work (a group, a page, a sheet): show only that step. No
  look-ahead and no recap of earlier steps.
- Folder and page names go in code blocks, never in markdown lists (numbered
  names render as a. b. c.).
- If more detail might help, offer it in one line instead of including it.

## Project

A 25-key all-1u, direct-pin (no diodes) handwired stenotype keyboard. Status as
of 2026-11-30: the keyboard is built and works (owner, 2026-11-30: "build is finished and works perfectly"); photos `reference_files/building-process-photos/soldering-switches-done.png`, `labeled-wiring.png`, `build-finished-and-working.png`. Phases 3 and 4 in the roadmap describe the superseded plans and were not ticked.

The owner already has soldering equipment (they said "welding tools"), epoxy, a
glue gun, a 3.2 mm drill bit, a USB-C data cable, a screwdriver, sandpaper, wire
strippers and a multimeter. The EVA foam liner is dropped, by decision.

Soldering supplies (owner, 2026-11-29, read off the tube photos, since deleted):
Vonder solder wire, 63/37 tin-lead (`Liga 63x37`), `Fluxo RA` core, 1 mm, 25 g; the
owner used it for keyboard switch repairs before and it worked well. 63/37 melts
at about 183 C and sets sharply, which suits the iron (fixed temperature, no
control) and 26 AWG wire; 1 mm is fine for the switch legs and the RP2040 pads.
It contains lead: ventilate, wash hands after. "RA" means rosin activated
(standard flux class, the most aggressive of R/RMA/RA; retailer listings also give
this solder as "fluxo RA"; no Vonder datasheet seen, checked 2026-11-29): no extra flux needed, but clean the
joints with isopropyl alcohol afterwards, especially the RP2040 pads (2.54 mm
apart). The owner also has no-clean liquid flux (use a tiny amount, never pour it
on switch legs: it can creep into the switch) and no solder wick (fix a filled
pad hole by reheating and pushing the wire through).

Repo layout (one folder per kind of thing; every diagram lives under `diagrams/`):

```text
CLAUDE.md                  this file
docs/                      ROADMAP, SOFTWARE-PLAN (pin map), PLAN-REVIEW, SOLDERING-GUIDE, LAPWING-NOTES
  cheatsheets/             steno stroke cheat sheets: SYMBOLS, JEFF-PHRASING, EMILY-MODIFIERS
firmware/                  steno25/ (QMK source), build_steno25.yml, compiled-backups/
diagrams/                  README.md lists every diagram
  plate/                   final-layout map, measures tables, generator script
  wiring/                  wiring overview, soldering, heat-shrink, generator script
  cheatsheets/             stroke-anatomy diagram for the steno cheat sheets (dark theme), generator script
  cardboard-test/          spacing test and 1:1 print sheets
  outdated/                superseded plate templates, the 16 mm layout and the tilted 21 mm layout (kept for history)
reference_files/           owner inputs: photos, layout images, keymaps.md, project-plan.md
debugging/                 local screenshots, not tracked
```

### Docs

| File | Role |
|---|---|
| `reference_files/project-plan.md` | The plan: design choices, build steps, parts and tools |
| `docs/ROADMAP.md` | Phased roadmap with checkboxes |
| `docs/SOFTWARE-PLAN.md` | Software decision (QMK + Plover), pin map, flashing and test steps |
| `docs/PLAN-REVIEW.md` | Review of the plan, parts list and references, with dated decisions |
| `docs/SOLDERING-GUIDE.md` | Best solder type, flux types and suggested soldering materials for future projects (2026-12-01) |
| `docs/LAPWING-NOTES.md` | Lapwing in Plover (2026-12-04): the `S1` key map and the `STN_S2` decision, `#` and `#*` strokes, fingerspelling strokes, `KWR` as a linker |
| `docs/cheatsheets/SYMBOLS-CHEATSHEET.md` | Symbol strokes (2026-12-05): every printable ASCII symbol is in Emily's symbols (`emily-symbols.py`, starter `SKWH`), not in the Lapwing JSON; quick table for code (`{` `}` `\|` `/` `\`), how A/O/`*`/E/U change the output, full table checked with the real lookup code; nothing needed in `user.json` |
| `docs/cheatsheets/JEFF-PHRASING-CHEATSHEET.md` | Jeff's phrasing (2026-12-05): how a phrasing stroke is built (starter + `A`/`O`/`*` + `E`/`U`/`F` + verb ender), starters, middle x structure matrix, short forms, all 199 enders, the 34 Lapwing words it hides; every example run through the real lookup code |
| `docs/cheatsheets/EMILY-MODIFIERS-CHEATSHEET.md` | Emily's modifiers (2026-12-05): one-stroke shortcuts (key on the left hand, `F` Ctrl / `R` Shift / `P` Super / `B` Alt, ending `LGTS`), letters, digits, F-keys, symbols and arrows; strokes checked with the real lookup code |
| `docs/cheatsheets/JEFF-PHRASING-CARD.md` | One-page practice card for Jeff's phrasing (2026-12-05): rungs 1 to 5 (who + go, more verbs, past with `D`, middle keys, structure keys), every stroke checked with the real lookup code |
| `docs/cheatsheets/pdf/` | Gruvbox dark PDFs of the cheat sheets (2026-12-07): `SYMBOLS-CHEATSHEET.pdf` (4 pages), `JEFF-PHRASING-CHEATSHEET.pdf` (9 pages). Built from the markdown with `node .agent/skills/pdf-builder/build-pdf.js docs/cheatsheets/<NAME>.md docs/cheatsheets/pdf/<NAME>.pdf --theme=gruvbox --title=<NAME>`; rebuild after editing a sheet. In a table cell a literal `\|` must be escaped, or the cell is cut |
| `docs/JAVELIN-NOTES.md` | Javelin (2026-12-05, from reading its source, nothing run on the board): how it works, how its console starts (`start_javelin_console`), built-in `suggestion` and `paper_tape` events, idea for a suggestion window, open items for a future Javelin + Lapwing flash |

### Firmware (`firmware/`)

| File | Role |
|---|---|
| `firmware/steno25/` | Draft QMK keyboard definition (`keyboard.json`, `rules.mk`, `config.h`, `keymaps/default/keymap.c`); compiled successfully in GitHub Actions on 2026-11-22; flashed and working on the bare board 2026-11-24 |
| `firmware/build_steno25.yml` | GitHub Actions workflow to copy into the `qmk_firmware` fork's `.github/workflows/`; builds `steno25` and uploads the `.uf2`; pushed as 7f4351c; first run succeeded 2026-11-22 |
| `firmware/compiled-backups/2026-11-22/handwired_steno25_default.uf2` | The compiled firmware from the first successful build: 54,272 bytes, sha256 `75cae09df4f67296713bb32c00407944de923a132d7df87bfc1c7c516f6e05c5`. A valid RP2040 UF2. Flashed 2026-11-24: the board boots, shows up as `COM10` (VID/PID FEED:5025) and Plover reads correct strokes from it |
| `firmware/compiled-backups/2026-11-27/handwired_steno25_default.uf2` | Backup of the firmware flashed on 2026-11-27 (owner): built from fork commit 610e3c4 for the 26-key final layout; 54,784 bytes, sha256 `5e9d1096bac5c3408d1d463d8ce30fd5763ff2306aae86cc8b3138ac6c23e1f6`. A valid RP2040 UF2 (107 blocks, family `0xE48BFF56`). Flashed in the finished keyboard, which works (owner, 2026-11-30) |
| `firmware/compiled-backups/2026-12-04/handwired_steno25_default.uf2` | Backup of the firmware flashed on 2026-12-04 (owner): built from fork commit 7b5a15a (both left `S` keys `STN_S2` for Lapwing, desk layer reworked); 54,784 bytes, sha256 `afede4c63c6e47a5c04671695868a5716f1e3d381c4cf76d2405526faa31632b`. A valid RP2040 UF2 (107 blocks, family `0xE48BFF56`). Flashed, works (owner) |
| `firmware/compiled-backups/2026-12-06/handwired_steno25_default.uf2` | Backup of the firmware flashed on 2026-12-06 (owner): built from fork commit d8611bd (run 47660337838): desk layer VS Code macros (right `T` Ctrl+J, right second-row `S` `OpenFld`, right `D` `PrevMD`), thumb `O` Ctrl+F, Shift + Backspace = Shift + Delete; 56,832 bytes, sha256 `c3f59344383d7ade3c5cbfd1bfe3e65f0077d1d446e4839da13d2379c7e8cd09`. A valid RP2040 UF2 (111 blocks, family `0xE48BFF56`). Flashed, works (owner, 2026-12-06) |

### Diagrams: plate (`diagrams/plate/`)

| File | Role |
|---|---|
| `diagrams/plate/plate-21mm-rows-layout.svg` | Map of the current layout (2026-11-28): straight rows like the Typey Type "Inner thumbers" diagram, 21 mm pitch (7 mm between holes), real scale 1:1 on A4 landscape. Hole edges in red (columns above row 1, rows at the left), boxes with the distance from the plate edges to each row and the start-end of every column, 9 standoffs, RP2040 box, wire slots, foam pads |
| `diagrams/plate/plate-21mm-rows-measures.md` | The same layout as tables and marking steps: rows, columns, row perimeter distances, centre of every hole, standoffs |
| `diagrams/plate/make_plate_21mm_rows.py` | Generates both files above (`python make_plate_21mm_rows.py <output folder>`; `--check` prints gaps under 7 mm and standoff clearances); edit its GEOMETRY block (GAP, ROW_Y, MOD_COL, plate W x H) and rerun. The wiring generator reads its geometry |

### Diagrams: wiring and soldering (`diagrams/wiring/`)

| File | Role |
|---|---|
| `diagrams/wiring/wiring-overview.svg` | Wiring diagram for the 26-key layout (redone 2026-11-27; plate map mirrored 2026-11-29 to the view from below, the way the owner solders): one switch's two legs, the RP2040 pad rows with the key on each pad, and the plate with signal wires and three GND chains; regenerated by `diagrams/wiring/make_wiring_overview.py` |
| `diagrams/wiring/soldering-switch-leg.svg` | How to solder a wire to a switch leg: strip and twist, tin the leg, join, good vs cold joint (2026-11-27) |
| `diagrams/wiring/soldering-gnd-branch.svg` | Two ways to join the three GND wires at the `#` switch (2026-11-29): all three on the leg, or the E wire joined to a bare patch on the star wire (patch insulated with hot glue or tape) |
| `diagrams/wiring/heat-shrink-rp2040.svg` | Diagram: soldering and sleeving the wires at the RP2040 end |

### Diagrams: cardboard tests and print sheets (`diagrams/cardboard-test/`)

| File | Role |
|---|---|
| `diagrams/cardboard-test/spacing-test-explained.svg` | Enlarged diagram of the cardboard spacing test: three columns, 19 mm apart, each with two 14 mm holes at 17, 18 and 19 mm row pitch |
| `diagrams/cardboard-test/spacing-test-sheet.svg` | The same test at 1:1 on A4, to print at 100% and glue onto the cardboard (3 mm corrugated, owner's measure); scale bar of 50 mm to check the print |
| `diagrams/cardboard-test/layout-pieces-sheet.svg` | 1:1 A4 print (16 mm pitch) of cut-out pieces (left 4 x 2, right 5 x 2, stacked `*` pair, 5 single thumb keys) to arrange in the tray and settle the layout before the plate is redrawn |

### Diagrams: cheat sheets (`diagrams/cheatsheets/`)

| File | Role |
|---|---|
| `diagrams/cheatsheets/stroke-anatomy.svg` | Dark Gruvbox diagram (2026-12-05): how a stroke is built in the Symbols, Jeff phrasing and Emily modifiers sheets, drawn on the 26-key layout, key colour = role, pressed keys of one example outlined, six verified examples each |
| `diagrams/cheatsheets/make_stroke_anatomy.py` | Generates it (`python make_stroke_anatomy.py <output folder>`) |
| `diagrams/cheatsheets/jeff-phrasing-card.svg` | Dark Gruvbox one-page practice card (2026-12-05), A4 landscape: Jeff phrasing rungs 1 to 5, same content as `docs/cheatsheets/JEFF-PHRASING-CARD.md`; 44 strokes checked with the real lookup |
| `diagrams/cheatsheets/make_jeff_card.py` | Generates it (`python make_jeff_card.py <output folder> [path to jeff-phrasing.py]`); verifies every stroke against `jeff-phrasing.py` and stops on a mismatch |

### Diagrams: outdated (`diagrams/outdated/`)

| File | Role |
|---|---|
| `diagrams/outdated/plate-tray-25x15.svg` | OUTDATED (19 mm pitch, slots with tabs; superseded 2026-11-27 by the 16 mm final layout). The old plate template: 205 x 108 mm, RP2040 above the keys |
| `diagrams/outdated/plate-tray-28x11.svg` | Spare template for the rejected 28 x 11 tray: 205 x 80 mm |
| `diagrams/outdated/make_plates.py` | Script that regenerates both plate templates (`python make_plates.py <output folder>`); edit its row positions if the row pitch changes |
| `diagrams/outdated/plate-21mm-tilted-layout.svg`, `plate-21mm-tilted-measures.md`, `make_plate_21mm_tilted.py` | OUTDATED (2026-11-28): the 21 mm layout with two hands tilted 28 degrees; the owner found it impossible to measure and mark accurately. Superseded by the straight-row layout |
| `diagrams/outdated/plate-16mm-final-layout.svg`, `plate-16mm-measures.md`, `make_plate_16mm.py` | OUTDATED (2026-11-28): the 16 mm pitch tilted layout (2 mm between holes broke the PVC) |

### Reference (owner inputs, do not edit)

| File | Role |
|---|---|
| `reference_files/project-plan.md` | The plan: design choices, build steps, parts and tools |
| `reference_files/building-process-photos/` | Owner's photos of parts and of the build (RP2040 top view, headers, components drawer, wiring, finished keyboard). No personal data (checked 2026-11-24), tracked; more build photos go here |
| `reference_files/layout-reference.svg` | Original 1:1 plate template, 240 x 135 mm, for the old 30 x 20 tray. Superseded by `diagrams/outdated/plate-tray-25x15.svg`; same key geometry |
| `reference_files/inner-thumbs-layout.png` | Typey Type Writer page showing the "Inner thumbers" layout the keyboard follows. No personal data, tracked |
| `reference_files/layout-reference2.jpg` | Early blueprint. Outdated (linear switches, EVA foam, 10 mm standoffs on a solid base), see `docs/PLAN-REVIEW.md` |
| (removed files) | After buying, the owner deleted the cart and listing screenshots, `reference_files/materials-links.txt` and `diagrams/usb-cable-under-plate.svg` (the rejected board-under-plate idea). Their findings are in `docs/PLAN-REVIEW.md`; do not recreate them |

## Design facts

- Layout: top row `S T P H * F P L T D`, bottom row `S K W R * R B G S Z`,
  thumb row `A O # E U` under columns 3 to 7, plus the MOD key (26th, GP15) at the far left of the thumb row.
  Left `S` and `*` are duplicated across two rows. This is the "Inner thumbers" layout
  from Typey Type (`reference_files/inner-thumbs-layout.png`), in straight rows (since 2026-11-28).
- 21 mm pitch (14 x 14 mm holes, 7 mm PVC between them), each hole cut individually; map in
  `diagrams/plate/plate-21mm-rows-layout.svg`. Two wire slots of 6 mm under the RP2040's pad rows.
- Plate: 240 x 159 x 2 mm expanded PVC (tray inner floor 242 x 161), 9 mounting holes (3.2 mm).
- Base: bamboo tray, 25 x 15 cm outer, 13 mm tall. The plate hangs on
  10 mm M3 female-female nylon standoffs glued to the tray (pack of 10, 8 used),
  fixed with M3x6 pan-head screws. The plate top sits above the rim, so the
  USB-C cable needs no cut.
- Controller: RP2040 16 MB, USB-C. 26 switches on 26 GPIOs (GP0 to GP22, GP26 to GP28), shared GND chains. GP23 (RGB LED) and GP24 (user button) stay out of the pin map.
  Pin headers come with the board but stay unsoldered; wires go straight to the
  pads.
- Wire: 26 AWG black throughout, 10 m. Label the signal leads and mark the GND
  chain.
- RP2040 mount: on top of the plate behind the top row, on 2 mm double-sided
  foam pads (about 5 x 12 and 9 x 12 mm, clear of the wire slot). Hot glue only
  if it works loose; no M3 screws. Order: switch ends of the wires first, then
  the RP2040 pads, then stick the board down.
- Switches: Outemu Brown (tactile; the owner already types
  steno on Ekko lavender). Keycaps: black 3D-printed PETG MX caps, 3 kits of 10
  = 30 (25 needed), blank.
- Firmware: QMK with `STENO_PROTOCOL = geminipr` and Plover on the computer
  (decided 2026-11-22); draft in `firmware/steno25/`, compiled successfully on 2026-11-22, flashed and working on the bare board 2026-11-24, then on the finished keyboard 2026-11-30, built with GitHub Actions inside the `KoliaK/qmk_firmware` fork using `firmware/build_steno25.yml` (chosen 2026-11-22). Javelin
  stays optional for later. Default pin map is in `docs/SOFTWARE-PLAN.md`; the
  firmware table must match whatever pads are actually wired.

## Status and open items

Details and dated decisions are in `docs/PLAN-REVIEW.md`; the task list is in
`docs/ROADMAP.md`.

- Parts: everything in the plan was bought 2026-11-22. The owner swapped the tray,
  standoffs and wire and added the foam pads, heat-shrink and hot glue.
- Firmware build (checked 2026-11-22): run #1 in the now-deleted `qmk_userspace`
  fork built nothing, as expected, and the userspace template is for keymaps only.
  The keyboard lives in `KoliaK/qmk_firmware` (public): `master` holds
  `keyboards/handwired/steno25/` (commit 894a38e; the four files have the same
  sizes as `firmware/steno25/`), and a local clone sits next to this repo. The build will run inside that fork
  with `firmware/build_steno25.yml`, pushed there as commit 7f4351c; its first run
  (id 45084620550, 2026-11-22 23:41 UTC) succeeded in 1 min 37 s and produced the
  artifact `steno25-firmware` (20.4 KB zip with the `.uf2`, kept 90 days). Steps are in `docs/SOFTWARE-PLAN.md`. The same push also started QMK's own CI
  workflows in the fork (CLI CI, CI Build Major Branch and others): ignore them.
- Hardware check 2026-11-24 (owner): the RP2040 was flashed twice with the `.uf2` (BOOT held while plugging in, drive `RPI-RP2`) without problems. The RST button works as a reset. Plover: Gemini PR on `COM10` (set under Configure, Machine, Options; the main window alone showed Disconnected until the port was set) shows correct strokes from the wire-touch test. Board buttons: `BOOT` (left edge), `RST` and `USR` (bottom, beside the RGB LED); `USR` (GP24) and the RGB LED (GP23) are unused by the firmware. Pin headers (two long strips and a small right-angle one) stay unsoldered.
- Decided against: the board under the plate, a 90 degree cable, any cut in the
  tray rim, an EVA foam liner, red wire, light linear switches.
- Decided 2026-11-22 (superseded 2026-11-28: all rows are now 21 mm apart): the thumb row stays 22 mm below row 2 (rows 1 to 2 are
  19 mm), as drawn in the templates.
- Decided 2026-11-27 (superseded 2026-11-28 by the 21 mm pitch below; owner, from a cardboard test with caps on switches; photos
  `reference_files/building-process-photos/ideal-keycap-spacing-test-2mm.png`, video
  `keycap-spacing-test-done.mp4`): 14 mm holes with 2 mm between them, rows and columns, so a
  16 mm pitch (a 2-key column is 30 x 14 mm). This replaces the 19 mm in
  `diagrams/outdated/plate-tray-25x15.svg`, `diagrams/outdated/make_plates.py` and the thumb-row figures, which are
  now outdated. The thumb keys are placed differently (arc, still open). Unverified conflict:
  the caps were measured 17 x 17 mm at the base, which would overlap by 1 mm at 16 mm pitch;
  the photos show them touching. A 2 mm PVC bridge between bays is also thin (the plate design
  uses 5 mm tabs).
- Decided 2026-11-28 (owner, from tests on the PVC): 2 mm of PVC between holes breaks, so the gap is 7 mm (21 mm pitch); 7 mm also
  does not stop a single finger from double-pressing. This replaces the 16 mm pitch. The layout was recomputed in
  `diagrams/outdated/make_plate_21mm_tilted.py` (old 16 mm files in `diagrams/outdated/`): hands at 28 degrees as before, 7 mm also between
  the hands and the star keys (hands moved 3 mm outward, stars 6 mm down) and between the thumb keys (arc positions recomputed, tilts
  0/17/27 kept); the whole layout sits 2.5 mm left of the plate centre line so the side margins are equal (about 7 mm at the 26th key and at Z).
  Standoff S9 (between the stars and `#`) was dropped for lack of room, 9 standoffs remain. The cardboard sheets in
  `diagrams/cardboard-test/` are still the 16 mm ones. Hand, thumb and 26th-key positions are still estimates from the photo.
- Decided 2026-11-28 (owner, later the same day): the tilted hands were too hard to measure and mark, so the keys go back to straight
  horizontal rows, like `reference_files/inner-thumbs-layout.png`: 10 columns x 2 rows at 21 mm pitch (`S T P H * F P L T D` over `S K W R * R B G S Z`),
  thumb row `A O # E U` under columns 3 to 7. The 26th key (MOD, GP15) sits in the thumb row at the far left, under the S column
  (`MOD_COL` in the script; claude's choice, the owner may move it). Rows at 76 / 97 / 118 mm from the top edge, so row 1 starts 14.5 mm below
  the RP2040 as before; block 203 mm wide, centred on the plate (18.5 mm from each side edge; the star column is 10.5 mm left of the centre line). The RP2040 is now centred on the plate (120 mm), above the gap between the stars and F. Plate 240 x 159 and the slots/foam pads
  are unchanged. Standoffs redone: S1-S4 along the top, S5-S9 along the bottom. The pin map is unchanged; the
  wiring overview was regenerated with the new key positions and the MOD key on the thumb GND chain. Sections above that describe the tilted hands
  (28 degrees, 26th key between the rows, group rectangles) are superseded; the files are in `diagrams/outdated/`.
- Wire slots (owner's idea, 2026-11-27): two slots, one under each row of solder pads along the RP2040's long edges,
  instead of one 36 x 6 mm slot in the middle; each wire goes straight up into its pad and the 2 mm gap under the board stays
  free. The board measures 23 x 53.5 mm (owner). Owner's measures: first pad 3 mm from the USB-C edge, pad row 50 mm long
  (outer extent of 20 pads at 2.54 mm), pad rows 15 mm apart (probably the gap between the pad edges; the photo shows about
  17.8 mm centre to centre). The 6 mm wide slots in `diagrams/plate/plate-21mm-rows-layout.svg` cover both; still check with the real
  board on the plate. Foam pads go in the solid middle strip.
- Pin map and keymap redone 2026-11-27 for the final layout (26 keys; `firmware/steno25/`; pushed to the fork as
  610e3c4 and built successfully by GitHub Actions on 2026-11-27, run 46058720506; flashed by the owner on 2026-11-27, backup in `firmware/compiled-backups/2026-11-27/`): left pad row GP0 to GP15 = left hand, `*` keys, thumbs and the 26th key (`MO` to a draft desk layer, GP15);
  right pad row GP16 to GP22 and GP26 to GP28 = right hand. Table in `docs/SOFTWARE-PLAN.md`. Bootmagic key is now the 26th key.
  The owner calls the 26th key MOD (2026-11-27). Desk layer (draft, owner edits 2026-11-27): top `*` Backspace, bottom `*` Enter,
  bootloader = MOD + `#` + `Z` as a two-key chord (custom keycodes in `keymap.c`), not a single key.
  Desk layer (owner, 2026-11-27): H copy, P paste, A cut, O Space, E undo, U redo, F Ctrl+A, Alt/Ctrl/Shift on K/W/R, Alt+Tab on the outer
  left second-row S, Esc, Tab, arrows, PgUp/PgDn, Delete, L Ctrl+Backspace; Home/End dropped; no free keys. Volume and mouse keys: owner does not want them.
  Changed 2026-12-06 (owner; pushed to the fork as b019c69 and built successfully, run 47659257187; superseded by the d8611bd build below, which was flashed, backup in `firmware/compiled-backups/2026-12-06/`): right `T` PgUp -> Ctrl+J (VS Code terminal), right second-row `S` PgDn -> macro `VS_OPEN` (Ctrl+K Ctrl+O, Open Folder; the owner wrote "Ctrl+K O", read as Ctrl+K Ctrl+O). Same day (owner, after the b019c69 build; pushed as d8611bd and built successfully, run 47660337838, flashed by the owner, backup saved): thumb `O` Space -> Ctrl+F (find; Space is the `SP` stroke in steno). Same day (owner): right `D` Delete -> macro `VS_PREVIEW` (Ctrl+K, then V without Ctrl, Markdown preview); Delete is now only Shift + Backspace (`T` + top `*`), handled in `process_record_user`. Edited in `firmware/steno25/` and copied to the fork.
  Reworked 2026-12-04 (owner; flashed and working; see the Lapwing entry below): P copy, H paste (swapped), T Shift, K Ctrl, W Alt, R Tab (Alt+Tab is a chord), outer left second-row S = Win, L Ctrl+S (Ctrl+Backspace dropped, already in steno). A one-key `LALT(KC_TAB)` closed the switcher at once.
- Lapwing (owner, 2026-12-04): the plover-lapwing-aio plugin (v1.5.0) is installed. Its Gemini PR key map sends `S1` (top-left key) as `#` and only `S2` as `S`; dictionaries cannot fix that (it is the system file `plover_lapwing/system.py`). Decision: both left `S` keys send `STN_S2` in the steno layer, so the thumb `#` is the only `#` (standard Plover treats S1 and S2 alike, so it works there too). Lapwing strokes that need the top-left `#` use the thumb key. A lone `#` stroke repeats the last translation (tested). Fork commit 7b5a15a, flashed and working 2026-12-04.
- Final layout (owner, 2026-11-27; the tilted-hands part is superseded 2026-11-28 by the straight rows, the tray, plate and standoff facts still hold; photo `reference_files/building-process-photos/final-layout-idea.jpg`): each hand a
  rigid 2-row block tilted about 28 degrees (rows rise toward the outside; left 4 columns S T P H, right 5 columns
  F P L T D), the two `*` keys stacked on the centre line, 5 thumb keys on an arc, RP2040 above the star keys, USB-C up.
  The 26th key (GP15, hold layer; the grey cap in the photo) sits at the outer end of the left rows, exactly between the
  two rows (owner, 2026-11-27), drawn one pitch past the S column. Holes are cut individually (no slots and tabs), traced with one cardboard stencil of 2 x 5 holes.
  Tray inner floor 242 x 161 mm (owner, 2026-11-27), so the plate is 240 x 159 mm. The hand, thumb and 26th-key positions in
  `diagrams/outdated/plate-21mm-tilted-layout.svg` were read off the photo (estimates, superseded). The standoffs (9 since 2026-11-28) are not glued yet; their
  positions were chosen (at least 35 mm from the corner supports); plan: fix them from below with screws, not glue alone. Screws are M3 x 6 mm (owner, 2026-11-27); tray floor is 2 mm thick (owner, 2026-11-27), so a bottom M3 x 6 screw engages about 4 mm in a standoff (about 3.5 mm with a thin washer): enough.
- Candidate tray 2026-11-26 (owner, not decided):
  black acrylic, 245 x 170 x 14 mm outer, about 12 mm inner height (owner's
  estimate, measure with calipers). With 10 mm standoffs and the 2 mm plate the
  plate top would sit flush with the rim. Note it is deeper than the bamboo tray
  (170 vs 150 mm).
- Layout idea 2026-11-26 (owner, draft, not decided):
  `reference_files/building-process-photos/layout-idea-black-tray.jpg`. Each hand
  rotated about 20 degrees (inner ends toward the user), thumbs in an arc, the
  two `*` keys stacked in the centre below the RP2040. A 26th key (GP15) behind
  the typing rows: decided 2026-11-26 (owner) to be a hold-layer key, contents
  still open (idea: a "desk" layer with Backspace, Enter, Esc, Tab, arrows, undo
  and `QK_BOOT`). Whether the QMK steno build also sends normal keycodes is
  unverified. PVC sheets (product page, owner): 297 x 210 mm, 2 mm expanded PVC,
  so the plate can be cut to any size the tray allows. The owner writes steno on
  a Scylla Mk2 and presses `*` with the opposite index; the `*` position stays
  open until tested with the plate in place. The owner has foam wrist rests.
- Unverified: the switch pin length and the exact RP2040 model. The pin map is verified: the finished keyboard works (owner, 2026-11-30).

## Working rules for this repo

- New diagrams and generator scripts go in `diagrams/<topic>/` (plate, wiring, cardboard-test); list them in
  `diagrams/README.md` and in the file table above. Superseded ones move to `diagrams/outdated/`.
- Diagram theme (owner, 2026-12-05): new diagrams use a dark theme in the Gruvbox dark palette, never a light one. Background `#282828`, panels `#32302f`, borders `#504945`, text `#ebdbb2`, muted text `#a89984` / `#928374`; accents red `#fb4934`, green `#b8bb26`, yellow `#fabd2f`, blue `#83a598`, purple `#d3869b`, aqua `#8ec07c`, orange `#fe8019`. Keep text contrast high and let colour carry meaning (one colour per role, with a legend). Reference: `diagrams/cheatsheets/make_stroke_anatomy.py` (its colour constants). Existing light diagrams stay as they are unless the owner asks to redo them.
- Treat `reference_files/` as user inputs. Do not edit them unless asked;
  propose changes or put them in a new file.
- Online shop listings return HTTP 403 to automated fetches. Ask the user to paste
  listing text instead of retrying.
- Shop and GitHub screenshots can show personal data (name, address, avatar).
  `.gitignore` keeps them out of git: never commit, share or upload such
  screenshots, and never copy personal data into files.
- Do not state a hardware dimension as fact without a source. Mark unverified
  numbers as unverified.
- Units are mm.
- Keep the `docs/ROADMAP.md` checkboxes current and record decisions in this file.
- Never send the user's personal details to external services.

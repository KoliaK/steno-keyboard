# Roadmap

25-key all-1u direct-pin bamboo steno keyboard. Status on 2026-11-30: **built and working.** Phases 3 and 4 below describe superseded plans and were not ticked.

Open issues behind Phase 0 are explained in `docs/PLAN-REVIEW.md`. Tick boxes as work completes.

| Phase | Goal | Gate to move on |
|---|---|---|
| 0. Resolve | Fix the plan and cart before spending money | Every box below ticked |
| 1. Order | Buy and receive all parts | Parts match the plan |
| 2. Prototype | Prove switch retention on 2 mm foam PVC | Switch and keycap hold |
| 3. Plate | Cut and fit the real plate | 25 switches dry-fit, chords clear |
| 4. Tray | Fix the standoffs | Plate bolts on, no wobble |
| 5. Wiring | Wire 25 switches to the RP2040 | Every switch passes continuity |
| 6. Firmware | Flash and test | All 25 keys register in steno mode |
| 7. Finish | Final assembly and polish | Keyboard usable at the desk |

## Phase 0. Resolve before ordering

- [x] Standoffs decided: 10 mm, pack of 10 (8 needed); `reference_files/project-plan.md` updated
- [x] Cart: 6 x 6 mm pack of 20 swapped for 10 mm female-female M3 nylon, pack of 10 (owner, not seen)
- [x] Tray inner size: not asked of the seller (tray bought); measured on arrival instead, see Phase 1
- [x] Tray decided: 25x15 (R$51.90), RP2040 on top of the plate behind the top row; template `diagrams/outdated/plate-tray-25x15.svg`
- [x] Cart: Mori 30x20 tray swapped for the 25x15 tray (owner, not seen)
- [x] Keycap count settled: 10 per pack, 3 packs = 30 (25 needed)
- [x] Keycaps are 3D printed (owner), so they are identical single-key (1u) caps; no profile or legend check needed
- [x] RP2040 listing: pin headers included, not soldered (owner checked); exact model still unverified
- [x] Cart: wire swapped for 10 m black (owner, not seen)
- [x] Switch type decided: keep Outemu Brown (the owner already types steno on Ekko lavender)
- [x] Solder: Vonder 63/37 tin-lead, Fluxo RA core, 1 mm (owner, 2026-11-29); clean the joints with isopropyl alcohol afterwards; details in `CLAUDE.md`
- [x] Tools owned: soldering gear, epoxy, 3.2 mm bit, USB-C data cable, screwdriver, sandpaper, wire strippers, multimeter
- [x] Hot glue added to the cart
- [x] Remaining items added to the cart: heat-shrink, double-sided foam pads (3x3 cm, 2 mm) (owner, not seen); spare knife blades are optional
- [x] `reference_files/layout-reference2.jpg` marked as superseded in `CLAUDE.md` (file left untouched)

## Phase 1. Order and receive

- [x] Materials bought (owner, 2026-11-22; the final cart was not seen by Claude)
- [x] All parts received; software prep done meanwhile (Plover installed, `firmware/steno25/` built; steps in `docs/SOFTWARE-PLAN.md`)
- [x] Arrival checks done
- [ ] Arrival checks: tray inner floor at least about 215 x 115 mm, plus rim height and floor thickness; keycap width and front-to-back depth (at most about 18 mm so neighbours do not touch at 19 mm pitch; the depth sets the row pitch) and stem fit on a switch, since printed stems can be tight or loose and the listing gives no dimensions; standoffs 10 mm long, female-female, M3, with their outer diameter; foam pads 2 mm thick; wire outer diameter (for the heat-shrink size); RP2040 pads and headers as expected
- [ ] Count switches, caps and screws

## Phase 2. Template and prototype

- [x] Thumb-row gap confirmed: keep 22 mm (rows 1 to 2 are 19 mm); the templates stay as drawn
- [x] Keycaps measured (owner, 2026-11-26): 17 x 17 mm base, 9 mm tall, so the rule gives an 18 mm row pitch
- [x] Key pitch set to 16 mm (owner, 2026-11-27): 14 mm holes with 2 mm between them, rows and columns, from the cardboard test
- [x] Final layout drawn at 16 mm pitch (2026-11-27): `diagrams/outdated/plate-16mm-final-layout.svg` and `diagrams/outdated/plate-16mm-measures.md`
- [x] Map redone for the 242 x 161 mm tray floor (plate 240 x 159), with the 26th key and a stencil-based marking method (now `diagrams/outdated/plate-21mm-tilted-measures.md`), 2026-11-27
- [x] Layout redone at 21 mm pitch (7 mm between holes, 2026-11-28), because 2 mm of PVC broke: `diagrams/outdated/plate-21mm-tilted-layout.svg` and `diagrams/outdated/plate-21mm-tilted-measures.md` (the 16 mm files are in `diagrams/outdated/`)
- [x] Layout changed to straight rows (2026-11-28), 21 mm pitch: `diagrams/plate/plate-21mm-rows-layout.svg` and `diagrams/plate/plate-21mm-rows-measures.md` (the tilted version is in `diagrams/outdated/`)
- [x] Check the straight-row map against the cardboard (row and column positions, MOD key spot), adjust `diagrams/plate/make_plate_21mm_rows.py` if needed, then mark and cut the PVC hole by hole (owner, 2026-11-30: build finished, works)
- [x] Pin map, firmware matrix and keymap redone for the final layout (2026-11-27): `firmware/steno25/`, table in `docs/SOFTWARE-PLAN.md`
- [x] New `steno25` files pushed to the `qmk_firmware` fork (commit 610e3c4) and built by the workflow: success (run 46058720506, 2026-11-27)
- [x] New firmware downloaded and flashed by the owner, backup saved in `firmware/compiled-backups/2026-11-27/` (2026-11-27)
- [x] Test the new keymap and pin map with the real switches once wired (owner, 2026-11-30: build finished, works)
- [ ] Decide how the standoffs are fixed (screws from below through the tray floor; measure the floor thickness and standoff bore first)
- [ ] Layout rework (owner draft 2026-11-26, `reference_files/building-process-photos/layout-idea-black-tray.jpg`): test hand angle, `*` position and thumb gap with the PVC in place, then rewrite `diagrams/outdated/make_plates.py` for per-key position and rotation
- [ ] Tray: compare the acrylic (245 x 170 x 14 mm) with the bamboo tray once it arrives; measure the acrylic inner floor and height with calipers
- [ ] 26th key: hold-layer key on GP15 (decided 2026-11-26); layer contents and a check that the steno build sends normal keycodes are open
- [ ] Print `diagrams/outdated/plate-tray-25x15.svg` at 100% on A4 landscape; check the 100 mm ruler
- [ ] Cut a 3-key test strip: one 14 mm slot, two glued tabs
- [ ] Test switch insert, removal and keycap pull on the strip
- [ ] Decide: retention fine as is, or add hot glue or a reinforcing strip

## Phase 3. Cut and fit the plate

- [ ] Cut the 205 x 108 mm plate outline with 3 mm corner radius
- [ ] Drill the 8 mounting holes, 3.2 mm
- [ ] Cut the three 14 mm slots (185, 185 and 90 mm long) and the 36 x 6 mm wire slot
- [ ] Cut 22 tabs, 5 x 14 mm
- [ ] Glue tabs with switches and keycaps as spacers (19 mm pitch), without gluing the switches
- [ ] Dry-fit all 25 switches and test adjacent chords for clearance

## Phase 4. Tray and standoffs

- [ ] Place the plate in the tray; mark the 8 standoff positions
- [ ] Test-fit a USB-C plug: the board is on top of the plate, so it should clear the rim without a notch
- [ ] Scuff standoff ends and bamboo; glue standoffs with the plate screwed on as an alignment jig
- [ ] Cure fully, remove the plate, pull-test each standoff

## Phase 5. Wiring

- [x] Write the pin map (25 GPIOs, avoiding GP23, GP24 and the LED pin; GP15 free); default map in `docs/SOFTWARE-PLAN.md`, picture in `diagrams/wiring/wiring-overview.svg` (owner, 2026-11-30: build finished, works)
- [x] Solder the GND chain across all 25 switches (black wire; mark it with tape flags or marker dots) (owner, 2026-11-30: build finished, works)
- [x] Solder 25 signal leads (black wire) at the switch ends; label each one (owner, 2026-11-30: build finished, works)
- [x] Feed the free ends up through the wire slot and solder them to the RP2040 pads (optional heat-shrink; see `diagrams/wiring/heat-shrink-rp2040.svg`) (owner, 2026-11-30: build finished, works)
- [x] Stick the RP2040 down on foam pads (about 5 x 12 mm and 9 x 12 mm, clear of the wire slot, stack two if wires crowd); hot glue only if loose; no M3 screws (owner, 2026-11-30: build finished, works)
- [x] Continuity-test every switch with the multimeter before bolting down (owner, 2026-11-30: build finished, works)

## Phase 6. Firmware

- [x] Fork `qmk/qmk_userspace` was created and tested, then deleted by the owner on 2026-11-22: not needed, the build runs in the `qmk_firmware` fork
- [x] First test run (#1, untouched template) built nothing, as expected: no keyboard and no build target yet. The workflow itself works
- [x] Learned from the README: a new keyboard cannot live in the userspace fork; it needs a fork of `qmk/qmk_firmware` (plan corrected)
- [x] `qmk_firmware` fork cloned to the PC at a local folder next to this repo (owner, 2026-11-22; clean, on `master`)
- [x] Plover installed (owner, 2026-11-22). QMK MSYS locally stays the build fallback if Actions ever fails
- [x] Draft QMK keyboard definition written in `firmware/steno25/` (direct pins, GeminiPR steno); compiled successfully in GitHub Actions on 2026-11-22, not tested on hardware
- [x] Fork `qmk/qmk_firmware` created and `keyboards/handwired/steno25/` added on its `master` (commit 894a38e; file sizes match `firmware/steno25/`; checked 2026-11-22). Its Actions list is QMK's own CI: nothing to run there
- [x] `firmware/build_steno25.yml` copied into the `qmk_firmware` clone, committed and pushed on the owner's request (commit 7f4351c, 2026-11-22); the first run started by itself
- [x] First `Build steno25 firmware` run (id 45084620550) succeeded on 2026-11-22: the build step took 18 s and uploaded the artifact `steno25-firmware` (20.4 KB zip, expires 2027-02-20)
- [x] Firmware downloaded and unzipped by the owner into `firmware/compiled-backups/2026-11-22/handwired_steno25_default.uf2` and committed to this repo (2026-11-22). Checked by Claude: valid RP2040 UF2, boot2 checksum correct, carries the `steno25` USB name and VID/PID FEED:5025; flashed and working on hardware 2026-11-24
- [ ] After wiring, write down which pad each switch uses and edit the `direct` table in `keyboard.json` to match
- [x] Flash the RP2040 (board alone first, before soldering): hold BOOT, drag the `.uf2` onto `RPI-RP2` (owner, 2026-11-24: worked, `COM10`; reflashed once more after testing RST, no issues)
- [x] RST button tested: it resets the board (owner, 2026-11-24)
- [x] Test all 25 keys, including both `S` and both `*` (owner, 2026-11-30: build finished, works)
- [x] Set Plover to Gemini PR on the new COM port (`COM10`, Configure, Machine, Options) and see strokes from a wire-touch test (owner, 2026-11-24)
- [x] Test chording with real switches after wiring (owner, 2026-11-30: build finished, works)
- [ ] Optional later: look at Javelin for standalone use (check its board list first; notes and open items in `docs/JAVELIN-NOTES.md`)

## Phase 7. Final assembly and polish

- [x] Bolt the plate down with M3x6 screws (owner, 2026-11-30: build finished, works)
- [x] Fit keycaps (owner, 2026-11-30: build finished, works)
- [ ] Add feet or pads under the tray if it slides
- [ ] Secure the USB cable (strain relief)
- [x] Update `CLAUDE.md` and this file with what changed during the build (status updated 2026-11-30)

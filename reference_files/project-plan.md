# 25-Key All-1u Direct-Pin Bamboo Steno Keyboard

## What It Is

A custom, handwired 25-key stenography keyboard built around an **all-1u** layout (no 2u bars or stabilizers) and **direct-pin wiring** (no diodes), housed in a **25×15 cm bamboo tray** (`250 × 150 mm`, 13 mm tall) with a **2 mm expanded PVC top plate** (`205 × 108 mm`).

Powered by an **RP2040 Dual Core Black 16MB** microcontroller with USB-C, the board has enough flash storage to run either **QMK** (with Plover) or standalone **Javelin** for portable/travel use across different machines without needing Plover running on the host. Only one firmware is flashed at a time. Decided: start with QMK and Plover; Javelin stays optional for later (see `docs/SOFTWARE-PLAN.md`).

### Key Design Choices

- **25-key all-1u layout (19 mm pitch, 14 × 14 mm switch cutouts):**
  - **Row 1 (10 keys):** `S`, `T`, `P`, `H`, `*`, `F`, `P`, `L`, `T`, `D`
  - **Row 2 (10 keys):** `S`, `K`, `W`, `R`, `*`, `R`, `B`, `G`, `S`, `Z`
  - **Row 3 / Thumb row (5 keys):** `A`, `O`, `#`, `E`, `U`
- **Direct-pin matrix:** Each of the 25 switches gets its own dedicated GPIO line (leaving `GP15` free), sharing a daisy-chained `GND` loop—simpler than a diode matrix for a 25-key steno board. On this board `GP23` drives the RGB LED and `GP24` is the user button, so keep both out of the pin map; check the board's pinout for `GP25`. Write the full pin map down before wiring.
- **25×15 cm bamboo tray base + 2 mm PVC plate:** Uses a flat rectangular bamboo tray with **10 mm M3 female-female nylon standoffs** and **M3 × 6 mm Phillips pan-head screws** to suspend the PVC plate cleanly above the tray floor while preserving natural mechanical switch acoustics (no EVA foam liner). The standoffs are 10 mm, not 6 mm, because the switch bodies and solder tails reach roughly 6 mm below the plate and the wires need room under them.
- **Slotted plate + 22 divider tabs:** Three straight horizontal slots (`14 mm` tall) are cut in the `2 mm` PVC plate and divided into `14 × 14 mm` switch bays using **22 scrap PVC tabs (`5 × 14 mm`)** anchored to the top and bottom slot lips.
- **RP2040 on top of the plate:** The board sits on top of the plate, behind the top row at the back-right where hands rarely reach, with USB-C facing the right edge, and its wires pass down through the `36 × 6 mm` slot. The plate top sits above the tray rim, so the USB-C cable clears the rim without any cut. The board must be raised slightly (2 mm double-sided foam pads at its two ends, clear of the slot; stack two pads if the wires crowd) so wires can run under it to its pads.

---

## Build Plan

1. **Prototype the Plate (3-key test strip)**
   - Print the 1:1 `diagrams/outdated/plate-tray-25x15.svg` template at 100% scale and verify the `100 mm` calibration ruler.
   - Cut a short test strip from the `2 mm` PVC: one `14 mm` slot and two glued `5 × 14 mm` tabs.
   - Test switch insert, removal, and keycap pull. If a switch is loose or a tab lets go, add hot glue under the switch or a reinforcing strip under the slot lips before cutting the real plate.
2. **Prep & Cut the PVC Top Plate**
   - Cut the `205 × 108 mm` top plate from the `2 mm` expanded PVC sheets, drill the 8 mounting holes (`Ø 3.2 mm`), cut the RP2040 wire slot (`36 × 6 mm`), and cut the three straight horizontal switch slots (`14 mm` tall).
   - Cut **22 divider tabs (`5 × 14 mm`)** from PVC offcuts.
3. **Fit the Switch Grid & Divider Tabs**
   - Use Outemu Brown switches and 1u keycaps as physical spacing references (`19 mm` pitch) to glue the **22 tabs (`5 × 14 mm`)** along the top and bottom edges of the horizontal slots without gluing switches permanently into the bays.
   - Dry-fit all 25 switches and test adjacent key chords for clearance.
4. **Mount Standoffs in the 25×15 Bamboo Tray**
   - Measure the tray (inner floor size, rim height, floor thickness) and check the `205 × 108 mm` plate fits with a few mm to spare. The board sits on top of the plate, so the USB-C cable passes over the rim and no notch is expected; test-fit a plug anyway.
   - Screw the plate onto the **10 mm M3 nylon standoffs** and set the assembly in the tray, so the plate holds all 8 standoffs in position.
   - Lightly scuff the bottom of the standoffs and the bamboo spots, clean away dust, and bond the standoffs with epoxy while keeping threads clear. Let it cure fully, unscrew the plate, and pull-test each standoff.
5. **Wire the Direct-Pin Matrix & RP2040**
   - Daisy-chain the `GND` line across the 25 switches using **26 AWG** black wire and run 25 individual signal leads, also black, to the RP2040 GPIOs (keeping `GP15` free, and `GP23`/`GP24` unused). Since everything is black, label each signal lead at the RP2040 end and mark the `GND` chain (tape flag or marker dots) so the two cannot be mixed up.
   - Strip with wire strippers, trim excess wire tails cleanly with precision flush cutters, and verify continuity/switch actuation on every switch with a multimeter before bolting the plate down.
   - Order: solder the switch ends of the wires first (plate upside down), then feed the free ends up through the wire slot and solder them to the RP2040 pads, then stick the RP2040 down.
   - At the RP2040 end, heat-shrink is optional insulation, not a connection. Slide a ~10 mm piece of 1.5 mm tubing onto each wire's free end, strip 3 mm and tin, solder through the pad hole, then slide the tube up to the board and shrink it. See `diagrams/wiring/heat-shrink-rp2040.svg`.
   - Fix the RP2040 to the plate with 2 mm double-sided foam pads in the middle band between its two pin rows, clear of the wire slot: about 5 × 12 mm under the left end and 9 × 12 mm under the USB-C end (the slot sits 6.5 mm from the left end and 11 mm from the right end of the board; both pads are drawn on the plate templates). Stack two pads per end if the wires crowd under the board. Add a dab of hot glue only if it works loose. Do not use the M3 screws; they are sized for the plate, not the board.
6. **Assemble & Flash Firmware**
   - Bolt the `2 mm` PVC top plate onto the **10 mm** nylon standoffs using **M3 × 6 mm** pan-head screws (holding each standoff steady while tightening so torque doesn't twist the glue bond).
   - Compile the draft QMK definition in `firmware/steno25/` (direct pins, GeminiPR steno), flash it onto the **RP2040 16MB** by dragging the UF2 onto the board in BOOTSEL mode, and test all 25 keys (both `S` and both `*`) and chording in Plover. See `docs/SOFTWARE-PLAN.md`. Javelin stays optional for later.

---

## What Is Needed

### Cart & Hardware Materials

- **1×** RP2040 Pico Pi Raspberry Dual Core Black 16MB (USB-C). Pin headers are included but not soldered; leave them off and solder the wires straight to the board's pads (headers would eat into the gap under the board).
- **1×** Bandeja De Bambu 25×15 cm Retangular Decorativa (13 mm tall, R$51.90). Swapped into the cart in place of the Mori 20×30 cm tray. Check the inner floor size on arrival (about 215 × 115 mm needed); the listing offers free returns for 30 days.
- **1×** Pack of 5× `2 mm` Expanded PVC Sheets (A4)
- **2×** Packs of 20× Outemu Brown Tactile Mechanical Switches (40 switches total: 25 keys + 15 spares). Decided: keep Brown.
- **3×** Kits of 10 black MX keycaps (30 total: 25 needed + 5 spare; R$47.40 per kit). Per the listing they are PETG, 3D printed, unpainted and blank, cross-stem MX compatible (Outemu is named), and each kit includes a free keycap remover. The listing gives no dimensions. On arrival, test-fit one on a switch: printed stems can fit tight or loose, and the caps should be at most about 18 mm wide so neighbours do not touch at 19 mm pitch.
- **1×** Pack of **10×** Espaçador Nylon Fêmea-Fêmea `10 mm`, Rosca M3 (8 needed + 2 spare). Swapped into the cart in place of the 20× `6 × 6 mm` pack.
- **1×** Pack of 50× Parafuso Cabeça Panela Phillips `M3 × 6 mm` (8 needed)
- **1×** Spool of `26 AWG` flexible **black** wire, 10 m total (about 5.6 m needed: roughly 4.8 m for the 25 signal leads and 0.8 m for the `GND` chain, both estimates). Swapped into the cart in place of the 5 m black + 5 m red variation.

### Cutting, Assembly & Soldering Tools

Already owned: soldering iron, solder wire and flux, epoxy, `Ø 3.2 mm` drill bit, data-capable USB-A to USB-C cable, Phillips screwdriver, fine sandpaper, wire strippers, multimeter.

In the cart:

- 18 mm utility knife
- 30 cm metal ruler
- A3 cutting mat
- Precision flush cutters
- Hot glue (prototype fallback in step 1, and backup for the RP2040 mounting in step 5)
- Heat-shrink tubing, 1.5 mm (2:1 shrink ratio), optional: about 30 pieces of 10 mm for the RP2040 end. Use 2 mm only if the wire measures thicker than about 1.1 mm.
- Double-sided foam pads, 3 × 3 cm, 2 mm thick (listing of 50 pcs, R$29.90) to mount the RP2040. Only 2 pads are needed; measure the thickness on arrival.

Optional extras (not in the cart):

- Optional: spare blades for the utility knife (foam PVC dulls them, but an 18 mm snap-off blade can be snapped to a fresh edge, so you may not need any)
- Optional: self-adhesive rubber feet for the tray, tweezers or helping hands, and cyanoacrylate (super glue) gel as a stronger alternative for the PVC tabs if the epoxy joints prove weak in the step 1 test.

### Software & Small Items (assumed at home)

- Software: a QMK build setup (QMK MSYS or the `qmk` command line) to compile the keyboard definition, or Javelin's tools if you choose standalone mode; Plover for chording tests.
- A printer and A4 paper for the 1:1 template, masking tape, a pencil or marker, and a pin or awl to transfer hole positions onto the PVC.
- A drill to go with the `Ø 3.2 mm` bit (confirm; a small hand drill or pin vise also works on foam PVC).

---

## Open Decisions

- **Row 1 to row 2 pitch:** 19 mm in the plate templates. It may shrink to 17-18 mm if the printed keycaps allow (the larger of 17 mm and cap depth + 1 mm), which makes one-finger chords like `H`+`R` easier. Decide after measuring the caps on arrival.
- Decided: the thumb row stays 22 mm below row 2, as drawn in the plate templates.

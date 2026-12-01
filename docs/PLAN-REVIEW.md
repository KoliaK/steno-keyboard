# Plan Review

Reviewed 2026-11-22: `reference_files/project-plan.md`, both layout references, the three shoplist screenshots and the 12 material links.

**Verdict:** the design is sound (layout, geometry, direct-pin wiring, part choices). One blocker (standoff height), a few missing items, and several risks to test before cutting. EVA foam is out by decision, so references to it below are only about the old blueprint.

**Status 2026-11-22:** the blocker and the cart gaps are resolved and the materials are bought. Open: only the arrival checks (tray inner size, keycap fit). Entries below keep their original text, with dated updates on top.

**Removed sources:** the cart and listing screenshots, `reference_files/materials-links.txt` and `diagrams/usb-cable-under-plate.svg` were deleted from the repo folder by the owner on 2026-11-22, after the purchase. Mentions of them below are historical; the findings stay here.

## Blocker

### B1. 6 mm standoffs are too short for the switches and wiring

**Resolved 2026-11-22:** 10 mm standoffs, pack of 10, applied in `reference_files/project-plan.md`. The owner swapped it into the cart.

- Plate top to switch bottom is about 5 mm for an MX switch. Under a 2 mm plate that is roughly 3 mm of switch body below the plate.
- Solder tails add more. Pin length is commonly quoted at about 3.3 mm, but I could not confirm it from a source; check the switch datasheet or measure one.
- Result: solder joints sit about 6.3 mm below the plate. A 6 mm standoff plus an epoxy layer leaves about 0 mm, so wires and joints would be crushed against the tray floor.
- The old blueprint used 10 mm standoffs. That gives about 3.7 mm of room, which is workable. 12 mm is easier for routing.
- Fix: buy M3 female-female nylon standoffs, 10 mm (or 12 mm). The M3x6 screws stay correct: 2 mm plate leaves 4 mm of thread engagement.

## Fix before ordering or cutting

### S1. Needed by the plan, not in the cart

**Update 2026-11-22:** the owner already has epoxy, the 3.2 mm drill bit, the USB-C data cable, the screwdriver, sandpaper and soldering gear. They also have wire strippers and a multimeter. Hot glue, heat-shrink and the foam pads were added to the cart; spare knife blades stay optional. Original list:

The plan lists these but the cart has none of them:

- Glue / epoxy (standoffs and PVC tabs)
- Drill and a 3.2 mm bit
- Small Phillips screwdriver (PH1 fits M3 pan head)
- Fine sandpaper or file
- Data-capable USB-A to USB-C cable
- Solder and flux (you said you have soldering tools; confirm these are included)

Used by the build but not listed in the plan at all:

- Wire strippers (flush cutters nick 26 AWG strands)
- Multimeter (step 4 says "verify continuity")
- Spare utility-knife blades (optional; an 18 mm snap-off blade can be snapped to a fresh edge)
- Heat-shrink or tape for wire joints, tweezers or helping hands
- Pencil or scriber, masking tape
- Pin headers: not needed. They come with the RP2040 unsoldered and stay off; wires go straight to the pads (confirmed by the owner, 2026-11-22)

### S2. Keycaps

**Update 2026-11-22:** each pack has 10 keycaps, so 3 packs give 30 (25 needed, 5 spare). The owner says they are 3D printed, so they are identical single-key (1u) caps and the row-profile concern no longer applies. The remaining risk is stem fit (printed stems can be tight or loose) and width: test one on arrival. Listing checked from `reference_files/keycaps.png` to `keycaps4.png` (2026-11-22): kit of 10 black caps plus a keycap remover, R$47.40, PETG, 3D printed, unpainted (blank), cross-stem MX compatible (Outemu is named), seller SHOPBVSCUSTOM with free 30-day returns. No dimensions are given. The photos show identical caps with a sloped top, at a footprint that looks like standard 1u next to white caps (not measured). Optionally ask the seller for the width and height.

- The original concerns (pack size, row-sculpted profiles, printed legends) are settled by the listing: 3 kits of 10 identical blank caps.

### S3. RP2040 mounting and wiring is unspecified

- The board sits on top of the plate over the 36x6 mm wire slot, so it covers the slot; it must be raised (foam pads, see below) for the wires to reach its pads from below. The listing includes pin headers, unsoldered; they stay off.
- The board appears to be a YD-RP2040-style clone (unverified). On that board GP23 drives the RGB LED and GP24 is the user button (per the 16MB board page); GP25 is unconfirmed. Keep these three out of the 25-pin map.
- "GP15 free" implies a 26-pin budget. Write the full pin map down before wiring.
- Decided (2026-11-22): tape, no M3 screws. Solder the switch ends first, then the free ends to the board's pads, then fix the board with 2 mm double-sided foam pads (3 x 3 cm listing, R$29.90) cut to about 5 x 12 mm (left end) and 9 x 12 mm (USB-C end), placed between the pin rows and clear of the wire slot, stacking two if wires crowd, plus a dab of hot glue only if it works loose. Correction 2026-11-22: the earlier 15 x 20 mm size would have covered part of the wire slot. The raised gap lets the wires run under the board to its pads. If the board has 2 mm mounting holes, M2 screws with nylon spacers also work; check on arrival.
- Rejected foam listings: black EVA sealing tape (25 mm x 3 mm x 10 m, R$19.73, single-sided, so it would not stick to the board) and 3M 9448A tissue tape (10 strips, R$34.90; 3M's data sheet gives about 0.15 mm total thickness, so the "2mm" in the title looks wrong and it would not create a gap). Source: [3M 9448A product page](https://www.3m.com/3M/en_US/p/d/b40070491/).
- Chosen foam listing (`reference_files/foam-tape.png`, overwritten twice while comparing): double-sided black foam pads, 3 x 3 cm, 2 mm, 50 pcs, R$29.90. Matches the plan (double-sided, no hot glue needed). The photos show thick foam, consistent with 2 mm, but that seller's earlier title was wrong, so measure the thickness on arrival. Stack two pads if wires crowd under the board. Cut one pad to about 5 x 12 mm and another to about 9 x 12 mm (zones are drawn on the plate templates). The "3M" branding is unverified and does not matter for this use.

### S4. USB-C cable exit

**Resolved 2026-11-22:** with the board on top of the plate in the 25 x 15 layout, the USB-C port sits roughly 17 mm above the tray floor (10 mm standoff, 2 mm plate, 2 mm pad, board and receptacle; estimate) while the 13 mm tray rim is at most 13 mm high. The plug clears the rim, so no notch is expected. Test-fit when the tray arrives.

### S5. Switch retention in 2 mm foam PVC

- MX plates are specified at 1.5 mm. 2 mm is marginal for the clips, and foam PVC is soft.
- The divider tabs are held only by their 5 x 2 mm end faces butt-glued to the slot lips. If the switch clips bear on the tabs (MX clips latch on two opposite sides), insertion and keycap-pull forces land on those small joints.
- Test first: build a 3-key test strip, then do insert, remove and keycap-pull tests. If loose, options are a dab of hot glue under each switch, or a reinforcing strip under the slots.

### S6. Gluing nylon standoffs to a finished bamboo tray

- Nylon is hard to bond, and oiled or lacquered bamboo is also a poor surface. Scuffing helps but may not be enough, and the plan itself warns about torque twisting the bond.
- Safer: screw the plate onto the standoffs and glue them with the plate in place as an alignment jig, so all 8 holes line up, then pull-test.
- If the bond is weak, fall back to through-screws from below (drill the tray floor, longer M3 screws).

### S7. The blueprint JPG is out of date

`reference_files/layout-reference2.jpg` disagrees with the plan and the SVG:

| Item | Blueprint JPG | Plan / SVG |
|---|---|---|
| Switches | Linear MX | Outemu Brown (tactile) |
| Standoffs | 10 mm, 8 labelled but 6 drawn | 10 mm (corrected, see B1), 8 holes in the templates |
| Base | Solid 15 mm slab, hanging hole, juice groove | Shallow bamboo tray |
| Liner | 2 mm EVA foam | None (decided) |
| Feet | 2 mm silicone feet | Not planned, not in cart |
| Thumb row spacing | About 19 mm, same as other rows | 22 mm in the SVG (rows 1 to 2 are 19 mm) |

Treat the plate templates in `diagrams/plate/` as the authority for geometry. Decided 2026-11-22: keep the 22 mm thumb-row gap (the owner prefers the thumbs a bit lower).

### S8. Switch type

**Decided 2026-11-22: keep Outemu Brown.** The owner has strong fingers and already types steno on Ekko lavender switches.

Outemu Brown is tactile and usually heavier than light linears. Steno means many keys at once, so many people prefer light linear switches. Not wrong, but the blueprint said linear; make it a deliberate choice.

### S9. Firmware is not "flash and go"

**Update 2026-11-22:** decided on QMK with GeminiPR and Plover. A draft definition is in `firmware/steno25/` and the steps are in `docs/SOFTWARE-PLAN.md`. Javelin stays optional for later.

- QMK's RP2040 docs list only generic predefined boards; a YD-RP2040 likely needs a custom handwired keyboard definition (direct pins, steno enabled).
- You flash QMK or Javelin, not both at once. Check Javelin's supported-board list for this board and 16 MB flash before committing to standalone mode.
- The plan has no firmware-authoring step. The roadmap adds one.

### S10. Tray alternatives (checked 2026-11-22)

**Decided 2026-11-22: option A, the 25 x 15 cm tray, with `diagrams/outdated/plate-tray-25x15.svg`.**

Two smaller trays were screenshotted. Neither listing gives the inner floor size, so every fit below is an estimate.

| Tray | Outer (mm) | Height | Price | Fits the current 240 x 135 plate? |
|---|---|---|---|---|
| Mori (was in the cart) | 300 x 200 | not listed | R$33.49 | Yes |
| Option A, `reference_files/alternative bamboo tray 25x15cm.png` | 250 x 150 | 13 mm | R$51.90 (8% off with coupon) | No: the inner floor is likely under 240 mm |
| Option B, `reference_files/alternative bamboo tray 28x11x1,5cm.png` | 280 x 110 | 15 mm | R$27.53 | No: narrower than the plate's 135 mm |

- The keys only need 185 x 55 mm. The 240 x 135 plate is mostly margin (27.5 mm left and right, 42 mm above the keys for the RP2040, 38 mm below).
- A compact plate of about 205 x 105 mm keeps the RP2040 above the keys (10 mm margins). That fits option A.
- A compact plate of about 205 x 80 mm moves the RP2040 to the right of the thumb row, where 57 mm is free (the board box in the SVG is 53.5 mm). That fits option B, if its inner floor is at least about 215 x 90 mm.
- Either way the template had to be redrawn (plate size, 8 hole positions, RP2040 position, wire slot); done, see the last bullet.
- With 10 mm standoffs the plate top sits about 12 mm above the tray floor, near or above the rim of a 13-15 mm tray (floor thickness unknown). The USB-C cable may then clear the rim without a notch. Verify on arrival.
- Recommendation at the time: option B for price and closeness to the key block, option A as the safer change. The owner chose A.
- Templates drawn 2026-11-22 (1:1, A4 landscape, tray outline dashed for reference): `diagrams/outdated/plate-tray-25x15.svg` and `diagrams/outdated/plate-tray-28x11.svg`. Same key geometry as the original (19 mm pitch, 14 mm bays, 22 tabs, thumb row 22 mm below row 2). Every hole sits at least 3.4 mm from any slot or the plate edge.

| | Plate for 25 x 15 tray | Plate for 28 x 11 tray |
|---|---|---|
| Plate size | 205 x 108 mm | 205 x 80 mm |
| RP2040 | Above the keys, 10 mm clear of row 1 | Beside the thumb row, 4 mm below row 2's slot |
| Inner floor needed (estimate) | About 215 x 115 mm | About 215 x 90 mm |
| Tray price | R$51.90 | R$27.53 |
| Risk | Low: plenty of room | Higher: tight height, one screw head 2.2 mm from the RP2040 |

### S11. RP2040 under the plate (checked 2026-11-22)

**Decided 2026-11-22: not used.** The owner keeps the RP2040 on top of the plate, behind the top row, and wants neither a 90 degree cable nor a cut in the rim. Kept below for reference.

The owner worries a hand would touch the board on top of the plate. Putting it under the plate is feasible in both new layouts, because no switch sits over the board's area (right of the thumb row in the 28 x 11 plate, above row 1 in the 25 x 15 plate).

- Height: the cavity is about 10 mm (the standoffs). The board is 1.6 mm plus a USB-C receptacle of roughly 3 mm (typical; verify on the real board), about 5 mm in total, or about 7 mm on a 2 mm foam pad. That leaves roughly 3 mm to the plate underside (estimate), enough for wires soldered on top.
- Mount: components facing up, stuck to the tray floor with a foam pad or hot glue. Solder the wires down through the pad holes from above; the joints then sit on the underside, so the pad or glue must lift the board about 1 mm.
- Plate: the 36 x 6 mm wire slot, the RP2040 box and the foam pad zones are no longer needed, so the plate stays solid. In the 28 x 11 layout the plate height could drop from 80 to 75 mm. Keep the standoffs clear of the board's footprint on the floor.
- USB-C cable: the plug sits at floor level, probably below the rim top (the rim is roughly 10 mm above the floor if the floor is about 5 mm thick; estimate). The owner does not want to cut the rim, so use one of these instead (test-fit on the real tray first). (a) Put the board on top of the plate in the 25 x 15 layout, at the back above row 1 where hands rarely reach; the plate top sits above the rim, so the cable clears it. (b) Keep the board under the plate and use a 90 degree (L-shaped) USB-C data cable: let the board's USB end poke about 5 mm past the plate edge so the plug head and cable rise beside the plate and drape over the rim. The gap between plate edge and rim is about 27 mm in the 28 x 11 tray if the plate is centred (estimate), enough for the plug head. Fallback if a notch is ever needed: tape the cut line, drill a row of overlapping 6 mm holes inside it, pare to the line with a chisel and sand. Diagram: `diagrams/usb-cable-under-plate.svg`.
- BOOT/RESET and the RGB LED are hidden. Flash the first firmware before closing up, add a bootloader keycode to the keymap, or drill a 3 mm access hole in the plate above the BOOT button.
- Service: leave 3-4 cm of slack on the wires so the plate can be lifted and flipped without desoldering.
- Heat is not a concern: the board draws a fraction of a watt.
- The heat-shrink diagram would flip: wires enter the pad holes from above instead of below.
- Recommendation: do it with option (b). The costs are one 90 degree USB-C data cable and a stricter assembly order (board fixed to the floor before the plate goes on). Confirm the rim height and floor thickness when the tray arrives.

### S12. Layout review (2026-11-22)

**Verdict:** keep it as drawn. The layout follows the standard steno machine geometry.

- The rows `S T P H * F P L T D` and `S K W R * R B G S Z` are the standard layout. The two `S` keys and two `*` keys cover the machine's tall `S` and the two star keys (Plover's Gemini PR protocol has `S1/S2` and `*1/*2`).
- The vowels sit where they do on a machine: `A` under the third left column (`P/W`), `O` under the fourth (`H/R`), `E` under the first right column (`F/R`), `U` under the second (`P/B`).
- One `#` in the middle of the thumb row replaces the machine's number bar. The owner took this layout from "Inner thumbers" on Typey Type; the screenshot `reference_files/inner-thumbs-layout.png` shows the identical key arrangement (checked 2026-11-22). Digits are `#` plus the finger keys, which either thumb can press. `5` (`A`) is the only digit that needs both thumbs, because `A` and `#` are two keys apart; the owner is fine with that. A second `#` at the left end of the thumb row is not needed.
- There are no `Fn`, `Pwr` or `Res` keys. Plover does not need them; mode switches can be dictionary entries.
- Row pitch (rows 1 to 2): the owner wants it as small as possible for one-finger chords like `H`+`R`. Three limits apply. (1) Keycap depth: the pitch must be at least the cap depth plus about 1 mm; the printed caps are not measured (the listing gives no size) and standard MX caps are about 18 mm. (2) The MX switch top housing is 15.6 mm ([CHERRY MX Developer Information](https://www.cherrymx.de/en/dev.html)), so 16 mm is a hard floor. (3) The foam PVC web between the two row slots is the pitch minus 14 mm: 17 mm leaves a 3 mm web, 16 mm a fragile 2 mm web. Rule: row pitch = the larger of 17 mm and (cap depth + 1 mm). With caps of about 18 mm that stays 19 mm; with caps of 16 mm or less it can drop to 17 mm. Decide after measuring the caps; the templates can be regenerated (the plate gets shorter by the difference). The 19 mm column pitch can stay, since it does not affect vertical pairs.
- The plate is flat and unstaggered, like a machine.

## Verified OK

- **Steno layout:** top row `S T P H * F P L T D`, bottom row `S K W R * R B G S Z`, thumbs `A O # E U` match standard steno. 25 keys = 23 unique steno keys plus a duplicated `S-` and `*`.
- **Geometry (from the SVG):** 19 mm pitch, 14 mm bays, 5 mm tabs. Slots are 185, 185 and 90 mm long; dividers 9 + 9 + 4 = 22 tabs; key centres line up with bay centres. The original plate (240 x 135 mm) and the new 205 x 108 mm plate both fit an A4 sheet; the templates print on A4 landscape.
- **Reference pitch and cutout:** 19.05 mm pitch and 14 x 14 mm cutout are the standard figures; 19 mm is fine.
- **Direct-pin wiring:** no diodes, no ghosting, full rollover. Right choice for steno.
- **Screws vs standoffs:** M3x6 into a 2 mm plate plus standoff works.
- **Plan vs cart quantities:** all match after the swaps (see the completeness check).
- **Wire:** about 4.8 m for signals (with generous slack; recomputed 2026-11-22 for the 205 x 108 plate) plus about 0.8 m for ground is needed (estimate). 10 m total is enough. Decided 2026-11-22 (revised): all black, 10 m, replacing the 5 m black + 5 m red variation. About 5.6 m is needed, so 10 m leaves a comfortable margin. With one colour, label the signal leads and mark the GND chain.
- **Tools you have covered:** cutters, knife, 30 cm ruler, A3 mat, soldering gear.

## Completeness check (2026-11-22)

| Need | Where it comes from | Status |
|---|---|---|
| RP2040 board | Cart | Ok. Headers stay unsoldered |
| 25 switches | Cart, 40 | Ok; Outemu Brown confirmed by the owner |
| 25 keycaps | Cart, 3 packs of 10 (R$142.20) | 30 caps, 5 spare; 3D printed, so test stem fit on arrival |
| Wire | Bought: 10 m black (owner, 2026-11-22) | About 5.6 m needed (4.8 m signals, 0.8 m GND; estimate). All black, so label the leads |
| PVC plate and tabs | Cart, 5 A4 sheets | Ok |
| Tray | 25 x 15 listing | Bought (owner, 2026-11-22); inner floor size unverified |
| 8 standoffs, 10 mm | 10-pack | Bought (owner, 2026-11-22) |
| 8 screws M3x6 | Cart, 50 | Ok |
| 2 foam pads | 50-pack listing | Bought (owner, 2026-11-22) |
| Heat-shrink 1.5 mm | Optional | Bought (owner, 2026-11-22) |
| Knife, ruler, mat, cutters, hot glue | Cart | Ok |
| Glue gun, epoxy, 3.2 mm bit, USB cable, screwdriver, sandpaper, strippers, multimeter, soldering gear | Owned | Ok |
| QMK build setup, Plover | The PC | Was missing from the plan; added |
| Printer, A4 paper, tape, pencil, awl or pin | Assumed at home | Was missing from the plan; added |
| A drill to go with the 3.2 mm bit | Assumed | Confirm |
| Rubber feet, tweezers, super glue gel | Optional | Nice to have |

Verdict: the parts and tools are covered, and the owner bought them on 2026-11-22. The final cart was not seen by Claude because the shoplist screenshots predate the changes. The two real gaps were on the software and small-items side, now in the plan. The switch type and the keycap count are settled; only the stem fit of the printed keycaps remains to be tested on arrival.

## Shoplist reconciliation

Prices are line totals from the screenshots. Sum: R$502.14. This is the original cart: since then the tray, standoffs and wire were swapped and the foam pads, heat-shrink and hot glue were added (final cart not seen).

| Cart item | Qty | R$ | Plan match | Link check |
|---|---|---|---|---|
| Parafuso Phillips M3x6, 50 pcs | 1 | 17.50 | Yes | Slug matches |
| Alicate de corte de precisao | 1 | 19.00 | Yes | Catalog link, unverified |
| Estilete 18 mm | 1 | 19.98 | Yes | Catalog link, unverified |
| Regua de metal 30 cm | 1 | 13.99 | Yes | Slug matches |
| Base de corte A3 45x30 cm | 1 | 31.99 | Yes | Slug matches |
| Switch Outemu Brown, 20 pcs | 2 | 79.80 | Yes (40 = 25 + 15 spare) | Catalog link, unverified |
| RP2040 Pico Black 16 MB | 1 | 34.99 | Yes | Catalog link, unverified |
| Espacador nylon femea 6x6 M3, 20 pcs | 1 | 29.49 | Height wrong (B1) | Slug matches |
| Placas PVC expandido 2 mm A4, 5 pcs | 1 | 29.99 | Yes | Slug matches |
| Cabo 26 AWG, 5 m black + 5 m red | 1 | 49.72 | Yes | Slug matches |
| Bandeja de bambu Mori 20x30 | 1 | 33.49 | Yes | Slug matches; dimensions unverified |
| Keycaps preto | 3 | 142.20 | Unknown (S2) | Slug matches; contents unverified |

## Links

All 12 Mercado Livre links returned HTTP 403 to automated fetching, so nothing was verified from the listings by Claude. Four of the links are opaque catalog IDs; by cart order they are the flush cutter, knife, switches and RP2040 board.

The owner has since checked the RP2040 headers, the keycap kits and the wire variation. What remains is checked on arrival (see `docs/ROADMAP.md`, Phase 1):

- Tray: inner floor size, rim height, floor thickness
- Keycaps: width and stem fit
- Standoffs: length, outer diameter, female-female
- Foam pads: thickness
- Wire: outer diameter

## Sources

- [Switch Dimensions and Physical Specifications (ai03 wiki)](https://wiki.ai03.com/books/case-and-plate-design/page/switch-dimensions-and-physical-specifications/revisions/97): plate 1.5 mm, plate top to PCB top 5 mm, 14 x 14 mm cutout, 19.05 mm spacing
- [CHERRY MX Developer Information](https://www.cherrymx.de/en/dev.html): switch housing dimensions
- [YD-RP2040 16MB](https://sites.google.com/view/raspberrypibuenosaires/yd-rp2040-16mb): GP23 RGB LED, GP24 user button
- [QMK RP2040 docs](https://docs.qmk.fm/platformdev_rp2040): predefined boards only

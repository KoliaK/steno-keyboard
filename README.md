# Steno25: a handwired 26-key stenotype

A cheap, handwired stenotype keyboard: 26 MX-style switches soldered directly to an RP2040 board, no PCB and no diodes. It runs [QMK](https://qmk.fm) with the GeminiPR protocol and works with [Plover](https://www.openstenoproject.org/plover/).

![The finished keyboard](reference_files/building-process-photos/build-finished-and-working.png)

The build is finished and working (November 2026). Everything here is the record of how it was designed and made, so you can copy it, change it, or learn from the mistakes.

## At a glance

| | |
|---|---|
| Keys | 26 MX-style switches (Outemu Brown, tactile), blank 3D-printed PETG keycaps |
| Layout | The Typey Type "Inner thumbers" layout in straight rows, 21 mm pitch, plus one extra `MOD` key |
| Controller | RP2040 board (16 MB, USB-C), wires soldered straight to the pads, headers left off |
| Matrix | None: 26 switches on 26 GPIOs, shared GND chains |
| Plate | 240 x 159 x 2 mm expanded PVC, every hole (14 x 14 mm) cut by hand |
| Mounting | Plate on M3 nylon standoffs in a shallow tray; the board sits on top of the plate, so the USB-C cable needs no cut in the tray |
| Wire | 26 AWG, 63/37 tin-lead solder |
| Firmware | QMK, `STENO_PROTOCOL = geminipr`, built with GitHub Actions |

## Layout

```text
S T P H * F P L T D
S K W R * R B G S Z
    A O # E U
MOD
```

The left `S` and the `*` each exist as two switches, one per row, and both send the same steno key. `MOD` (GP15) is a hold-layer key: while it is held, the keyboard types ordinary keys (arrows, Backspace, Enter, copy and paste, Alt+Tab as a two-key chord and so on) instead of steno, so you do not need a second keyboard on the desk. The bootloader is a two-key chord (`MOD` + `#` + `Z`), so it cannot be hit by accident.

## What is in the repo

```text
firmware/             QMK keyboard definition (steno25/), the GitHub Actions workflow, compiled .uf2 backups
diagrams/plate/       1:1 plate map for marking the PVC, measures tables, generator script
diagrams/wiring/      wiring overview, soldering and heat-shrink diagrams, generator script
diagrams/cardboard-test/  spacing tests and print sheets
diagrams/outdated/    superseded layouts (kept for history)
docs/                 roadmap, software plan with the pin map, plan review
reference_files/      the plan, layout reference, build photos
```

`diagrams/README.md` lists every diagram.

## Build it yourself

1. **Plan.** `reference_files/project-plan.md` has the design choices, parts and tools. `docs/PLAN-REVIEW.md` records what was checked and decided, with dates.
2. **Cut the plate.** Print `diagrams/plate/plate-21mm-rows-layout.svg` at 100% on A4 landscape (check the 50 mm scale bar), then follow `diagrams/plate/plate-21mm-rows-measures.md`. To change the layout, edit the GEOMETRY block of `diagrams/plate/make_plate_21mm_rows.py` and rerun it (Python 3, no dependencies beyond the standard library).
3. **Wire it.** `diagrams/wiring/wiring-overview.svg` shows which GPIO each key goes to. Solder one wire per switch to its pad, and chain the other leg of each switch to GND. The pin map is also in `docs/SOFTWARE-PLAN.md` and in `firmware/steno25/keyboard.json`; the two must match what you actually wired.
4. **Flash.** Hold BOOT while plugging in the board, then drag `firmware/compiled-backups/2026-11-27/handwired_steno25_default.uf2` onto the `RPI-RP2` drive. To change the firmware, copy `firmware/steno25/` into `keyboards/handwired/steno25/` of a QMK fork; `firmware/build_steno25.yml` is a workflow that builds it on GitHub Actions. Steps are in `docs/SOFTWARE-PLAN.md`.
5. **Use it.** In Plover, choose Gemini PR as the machine and set the serial port (Configure, Machine, Options).

## Lessons learned

- **Do not leave 2 mm of PVC between holes.** It breaks. 7 mm (21 mm pitch) holds.
- **Tilted hands looked nice but were too hard to mark by hand.** Straight rows are far easier to measure and cut accurately, and the layout still works.
- **Cardboard first.** A cardboard stencil with real switches and caps showed the spacing problems before any PVC was cut.
- **Test the controller alone before soldering.** The board was flashed and checked in Plover with a wire touched to the pads before any switch was wired.
- **No diodes, no matrix:** direct pins make the wiring and the firmware trivial, at the cost of using almost every GPIO.

## Notes on the docs

The docs are a working log, written while building. Some pages (for example the early phases of `docs/ROADMAP.md` and the files in `diagrams/outdated/`) describe plans that were later replaced; each is dated, and the newest decision wins. Part prices were in Brazilian reais from Mercado Livre listings and are not repeated here.

## Credits

The layout is the "Inner thumbers" layout shown on [Typey Type](https://didoesdigital.com/typey-type/). Steno software is [Plover](https://www.openstenoproject.org/plover/) by the Open Steno Project; firmware is [QMK](https://qmk.fm).

## License

MIT, see `LICENSE`. The Typey Type layout image in `reference_files/` belongs to its authors.

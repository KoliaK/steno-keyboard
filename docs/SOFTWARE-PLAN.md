# Software Plan

Written 2026-11-22 while the parts are in transit. The firmware draft is in `firmware/steno25/`.

## Decision

| Piece | Choice | Role |
|---|---|---|
| Firmware on the RP2040 | **QMK**, `STENO_PROTOCOL = geminipr` | Reads the 26 switches and sends strokes to the computer over a USB serial port |
| Program on the computer | **Plover** (Gemini PR machine) | Turns strokes into text using the dictionaries |
| Javelin | **Not now** | Optional later: standalone steno with the dictionary stored on the keyboard |

Plover is not firmware. The board needs firmware to exist as a steno keyboard at all (QMK or Javelin), and Plover then reads it like a steno machine. You flash one firmware at a time, and swapping is a drag-and-drop UF2 file, so starting with QMK does not lock Javelin out.

## Why QMK with Plover first

- **Matches your layout.** GeminiPR keeps the two `S` keys, the two `*` keys and the number bar as separate keys (the QMK docs say it can tell top and bottom `S` apart). Your layout needs exactly that.
- **Documented path for a handwired board.** QMK describes direct pins in `keyboard.json` with `"processor": "RP2040"` and `"bootloader": "rp2040"`; the draft follows that shape.
- **Easy to undo.** Hold BOOT while plugging in and the board shows up as a drive.
- **Javelin on a custom board is the unknown.** The Javelin project builds for a named board (`JAVELIN_BOARD=...`) or through its online firmware builder, and its docs point to a 16 MB RP2040 for on-device dictionaries, which your board has. I could not confirm that a handwired 25-key board is supported without adding a board definition to its source. Check its board list when the keyboard works.
- **Plover HID is the other QMK option.** It is mutually exclusive with GeminiPR and only understood by Plover 5.1.0 or newer. GeminiPR is the more established path, so use it first.

## What to do while waiting

Plover is already installed (owner, 2026-11-22). Then pick how to build the firmware.

**Route A (chosen 2026-11-22): GitHub Actions, the routine you use for your Scylla.** Nothing to install on the PC. Build errors only show up in the Actions log after each push.

QMK's userspace template is for keymaps of keyboards that already exist in QMK, and its README says: "You must still fork the main QMK repository if writing firmware for a *new* keyboard." So the keyboard lives in a fork of `qmk/qmk_firmware`. Update 2026-11-22: the build now runs inside that same fork with one workflow file, so a separate `qmk_userspace` repo is not needed (the owner deleted it).

1. Done: `KoliaK/qmk_firmware` is forked, and its `master` holds `keyboards/handwired/steno25/` (the four files from `firmware/steno25/`).
2. Copy `firmware/build_steno25.yml` from this repo to `.github/workflows/build_steno25.yml` in your `qmk_firmware` clone (a local folder next to this repo), then commit and push to `master`.
3. Open the Actions tab of your fork, choose `Build steno25 firmware` in the workflow list and press Run workflow. It also runs by itself on pushes that touch the keyboard folder or the workflow file.
4. When it finishes, open the run and download the `steno25-firmware` artifact. It is a zip with `handwired_steno25_default.uf2` inside.

The workflow copies QMK's own userspace build (same container image `ghcr.io/qmk/qmk_cli:latest`, same dependency and `qmk_home` steps, same action versions) and builds inside the firmware repo instead. It has not been run yet.

**Route B: local build.**

1. Install QMK MSYS from `msys.qmk.fm`, open its terminal and run `qmk setup`.
2. Copy the draft: `cp -r <path to this repo>/firmware/steno25 ~/qmk_firmware/keyboards/handwired/steno25`
3. Compile: `qmk compile -kb handwired/steno25 -km default`. The `.uf2` appears in `~/qmk_firmware`.

Route B is quicker for fixing errors because they show up instantly, and it is about the same effort as Route A now that Route A needs two forks.

**Run history.** Run #1 (2026-11-22, started by hand on commit 940d6f5, the untouched template): the build job passed with the warning "No files were found with the provided path: *.bin *.hex *.uf2", and the publish job failed with "Artifact not found for name: Firmware". Cause: the fork had no keyboard and no build target, so nothing was built. The workflow itself is healthy. That fork was deleted by the owner on 2026-11-22 and is no longer needed.

**Run 2 (2026-11-22, id 45084620550, started by the push of `7f4351c`): success.** The job `Build steno25` took 1 min 34 s: checkout 46 s, build 18 s, upload 1 s. It produced the artifact `steno25-firmware` (20,852 bytes, a zip with the `.uf2`, kept until 2027-02-20). So the keyboard definition, the `STN_` keycodes, the `keymap_steno.h` include and the workflow all work as written. The same push also started QMK's own CI in the fork (CLI CI, Lint Format, Regenerate Files, Unit Tests and others); they are noise, and the heavy `CI Build Major Branch` was skipped.

**Firmware file checked 2026-11-22:** `firmware/compiled-backups/2026-11-22/handwired_steno25_default.uf2` is in this repo (54,272 bytes, sha256 `75cae09df4f67296713bb32c00407944de923a132d7df87bfc1c7c516f6e05c5`). Claude verified that it is a well-formed UF2 for the RP2040: 106 blocks of 256 bytes at contiguous flash addresses from `0x10000000`, family id `0xE48BFF56`, a correct boot2 checksum and a valid reset vector. The USB descriptors inside carry the name `steno25`, the maker `handwired` and VID/PID `FEED:5025`, so it is the keyboard definition from `firmware/steno25/`. A file check cannot show that the pin map or the steno strokes work; that needs the board.

**Userspace fork:** the owner deleted `KoliaK/qmk_userspace` on 2026-11-22. Nothing depends on it.

**Firmware fork, checked 2026-11-22:** `KoliaK/qmk_firmware` is a public fork with `master` as its default branch. Its commit `894a38e` ("add steno25 firmware files") holds `keyboards/handwired/steno25/` with the four files, and their sizes match `firmware/steno25/` exactly (484, 2182, 197 and 715 bytes); `keyboard.json` reads the same. The local clone at a local folder next to this repo is clean, on `master`, at the same commit. The fork's Actions tab lists QMK's own CI workflows (Lint Format, Unit Tests and so on): you do not run any of them. The one to run is `Build steno25 firmware`, after step 2.

**Hardware, 2026-11-24 (owner):** the board booted with the default flash settings (no extra boot2 define needed), enumerated as `COM10`, and Plover in Gemini PR mode showed the correct strokes from a wire-touch test. Still untested: the pin map against real wiring.

## Flashing: how it differs from your Scylla

The drag-and-drop part is the same: the board shows up as a drive and you drop the `.uf2` on it. Getting into that mode is different:

- A bare RP2040 board has no built-in double-tap of the reset button like the Scylla. For the first flash, hold BOOT while plugging in USB (or hold BOOT and tap RESET).
- Once QMK is running, you can switch on double-tap reset by uncommenting the lines in `firmware/steno25/config.h`. The board's RST button was tested on 2026-11-24 and does reset the chip, so this should work; double-tap itself is untested.
- The other way in, once QMK is running, is to hold the MOD key (the 26th key, matrix position row 0, column 0, which is QMK's default bootmagic key) while plugging in (bootmagic).

## Pin map

There is no PCB: every switch gets one wire to its own GPIO pad on the RP2040 board and one wire to the shared GND chain. The table below is the default in `keyboard.json`, redone on 2026-11-27 for the final layout (26 keys: the 26th key sits between the two left rows at their outer end). It follows the two pad rows of the board with USB-C up: the left row is GP0 to GP15, the right row is GP16 to GP22 and GP26 to GP28, so the left hand, the `*` keys, the thumbs and the 26th key go to the left row and the right hand goes to the right row.

| Group | Key to GPIO |
|---|---|
| Left hand, outer to inner column | `S` top `GP0`, `S` second `GP1`, `T` `GP2`, `K` `GP3`, `P` `GP4`, `W` `GP5`, `H` `GP6`, `R` `GP7` |
| `*` keys | top `*` `GP8`, bottom `*` `GP9` |
| Thumbs | `A` `GP10`, `O` `GP11`, `#` `GP12`, `E` `GP13`, `U` `GP14` |
| 26th key (hold layer) | `GP15` |
| Right hand, outer to inner column | `D` `GP28`, `Z` `GP27`, `T` `GP26`, `S` `GP22`, `L` `GP21`, `G` `GP20`, `P` `GP19`, `B` `GP18`, `F` `GP17`, `R` `GP16` |

- **Order on the pads:** going down the left pad row (USB-C end at the top) the pads are GP0, GP1, GND, GP2 and so on to GP15, so the keys sit in the same order as on the plate, outer left hand first. On the right row the order from the top is GP28, GP27, GP26, GP22 to GP16, so the outer right-hand keys come first. Read from the board photo `reference_files/building-process-photos/RP2040.png`; check the labels on the board.
- **Unused on purpose:** `GP23` (RGB LED), `GP24` (user button), `GP25` and `GP29`.
- **Keymap:** layer 0 is the steno layer. The 26th key is called **MOD**: it is `MO(1)`, and while it is held layer 1 (a draft "desk" layer, set 2026-11-27) gives ordinary keys. Left top row: `S` Escape, `T` Shift, `P` copy, `H` paste. Left second row: `S` Win, `K` Ctrl, `W` Alt, `R` Tab (Alt+Tab is the chord `W` + `R`; changed 2026-12-04, a one-key Alt+Tab closes the switcher at once). Thumbs: `A` cut, `O` Space, `E` undo, `U` redo. Top `*` Backspace, bottom `*` Enter. Right top row: `F` Ctrl+A, `P` Up, `L` Ctrl+S, `T` Page Up, `D` Delete; right second row: `R B G` Left Down Right, `S` Page Down. Home and End are dropped (owner does not use them). The bootloader is MOD + `#` + `Z` held together (custom keycodes in `keymap.c`; it only resets when both are down). No free keys are left on the layer. Whether the steno build also sends ordinary keycodes while Plover is running is unverified until tested.
- **You do not have to follow this table when soldering.** The pads on the board are labelled with their GP numbers. Wire each switch to any labelled pad that is convenient, write down what you wired, and then edit the `direct` table in `keyboard.json` to match. Only the firmware table has to agree with reality.
- Every switch also needs its second leg on the GND chain; one GND pad on the board is enough for the chain.
- A picture of all of this is in `diagrams/wiring/wiring-overview.svg` (redone 2026-11-27 for the 26-key layout: one switch, the board's pads with their keys, and the plate with wires and GND chains). `diagrams/wiring/make_wiring_overview.py` regenerates it.

## When the parts arrive

1. **Board alone, before any soldering.** Hold BOOT while plugging in USB. A drive named `RPI-RP2` appears. Drag `firmware/compiled-backups/2026-11-22/handwired_steno25_default.uf2` from this repo onto it. The board restarts and a new COM port appears in Device Manager.
2. **Plover.** Configure, Machine tab: choose Gemini PR, then click the options button next to it and set Port to the new COM port (`COM10` on 2026-11-24), baud 9600. Apply. Without the port set, the main window shows Disconnected. Open the paper tab.
3. **Test without switches.** Touch a wire from a GND pad to a labelled GPIO pad and the matching key shows up as a stroke on the paper tab. This checks the firmware and the pin map before anything is glued.
4. **After wiring,** press every key (both `S`, both `*`, the `#`, the 26th key and its desk layer) and compare with the table.
5. **Bootloader later.** With the firmware running, hold the MOD key while plugging in to reach the bootloader (bootmagic), or press MOD + `#` + `Z` once QMK is running, use the BOOT button, or enable double-tap reset (see above).

## If something goes wrong

| Symptom | Likely cause and fix |
|---|---|
| No `RPI-RP2` drive | Cable is charge-only, or BOOT was not held while plugging in |
| Drive shows up but no COM port after flashing | Firmware did not boot: try another QMK flash define for this board (see the QMK RP2040 page), or confirm `STENO_ENABLE` built in |
| A key does nothing or sends another key | The `direct` table does not match the wiring: fix `keyboard.json` and reflash |
| Several keys fire at once | A signal wire touches the GND chain or a neighbour; check with the multimeter |
| Plover says Disconnected | The port is not set in the Gemini PR options (Configure, Machine, Options). Set it, then click the refresh arrow; replug the board if the port is missing |
| Plover shows no port | Close other programs that hold the port, replug, pick the port again |

## Not verified

- The pin map against real wiring (boot, flash and Gemini PR strokes were confirmed on 2026-11-24 with a wire-touch test).
- Confirmed 2026-11-22: `firmware/build_steno25.yml` builds as written, and the draft compiles with the `STN_` keycodes and the `keymap_steno.h` include.
- That the compiled firmware really sends the right strokes: only a test with Plover and the board can show it.
- The editor's red squiggle on `#include "keymap_steno.h"` is only the editor not finding QMK's headers; the build accepts the include.
- Whether Javelin supports this handwired layout without a custom board definition.
- The physical pad order on the real board.

## Sources

- [Stenography in QMK](https://docs.qmk.fm/features/stenography): `STENO_ENABLE`, `STENO_PROTOCOL`, GeminiPR, `STN_N1`, Plover HID
- [Raspberry Pi RP2040 in QMK](https://docs.qmk.fm/platformdev_rp2040): RP2040 support, GP pin names, double-tap reset
- [External QMK Userspace](https://docs.qmk.fm/newbs_external_userspace): GitHub Actions builds from your own fork
- [qmk_userspace README](https://github.com/qmk/qmk_userspace) and [its reusable build workflow](https://github.com/qmk/.github/blob/main/.github/workflows/qmk_userspace_build.yml): keymaps only, new keyboards need a fork of `qmk_firmware`; the container, dependency and `qmk_home` steps were copied into `firmware/build_steno25.yml`
- [javelin-steno-pico](https://github.com/jthlim/javelin-steno-pico): Javelin for RP2040 and RP2350, `JAVELIN_BOARD`

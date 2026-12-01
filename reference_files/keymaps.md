# Keymaps (steno25, 26 keys)

Source: `firmware/steno25/keymaps/default/keymap.c`. Written 2026-11-27.
Keys are shown in reading order; physically each hand is tilted and the two `*` keys are stacked in the middle.
The 26th key, between the two left rows at their outer end, is called **MOD**.

## Layer 0: steno (Gemini PR)

```text
          S      T      P      H       *        F      P      L      T      D

 MOD      S      K      W      R       *        R      B      G      S      Z
 (hold)

                         A      O      #      E      U
```

MOD does not send anything on this layer: holding it switches to layer 1.

## Layer 1: desk (hold MOD)

```text
          S      T      P      H       *        F      P      L      T      D
         Esc    Tab   Paste   Copy   Bksp    Ctrl+A   Up   Ctrl+Bksp PgUp   Del

 MOD      S      K      W      R       *        R      B      G      S      Z
 (hold) Alt+Tab Alt   Ctrl   Shift  Enter    Left   Down   Right  PgDn   BOOT*

                         A      O      #      E      U
                        Cut   Space  BOOT*   Undo   Redo
```

`*` BOOT = bootloader: hold MOD, then press `#` and `Z` together. `#` and `Z` do nothing on their own.

Keys with no job on this layer send nothing, so no steno stroke can fire while MOD is held.

## Quick list

| Key (layer 1) | Sends |
| --- | --- |
| Left `S` (top row) | Esc |
| Left `T` | Tab |
| Left `P` | Ctrl+V (paste) |
| Left `H` | Ctrl+C (copy) |
| Left `S` (second row, outer) | Alt+Tab |
| Left `K` | Alt |
| Left `W` | Ctrl |
| Left `R` | Shift |
| Top `*` | Backspace |
| Bottom `*` | Enter |
| Right `F` | Ctrl+A |
| Right `P` | Up |
| Right `L` | Ctrl+Backspace |
| Right `T` | Page Up |
| Right `D` | Delete |
| Right `R` `B` `G` | Left, Down, Right |
| Right `S` (second row) | Page Down |
| Thumb `A` | Ctrl+X (cut) |
| Thumb `O` | Space |
| Thumb `E` | Ctrl+Z (undo) |
| Thumb `U` | Ctrl+Y (redo) |
| `#` + `Z` | Bootloader (with MOD held) |

Draft until tested on the real board. Whether the steno build sends ordinary keys while Plover is running is unverified.

To change a key, edit `keymap.c`, copy the files into the `qmk_firmware` fork, push, and run the `Build steno25 firmware` workflow (see `docs/SOFTWARE-PLAN.md`).

# Keymaps (steno25, 26 keys)

Source: `firmware/steno25/keymaps/default/keymap.c`. Written 2026-11-27, updated 2026-12-04 (Lapwing `S2` change and desk layer rework; flashed and working, owner).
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

Both left `S` keys send `S2` (since 2026-12-04). Lapwing reads `S1` as `#`, so this keeps the thumb `#` as the only `#`; see `docs/LAPWING-NOTES.md`.

## Layer 1: desk (hold MOD)

```text
          S      T      P      H       *        F      P      L      T      D
         Esc   Shift  Copy   Paste  Bksp    Ctrl+A   Up   Ctrl+S  Ctrl+J  PrevMD

 MOD      S      K      W      R       *        R      B      G      S      Z
 (hold)  Win   Ctrl   Alt    Tab    Enter    Left   Down   Right OpenFld BOOT*

                         A      O      #      E      U
                        Cut   Ctrl+F BOOT*   Undo   Redo
```

`*` BOOT = bootloader: hold MOD, then press `#` and `Z` together. `#` and `Z` do nothing on their own.

Keys with no job on this layer send nothing, so no steno stroke can fire while MOD is held.

## Quick list

| Key (layer 1) | Sends |
| --- | --- |
| Left `S` (top row) | Esc |
| Left `T` | Shift |
| Left `P` | Ctrl+C (copy) |
| Left `H` | Ctrl+V (paste) |
| Left `S` (second row, outer) | Win |
| Left `K` | Ctrl |
| Left `W` | Alt |
| Left `R` | Tab |
| Top `*` | Backspace (with Shift held: Shift+Delete) |
| Bottom `*` | Enter |
| Right `F` | Ctrl+A |
| Right `P` | Up |
| Right `L` | Ctrl+S (save) |
| Right `T` | Ctrl+J (VS Code: open/close terminal) |
| Right `D` | Macro `VS_PREVIEW`: Ctrl+K, then V without Ctrl (VS Code: Markdown preview) |
| Right `R` `B` `G` | Left, Down, Right |
| Right `S` (second row) | Macro `VS_OPEN`: Ctrl+K then Ctrl+O (VS Code: Open Folder) |
| Thumb `A` | Ctrl+X (cut) |
| Thumb `O` | Ctrl+F (find) |
| Thumb `E` | Ctrl+Z (undo) |
| Thumb `U` | Ctrl+Y (redo) |
| `#` + `Z` | Bootloader (with MOD held) |

Alt+Tab is the chord `W` + `R` (a one-key Alt+Tab closes the switcher at once). The firmware with this layout was flashed on 2026-12-04 and works (owner). Whether the steno build sends ordinary keys while Plover is running is unverified.

To change a key, edit `keymap.c`, copy the files into the `qmk_firmware` fork, push, and run the `Build steno25 firmware` workflow (see `docs/SOFTWARE-PLAN.md`).

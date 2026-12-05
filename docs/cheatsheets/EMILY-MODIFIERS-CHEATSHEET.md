# Emily's modifiers cheat sheet

Written 2026-12-05 from `emily-modifiers.py` in the Plover config folder. Every stroke in the tables was run through the file's own `lookup` and checked to give the key shown (with Ctrl). It sends a keyboard shortcut in **one stroke**: the left hand picks the key, the right hand picks the modifiers, and the stroke always ends in `LGTS`.

## How a stroke is built

`key` (left hand + vowels) + `modifiers` (`F` `R` `P` `B`) + `LGTS`

| Right-hand key | Modifier |
|---|---|
| `F` | Ctrl |
| `R` | Shift |
| `P` | Super (Windows key) |
| `B` | Alt |

Press any combination of `F R P B` (in that order in the stroke) together with `LGTS`. With none of the four the stroke does nothing (no entry). If the key part has no vowel and no `*`, write a hyphen before the modifiers (`KR-FLGTS`, not `KRFLGTS`).

Example: `KR` (c) + `F` (Ctrl) + `LGTS` = `KR-FLGTS` = Ctrl+C.

## Modifier combinations

| Modifiers | Keys | Example with `KR` (c) | Result |
|---|---|---|---|
| Ctrl | `F` | `KR-FLGTS` | `{^}{#control(c)}{^}` |
| Shift | `R` | `KR-RLGTS` | `{^}{#shift(c)}{^}` |
| Super | `P` | `KR-PLGTS` | `{^}{#super(c)}{^}` |
| Alt | `B` | `KR-BLGTS` | `{^}{#alt(c)}{^}` |
| Ctrl+Shift | `FR` | `KR-FRLGTS` | `{^}{#control(shift(c))}{^}` |
| Ctrl+Super | `FP` | `KR-FPLGTS` | `{^}{#control(super(c))}{^}` |
| Ctrl+Alt | `FB` | `KR-FBLGTS` | `{^}{#control(alt(c))}{^}` |
| Shift+Super | `RP` | `KR-RPLGTS` | `{^}{#super(shift(c))}{^}` |
| Shift+Alt | `RB` | `KR-RBLGTS` | `{^}{#alt(shift(c))}{^}` |
| Super+Alt | `PB` | `KR-PBLGTS` | `{^}{#super(alt(c))}{^}` |
| Ctrl+Shift+Super | `FRP` | `KR-FRPLGTS` | `{^}{#control(super(shift(c)))}{^}` |
| Ctrl+Shift+Alt | `FRB` | `KR-FRBLGTS` | `{^}{#control(alt(shift(c)))}{^}` |
| Ctrl+Super+Alt | `FPB` | `KR-FPBLGTS` | `{^}{#control(super(alt(c)))}{^}` |
| Shift+Super+Alt | `RPB` | `KR-RPBLGTS` | `{^}{#super(alt(shift(c)))}{^}` |
| Ctrl+Shift+Super+Alt | `FRPB` | `KR-FRPBLGTS` | `{^}{#control(super(alt(shift(c))))}{^}` |

Modifiers alone (no key): leave the left hand empty, e.g. `-FLGTS` presses and releases Ctrl, `-PLGTS` Super, `-BLGTS` Alt (not tested in an application).

## Letters

Left-hand fingerspelling strokes. Add the modifiers and `LGTS`.

| Letter | Stroke | With Ctrl |
|---|---|---|
| a | `A` | `AFLGTS` |
| b | `PW` | `PW-FLGTS` |
| c | `KR` | `KR-FLGTS` |
| d | `TK` | `TK-FLGTS` |
| e | `E` | `EFLGTS` |
| f | `TP` | `TP-FLGTS` |
| g | `TKPW` | `TKPW-FLGTS` |
| h | `H` | `H-FLGTS` |
| i | `EU` | `EUFLGTS` |
| i | `AOEU` | `AOEUFLGTS` |
| j | `SKWR` | `SKWR-FLGTS` |
| j | `SKWRAEU` | `SKWRAEUFLGTS` |
| k | `K` | `K-FLGTS` |
| l | `HR` | `HR-FLGTS` |
| m | `PH` | `PH-FLGTS` |
| n | `TPH` | `TPH-FLGTS` |
| o | `O` | `OFLGTS` |
| p | `P` | `P-FLGTS` |
| q | `KW` | `KW-FLGTS` |
| r | `R` | `R-FLGTS` |
| s | `S` | `S-FLGTS` |
| t | `T` | `T-FLGTS` |
| u | `U` | `UFLGTS` |
| v | `SR` | `SR-FLGTS` |
| w | `W` | `W-FLGTS` |
| x | `KP` | `KP-FLGTS` |
| y | `KWH` | `KWH-FLGTS` |
| z | `STKPW` | `STKPW-FLGTS` |
| z | `STKPWHR` | `STKPWHR-FLGTS` |

`AOEU` (i), `SKWRAEU` (j) and `STKPWHR` (z) are alternative strokes for the magnum layout (marked `magnum` in the file).

## Digits

The key part is `AO` plus the bottom-left row counted in binary: `R` = 1, `W` = 2, `K` = 4, `S` = 8.

| Digit | Left-hand keys | Stroke with Ctrl |
|---|---|---|
| 0 | `AO` | `AOFLGTS` |
| 1 | `RAO` | `RAOFLGTS` |
| 2 | `WAO` | `WAOFLGTS` |
| 3 | `WRAO` | `WRAOFLGTS` |
| 4 | `KAO` | `KAOFLGTS` |
| 5 | `KRAO` | `KRAOFLGTS` |
| 6 | `KWAO` | `KWAOFLGTS` |
| 7 | `KWRAO` | `KWRAOFLGTS` |
| 8 | `SAO` | `SAOFLGTS` |
| 9 | `SRAO` | `SRAOFLGTS` |

## Function keys

Same as digits, with `T` and `P` held as well: `TP` + the count (1 to 12) + `AO`.

| Key | Left-hand keys | Stroke with Ctrl |
|---|---|---|
| F1 | `TPRAO` | `TPRAOFLGTS` |
| F2 | `TPWAO` | `TPWAOFLGTS` |
| F3 | `TPWRAO` | `TPWRAOFLGTS` |
| F4 | `TKPAO` | `TKPAOFLGTS` |
| F5 | `TKPRAO` | `TKPRAOFLGTS` |
| F6 | `TKPWAO` | `TKPWAOFLGTS` |
| F7 | `TKPWRAO` | `TKPWRAOFLGTS` |
| F8 | `STPAO` | `STPAOFLGTS` |
| F9 | `STPRAO` | `STPRAOFLGTS` |
| F10 | `STPWAO` | `STPWAOFLGTS` |
| F11 | `STPWRAO` | `STPWRAOFLGTS` |
| F12 | `STKPAO` | `STKPAOFLGTS` |

## Symbols, arrows and editing keys (the `*` table)

Add `*` to the key part for symbols and navigation keys. `A` and `O` after the left-hand keys pick the variant: none, `A`, `O`, `AO` (the four columns). An empty cell means no entry.

| Left keys | none | `A` | `O` | `AO` |
|---|---|---|---|---|
| `TR*` | `TR*` tab | `TRA*` backspace | `TRO*` delete | `TRAO*` escape |
| `KPWR*` | `KPWR*` up | `KPWRA*` left | `KPWRO*` right | `KPWRAO*` down |
| `TKPWR*` | `TKPWR*` page_up | `TKPWRA*` home | `TKPWRO*` end | `TKPWRAO*` page_down |
| `TKWR*` | `TKWR*` AudioPlay | `TKWRA*` AudioPrev | `TKWRO*` AudioNext | `TKWRAO*` AudioStop |
| `TKW*` | `TKW*` AudioMute | `TKWA*` AudioLowerVolume | `TKWO*` AudioRaiseVolume | — |
| (no keys) `*` | — | `A*` return | `O*` tab | `AO*` space |
| `TK*` | `TK*` `!` | — | `TKO*` `¬` | `TKAO*` `¡` |
| `TP*` | `TP*` `"` | — | — | — |
| `TKHR*` | `TKHR*` `#` | — | — | — |
| `KPWH*` | `KPWH*` `$` | — | — | — |
| `TKPW*` | `TKPW*` `%` | — | — | — |
| `TWR*` | `TWR*` `&` | — | — | — |
| `T*` | `T*` `'` | — | — | — |
| `TPH*` | `TPH*` `(` | `TPHA*` `<` | `TPHO*` `[` | `TPHAO*` `{` |
| `KWR*` | `KWR*` `)` | `KWRA*` `>` | `KWRO*` `]` | `KWRAO*` `}` |
| `H*` | `H*` `*` | — | — | `HAO*` `×` |
| `R*` | `R*` `+` | — | — | — |
| `W*` | `W*` `,` | — | — | — |
| `PH*` | `PH*` `-` | — | — | — |
| `K*` | `K*` `.` | — | — | — |
| `KP*` | `KP*` `/` | — | — | `KPAO*` `÷` |
| `HR*` | `HR*` `:` | — | — | — |
| `KW*` | `KW*` `;` | — | — | — |
| `PWHR*` | `PWHR*` `=` | — | — | — |
| `TPW*` | `TPW*` `?` | `TPWA*` `¿` | — | — |
| `TKPWHR*` | `TKPWHR*` `@` | — | — | — |
| `TW*` | `TW*` `\` | — | — | — |
| `KPR*` | `KPR*` `^` | `KPRA*` `«` | `KPRO*` `»` | — |
| `WR*` | `WR*` `_` | — | — | `WRAO*` `µ` |
| `P*` | `P*` ``` | — | — | — |
| `PW*` | `PW*` `|` | — | — | — |
| `TPWR*` | `TPWR*` `~` | — | — | — |

The stroke shown is the key part; add the modifiers and `LGTS` after it (`TK*` + `F` + `LGTS` = `TK*FLGTS`, Ctrl+!). The rows with an empty left side use `A*`, `O*`, `AO*` alone: `A*` Return, `O*` Tab, `AO*` Space.

## Common shortcuts

| Shortcut | Stroke |
|---|---|
| Ctrl+C copy | `KR-FLGTS` ({^}{#control(c)}{^}) |
| Ctrl+V paste | `SR-FLGTS` ({^}{#control(v)}{^}) |
| Ctrl+X cut | `KP-FLGTS` ({^}{#control(x)}{^}) |
| Ctrl+Z undo | `STKPW-FLGTS` ({^}{#control(z)}{^}) |
| Ctrl+Shift+Z redo | `STKPW-FRLGTS` ({^}{#control(shift(z))}{^}) |
| Ctrl+A select all | `AFLGTS` ({^}{#control(a)}{^}) |
| Ctrl+S save | `S-FLGTS` ({^}{#control(s)}{^}) |
| Ctrl+F find | `TP-FLGTS` ({^}{#control(f)}{^}) |
| Ctrl+Tab next tab | `TR*FLGTS` ({^}{#control(tab)}{^}) |

## Other ways in the same dictionary

The movement mode (`STPH` strokes) and the commands in `lapwing-commands.json` cover arrows and Home / End; the desk layer on the keyboard covers copy, paste and the rest. This dictionary is the general fallback: any Ctrl / Alt / Shift / Super combination of any letter, digit, F-key, symbol or arrow.

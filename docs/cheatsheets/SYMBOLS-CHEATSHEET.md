# Symbol cheat sheet (Emily's symbols)

Written 2026-12-05. Every stroke below was run through the real `emily-symbols.py` lookup in the Plover config folder (checked against every single-stroke entry in the enabled Lapwing JSON files: one stroke, `SKWHA*FP` for `"`, also exists in `lapwing-base.json`; Emily's file has priority, so it is the one that works). The file is a Python dictionary, so searching the Lapwing JSON files will not find these.

## Quick answers for code

| Symbol | Stroke | Symbol | Stroke |
|---|---|---|---|
| `{` | `SKWHEUFPL` | `}` | `SKWHEURBG` |
| `\|` | `SKWH-PB` | `/` | `SKWH-RP` |
| `\` | `SKWH-FB` | `[` | `SKWHEFPL` |
| `]` | `SKWHERBG` | `(` | `SKWH-FPL` |
| `)` | `SKWH-RBG` | `<` | `SKWHUFPL` |
| `>` | `SKWHURBG` | `=` | `SKWH-PBLG` |
| `+` | `SKWH-G` | `~` | `SKWH-FPBG` |
| `` ` `` | `SKWH-P` | `_` | `SKWH-BG` |
| `;` | `SKWH-RB` | `:` | `SKWH-LG` |
| `,` | `SKWH-B` | `&` | `SKWH-FBG` |
| `$` | `SKWH-RPBL` | `@` | `SKWH-FRPBLG` |
| `%` | `SKWH-FRPB` | `!` | `SKWH-FR` |
| `#` | `SKWH-FRLG` | `^` | `SKWH-RPG` |
| `*` | `SKWH-L` | `?` | `SKWH-FPB` |

Forward slash: `SKWH-RP`. Lapwing also has `OEU`, which types `/` attached on both sides.

## How a stroke is built

`SKWH` + optional `A` / `O` + optional `*` + optional `E` / `U` + pattern keys (right hand), then optional `T` / `S` for repeats.

| Part | Effect |
|---|---|
| no `A`, no `O` | symbol attached to both neighbours, no spaces (right for code) |
| `A` | adds a space on the left |
| `O` | adds a space on the right |
| `AO` | spaces on both sides, e.g. `SKWHAO-PB` types ` \| ` |
| `*` | capitalises the next word |
| `E`, `U`, `EU` | picks the 2nd, 3rd or 4th symbol of the row in the table below |
| `S` | repeat once more (2 in total) |
| `T` | repeat 2 more times (3 in total) |

With no vowel or `*` in the stroke, Plover writes a hyphen after `SKWH` (`SKWH-PB`). Without it `SKWHPB` would be read with the `P` as part of the starter.

## Full table

Columns: no vowel, `E`, `U`, `EU`.

| plain | `E` | `U` | `EU` |
|---|---|---|---|
| `!` `SKWH-FR` | `¬` `SKWHEFR` | `↦` `SKWHUFR` | `¡` `SKWHEUFR` |
| `"` `SKWH-FP` | `“` `SKWHEFP` | `”` `SKWHUFP` | `„` `SKWHEUFP` |
| `#` `SKWH-FRLG` | `©` `SKWHEFRLG` | `®` `SKWHUFRLG` | `™` `SKWHEUFRLG` |
| `$` `SKWH-RPBL` | `¥` `SKWHERPBL` | `€` `SKWHURPBL` | `£` `SKWHEURPBL` |
| `%` `SKWH-FRPB` | `‰` `SKWHEFRPB` | `‱` `SKWHUFRPB` | `φ` `SKWHEUFRPB` |
| `&` `SKWH-FBG` | `∩` `SKWHEFBG` | `∧` `SKWHUFBG` | `∈` `SKWHEUFBG` |
| `'` `SKWH-F` | `‘` `SKWHEF` | `’` `SKWHUF` | `‚` `SKWHEUF` |
| `(` `SKWH-FPL` | `[` `SKWHEFPL` | `<` `SKWHUFPL` | `{` `SKWHEUFPL` |
| `)` `SKWH-RBG` | `]` `SKWHERBG` | `>` `SKWHURBG` | `}` `SKWHEURBG` |
| `*` `SKWH-L` | `∏` `SKWHEL` | `§` `SKWHUL` | `×` `SKWHEUL` |
| `+` `SKWH-G` | `∑` `SKWHEG` | `¶` `SKWHUG` | `±` `SKWHEUG` |
| `,` `SKWH-B` | `∪` `SKWHEB` | `∨` `SKWHUB` | `∉` `SKWHEUB` |
| `-` `SKWH-PL` | `−` `SKWHEPL` | `–` `SKWHUPL` | `—` `SKWHEUPL` |
| `.` `SKWH-R` | `•` `SKWHER` | `·` `SKWHUR` | `…` `SKWHEUR` |
| `/` `SKWH-RP` | `⇒` `SKWHERP` | `⇔` `SKWHURP` | `÷` `SKWHEURP` |
| `:` `SKWH-LG` | `∋` `SKWHELG` | `∵` `SKWHULG` | `∴` `SKWHEULG` |
| `;` `SKWH-RB` | `∀` `SKWHERB` | `∃` `SKWHURB` | `∄` `SKWHEURB` |
| `=` `SKWH-PBLG` | `≡` `SKWHEPBLG` | `≈` `SKWHUPBLG` | `≠` `SKWHEUPBLG` |
| `?` `SKWH-FPB` | `¿` `SKWHEFPB` | `∝` `SKWHUFPB` | `‽` `SKWHEUFPB` |
| `@` `SKWH-FRPBLG` | `⊕` `SKWHEFRPBLG` | `⊗` `SKWHUFRPBLG` | `∅` `SKWHEUFRPBLG` |
| `\` `SKWH-FB` | `Δ` `SKWHEFB` | `√` `SKWHUFB` | `∞` `SKWHEUFB` |
| `^` `SKWH-RPG` | `«` `SKWHERPG` | `»` `SKWHURPG` | `°` `SKWHEURPG` |
| `_` `SKWH-BG` | `≤` `SKWHEBG` | `≥` `SKWHUBG` | `µ` `SKWHEUBG` |
| `` ` `` `SKWH-P` | `⊂` `SKWHEP` | `⊃` `SKWHUP` | `π` `SKWHEUP` |
| `\|` `SKWH-PB` | `⊤` `SKWHEPB` | `⊥` `SKWHUPB` | `¦` `SKWHEUPB` |
| `~` `SKWH-FPBG` | `〜` `SKWHEFPBG` | `⊇` `SKWHUFPBG` | `˜` `SKWHEUFPBG` |
| `↑` `SKWH-FPBL` | `←` `SKWHEFPBL` | `→` `SKWHUFPBL` | `↓` `SKWHEUFPBL` |

## Computer functions (same starter)

| plain | `E` | `U` | `EU` |
|---|---|---|---|
| Tab `SKWH-FG` | Backspace `SKWHEFG` | Delete `SKWHUFG` | Escape `SKWHEUFG` |
| Up `SKWH-RPBG` | Left `SKWHERPBG` | Right `SKWHURPBG` | Down `SKWHEURPBG` |
| Page Up `SKWH-FRPBG` | Home `SKWHEFRPBG` | End `SKWHUFRPBG` | Page Down `SKWHEUFRPBG` |

The media strokes (`FRBG`, `FRB`) also exist; not needed for coding.

## Shorthand strokes outside Emily's (2026-12-05)

Found by scanning the dictionaries Plover has enabled (checked in `plover.cfg`, 2026-12-05: the 11 Lapwing defaults; `main.json` and `commands.json` are not enabled) for entries whose output is the symbol (single strokes only; no multi-stroke entry outputs any symbol). "Attach" says how the symbol joins its neighbours; Emily's strokes always attach both sides unless you add `A` / `O`.

| Symbol | Shorthand | Attach |
|---|---|---|
| `!` | `TP-BG` | to the left, capitalises the next word |
| `?` | `KW-PL`, `H-F` | same |
| `.` | `TP-PL` | same |
| `.` | `P-P` | both sides, no capital (`3.14`) |
| `,` | `KW-BG` | to the left |
| `:` | `STPH-FPLT` | to the left, no capital |
| `:` | `K-L`, `KHR-PB` | both sides |
| `;` | `STPH*FPL` | to the left, no capital |
| `-` | `H-PB` | both sides |
| `-` | `H*PB` | none (standalone) |
| `/` | `OEU` | both sides |
| `@` | `A*T` | both sides |
| `^` | `KA*RT` | both sides |
| `_` | `RUPBD` | both sides |
| `<` | `AEPBG` | to the right |
| `>` | `A*EPBG` | to the left |
| `{` | `TPR-BGT` | to the right |
| `}` | `TPR*BGT` | to the left |
| `` ` `` | `KH-FG` | to the right |
| `` ` `` | `KH*FG` | to the left |
| `"` | `KW-BGS` | opens: space before, joins the next word, capitalises it |
| `"` | `KW-GS` | opens: space before, joins the next word, which keeps its own capital (carries the capital state) |
| `"` | `KW*GS` | closes: joins the previous word |
| `'` | `KW*BGS` | opens: space before, joins the next word, capitalises it |
| `'` | `KR-RG` | opens, same as `KW-GS` |
| `'` | `KR*RG` | closes, joins the previous word |
| `(` | `STPH-FPLTS` | to the right (opens) |
| `(` | `PREPB` | to the right, carries the capital state |
| `)` | `STPH*FPLTS` | to the left (closes) |
| `)` | `PR*EPB` | to the left, carries the capital state |
| `[` | `PWR-BGT` | to the right |
| `]` | `PWR*BGT` | to the left |
| `%` | `P*ERS` | to the left |
| `&` | `SKP*` | standalone |
| `#` | `HAERB` | to the right (the word "hash") |
| `#` | `HA*ERB` | both sides |

No Lapwing shorthand for `+`, `\`, `|`, `~`, `=`, `$`, `*`: only the Emily strokes above. (Plover's default `main.json` has strokes for some of them, but it is not enabled here.)

The lone `#` stroke (number key only) is `=repeat_last_translation` in `lapwing-base.json`, not the `#` symbol. With no earlier translation to repeat, it is unverified what the board types.

## Gaps

Every printable ASCII symbol is covered. Nothing needs adding to `user.json` for symbols.

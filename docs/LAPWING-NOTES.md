# Lapwing notes

Notes from setting up Lapwing in Plover (2026-12-04). Plugin: `plover-lapwing-aio` 1.5.0, installed in
`%LOCALAPPDATA%\plover\plover\plugins\win\Python313\site-packages\plover_lapwing\`. Entries below were read from
its dictionaries (`lapwing-base.json`, `lapwing-commands.json`) unless marked otherwise.

## Setup check

Plugins Manager lists the plugin, `Configure > System` offers `Lapwing`, `Configure > Dictionaries` shows the
Lapwing dictionaries without errors, and strokes show up in the Paper Tab. The keyboard sends standard Gemini PR.

## Keyboard: the top-left key

Lapwing's Gemini PR key map (`plover_lapwing/system.py`) sends `S1` (top-left) as `#` and only `S2` as `S`.
Dictionaries cannot change that. Decision: both left `S` keys send `STN_S2` in `firmware/steno25/`, so the thumb
`#` is the only `#`. Standard Plover treats `S1` and `S2` alike, so this works there too.

## Special strokes

| Stroke | Entry | What it does |
|---|---|---|
| `#` alone | `=repeat_last_translation` | Types the last translation again, once per press. Comes from the plover-last-translation macro; `=repeat_last_translation:2` repeats two |
| `#*` (`*#`) | `{*}` | Retroactively toggles the asterisk on the previous stroke and translates it again. Press again to remove the star |

Examples of `#*`: `T-L` is `it will`, `T*L` is `it'll`, so `*#` after `T-L` gives `it'll`. `W` is `with`, `W*` is the
fingerspelled `w`, so `*#` after `W` gives `w`. It is not a bug: the starred stroke is a different entry.

## Quotes and apostrophes

Tested on the keyboard (owner, 2026-12-04): `KR-RG` / `KR*RG` for single quotes and `KW-GS` / `KW*GS` for double
quotes open and close correctly. The pattern is `{~|X^}` opens, `{^~|X}` closes. The other rows are read from the
dictionary and not tested. An earlier version of this table had open and close swapped; it was wrong.

| Output | Stroke | Entry |
|---|---|---|
| open `'` (space before, attached to the next word) | `KR-RG` | `{~\|'^}` |
| close `'` (no space, attached to the previous word) | `KR*RG` | `{^~\|'}` |
| open `"` | `KW-GS` | `{~\|"^}` |
| close `"` | `KW*GS` | `{^~\|"}` |
| open `"` and capitalize the next word | `KW-BGS` | `{} " {^}{-\|}` |
| open `'` and capitalize the next word | `KW*BGS` | `{} ' {^}{-\|}` |
| `,` then open `"` | `KWR-GS` | `{,} {~\|"^}` |
| `.` then `"`, next word capitalized (sentence ends inside the quote) | `KWR*BGS` | `{^}."{-\|}` |
| `"` then capitalize the next word (not tested; same idea as `KW-BGS`) | `SKWHA*FP` | `"{^}{-\|}` |
| `'s` suffix | `AES` | `{^'s}` |

Contractions are whole-word entries, not an apostrophe stroke plus letters. Many are the base word with `*` added,
so `*#` after the plain stroke gives them: `T*S` is `it's`, `T*L` is `it'll`, `THA*S` is `that's`. Others are plain
briefs: `n't` words use `-PBT` (`KAPBT` can't, `S-PBT` isn't, `TKEUPBT` didn't, `WOEPBT` won't, `TKOEPBT` don't),
and `AOEUPL` is `I'm`, `AOEUF` is `I've`, `AOEUL` is `I'll`. To find one, search the word in the Dictionaries lookup.

## Capitalization of the last word

| Stroke | Effect |
|---|---|
| `KA*PD` | capitalize the last word (`player` to `Player`); tested (owner, 2026-12-04) |
| `KPA*D` | the same, with Plover's built-in `{*-\|}` |
| `HRO*ERD` | uncapitalize the last word |
| `KPA*LD` | uppercase the last word; not tested, read from the entry (`upper_first_word`) |
| `KPA` | capitalize the next word, stroked before it |

## Fingerspelling

| Output | Stroke |
|---|---|
| lowercase letter | the letter stroke plus `*` (`STKPW*` is `z`) |
| uppercase letter | the letter stroke plus `*P` (`STKPW*P` is `Z`) |
| space, then the letter | the letter stroke plus `*B` (`STKPW*B` is a space and `z`) |
| `y` / `Y` | `KWH*` / `KWH*P` (standard Plover: `KWR*` / `KWR*P`) |

Only `y` differs from standard Plover. `z` is also on `STK*`.

## KWR is a linker, not a letter

`KWR` attaches endings: `KWREU` is `{^y}`, `KWRE` is `{^e}`, `KWRAOE` is `{^ie}`, and `berry` is `PWER/KWREU`.
Do not use `KWREU` for a standalone `y`; use `KWH*`. A fingerspelled letter after `KWREU` gets a space before it,
because `{^y}` is not a fingerspelled letter (this caused a space before `z` in a test). Reason for the change
(owner's pasted explanation, source not checked): `KWH` is the y sound so that `KWR` stays free as the silent
linker for vowel-initial syllables and suffixes.

## Not checked

The dictionaries are the plugin's own; no personal dictionary is involved. `reference_files/keymaps.md` still shows
the old desk layer (owner input, not edited).

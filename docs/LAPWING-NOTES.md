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

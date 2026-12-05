# Javelin notes (2026-12-05)

Background for flashing Javelin instead of QMK in the future, ideally with Lapwing.
Nothing here was run on the keyboard: it comes from reading the README and source of
`jthlim/javelin-steno` and `jthlim/javelin-steno-pico` on 2026-12-05. Mark anything
below as unverified until it is tested on the board.

## What Javelin is

- A steno engine that runs on the RP2040 itself. The dictionary (Plover JSON, Lapwing
  included) is compiled into flash; the 16 MB board has plenty of room.
- The board turns strokes into text and sends it as ordinary keystrokes. The computer
  sees a plain keyboard, so Plover is not needed and there is no COM port for steno.
- It replaces QMK (one firmware at a time, drag-and-drop UF2). The desk layer, the MOD
  key and the both-`S`-send-`STN_S2` change in `firmware/steno25/` would have to be
  redone in Javelin's own key config and script.
- It also speaks Gemini PR, TX Bolt, ProCAT and Plover HID, so Plover can still read it.
- Unverified: whether a handwired 25-key board is supported without a custom board
  definition (the build uses `JAVELIN_BOARD=...` or the online builder). See
  `docs/SOFTWARE-PLAN.md`.

## The console (read from source)

- **Start it:** the computer sends the text `start_javelin_console` followed by a newline
  (`start_console_command_detector.cc`). The script command `{:console}` also starts it
  (`Console>{^ ^}{:console}`), and `{:console:<cmd>}` runs one command, for example
  `{:console:set_space_position after}`. Which stroke triggers `{:console}` by default is
  not documented.
- **Transport (RP2040):** USB serial if the serial console is active, otherwise a
  dedicated HID interface with 64-byte reports (`pico_console.cc`,
  `console_report_buffer.cc`).
- **Built-in commands:** `hello`, `help`, `enable_events <names>`, `disable_events <names>`.
  Other commands register themselves; `help` lists them. The README points to the console
  tool on the Javelin web tools (https://lim.au/#/software/javelin-steno-tools) for the list.
- **Events the board can push:** `analog_data`, `button_state`, `dictionary_status`,
  `paper_tape`, `script`, `suggestion`, `template_value`, `text`.
- **Lookup:** `{:lookup}` is documented as "Starts interactive lookup mode"
  (`Lookup>{^ ^}{:lookup}`). Not read yet: what it shows and where.

## Suggestions are already built in

`engine_normal_mode.cc` (`PrintSuggestions`) looks back up to 8 segments and finds shorter
ways to write the same text. It also suggests fingerspelling shortcuts. With the
`suggestion` event enabled, it sends:

```text
EV e: s
c: <count>
t: <text>
o: [<strokes>,<strokes>]
d: <dictionary name>
```

The paper tape (`paper_tape` event) sends `EV e: p`, then `o:` (stroke), `t:` (translation),
`d:` (dictionary name) and `u:` (undo count when the stroke replaced earlier output).

## The window already exists: Javelin Firmware Tools (checked 2026-12-05)

The web page https://lim.au/#/software/javelin-steno-tools (button "Firmware Tools") is
a canvas app. Without a device it shows a "Connect to Device" button and a link to
download a desktop app. Its tool tiles, seen in a screenshot (not connected to any
device, so none of them was tried):

- Stenography tools: Active Dictionaries, Add Translation, Dictionary Management,
  **Lookup**, **Paper Tape**, Plover HID Inspector, Serial Bridge, Settings, Steno Layout,
  **Suggestions**, Template Values, Writing Log, Writing Speed.
- General tools: Assets, Audio, Beacon, Bluetooth, Bootloader, Clock, Console, Host
  Layout, Infrared, Key Layout, Script, Security Key, TOTP.

So a lookup window and a suggestions window are already provided by Javelin, and they
presumably use the console events above. Unverified: how they connect (WebHID or WebSerial
from the browser, or the desktop app) and what each tool shows. Writing your own program
is only worth it if these do not do what you want.

If building one: open the serial port, send `start_javelin_console`, then
`enable_events suggestion paper_tape`, and parse the `EV e: s` and `EV e: p` blocks. A
firmware fork is only needed to change the suggestion logic or add new events.

## Lapwing with Javelin (not yet looked at)

- The `S1`-sends-`#` problem in `docs/LAPWING-NOTES.md` came from Plover Lapwing's
  Gemini PR key map. Javelin has its own key config, so redo that decision there.
- Check whether Javelin accepts the Lapwing dictionaries and its system definition, and
  whether it can use the system from plover-lapwing-aio as is.

## Open items

- [x] Check the Javelin web tools in a browser for an existing suggestions view: it has
  Lookup, Suggestions and Paper Tape tools (2026-12-05). Not tried with a device.
- [ ] Try them with a Javelin-flashed board: connection method and what each tool shows.
- [ ] Read the `{:lookup}` code.
- [ ] Confirm board support for this handwired layout before flashing.
- [ ] Check Lapwing dictionary and system support.

## Sources

- https://github.com/jthlim/javelin-steno
- https://github.com/jthlim/javelin-steno-pico
- https://lim.au/#/software/javelin-steno-tools (page is a JavaScript app, not read)

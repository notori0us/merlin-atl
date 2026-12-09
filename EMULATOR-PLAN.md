# EMULATOR-PLAN.md: build the software emulators

Written 2026-12-07 23:30 by Claude at Chris's request, as the brief for a fresh
session. It states goals and boundaries, not a step list: the building session decides
the detail. Tags as everywhere: [M] measured, [I] inference, [D] documentation, [?]
unknown.

**Status 2026-12-08:** built in `emu/`, first slice and then the remaining features the same day; what follows describes the first slice (control unit core, set
model, screen, word log, replay harness, a second station, the 34-button face).
`emu/README.md` says how to run it, what is modelled, which constants were chosen
and what the replay shows. This file stays as the brief.

## Why

Chris's end goals, in his order (`PLAN.md`, top):

1. faithful emulation with software, driving real sets once we know we are right;
2. the ability to iterate quickly;
3. documentation and archival of the protocol, verified by being able to re-create it.

Tonight's aim in his words: "building emulators in software primarily so that we have
our logic in a way a human can interact with".

## What to build

Two programs that talk to each other only in the real protocol, and a screen to use
them:

| Part | What it is | Goal |
|---|---|---|
| Set emulator | an on-screen voice terminal per model: buttons, red and green lamps, hook, T/P switch, ringer, loudspeaker | behaves as a real set does: turns inputs into status words, turns control words into lamps and sound |
| Control unit emulator | the 410's logic: lamp scan, lines, intercom, hold, transfer, alerts, timers | sends the control words the real 410 sends for the same inputs |
| Word view | a live log of the words on each port | a human sees what each key press sent and what came back |
| Replay harness | recorded captures fed to the control unit emulator | the captures become automated tests |

## The rule that matters most

Chris: the emulators are not "I pressed a button and the 410 did X"; they are "I
pressed a button, which sent a control signal".

- The set and the control unit exchange only 16-bit words: one control word out and
  one status word back per port per 25 ms tick. Neither reaches into the other.
- A key press changes the set's status word. The control unit reads the word. Lamps
  and sounds happen only because a control word said so.
- The set makes the flash rhythms itself from the static lamp value, the slow flash in
  step with the phase bit (`PROTOCOL.md` 4.2).
- The word log is written in the capture file format, so `tools/timeline.py` and the
  other tools read emulator output and real captures alike.
- CRC and line framing are a separate layer, added when hardware arrives.

Kept this way, the same control unit core can later drive a real set, the same set
model can later answer the real 410, and the captures test both.

## Decided already (do not reopen without Chris)

- Emulating the 410 comes first; SIP stands in for outside lines later (D-22).
- Audio is switched in software, fully digital (D-23). Audio paths are not part of
  the first emulator beyond playing alerts and tones.
- No tracing of the 410's internals, no ROM dumps.
- Unknowns stay unknown: nothing is guessed silently.

## Recommended shape (an agent's evaluation, 2026-12-07; the builder may improve it)

- Control unit core: plain Python, standard library only, a state machine advanced one
  tick at a time (`status word per port in, control word per port out`). Time is
  counted in polls, never read from a clock, so tests run faster than real time and a
  later port to another language is mechanical.
- Set model: Python holds the status word; the browser reports inputs (key down, key
  up, hook, switch) and draws lamps and plays sound from the control words it is sent.
- Screen: plain HTML, SVG and WebAudio served by the same Python process. One browser
  tab per station. A small panel plays the outside world (ring line A, caller gives
  up, far end hangs up).
- On this laptop: Python 3.14, Firefox. No Node. Nothing needs installing.
- Sounds: `tools/synth_sounds.py` and the ready files in `sounds/`.
- Suggested home: a new `emu/` directory in this project.

## Honest marking

- Every constant carries its provenance tag and source, as the documents do.
- The screen shows a visible badge on any look or sound that is not [M] or [D].
- Known guesses that would otherwise be baked in: lamp value 7 [?]; value 5's wink
  (not filmed); the hold-reminder beat mechanism [I] (times are [M]); hang-up
  threshold [?]; self-test look and sound; anything in `OPEN.md`.
- Where the emulator needs a fact the documents lack, say so and leave it out, or mark
  it. Do not invent.

## A sensible first slice

One 10-button set on screen against the control unit core, showing the word log:
start-up and the lamp scan with the phase bit; selecting a line; lift and hang up;
Speaker; Hold with the reminder; a "ring line A" button; T/P. Then the replay harness
on the captures whose stimulus is all in the status column, then a second station,
then the 34-button faces. What "done" means in the end is `PLAN.md`'s: every row of
`SCENARIOS.md` behaves on the emulators as on the real 410.

## Read first

| Document | For |
|---|---|
| `CLAUDE.md` | project index and rules |
| `PROTOCOL.md` 3, 4, 5 | words, lamp values and looks, alert codes, key codes, idle codes |
| `BEHAVIOUR.md`, `BEHAVIOUR-SEQUENCES.md` | what the 410 does and in what order, with timers in polls |
| `SCENARIOS.md` | acceptance rows and the captures behind them |
| `SOUNDS.md` | alert and tone recipes |
| `DESIGN.md` | role tables for set and control unit, decisions |
| `tools/README.md` | capture file format, existing parsers |
| `faceplates/` | pictures of the faces from the manuals (agent search of 2026-12-07; the README it was to write does not exist) |
| `notes/2026-12-07c` | tonight's measurements, newest facts |

## Faceplates: what the search found (agent, 2026-12-07, unreviewed)

- Authoritative AT&T front views exist for the classic 10-button set (no legends), the
  classic 34-button set (all legends) and the BIS-34D. The BIS-10 has no front view:
  its layout below the dial pad is [?]. Draw it marked as unknown, or wait for
  Chris's photo.
- No document gives key codes or lamp addresses; laying the project's table onto a
  drawing by position is the project's own mapping.
- Reported disagreements with `PROTOCOL.md`, to check before relying on either: the
  ten buttons sit above the dial pad, not beside it; the plain 34-button set has no
  lamps on its 24 right-hand buttons; the 5.2 table is the attendant's layout, and an
  ordinary station differs (Admin Manual p. 20).
- Photos of Chris's three sets would settle: model labels, printed legends, which
  buttons have lamps and which lamp of a pair is red, the BIS-10's lower area.

## Boundaries

- This is software only. No hardware is connected, no capture is run, no call is
  placed. The bench rules in `BENCH.md` stand.
- `DRIVE-AD3-DRAFT.md` (driving a real set from the Analog Discovery) is an unreviewed
  draft; nothing in it is agreed.
- An unverified observation to check, not to build on: after a lift the scan may pause
  about 200 ms and repeat one lamp word (seen in one capture, `2026-12-04_235829`).
- Reference documents are changed only when a fact changes; the emulator's own notes
  live in `emu/`.

## Loose ends handed over

- All of tonight's document changes are uncommitted; commit when Chris asks.
- Three document slips reported by an agent, not yet checked: `PROTOCOL.md` 1 on
  whether the CRC rules out the inverted reading; `DESIGN.md` 8 idle level against
  `PROTOCOL.md`; `tools/capture_atl.py` pointing to `NOTES.md` for the hookup.

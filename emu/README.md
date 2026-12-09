# emu/: the software emulators

A control unit core and set models that exchange only the real 16-bit words, a browser
screen to use them, and a harness that replays the captures against the core. Built
2026-12-08 from `EMULATOR-PLAN.md`, in two sittings: lines, hold, ringing and program
mode first, then the rest of what `BEHAVIOUR-SEQUENCES.md` describes. Software only:
nothing here touches the bench.

Tags as everywhere: [M] measured, [M1] measured once, [I] inference, [D]
documentation, [?] unknown. The reference documents stay the authority; every rule in
the code cites its section.

## Run

    cd ~/workspace/merlin-atl
    python3 -m emu.server                  # then open http://127.0.0.1:8410/ in Firefox
    python3 -m emu.server --sets 10:bis34d,11:10btn,12:bis10 --warm --state ~/merlin-emu.json
    python3 -m unittest emu.test_emu       # 65 tests, about 30 s
    python3 -m emu.replay                  # every capture, one line each, several minutes
    python3 -m emu.replay --detail 2026-12-06_183326
    python3 -m emu.replay --score emu/REPLAY-SCORE.md

The first page is the control unit: outside lines (call arrives, caller gives up, far
end hangs up), station ports (plug, unplug), power-cycle, the two option switches, the
programming it holds, and the list of things the emulator refused. Each set opens in
its own tab. `--warm` skips the 6.45 s power-on wait. `--state FILE` keeps the
programming across restarts; without it the programming survives a power-cycle but
not the end of the process. Sound needs one click in the tab (browser rule) and the
project's `.venv`.

A set is used as the manuals say: T/P at P, a button, then its code programs the
button; at station 10, P and then Administer is administration. The labels of the
feature buttons on screen follow the programming.

## Files

| File | What |
|---|---|
| `words.py` | the words as constants: addresses, scan order, key codes, alert codes, CRC |
| `cu.py` | control unit core: `send()` gives one control word per port, `receive()` takes the status words. Time is the poll counter. Link, lamps, lines, hold, transfer, conference, alerts |
| `intercom.py` | part of the core: intercom calls, announce, pages, signalling, messages, Call Pickup, the feature buttons |
| `program.py` | part of the core: program mode, button programming, administration |
| `setmodel.py` | set model: inputs to status word, control words to lamp values, address 18, alert events |
| `bench.py` | the wire between them; the word log in the decoded-capture format |
| `faces.py` | button layouts and labels; plain-language names of words for the log |
| `server.py`, `web/` | the screen: real-time loop, pages, inputs, sounds |
| `replay.py` | replay harness; `REPLAY-SCORE.md` is its output |
| `test_emu.py` | the documented sequences as tests |

## What is modelled

| Area | Covered | Source |
|---|---|---|
| Link | power-on sequence with and without a set; attach, also at P and at T; flagged polls and give-up on unplug; fillers, phase bit, the 39-word scan in 44 slots | `PROTOCOL.md` 3.3, 4 |
| Lines | select on hook, lift, hang up, change line off hook, the marker rule R4, what other stations see (1, 5, marker moving on and back) | `BEHAVIOUR.md` R3, R4; Seq B.1, B.2, B.7, B.8 |
| Station lamps | an Auto Dial button's lamp is 1 while that station is off hook or on its speaker (attendant: 93 to 9C, A3 to AC; others: 86 for station 10) | R7; Seq B.7 |
| Hook | one off-hook poll is acted on; on hook must last 200 ms | R9 |
| Speakerphone | Speaker on hook, during a handset call, handset down with speaker on, handset up on a speaker call; station 10's own lamp 93 | Seq B.4, B.2 |
| Incoming call | Ring, Delayed Ring, No Ring; second ringing line; call waiting (8B once); caller gives up; answer by lift or Speaker | Seq B.5, B.6, B.9 |
| Alerts | 0x0000 before every alert; the 41-poll tick; repeat every fifth tick; lone 0x0000 after a lift and after a once-only alert | R6 |
| Hold | 3, 7, 3, 1, 8; lamp 5 elsewhere; retrieve; lamp A; reminder 96 / 92 on the 2513/12-poll beat; Automatic Hold Release | Seq C.1 to C.4 |
| Program mode | entry and exit words, reminder, ring option per line, personalized ring, Voice Announcement Disable | R11; Seq F.1 to F.4 |
| Intercom | both appearances; station calls with voice announce or, with announcements disabled, the ring 0E / 0A; answer by lifting; a second caller on the second appearance; busy and error tone for the caller | R8; Seq D.1 to D.4, D.8 |
| Paging | group page (`18=3`), answering one; loudspeaker page by code and by button | Seq D.5, D.6 |
| Signalling, messages | Auto Dial button as signal beep (05 / 01, as long as the key) or as the intercom number; Send Message and the Message key | Seq D.7, D.9, D.10 |
| Transfer | plain and announced; ring 97 with the target's ring choice, 93 with an announce; Transfer Return by count; target on Do Not Disturb; sender takes the call back; a line the target has no button for | Seq C.5 to C.9, B.13 |
| Conference, Drop | adding a held or a free line; hold and retrieval of the conference; hang-up; dropping a leg or the only line | Seq C.11 to C.13 |
| Bridging | a second station joins (F at the first); Privacy keeps it out and lets it in when switched off; Line Request with alert 96 | Seq C.14, B.10 |
| Call Pickup | `#3` + station or the programmed button; the 4.2 s give-up | Seq C.15 |
| Feature buttons | programming a button in program mode (`*6nn`, `*66`, `*70`, `*71`, `*72`, `*85`, `*90`, `*95`, `*73`, `*74`), all silent; the toggles with their lamp; one feature, one button | Seq F.5, F.6 |
| Dialling memories | Outside Auto Dial and speed-dial codes on hook (speaker call); Personal and System Speed Dial entry; Last and Saved Number as silent keys | Seq E |
| Line selection order | `**` + line buttons; the empty list (Intercom selected) | Seq F.7, B.16 |
| Administration | entry by Administer or `#01` as the first key, option switch 1; station selection; line assignment with the D6 refusal; restriction; button-free operation; paging groups; Transfer Return count; System Speed Dial; leaving | Seq G.1 to G.8, G.10 |
| Restrictions | digits withheld from the line, both positions of option switch 6; nothing on the data pair | Seq I |
| Audio | not carried. The screen names what each pair would carry and plays the control unit's tones (dial, ringing, busy, error, announce beep) from `tools/synth_sounds.py` | Seq H; `SOUNDS.md` |
| Self-test at T | made by the set page alone: lamps flash, continuous ring | Seq A.5 |

Refused aloud on the first page, because the documents have no capture of them or mark
them [?]: Hold, Transfer, Conference or Drop on an intercom call; Transfer of a
conference; Conference with a line in use elsewhere; T/P to P during a call; lifting
the handset in program mode; System Reset `*99` and `*4n`; `#*` retrieval; the "third
station takes Intercom" lamp `82=1` of Seq D.4; Auto Answer-Intercom beyond its lamp;
the digits and pauses actually sent to a line.

## Where the documents leave a choice

| Constant | Chosen | Documents |
|---|---|---|
| Key to lamp word | 50 ms | 50 typical, 25 and 75 seen [M] |
| Lift to lamp word | 125 ms | 125 to 175 [M] |
| Hang-up accepted after | 200 ms on hook | 50 ignored, 200 accepted, between unknown [?] |
| Hang-up to lamp word | 225 ms | 200 to 225 [M] |
| Hold to first word | 100 ms | 75 to 100 [M] |
| Speaker on hook to `18=4` | 175 ms | 175 to 275 [M] |
| Power-on to attach | 6.45 s | 6.45, 6.52, 6.74 [M] |
| Flagged polls | 12 | 12 twice, 10 once [M] |
| Tick | 41 polls, never slips | slips late 1 to 3 polls now and then [M], cause [I] |
| Tick shared by all stations | yes | one clock or one per station [?] |
| Hold reminder | free-running beat, twelfth beat after Hold | grid [M], mechanism [I] |
| Delayed Ring | 8.9 s, then the next tick | [M1] |
| Program entry | 81 and the first two line lamps at once, the rest with the scan | seen in two captures, rule [?] |
| Clear words 80 / 90 / A0 | the set darkens that lamp block | [I] |
| A set that stops answering | its calls are released | not captured [?] |
| Another station hangs up | its station lamp goes 0 before the line lamps | order on the lift [M], on the hang-up [I] |
| Marker after a call on a line chosen by hand | stays on that line | [I] |
| Delayed or No Ring call on a line that is not selected | lamp 4 only | not captured [I] |
| Call arriving while a held line is selected on hook | the new call takes the marker | [I] |
| Speaker pressed on hook with no selected line | nothing sent | not captured [?] |
| Transfer to lamp words | 100 ms | [M] one capture read (`2026-12-06_003027`) |
| Conference add and hold; retrieval | 150 ms; 175 ms | [M1] `2026-12-06_182657` |
| Transfer Return, count 1 / 3 / 5 | 0.65 s / 15.4 s / 21.95 s after the last digit; other counts interpolated | [M]; at count 3 it spreads 12.7 to 18.4 s [?] |
| Announced transfer: line lamp to 6 | 0.6 s after the announce | 0.4 to 1.5 s [M] |
| Hold reminder after a transfer has returned | stops | [?] |
| Transfer to a jack with no set | parked, then returns | [?] |
| Transfer arriving at a busy station | lamp 4 and one quiet transfer ring | not captured [?] |
| What the joining set is sent when it bridges | lamp 3 | not captured [?] |
| Do Not Disturb switched on while a call rings | the call stops ringing there | [?] |
| The party left behind when an intercom call ends | nothing sent | not captured [?] |
| A page when a member's speaker is taken | that member is left out | [?] |
| A page that reaches nobody | busy tone | [I] |
| Paging groups 71 to 79 | empty | factory content [?] |
| A repeated line button during `**` entry | ends the entry | [M1], cause [?] |
| The scan after a burst of command words | at most two scan words back to back, the rest stays late | [I from M]; rule open (`OPEN.md` A-21) |
| Self-test ring at T | the factory outside ring 8F repeated | "continuous default ring" (Chris 2026-12-08); which ring [?] |

Not reproduced at all: the repeats of a reaction's last word (`83=3` three times after a
lift), and the scan's pause after a status change. The replay compares events, not
fillers.

## Shape (choices of the build; all reversible, none is a project decision)

- `cu.py` keeps per port a lamp picture and a word queue. A change that the 410 sends
  at once is pushed to the queue; a change it leaves to the scan only alters the
  picture. Scan words owed while the queue was busy go out back to back.
- Reactions are scheduled in polls from the status word that caused them.
- The outside world is three calls on the core: `line_ring`, `line_caller_gone`,
  `line_disconnect`. SIP will later sit behind the same three.
- The set model is in Python so that tests and the replay run without a browser. The
  browser makes the flash rhythms from the lamp value and the phase bit.
- Alert sounds come from `tools/synth_sounds.py`, called by the server and cached in a
  temporary folder: one recipe, `SOUNDS.md` R8.
- The server listens on 127.0.0.1 only and pushes one message per poll per tab.

## Honest marking on the screen

| Shown | Badge or note |
|---|---|
| Lamp value 5 | `nf`: wink not filmed; drawn 350 / 50 ms [D] |
| Lamp value 7 | `?`: look unknown; drawn red + green wink [I] |
| Lamp values A, D, F | `M1` |
| Lamp values 9, B, C, E | `?`: never sent; nothing drawn |
| Self-test at T | `?`: local to the set; flash rhythm not measured; ring as in the table above |
| Control-unit tones | synthesised from the measured recipe; played in the tab of the set that would hear them |
| Alert sounds | synthesised, numerically checked only, timbre not the sounder's (`OPEN.md` D-21) |
| D6, BE | "prediction" beside the ringer line |
| Which of a button's two lights is red | drawn red left, green right; not checked against a set [?] |
| Key click, HFAI, Microphone, clock buttons, volume | not drawn (local to the set, never on the data pair) |

## Replay against the captures

State 2026-12-08, second sitting (`REPLAY-SCORE.md`, written by the harness):

| Captures | same | same, some only within a scan pass | differs | skipped |
|---|---|---|---|---|
| 137 | 61 | 16 | 49 | 11 |

After the first sitting it was 38, 7, 81. Events compared: 3388 lamp, audio and alert
events in 126 captures; 2789 reproduced within 6 polls (alerts 8), 292 more within
one scan pass. Skipped: 10 link captures (power-up, plug, unplug), which the unit
tests cover instead, and one file shorter than 2.5 s.

What makes a capture differ, as far as looked at: programming of the day that one
port does not show (which button holds which feature, settings made off the tap); a
capture that starts in the middle of a call; another station's actions that leave no
trace the harness can read; the uncaptured cases of the table above; and emulator
faults not yet found. The 49 have not been gone through one by one.

What the harness takes from a capture besides the status words (start state, clock
phases, programming, inferred line events) is listed in the docstring of `replay.py`;
the last of these makes the word that reveals a call match by construction. It also
takes the station number from `captures/INDEX.md` and the moment a transfer returns
from the capture.

## Open items raised by the build

In `OPEN.md`, the one list: A-21 (how the scan moves after a burst of commands or a
status change; the repeated last word), A-22 (`19=0`, `18=5` before the clear words on
entering program mode), A-23 (the uncaptured cases in the table above), D-24 (Chris
tries the emulators). The faces use `PROTOCOL.md` 5.2 and two manual pictures in
`faceplates/` (User's Guide p. 2, Administration Manual p. 20); that folder has no
README.

## Next

1. Chris uses it and says what looks, sounds or behaves wrong (D-24).
2. The scan's timing (A-21): it decides whether scan-carried words land on the right
   poll, which is most of the "same*" rows.
3. Replay: the link captures (power-up, plug, unplug) are covered by tests only; what
   another station did can be read from one port only in part.
4. SIP behind `line_ring`, `line_caller_gone`, `line_disconnect` (D-22), and audio.

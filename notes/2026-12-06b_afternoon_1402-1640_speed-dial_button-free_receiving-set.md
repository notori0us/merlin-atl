# Lab log 2026-12-06b: afternoon, 14:02 to 16:40 (speed dial, paging, button-free operation, what the receiving set is told, programming on the 10-button set)

- Covers: 2026-12-06, two entries headed "(later)" with no time (General Purpose Adapter
  report, "Other" jack), then 14:02 to 16:40. 14:02 to 15:26: tap on jack 10 (BIS-34D).
  From 15:32: tap on jack 11 (classic 10-button set). Ends with the creation of
  `SCENARIOS.md` and the first plan for the emulators.
- Split from NOTES.md lines 1326-1720 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 1293 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- "(later) ... General Purpose Adapter", hypothesis that the adapter puts its device on
  pins 7-8: `2026-12-06c` 17:00 reads the User's Guide p. 22 (Basic / Join switch), which
  fits a device on the conversation path at least as well; "the guess stays unproven [?]".
- 15:32, 15:39, 16:01 and 16:28 cite file names whose seconds are wrong. The files are
  `2026-12-06_153237`, `2026-12-06_153912`, `2026-12-06_160151` and `2026-12-06_162823`.
- The 15:43 entry (User's Guide found) stands before the 15:42 capture.
- 16:01, "bit 2 of the type looks like 'full alert' versus 'subdued alert'" [I]: measured
  by microphone at `2026-12-06f` 22:49 to 23:12. The codes with bit 2 clear are 9 to 15 dB
  quieter.
- 16:28, "lamp 86 on that set no longer shows station 10's state": station 10's busy lamp
  on this set is 8A in `2026-12-06c` from 17:08 to 19:05 and 86 again at 19:17; the move
  is an open question (`2026-12-06c` 19:17).
- "Bench:" lines (14:02, 15:50, 16:25, 16:28) and the 16:40 list: "paging group 70 = 10,
  11, 13" was wrong (`2026-12-06d` 19:55), and every bench-state list is void after a
  power-off of the control unit (`2026-12-06d` 20:48). A stored speed dial does not
  survive a power-off either (`2026-12-06e`, the 22:03 bullet of the 22:01 entry).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L1326-1720, unchanged -->
## 2026-12-06 (later) second-hand data point: General Purpose Adapter on a Model 820

Not our bench. A message Chris received (with a photo, `~/Downloads/IMG_7918.jpg`):
the sender's Model 820 (Feature Package 2 / V1 cartridge), a brown classic 10-button
set with an adjunct port, a General Purpose Adapter (GPA) on that port with its switch
on "voice", and an ordinary analog phone on the GPA. Report: calling 10 from the brown
set and leaving that call up, "there's still tone on the analog phone attached to the
GPA"; the sender concludes the audio is multiplexed or on another pair.

- Unverified, second-hand [?]. Which tone (dial tone?) and whether the analog phone can
  place its own call meanwhile were not stated.
- Fits our measured two-pair picture: the set has a second audio pair (pins 7-8)
  independent of the conversation pair (4-5). Hypothesis [I]: the GPA puts its device
  on the 7-8 pair, so the control unit can give it a talk path while the set's own
  call is on 4-5. Not measured; we have no GPA on the bench. Our manuals only list the
  GPA as an accessory (admin manual p. 15), no wiring.
- Test that would settle it: scope on pins 7-8 at that set's jack while the analog
  phone is off hook.

## 2026-12-06 (later) "Other" jack: parked for later

- Chris looked: the "Other" jack on the sets has 4 pairs (8 contacts), like "Line". [M]
- Service manual [D] (CIB 2864 pp. 15-17): "Line" goes to the control unit and is not
  for accessories; "Other" takes the Hands-Free Unit, Headset Adapter or Manual
  Multipurpose Adapter through a special accessory cord (blue tips, D8AC). No pinout
  given. The Manual Multipurpose Adapter has Voice and Data switches, which matches the
  "set to voice" box in the second-hand report above.
- Same correspondent, second-hand [?]: "I think there's a way to set the adjunct port
  to use one of the outside lines, possibly both ways. I've read it's possible to use
  it as an analog modem dial-in with that line."
- Chris: note it for later, not now (the accessory cable is the obstacle). Plan when
  picked up: continuity map Line pins vs Other pins on an unplugged set, then a DC
  voltage map with a multimeter before any scope lead, then scope the safe pins during
  a call and a page. Do not plug devices into "Other" or bridge pins before the map.

## 2026-12-06 14:02 System Speed Dial: store `#60` = 101 in administration, then use it

`captures/2026-12-06_140241_line10_admin_system-speed-dial-hash60-star90-101_then-dial-hash60-on-line-A.*`
(90 s). Station 10 (BIS-34D) on the tap at jack 10, Admin switch on Admin. Manual [D]
p. 24: in administration mode dial `#60`-`#99`, then `*90` + number. Chris: "yeah that
worked, no beeps or lighting up tho".

      6.79 s  T/P to P; 10.02 s Administer (7C): usual admin lamps (81 = 3 -> 2, A1 = 2)
     13.84 s  keys 4B 59 53 (* 6 0): a false start, then T/P out (19.89 s) and in again
     25.89 s  Administer; 28.79 s keys 5B 59 53 (# 6 0); 32.19 s 4B 5A 53 (* 9 0);
              34.12 s 48 53 48 (1 0 1)
     36.79 s  T/P to centre: 83 = 2, 81 = 0, A1 = 0
     38.59 s  off hook on Line A (93 = 1, 83 = 3); 40.49 s keys 5B 59 53 (# 6 0)
     46.74 s  on hook (93 = 0, 83 = 2)

- Storing a System Speed Dial number draws no word from the control unit: no lamp, no
  confirmation alert, nothing per digit. Using it is three key codes and silence; the
  control unit dials from memory. Same pattern as redial and Outside Auto Dial. [M1]
- Dial pad: 6 = 59 (others as before: # 5B, * 4B, 9 5A, 0 53, 1 48).
- Bench: system speed dial 60 now holds 101.

## 2026-12-06 14:08 Loudspeaker Paging (Intercom + 6), nothing on the paging terminals

`captures/2026-12-06_140832_line10_loudspeaker-page_intercom-6_no-paging-equipment.*`
(35 s). Station 10 (BIS-34D), handset. Manual [D]: Loudspeaker Page = Intercom + 6 (or
a button programmed `*66`). Chris: "I heard the intercom announce on the handset"
(taken as: a tone like the announce beep in the earpiece after dialling 6; to confirm).

      3.37 s  off hook on Line A (93 = 1, 83 = 3)
      5.89 s  Intercom (69) -> 83 = 3 -> 2 -> 0, 81 = 1 -> 3
      7.07 s  key 59 (6)
     14.62 s  on hook -> 93 = 0, 81 = 3 -> 2 -> 0, 83 = 2

- After the 6 the control unit sends the set nothing: the Intercom lamp stays 3 for the
  7.5 s of the page and no alert word appears. Whatever Chris heard is audio on the
  handset pair, not a command. The control unit accepts the page with no paging
  equipment connected (no busy, no refusal on the data pair). [M1]
- One poll at 1.87 s decoded with bit errors (status 4043, control 8a80): a capture
  glitch, ignore.

## 2026-12-06 14:38 quick incoming call test (Chris's request)

`captures/2026-12-06_143850_line10_quick-incoming-call-test_line-A.*` (40 s;
`ring_merlin.sh 141` at 14:38:55.9). 83 = 6 at 3.43 s; ring word 8F at 3.96, 9.06,
14.21, 19.36 s; Speakerphone (4C) at 20.26 s -> 18 = 4, 93 = 1, 8E = 1, 83 = 3.

- The ring word is 8F, so station 10's personalized ring is back on the default
  (choice 4), as Chris thought. Closes the open item from last night's bench-state list.

## 2026-12-06 15:26 Administration: button-free line operation of station 11 (`*31`, `*32`, `*34`)

`captures/2026-12-06_152611_line10_admin_button-free-station-11_star31_star32_star34_retry.*`
(75 s; a first attempt was cancelled at Chris's request, no file). Station 10 (BIS-34D)
on the tap, Admin switch on Admin. Manual [D] pp. 25-26: select the station, `*31` =
button-free with ringing (green flashes rapidly), `*32` = button-free without ringing
(flashes slowly), `*34` = back to a button per line (steady). Chris: "done, made sense".

      5.10 s  T/P to P; 8.40 s Administer (7C)
     16.40 s  Auto Dial 11 (55) -> 94 = 1, 83/85/87/89 = 1, 81 = 3
     19.70 s  keys 4B 58 48 (* 3 1) -> 94 = 8 twenty-five ms after the last key
     24.05 s  keys 4B 58 50 (* 3 2) -> 94 = 4
     29.32 s  keys 4B 58 49 (* 3 4) -> 94 = 1
     34.45 s  T/P to centre -> A1 = 0, 94 = 0, line lamps and 81 restored

- The setting is shown on the selected station's Auto Dial lamp with known codes:
  1 = normal ("square"), 8 = button-free ringing, 4 = button-free not ringing. The
  station stays selected after each code (unlike `*2n`). No alert word. [M1]
- Dial pad: 4 = 49, 2 = 50, 3 = 58.
- Station 11 ends in normal operation (94 = 1 after `*34`).
- Not seen: what a button-free set itself is sent (its line lamps should stay dark);
  the tap was on station 10.

## 2026-12-06 15:32 button-free operation seen from the button-free set (tap on jack 11)

Re-cabled by Chris: tap between jack 11 and the 10-button set; BIS-34D straight into
jack 10. Check: `captures/2026-12-06_153158_tap-check_jack11_10button_idle.*` (status
0042, 83 = 2).

`captures/2026-12-06_153232_line11-10button-on-tap_button-free-star31_offhook_incoming-call_back-to-star34.*`
(100 s; `ring_merlin.sh 141` at 15:33:19.7 = 41 s in). Station 10 sets station 11 to
`*31`, station 11 goes off hook, takes an incoming call, station 10 sets `*34`.

      0.10 s  86 = 1    (Auto Dial 10 lamp: station 10 busy = in administration mode)
     11.65 s  83 = 2 -> 0   `*31` takes effect: the selected-line lamp goes dark
     17.42 s  86 = 0    (station 10 left administration)
     18.87 s  off hook (0142) ... 22.94 s on hook: NO control word at all
     41.14 s  ring word 108F (one ring heard before answering); no lamp changes
     44.09 s  off hook ... 49.69 s on hook: again no control word
     51.84 s  86 = 1; 59.29 s 83 = 0 -> 2 (`*34`: line lamp back); 60.99 s 86 = 0

- A button-free set is sent no lamp words for lines: not when it goes off hook, not
  when a call rings, not when it answers. The only word for an incoming call is the
  ring alert. Line choice and connection happen entirely in the control unit. [M1]
- Its own busy lamp (93 on station 10) has no counterpart here; the 10-button set got
  nothing on any address while off hook.
- An ordinary station sees the attendant's administration session as "station 10 busy"
  (86 = 1).
- Station 11 is back to normal operation (83 = 2 at 59.29 s).
- Chris: "all dark, and dialtone by lifting, yep."

## 2026-12-06 15:37 what the receiving set is told: voice announce, group page, signal beep

`captures/2026-12-06_153709_line11-10button-on-tap_receives_voice-announce_signal-beep_group-page-70.*`
(65 s). Tap on station 11 (10-button, idle, on hook throughout); everything done at
station 10 (BIS-34D). Chris: "same energy, no announce beep on 70". Order on the wire:
one voice announce, two group pages, then four signal beeps.

    Each time station 10 lifts its handset on Line A (1.70, 18.85, 26.40, 48.02 s):
      86 = 1 (station 10 busy), 83 = 2 -> 3 -> 1 (Line A in use elsewhere), 85 = 2
      (station 11's line selection moves to Line B); when station 10 presses Intercom:
      83 = 0, 85 = 0, 83 = 2 (Line A free, selection back on A).
     6.92 s  voice announce (Intercom + 11): 18 = 1, 81 = 4 -> 6, 8E = 1, 86 = 8, 83 = 0
    17.57 s  ends: 18 = 5, 86 = 0, 81 = 2 -> 0, 8E = 0, 83 = 2
    21.95 s  group page (Intercom + 70): 18 = 3, 81 = 4 -> 6, 8E = 1, 86 = 8, 83 = 0
    25.57 s  ends, same closing words; a second page 28.80-33.12 s, identical
    49.35 s  signal beeps: alert 0005 ... 0000 four times (75, 450, 275, 600 ms),
             86 = 8 for the length of each beep, 1 between (station 10 off hook)

- NEW: audio control (address 18) value 3 = group page, against 1 = voice announce.
  Everything else is identical, so 18 is where the control unit tells the set which
  kind of speaker call this is. Known values now: 5 idle/handset, 4 speakerphone,
  1 voice announce (beep, talk-back), 3 group page (no beep). [M1]
- In both cases the Intercom lamp goes 4 -> 6 (ringing and selected), so lifting the
  handset answers, and the caller's Auto Dial lamp shows 8.
- No alert word for an announce or a page: the beep is audio (pins 7-8, measured
  2026-12-06 01:3x), not a ring command.
- Automatic line selection is visible from the idle set: when its selected line is
  taken by someone else the red "selected" lamp (2) moves to the next line.

## 2026-12-06 15:39 a transfer seen from the receiving set

`captures/2026-12-06_153913_line11-10button-on-tap_receives-transfer-from-10_answers.*`
(65 s; `ring_merlin.sh 141` at 15:39:18.2). Tap on station 11 (10-button). Station 10
answers Line A, Transfer + 11, hangs up; station 11 answers. Chris: "good".

      3.31 s  83 = 6, ring 8F at 4.00 s            call arrives (rings here too)
      6.36 s  86 = 1, 83 = 6 -> 3 -> 1, 85 = 2     station 10 answers; selection moves to B
      8.98 s  83 = 5                               station 10 presses Transfer (held elsewhere)
      9.68 s  83 = 4, 85 = 0, 83 = 6               the transfer arrives: ringing and selected
     10.13 s  alert 97, again at 15.25 s           transfer ring, 5.125 s apart
     11.98 s  86 = 0                               station 10 hangs up
     16.88 s  off hook -> 83 = 3 125 ms later      answered
     22.30 s  on hook -> 83 = 2

- For the target, a transferred call is the line's lamp going to 6 plus alert 97 in
  place of 8F; nothing else distinguishes it. The lamp passes through 5 (held at
  another station) for 0.7 s while the transferring party dials. [M1]

## 2026-12-06 15:43 User's Guide found (research agent, at Chris's request)

- `manuals/incoming/merlin-206-410-820-fp2-users-guide.pdf` + `.txt`: "MERLIN
  Communications System User's Guide, Models 206, 410 and 820 with Feature Package 2",
  999-500-136IS, Issue 2, September 1985. From archive.org (manualsonline collection).
  26 pages, text layer; a 2000 re-typeset, so button symbols are missing from the text.
- Also `manuals/incoming/merlin-206-410-installation-guide.*` (518-600-000 IS, Issue 5,
  July 1986), body not yet read.
- I checked the Personal Speed Dial section in the text myself [D] p. 17: T/P toward
  you, dial the code `#01`-`#22`, dial `*90`, dial the number, T/P to centre; 5- and
  10-button sets only. Used like System Speed Dial (dial the code off hook).
- From the agent's reading of the guide [D], not yet checked line by line by me:
  codes `*70` Auto Answer, `*76` Touch-Tone Enable, `*85` Call Pickup, `*66`
  Loudspeaker Page; `#*` retrieves a held call on a button-free set; `##` for an
  outside number starting with #; Automatic Line Selection = T/P, `**`, line buttons in
  order; Outside Auto Dial special characters Hold = pause 1.5 s, Drop = stop, Recall
  then Hold = flash, Transfer = switch to Touch-Tone; p. 4 distinctive ringing:
  intercom a beep, outside one long ring, transferred one short and one long. Nothing
  on the BIS-34D display.

## 2026-12-06 15:42 dial codes on the 10-button set, partial (started late in the window)

`captures/2026-12-06_154242_line11-10button-on-tap_dial-codes_hash24-redial_hash23-saved_hash60-speed-dial.*`
(80 s). Tap on station 11 (10-button). Nothing happened until 49.5 s, so only the
first part of the plan is in the capture.

     49.52 s  off hook (83 = 2 -> 3); keys 48 53 48 (1 0 1); on hook 55.32 s
     57.10 s  off hook; keys 5B 50 49 (# 2 4) = Last Number Redial by code
     65.37 s  keys 4B 50 58 (* 2 3), i.e. star, not the # of `#23`; on hook 70.15 s
     72.72-74.45 s  off hook, no keys; 76.12 s off hook again; capture ends 80 s

- The control unit sent nothing in reply to `#24` (nor to the other keys): only the
  hook-switch lamp 83 = 2 <-> 3. Note the 10-button station gets no "own busy" lamp
  word, unlike station 10 (93 = 1). [M1]
- `#23` and `#60` from this set are not captured yet; whether `#24` redialled is for
  Chris to say.

## 2026-12-06 15:48 personal speed dial attempt on the 10-button set: not completed

`captures/2026-12-06_154814_line11-10button-on-tap_personal-speed-dial-hash01_hash23-save-and-recall_hash60.*`
(120 s; the filename describes the plan, not what is in it). Tap on station 11.

      5.42 s  T/P to P (0442): 81 = 1, line lamps 6, reminder 83 at 6.25/11.37/16.50 s
      9.32 s  keys 5B 53 48 (# 0 1)
     12.67 s  handset lifted while still in P (0542); 14.45 s keys 5B 53 48 again
     17.95 s  T/P to centre, still off hook (0142): 83 = 6 -> 0, other program lamps
              cleared, and no line is selected (83 stays 0)
     23.45 s  on hook -> 83 = 2
     23.5-120 s  nothing

- `*90` and the number were never dialled, so no speed dial was stored, and none of
  the "use" steps happened. Ask Chris what went wrong at the set.
- Seen in passing: leaving program mode with the handset already off hook leaves the
  set on no line (selected-line lamp 0) until it hangs up. [M1]

## 2026-12-06 15:50 10-button set: Personal Speed Dial, Saved Number by code, System Speed Dial

`captures/2026-12-06_155053_line11-10button-on-tap_personal-speed-dial-hash01_hash23-save-and-recall_hash60_retry.*`
(120 s). Tap on station 11 (10-button), Line A. Procedure from the User's Guide [D]
p. 17. Chris: "I guess #60 AND #23 worked"; on `#01`: "seemed to yeah".

      (in P from before 2 s)  reminder 83 every 5.125 s
      8.24 s  keys # 0 1; 16.09 s * 9 0; 18.34 s 1 0 1; 20.69 s T/P to centre
     22.27 s  off hook; 26.64 s # 0 1 (Personal Speed Dial); on hook 30.87 s
     31.87 s  off hook; 33.72 s # 0 1; 36.74 s # 2 3 (save); on hook 39.12 s
     41.27 s  off hook; 43.22 s 1 0 2; on hook 49.37 s
     50.52 s  off hook; 51.52 s # 2 3 (Saved Number Redial); on hook 55.17 s
     56.92 s  off hook; 57.49 s # 6 0 (System Speed Dial); on hook 62.72 s

- Not one control word in reply to any code, while programming or using: only the
  program-mode lamps and reminder, and 83 = 2 <-> 3 with the hook switch. All four
  memories (last number, saved number, personal and system speed dial) are invisible
  on the data pair from this set too. [M1]
- Bench: station 11 personal speed dial 01 = 101; its saved number = 101.

## 2026-12-06 16:01 an announced transfer seen from the receiving set: new alert code 93

`captures/2026-12-06_160152_line11-10button-on-tap_receives-announced-transfer-from-10_answers.*`
(65 s; `ring_merlin.sh 141` at 16:01:57.2). Tap on station 11 (10-button). Station 10
answers Line A, Transfer, Intercom, 11, speaks, hangs up; station 11 answers.

      3.43 s  83 = 6, ring 8F at 3.73 s
      5.80 s  86 = 1, 83 = 6 -> 3 -> 1, 85 = 2      station 10 answers
      9.73 s  83 = 5                                station 10 presses Transfer
     17.18 s  18 = 1, 81 = 4, 8E = 1, 86 = 8, 85 = 0, 81 = 6, 83 = 4, 81 = 4, then
              17.60 s 83 = 6        announce opens; the LINE ends up selected, not Intercom
     18.13 s  alert 0093, once      NEW code
     28.03 s  18 = 5, 86 = 0, 81 = 0, 8E = 0        station 10 hangs up
     28.38 s  alert 0097            normal transfer ring
     30.85 s  off hook -> 83 = 3;   35.00 s on hook -> 83 = 2

- New alert code 93 = PPP 4, type 13 = type 17 (transfer ring) with bit 2 cleared.
  With 8F/8B and 05/01 that makes three pairs where the bit-2-clear form is used when
  the set is already busy with audio, so bit 2 of the type looks like "full alert"
  versus "subdued alert" [I]. What 93 sounded like at station 11: to ask Chris.
- During an announced transfer the control unit makes the transferred line the selected
  ringing call (83 = 6, 81 = 4), which is why lifting the handset gets the outside
  caller, as the manual says.

## 2026-12-06 16:10 announced transfer, second run (alert 93 repeats)

`captures/2026-12-06_161045_line11-10button-on-tap_receives-announced-transfer_second-run_listening-for-alert-93.*`
(65 s; `ring_merlin.sh 141` at 16:10:50.7). Station 10 did the announced transfer two
and a half times (it took the call back on Line A at 37.98 s and 59.45 s).

     17.13 s  announce opens (18 = 1 ...), alert 93 at 17.35 s; closes 28.30 s,
              alert 97 at 28.58 and 33.70 s
     45.80 s  announce opens, alert 93 at 46.13 s; closes 54.55 s, alert 97 at 55.35 s

- Alert 93 is sent once at the start of every announced transfer, 0.2-0.95 s after the
  speaker opens (three out of three); 97 only after the announcer hangs up. [M1]
- Chris, listening at station 11: "it got a single ring and a beep, and the ring was
  quieter it seemed". So 93 = one quieter ring (the beep is the announce beep, audio on
  pins 7-8). Third alert pair where the bit-2-clear code is heard as the subdued form.

## 2026-12-06 16:25 Auto Answer-Intercom (`*70`) on the 10-button set (no Hands-Free Unit)

`captures/2026-12-06_162519_line11-10button-on-tap_program-auto-answer-star70_toggle_intercom-call-from-10.*`
(100 s). Tap on station 11 (10-button). User's Guide [D] pp. 11, 15: `*70`, "used only
with a Hands-Free Unit", needs a button with lights. Chris: "I don't think the intercom
differed...?"

      7.29 s  T/P to P; 12.86 s button 71 (right column, second from top; lamp 88)
     18.39 s  keys 4B 4A 53 (* 7 0); 20.64 s T/P to centre
     24.69 s  button 71 -> 88 = 1 fifty ms later (Auto Answer on)
     34.94 s  intercom call from 10: 18 = 1, 81 = 4 -> 6, 8E = 1, 86 = 8, 83 = 0
     47.24 s  button 71 -> 88 = 0 (turned off during the call)
     51.66 s  call ends (usual closing words)
     59.61 s  second intercom call, Auto Answer off: identical words; ends 65.04 s
     74.11 s  button 71 -> 88 = 1 (left ON at the end of the capture)

- Auto Answer is a toggle kept by the control unit: button code in, lamp 1/0 back.
  With it on, the words sent for an incoming voice-announced intercom call are exactly
  the same as with it off (18 = 1 both times), on a set without a Hands-Free Unit.
  Whether a set with an HFU gets something different is untested. [M1]
- Dial pad: 7 = 4A.
- Bench: station 11 button 71 is now Auto Answer, and it is ON (88 = 1).

## 2026-12-06 16:28 Call Pickup button (`*85`) on the 10-button set

`captures/2026-12-06_162824_line11-10button-on-tap_program-call-pickup-button-star85_then-pick-up-call-ringing-at-10.*`
(80 s; `ring_merlin.sh 141` at 16:28:56.3). Tap on station 11 (10-button). User's
Guide [D] p. 16: lift the handset, touch Call Pickup, dial the intercom number.

     13.89 s  T/P to P (88 = 1 -> 0 at 15.91 s: the Auto Answer lamp is blanked in P)
     18.54 s  button 70 (right column, third from top; lamp 86); 21.26 s keys 4B 52 51
              (* 8 5); 24.06 s T/P to centre (88 = 1 again at 24.76 s)
     30.44 s  83 = 6, ring 8F at 30.96 s
     32.91 s  Intercom (69) on hook -> 83 = 4, 81 = 2; 35.36 s off hook -> 81 = 3
     40.61 s  button 70 (Call Pickup): nothing back
     43.09 s  keys 48 53 (1 0) -> 50 ms after the last key: 81 = 3 -> 2 -> 0,
              83 = 4 -> 1 -> 3 (connected to the ringing line)
     50.06 s  on hook -> 83 = 2;  51.19 s button 71 -> 88 = 0 (Auto Answer off)

- Chris: "buttons light did nothing."
- The Call Pickup button is a silent prefix that stands for `#3`: same result on the
  wire as the dial code (2026-12-06 02:30), no lamp of its own. [M1]
- Feature lamps of the set (here Auto Answer, 88) are switched off while the set is in
  program mode and restored on leaving it.
- Dial pad: 8 = 52, 5 = 51. With today's captures every dial-pad key is measured:
  1 48, 2 50, 3 58, 4 49, 5 51, 6 59, 7 4A, 8 52, 9 5A, 0 53, * 4B, # 5B.
- Bench: station 11 button 70 is now Call Pickup (it was the default Auto Dial 10, so
  lamp 86 on that set no longer shows station 10's state); button 71 = Auto Answer,
  now OFF.

## 2026-12-06 16:31 Automatic Line Selection order (`**` + line buttons) on the 10-button set

`captures/2026-12-06_163143_line11-10button-on-tap_automatic-line-selection_starstar_B-A_then-restore-A-B-C-D.*`
(70 s). Tap on station 11 (10-button). User's Guide [D] p. 20: T/P to P, `**`, touch
line buttons in the desired order, T/P to centre. Chris: "yup it moved up. that red
light is actually burned out but it behaved correctly" (Line B red lamp on this set).

      2.97 s  T/P to P; 6.09 s keys 4B 4B (* *); 9.39 s Line B (78); 10.57 s Line A (68)
     13.07 s  T/P to centre -> 83 = 6 -> 0, 85 = 6 -> 2: Line B is now the selected line
     14.02-23.51 s  the same again (P, * *, B, A, centre) -> 85 = 2
     26.01 s  off hook -> 85 = 2 -> 3 (Line B taken); 28.01 s on hook -> 85 = 2
     29.21 s  T/P to P; 31.54 s * *; 32.94 s A (68), 33.36 s B (78), 33.76 s C (79),
              34.14 s D (7A); 35.26 s T/P to centre -> 85 = 0, 83 = 2 (Line A selected)
     36.86 s  off hook -> 83 = 3; 38.11 s on hook -> 83 = 2

- Nothing is sent back for `**` or the line buttons (after `**` they do not step the
  ring option lamps). The new order shows only on leaving P: the selected-line lamp
  (2) sits on the first line of the list, and going off hook takes that line. [M1]
- Station 11 order restored to A, B, C, D.
- A 75 ms status 0842 at 35.54 s is the T/P switch overshooting to T on the way back.

## 2026-12-06 16:40 scenario list written; end of the afternoon session

- `SCENARIOS.md` created at Chris's request: every captured use case as a row (link,
  lines, hold/transfer/conference, intercom/paging, dialling memories, programming,
  administration, audio), with the words expected on the data pair and the capture
  that shows them, plus a "not captured yet" list. It is an index of `PROTOCOL.md`
  section 6 and this log, written from them in one pass and not yet proof-read row
  by row against the captures.
- Bench at the end: tap on jack 11 with the 10-button set, BIS-34D straight into jack
  10, probes on pins 1 and 2. Station 11: button 70 = Call Pickup (was Auto Dial 10),
  button 71 = Auto Answer (off), personal speed dial 01 = 101, saved number 101, line
  order A B C D, normal (not button-free), unrestricted. Station 10: speed dial 60 =
  101, Outside Auto Dial button = 101, paging group 70 = 10, 11, 13. Admin switch:
  check it is back on Normal.
- Next: start the handset emulator in software against `SCENARIOS.md`; open bench
  items are in that file's last section.
- Chris (16:40): "we might also transition into pretending to be our own merlin by
  driving a handsets lights and rings, and in that way you can test what you wanted
  to". I.e. the next bench phase may be a home-made control unit driving one real set.
  That would answer what passive capture cannot: lamp values 9, B, C, E and 7, A, every
  alert code and the meaning of its bits, address 19, and the link's timing tolerances.
  Not started. Needs working out first: how the set is powered (-48 V on pin 3)
  with the 410 out of the circuit, and a driver that reproduces the measured levels on
  pins 1-2 (see PROTOCOL.md electrical section); nothing gets connected to a set
  until that is written down and Chris has agreed to it.


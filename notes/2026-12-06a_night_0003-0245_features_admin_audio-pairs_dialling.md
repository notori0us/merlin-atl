# Lab log 2026-12-06a: night, 00:03 to 02:45 (features on the data pair, administration, the two audio pairs, dialling)

- Covers: 2026-12-06 00:03 to 02:45. Second half of the night session begun in
  `2026-12-05b`. 00:03 to 01:05: tap on jack 11 (BIS-34D). 01:12 to 01:24: tap back on
  jack 10, administration mode. 01:31 to 02:17: AD3 on the audio pairs (pins 7-8, then
  pins 4-5). 02:20 to 02:42: data pair again (dialling, redial, Outside Auto Dial, Call
  Pickup, Send Message, call restriction). 02:45: bench state left behind. Line B on the
  gateway from 00:51.
- Split from NOTES.md lines 646-1325 on 2026-12-07, text unchanged. Old line N of NOTES.md
  is line N - 598 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- 00:03, the announce beep "either audio from the 410 on a voice pair or made by the set"
  [?]: settled at 01:31 in this file. It is audio from the control unit on pins 7-8.
- 00:24, "The earlier 'address 01, seen once, not examined' note was probably word
  `0001`": checked on 2026-12-07 for the index, the decoded file `2026-12-04_235323` holds
  no word `0001`; its last line is a cut-off burst printed as `C 00010`.
- 00:26 (return after about 26 s, "Not reconciled") and 00:30 ("Return came 16.9 s after
  the transferring set hung up"): `2026-12-06c` 17:23 and 17:35 show the timer runs from
  the last dialled digit, about one ring period per count of Transfer Return. The 26 s of
  00:26 stays unexplained there.
- 00:51, Chris heard no call-waiting alert, then "a quiet single ring": measured at
  `2026-12-06f` 22:49 (take 3). 8B sounds like the 8F ring about 10 dB quieter and is sent
  once.
- 01:12, `*21` ("on the `1`, `81=2`, `94=0`"): it did not set the Transfer Return count,
  because a station was selected (`2026-12-06c` 17:35, run 2).
- 01:24, "station 10's personalized ring is now choice 5": it was back on choice 4 at
  `2026-12-06b` 14:38.
- 01:31, "the hands-free reply from the called set is not on pins 7-8": that was with the
  Microphone button off. With it on the reply is on pins 7-8 (01:44-01:55, 01:50, 02:09,
  02:12 in this file).
- 01:50, "pins 7-8 = speakerphone/announcement pair": narrowed by 01:57, 02:15 and 02:17.
  An outside call on the speakerphone uses pins 4-5 in both directions; pins 7-8 carry
  only announcements, pages and the replies to them.
- 02:06 and 02:45, "paging group 70 is now 10, 11, 13": read back as 11, 12, 13 at
  `2026-12-06d` 19:55 ("my error ... Closed"). All bench-state lists, the 02:45 one
  included, are void after any power-off of the control unit (`2026-12-06d` 20:48).
- 02:20, "the DTMF Chris heard is made by the control unit" [I]: measured on pins 4-5 at
  `2026-12-06e` 21:25 to 22:09 and `2026-12-06g` 23:48.
- 02:29 and 02:30 cite files `..._022903_...` and `..._023043_...`, which do not exist.
  The files are `2026-12-06_022902` and `2026-12-06_023042`.

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L646-1325, unchanged -->
## 2026-12-06 00:03 capture: Line Request, then intercom call to an off-hook set

`captures/2026-12-06_000351_jack11_bis34d_line-request-beep_then-intercom-call-while-off-hook.*`,
60 s, no CRC failures.

- 6.84 s station 10 off hook on Line A (`86=1`, `83=1`, marker to Line B).
- 14.74 s station 11 pressed Line A on hook (`0068`, held 4 s): `85=0`, `83=3`.
- 24.24 s station 10 hung up: `000`, then `096` once, `86=0`, `83=2`.
- 44.1 s station 11 off hook on Line A (`83=3`). 49.8 s station 10 off hook (took Line B).
- 52.49 s intercom call from 10 arrives: `18=1`, `81=4`, `8E=1`, `86=8`. `83` unchanged.
  Capture ended 8 s later with the call still up.
- Chris: at 24 s "short lil ring as a notice the line is free". At 52 s the caller's
  voice came through the speaker while he stayed on the outside line, preceded by a
  single beep; his remark: "I guess that's why we have two analog voice lines".
- No alert code accompanied that beep, so it is either audio from the 410 on a voice
  pair or made by the set when `18=1` arrives. [?] The second pair (pins 7-8) carrying
  the announcement while pins 4-5 carry the outside call is the obvious reading [I];
  a scope on 7-8 during a voice announcement would confirm it.

## 2026-12-06 00:07 capture: Do Not Disturb attempt (wrong button pressed; my instruction was ambiguous)

`captures/2026-12-06_000744_jack11_bis34d_program-dnd-star71-on-button-67_dnd-on_incoming-call_dnd-off.*`,
120 s, no CRC failures. The filename says button 67, but the button actually pressed
was 7A (Line D, top of the left block's first column): I had written "top button of the
first tall column" and Chris took the leftmost column.

- 4.0 s P. 14.3 s `7A`: `89=D` (Line D to Delayed Ring). `*` `7` `1` (4B 4A 48): no
  control traffic. 24.6 s `7A`: `89=4`; 25.3 s `7A`: `89=6` (Line D back on Ring).
- 26.0 s `72` (Privacy button) then `*71`: no control traffic at all. Unknown whether
  that reprogrammed button 72 from Privacy to Do Not Disturb. [?]
- 32.5 s centre. 40.4 s test call: `83=6`, `08F`: rang normally. Answered 43.4 s, hung
  up 43.9 s.
- Useful by-product: dialled digits in program mode produce no control traffic.

## 2026-12-06 00:11 capture: Do Not Disturb programmed on button 67, incoming call

`captures/2026-12-06_001108_jack11_bis34d_dnd-retry_program-star71_dnd-on_incoming-call_dnd-off.*`,
120 s, no CRC failures. Chris: "that worked".

- 3.6 s P. 5.74 s `67` (top of first 12-button column), then `4B 4A 48` (`*71`): no
  control traffic in response. 15.3 s centre.
- 20.17 s `67` in normal mode: `9C=1` (Do Not Disturb on; lamp address 9C = top of that
  column, as the address rule predicted).
- 40.36 s test call (`ring_merlin.sh 141`, 00:11:50.6): `83=6`, `83=4`, `85=2`; no alert
  code. 76.9 s caller gave up: `83=0`, `85=0`, `83=2`.
- No second press of `67` in the capture: Do Not Disturb was still on at station 11
  when the recording ended.

## 2026-12-06 00:15 capture: reprogram Privacy (*72), program Auto Dial 10 (*610), signal 10

`captures/2026-12-06_001556_jack11_bis34d_reprogram-privacy-star72_program-autodial-star610_manual-signal-10.*`,
90 s, no CRC failures. Background: after the 00:07 attempt the Privacy button (72) no
longer lit (Chris); my reading was that `*71` moved Do Not Disturb onto it and the later
`*71` on button 67 moved it away again, leaving 72 blank.

- 1.2 s P. 3.6 s `72`, `4B 4A 50` (`*72`). 15.8 s `5F` (second from top, first 12-button
  column), `4B 59 48 53` (`*610`). No control traffic for any of it. 22.5 s centre.
- 23.5 s `72`: `8A=1`; again: `8A=0`. Privacy is back on its button, which supports the
  reading above.
- 25.3 s `67`: `9C=1`; again: `9C=0`. Do Not Disturb now off at station 11.
- 26.5-32.7 s `5F` pressed about ten times on hook: no control traffic to station 11.
  Chris: it made "a paging beep" at station 10 (Manual Signaling). The alert code went
  to station 10, which is not on the tap.
- 40.1 s off hook on Line A, `5F` twice: no control traffic, no visible action (Chris:
  the auto dial "didn't necessarily happen").
  Chris afterwards: the button only dials when Intercom is the selected line ("intercom
  has to be active and then it intercoms"); I had wrongly said lifting the handset was
  enough.
- 56.5 s station 10 off hook: `9B=1` (busy lamp of the new button; lamp address 9B =
  second from top, as predicted). 67.6 s `9B=0`.
- To capture: the signal beep's alert code, by giving station 10 an Auto Dial button for
  11 (`*611`) and pressing it on hook. Yesterday's `0005` on station 10 when it pressed
  its own Auto Dial 10 button is probably this beep.

## 2026-12-06 00:19 capture: Manual Signaling received at station 11

`captures/2026-12-06_001956_jack11_bis34d_manual-signal-received-from-10_on-hook-then-off-hook.*`,
60 s, no CRC failures. Station 10 had been given an Auto Dial button for 11 (`*611`).
Chris: "a single beep" per press.

- 6.284 s `000`, 6.309 s `005`, 6.334 s `9B=8`; 7.159 s `000`, `9B=0`. Same again at
  7.584 / 7.609 / 8.384 s. Two signals in the capture; each `005` is cancelled by `000`
  0.85 s and 0.78 s later, presumably on button release.
- 11.7-14.0 s station 10 off hook twice briefly (`9B=1`, Line A lamps).
- 15.56 s voice-announced intercom call from 10: `18=1`, `81=4`, `8E=1`, `9B=8`, `83=0`,
  `81=6`. 26.3 s station 11 lifted the handset: `18=5`, `81=3`, `8E=0`, `9B=1`. 27.2 s
  hung up.
- The off-hook signalling step (signal while 11 is on a line) is not in the capture.
- Chris, tested by ear afterwards (not recorded): "pushing the button for longer =
  longer beep". So `005` starts a tone and `000` stops it.

## 2026-12-06 00:24 capture: Manual Signaling, short and long, on hook and off hook

`captures/2026-12-06_002434_jack11_bis34d_manual-signal-from-10_short_long-hold_then-while-11-off-hook.*`,
45 s, no CRC failures.

- Station 11 on hook: `005` at 12.130 s, `000` at 12.955 s (0.83 s); `005` at 14.555 s,
  `000` at 16.580 s (2.03 s). Sender's lamp `9B=8` for the same spans.
- 18.7 s station 11 off hook on Line A.
- Off hook: `001` at 21.354 s, `000` at 23.804 s (2.45 s); `001` at 24.379 s, `000` at
  24.629 s (0.25 s). Lamp `9B=8` likewise. Chris: "it beeped a bit quieter offhook".
- So the 410 picks a different code (01 instead of 05) when the target is off hook, and
  the beep length is the time between the code and the following `000`. The earlier
  "address 01, seen once, not examined" note was probably word `0001` like this.

## 2026-12-06 00:26 capture: transfer from 10 to 11, unanswered, returns to 10

`captures/2026-12-06_002638_jack11_bis34d_transfer-from-10-to-11_unanswered_returns-to-10.*`,
90 s, no CRC failures. Calls via `ring_merlin.sh 141` at 00:26:49.1 and (second,
at Chris's request, to count rings by ear) 00:27:59.7; the second one's start is in
the tail of this capture.

- 8.47 s call arrives (`83=6`, `08F`). 10.39 s station 10 answers (`9B=1`, `83=1`).
- 14.02 s `83=5` (station 10 pressed Transfer: line shows held-elsewhere). 15.92 s
  `83=4`, `85=0`, `83=6`; 16.067 s `097`.
- `097` again at 21.191, 26.316, 31.441, 36.566, 41.765, 46.915 s: seven in all. The
  first five are 5.125 s apart, the last two gaps are 5.199 and 5.150 s.
- 47.59 s station 10 takes the line back (`83=1`), 48.3 s hangs up.
- The code sent to station 11 stays `097` after the call has returned to station 10;
  nothing on station 11's wire marks the return.
- Chris (second, unrecorded-by-design run): four full rings at 11, then both sets ring,
  "out of sync this time". The admin manual says the default return is after three
  rings [D]; four were heard, and five `097` at even spacing precede the timing shift.
  Not reconciled.
- Tail: 78.99 s second call (`83=6`, `08F`), 82.5 s answered at 10, 83.7 s `83=5`,
  85.0 s `83=6`, 85.913 s `097`.

## 2026-12-06 00:30 capture: transfer from 11 to 10, unanswered, return ring at 11

`captures/2026-12-06_003027_jack11_bis34d_transfer-from-11-to-10_unanswered_return-ring-at-11.*`,
90 s, no CRC failures. Call via `ring_merlin.sh 141` at 00:30:38.4.

- 8.31 s call (`83=6`, `08F`), 9.86 s answered. 11.66 s Transfer (`0162`): `83` 3 -> 7 ->
  5 -> 8. 12.9 s `48`, 13.4 s `53` (1, 0, no Intercom press needed). 15.03 s hung up
  (`85=2`); `83` stays 8 while the call rings at station 10.
- 31.930 s return: `83=4`, `85=0`, `83=6`; 32.055 s `097`, again 37.205 s. 38.8 s
  answered (`83=3`).
- Return came 16.9 s after the transferring set hung up: three ring cycles (15.4 s)
  plus the lead-in, so "after three rings" [D] fits, and the fourth cycle is the first
  with both sets ringing.
- The transfer-return ring is the same code as the transfer ring (`097`).

## 2026-12-06 00:51 capture: call waiting (two CO lines), station 11

`captures/2026-12-06_005158_jack11_bis34d_call-waiting_on-line-a_second-call-line-b_hold-and-swap.*`,
90 s, no CRC failures. 410 line jack B now on GXW4216 port 10 (ext 142); Chris: "A and B
is alive". Calls: `ring_merlin.sh 141` at 00:52:08.7, `ring_merlin.sh 142` at 00:52:26.4.
I started this one without waiting for an explicit "go".

- 8.47 s Line A rings (`83=6`, `08F`), 11.7 s answered (`83=3`).
- 26.168 s second call: `85=4`; 26.443 s `08B` (alert type 0B), once. No further alert
  before Hold at 32.27 s.
- 32.27 s Hold (`83` 3 -> 7 -> 3 -> 1 -> 8). 33.47 s Line B (`78`): `85` 4 -> 1 -> 3.
- 45.6 s Line A (`68`) without Hold: `85` 3 -> 2 -> 0 (Line B released), `83` 8 -> 1 -> 3.
- 47.5 s Line B: `83` -> 2 -> 0 (Line A released), `85` 1 -> 3 (fresh seizure). 48.1 s
  Line A: `85` -> 0, `83` 1 -> 3. 51.0 s hung up.
- Chris heard no call-waiting alert at all, although `08B` was sent once at 26.44 s.
  Open: too quiet / too brief to notice, speaker volume, or the set does not sound it
  when off hook. Re-tested by ear 00:55 (two calls, no recording): Chris heard
  "a quiet single ring, maybe it was same volume as normal but seemed quieter".

## 2026-12-06 00:56 capture: conference of Lines A and B, then Drop

`captures/2026-12-06_005634_jack11_bis34d_conference-line-a-and-b_then-drop-line-b.*`,
90 s, no CRC failures. Calls: 141 at 00:56:45.0, 142 at 00:57:00.8.

- 12.4 s Line A answered. 24.146 s Line B call: `85=4`, 24.271 s `08B` (once again).
- 27.5 s Hold (`83` -> 8). 30.0 s Line B (`78`): `85` 4 -> 1 -> 3.
- 32.50 s Conference (`016a`): no control traffic. 33.27 s Line A (`68`): `83` 8 -> A ->
  3. Both `83` and `85` now 3. Chris: "both lamps were solid red and green".
- 43.7 s Drop (`016b`): nothing. 46.05 s Line A (`68`): `83` 3 -> 1 -> 0 (Line A dropped;
  the plan said Line B).
- 51.5 s Drop, 52.7 s Line B (`78`): `85` 3 -> 2 -> 0.
- 54.3 s hook flash, then more line presses on idle lines (fresh seizures and releases),
  58.8 s Drop + Line B: `85` 3 -> 2 -> 0. 61.9 s hung up.

## 2026-12-06 01:00 capture: station 10 bridges onto station 11's call; Privacy blocks it

`captures/2026-12-06_010019_jack11_bis34d_station-10-bridges-onto-line-a_then-privacy-blocks-it_hang-up.*`,
100 s, no CRC failures. Call: `ring_merlin.sh 141` at 01:00:30.3. A first attempt at
00:59 was cancelled at Chris's request before anything was written.

- 9.9 s answered at 11 (`83=3`).
- 14.5 s station 10 off hook (`9B=1`, on Line B `85=1`); 16.26 s it pressed Line A:
  `85=0`, `83=6`, `83=F`. 22.16 s station 10 hung up: `9B=0`, `83=6`, `83=3`.
- 23.9 s Privacy on (`8A=1`). 25.4 s station 10 off hook, 27.2 s leaves Line B
  (`85=0`): `83` stays 3. Blocked. 37.9 s station 10 hung up. Same again 44.9-47.4 s.
- 48.6 s Privacy off (`8A=0`). 51.08 s `83=6`, `83=F` (station 10, still off hook, gets
  in now). 56.7 s it hangs up: `83` F -> 6 -> 3.
- 60.6 s third bridge: `83` -> 6 -> F at 61.5 s, back to 3 at 70.1 s.
- 72.7 s Privacy on, 73.9-78.4 s station 10 blocked again.
- 80.5 s station 11 hung up with the caller still connected: `83=2` 200 ms later.
  81.3 s Privacy off.
- Chris: with station 10 bridged on, Line A's lamp was "flashing red and green
  alternate like one per secondish" (value F). Blocked by Privacy, station 10 heard
  "nothing, just silence".

## 2026-12-06 01:05 capture: invalid intercom calls and idle fixed buttons, station 11

`captures/2026-12-06_010530_jack11_bis34d_intercom-to-99_intercom-to-self_transfer-conference-drop-idle.*`,
60 s, no CRC failures.

- 5.0 s off hook, 7.8 s Intercom (`69`): `83` -> 0, `81` 1 -> 3. 9.4 s `5A` `5A` (99).
  No control traffic. Chris heard "alternating tones". 14.1 s hung up.
- 15.6 s off hook, Intercom, `48` `48` (11, own number). No control traffic. Chris
  heard busy tone. 23.4 s hung up.
- 28.0 s `62` (Transfer), 29.6 s `6A` (Conference), 30.8 s `6B` (Drop), on hook, idle:
  no response from the 410.

## 2026-12-06 01:12 capture: administration mode at jack 10 (tap moved back, BIS-34D)

`captures/2026-12-06_011212_jack10_bis34d_admin-mode_select-11_remove-add-line-d_star21-star23_administer-busy-line.*`,
120 s, no CRC failures. Tap back on jack 10 with the BIS-34D; a 10-button set on jack
11; Admin switch on. A first attempt was cancelled at Chris's request.

- 8.8 s P (`81=1`, lines 6, one `083`). 10.8 s Administer (`047c`): `81=3`, `A1=2`, lines
  4 then 0, `81=2`. No further reminder ring for the rest of the capture.
- 19.4 s Auto Dial 11 (`0455`): `94=1`, `83/85/87/89=1`, `81=3`.
- 28.4 s Line D (`7A`): `89=0`. 33.7 s again: `89=1`.
- 38.4 s `4B 50 48` (`*21`): on the `1`, `81=2`, `94=0`, line lamps 0. 40.8 s `4B 50 58`
  (`*23`): nothing.
- 59.4 s Line A (`68`): nothing. 60.2 s the tapped set itself went off hook (`0543`);
  Line A, B, C, Intercom presses up to 83 s: nothing. No refusal ring, no alert code.
- 87.0 s on hook, 91.1 s centre: `A1=0`, lamps resent; `8A=1` for one second during the
  restore, then 0 (not understood); station 11 was off hook on Line A (`83=1`).
- Chris afterwards: "not sure what that got us?" Result: the lamp picture of
  administration, no new lamp codes, refusal ring not triggered (station was no longer
  selected when Line A was pressed).

## 2026-12-06 01:15 capture: administration refusal ring

`captures/2026-12-06_011535_jack10_bis34d_admin-select-station-11-while-it-is-off-hook_refusal-ring-attempt.*`,
40 s, no CRC failures. Station 11 off hook on Line A from before the start.

- 5.7 s P, 8.7 s Administer (`A1=2`), 14.9 s Auto Dial 11 (`0455`): `94=1`, lines 1,
  `81=3`. Selecting a busy station is allowed; no alert.
- 26.356 s Line A (`0468`): word `10d6` at 26.431 s, no lamp change. Again at 27.28 s
  (`0d6` at 27.356) and 31.1 s (`0d6` at 31.205). Code D6 = ring 6, type 16.
- By 36.98 s station 11 had hung up: Line A press gave `83=0`; 37.78 s again `83=1`
  (assignment removed and restored).
- 39.6 s Administer pressed again (no response); capture ended still in admin mode.
- To ask Chris: what D6 sounded like.

## 2026-12-06 01:24 capture: does the refusal ring follow the set's ring choice? (no)

`captures/2026-12-06_012437_jack10_bis34d_change-own-ring-then-admin-refusal_does-d6-follow-ring-choice.*`,
120 s, no CRC failures. Idea from Chris: change the attendant set's ring and see whether
the refusal code changes. Station 11 off hook on Line A.

- 19.5 s P: reminder `083`. 22.4 s Speaker: reminder `0A3` (ring 5) from then on (seven
  more at ~5.1 s spacing).
- 55.2 s centre, 56.6 s P, 58.5 s Administer. 64.1 s Auto Dial 12 (`5D`, `95=1`), 68.4 s
  Auto Dial 11 (`55`, `94=1`).
- Line A (`68`) at 69.4, 70.0, 71.8, 72.2, 78.1, 78.8 s: `0D6` each time. Unchanged by
  the ring change. Chris: "refusal sounded the same as last time I think".
- 90.5 s Line A again (station 11 now on hook): `83=0`; 90.9 s: `83=1`. Restored.
- 93.1-95.3 s Auto Dial buttons pressed in turn: `5D 65 66 5E 56 57 5F 67` lit `95 96
  97 98 99 9A 9B 9C` one at a time. 96.9 s `67` + Administer.
- 102.5 s centre. Then normal-mode presses (lines, Speaker on/off, Intercom).
- Bench state: the seven restoring Speaker presses were not made in program mode, so
  station 10's personalized ring is now choice 5 (was 4).

## 2026-12-06 01:31 first audio captures: pins 7-8 at station 10

Probes moved by Chris: 1+ -> pin 7, 2+ -> pin 8 (ground and 1-/2- still on pin 6).
New tool `tools/capture_audio.py` (records both channels, saves the difference as
`.wav`, raw volts as `.npz`, a plot as `.png`). It needs numpy/matplotlib, which the
system Python lacks, so there is now a project-local environment: run it with
`.venv/bin/python tools/capture_audio.py NAME [--seconds N] [--range 5|50]`.

- `captures/2026-12-06_013151_pins7-8_idle_sanity-check_high-range.*` (3 s, +/-25 V
  range): both wires about +0.28 V vs pin 6, differential noise ~1.3 mV rms.
- `captures/2026-12-06_013204_pins7-8_line10_voice-announce-from-11_speech.*` (30 s,
  +/-2.5 V range): wires at +2.25 V vs pin 6 on this range (the pair floats; the level
  is set by the scope inputs, not by the 410). Quiet (0.3 mV rms) until 25.74 s, when
  both wires step up 0.2 V together; 26.119-26.436 s a 650.2 Hz beep, 125 mV p-p, odd
  harmonics at 0.24 / 0.09 / 0.06 of the fundamental; from 27.5 s speech, up to 0.6 V
  p-p. Chris started the call late, so the recording ends 4 s into the speech and the
  talk-back direction is not in it.
- A faint tone drifting from 7.8 to 8.4 kHz at 0.3 mV is present throughout, also at
  idle; source unknown (scope or laptop pickup is likely).
- Result: pins 7-8 carry the intercom announcement to the speaker, and the beep before
  it is audio generated by the 410.
- `captures/2026-12-06_013400_pins7-8_line10_voice-announce-from-11_speech-both-directions.*`
  (40 s): beep at 4.0 s; caller's speech 6-8.5 s (40-80 mV rms per half second); from
  9.5 to 15 s, where Chris was to speak toward station 10's set, at most 1 mV; caller's
  speech again 15-20.5 s. So the hands-free reply from the called set is not on pins
  7-8 (if Chris spoke as planned; to confirm with him). Pins 4-5 are the next place to
  look.
- Chris confirmed he did say "four, five, six" at station 10 in that gap.
- Probes then moved to pins 4-5 (1+ -> pin 4, 2+ -> pin 5). Idle on the +/-25 V range:
  both wires about +2.45 V vs pin 6, noise ~1.5 mV rms
  (`captures/2026-12-06_013659_pins4-5_idle_sanity-check_high-range.*`).
- `..._013704_pins4-5_line10_voice-announce-from-11_CLIPPED-low-range.*`: unusable; both
  wires stepped above the +/-2.5 V range's limit for the 5 s of the call. My range
  choice. `..._013812_pins4-5_line10_idle-only_no-call-made_high-range.*`: I started it
  before Chris was ready; idle only. A further take was killed unwritten. Chris:
  "something went wrong with you. clear up and do a fresh one".
- `captures/2026-12-06_014219_pins4-5_line10_voice-announce-from-11_speech-both-directions_wide-range.*`
  (45 s, +/-25 V range): call from 19.8 to 24.8 s only. Both wires step from 2.45 to
  3.02 V for its duration. No 650 Hz beep on this pair. Three speech bursts at 21.1,
  21.9 and 22.8 s (up to 0.3 V peak), then silence, then a hang-up transient. One group
  of three words only: whose voice it is cannot be told from this recording.


## 2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)

- `captures/2026-12-06_014442_pins4-5_line10_two-calls_...*` (50 s, wide range): one call
  30.7-41.7 s; speech on pins 4-5 at 32-34 s, 38-40 s, 40.5-41.5 s. Chris: "I did it
  wrong". Call-only clips cut for listening: `captures/*_call-only_clip.wav` (play with
  `pw-play`).
- Chris listened to the clips. In the pins 7-8 clip (`013400`) he hears "4 5 6 this time
  with the microphone on": words he spoke at station 10's set, after pressing the
  set's Microphone button. So (a) hands-free reply needs the Microphone button on, an
  step I never asked for, and (b) with it on, the reply appears on pins 7-8. My earlier
  note that the reply "is not on 7-8" described the microphone-off state only.
- I cannot listen to audio; I only see levels and spectra, so which words are in which
  clip has to come from Chris.
- State of knowledge: the announce beep and announcement are on 7-8 [M1]; the reply
  with Microphone on is on 7-8 per Chris's ears [M1]; pins 4-5 carry speech and a level
  step during the same calls, role unidentified. Chris, fairly: "what are we even
  doing? what are you trying to learn?"

## 2026-12-06 01:50 audio pairs identified (transcription tool added)

- Chris asked why I could not parse the recordings. I cannot hear audio, but a local
  speech-to-text program can: `faster-whisper` installed into `.venv`, wrapper
  `tools/transcribe.py` (`.venv/bin/python tools/transcribe.py FILE.wav`; model
  `small.en`, runs on the laptop, nothing uploaded; model files downloaded once).
- Transcripts of the earlier clips: pins 7-8 (`013400`): "One, two, three." (caller),
  "Four, five, six." (very faint, ~1 mV: Chris at station 10 with Microphone off),
  "Four, five, six with the microphone on this time." (full level). Pins 4-5
  (`014219`): "7, 8, 9."; (`014442`): "Testing, testing, one, two, three." twice.
- `captures/2026-12-06_015038_pins4-5_line10_narrated-by-chris_which-set-is-speaking.*`
  (60 s, wide range): pins 4-5 idle (2 mV) until 35 s; from 35 to 41 s both wires at
  3.0 V and one sentence: "I am now speaking into the handset of line 10." Whatever
  else Chris said in the other 54 s (other sets, speaker) left nothing on this pair.
- Result (Chris's hypothesis, now measured): pins 4-5 = handset pair, live only while
  this set's handset is off hook; pins 7-8 = speakerphone/announcement pair, both
  directions, reply gated by the Microphone button. The 5-second level steps in the two
  earlier pins 4-5 recordings were therefore station 10's handset being lifted.
- Shown at 01:53: `captures/2026-12-06_015344_pins4-5_line10_outside-call-answered-on-handset_hold-music_no-speech.*`
  (45 s; call via `ring_merlin.sh 141`). Handset lifted at 6 s (a +/-2 V transient,
  then both wires at 3.0 V); hold music at 24-70 mV rms from 8 to 25 s with Chris
  silent; hung up at 25 s. The transcriber printed "You" twice: its usual false output
  on music or silence, not speech.

## 2026-12-06 01:57 pins 7-8 during an outside call on the speakerphone: silent

`captures/2026-12-06_015741_pins7-8_line10_outside-call-on-speakerphone_mic-on_mic-off_then-handset.*`
(60 s, wide range; call via `ring_merlin.sh 141` at 01:57:47.4). Probes back on pins
7-8 at Chris's suggestion ("same test rig on the 7-8 just to be sure"). Plan: answer on
Speakerphone, stay quiet, speak with Microphone on, then off, then lift the handset.

- Pins 7-8 stayed at idle for all 60 s: 1 mV rms, level unchanged at 2.3 V, apart from
  2 mV at 38-41 s. No music, no speech; the transcriber found nothing.
- If Chris carried out the steps (to confirm), an outside call on the built-in
  speakerphone does not use pins 7-8 at all, so my prediction was wrong: the set must
  put its speakerphone on the handset pair 4-5, and pins 7-8 serve only audio that the
  410 sends on its own (voice announcements and their replies).
- Chris's reading: "I think 7/8 have to do with paging." Fits everything measured:
  the only audio ever seen on 7-8 is the intercom voice announcement (a page to one
  set) and the reply to it. Group paging (Intercom + 70-79) would be the direct test.

## 2026-12-06 02:00 pins 7-8: group page attempt (70 gave busy), voice announce instead

`captures/2026-12-06_020015_pins7-8_line10_group-page-from-11_intercom-70.*` (40 s, wide
range). The filename says group page, but Chris reports that Intercom + 70 "just showed
busy" (no paging group has been administered), so he dialled Intercom + 10 instead.

- 20.95 s both wires step 2.3 -> 2.5 V; 21.25-21.6 s 650 Hz beep (~48 mV rms);
  22.4-26 s speech, transcribed "this is a page from group from line 11"; step ends
  29.05 s. (The transcriber repeated the sentence at 30-40 s where the line is silent:
  a false repeat.)
- So this is a second voice-announce recording on 7-8, same picture as 01:32. A real
  group page still needs a paging group set up in administration first.

## 2026-12-06 02:06 pins 7-8: real group page

Before it, Chris put station 10 into paging group 70 in administration (`*70`, removed
12, added 10, Administer), not recorded. Manual [D]: groups are preassigned in threes
(11-13 = first group, 14-16 second, ...), max three sets per group; station 10 is in
none by default, which is why Intercom + 70 from station 11 gave busy earlier.

`captures/2026-12-06_020629_pins7-8_line10_real-group-page-70-from-11_after-adding-10-to-group.*`
(40 s, wide range):

- 13.5-22.5 s both wires at 2.5 V; speech 14.3-17.4 s, transcribed "This is a real
  group page." and "I didn't hear a beep." No 650 Hz anywhere in the recording.
  More speech at 19-22 s (not transcribed). A second, quieter stretch 28-35 s.
- Result: a group page arrives on pins 7-8 like a voice announcement, but without the
  beep.
- Bench state: paging group 70 is now 10, 11, 13 instead of the default 11, 12, 13.

## 2026-12-06 02:09 pins 7-8: hands-free reply, one talker at a time and both at once

`captures/2026-12-06_020905_pins7-8_line10_voice-announce_caller-only_reply-only_both-at-once_mic-on.*`
(55 s, wide range). Station 11 calls 10 by Intercom; Microphone on at station 10.
Chris's question: "my hands free reply is weird? can we zero into that?" and his model:
"one pair for the conversation, one pair for paging".

- 24.8 s both wires 2.3 -> 2.5 V (still up when the recording ended); beep 25.0-25.4 s
  (~40 mV rms).
- Caller only, 28.6-31.4 s: 45-95 mV rms. Transcribed "One, two, three." (the words
  before it came out as an invented "next slide" sentence: transcriber error).
- Reply only: a 0.2 s burst at 34.4 s (83 mV), then 36.6-39.0 s at 20-52 mV rms,
  transcribed "Reply speaking, four, five, six." So the reply is on 7-8 at roughly
  half to equal the caller's level. [M1]
- Both at once, about 42-54 s: no continuous speech, only bursts of 0.2-0.4 s
  (9-37 mV) separated by seconds at 2-3 mV; nothing transcribable even amplified.
  Consistent with a voice-switched speakerphone that blocks both directions when both
  ends are loud, but what Chris actually did and heard in this part is not yet
  recorded, so [?].
- Background with the call up is 2-3 mV after the first reply against 1 mV before it
  (open microphone picking up the room?) [?].

## 2026-12-06 02:12 pins 7-8: reply with the caller's handset unplugged (Chris's control)

`captures/2026-12-06_021217_pins7-8_line10_voice-announce_reply-with-line11-handset-unplugged.*`
(55 s, wide range). Chris's idea: unplug station 11's handset cord while replying at
station 10, so the reply cannot be station 11's handset hearing him across the room.
(About the earlier "weird": "nothing weird just was confused by it".)

- 8.0 s level step and beep; 9.5-13 s caller: "Callers peaking, one, two, three."
  (25-78 mV rms).
- 25.5-30.2 s, station 11's handset unplugged: "Reply with handset unplugged with
  microphone on, four, five, six." at 20-70 mV rms, the same level as the 02:09 reply.
- 35.2 s "Handset is back." Call ended 38.0 s (level back to 2.3 V).
- Result [M1]: the hands-free reply on pins 7-8 comes from station 10's own
  microphone, sent by the set onto the paging pair. Not acoustic pickup at the caller.

## 2026-12-06 02:15 pins 4-5: outside call on the speakerphone, handset down

`captures/2026-12-06_021515_pins4-5_line10_outside-call-on-speakerphone_handset-down.*`
(50 s, wide range; call via `ring_merlin.sh 141` at 02:15:20.9). Plan: answer with
the Speakerphone button, listen, say "speakerphone call, microphone on", hang up.

- 6 s: answer transient (+/-1.3 V), both wires 2.5 -> 3.0 V; hold music 34-71 mV rms
  from 8 to 22 s; back to 2.5 V at 22 s. Same picture as the handset call at 01:53.
- So the 0.6 V step is "this set is on a call", not specifically "handset lifted",
  and a speakerphone call uses pins 4-5 (to confirm with Chris that the handset
  stayed down).
- Chris's spoken sentence was not transcribed and does not stand out in the levels:
  the music is as loud as speech on this pair, so this recording does not show the
  speakerphone microphone's direction on 4-5. Needs a call without music.

## 2026-12-06 02:17 pins 4-5: outside call with a silent far end, speakerphone and handset

`ring_merlin.sh` gained `--silent` (application `Wait` in place of hold music) at
Chris's request ("do the music free version actually ringing 141"). Chris confirmed for
the 02:15 call: "I heard the music on the speaker".

`captures/2026-12-06_021733_pins4-5_line10_outside-call-on-speakerphone_silent-far-end_speech-at-10.*`
(50 s, wide range; `ring_merlin.sh 141 --silent` at 02:17:39.0). Chris narrated his own
sequence; transcript: "This is line 10 on the speakerphone, and this is line 10 on the
handset, and this is back to speakerphone microphone on."

- 5.0 s answer transient, level 2.5 -> 3.0 V; call ends 28.5 s.
- About 9-12 s, speakerphone: 10-20 mV rms. Transient at 12.5 s (handset lifted, to
  confirm). About 13.5-16 s, handset: 21-50 mV rms. Large transients at 25-25.5 s
  (handset replaced, to confirm), then speakerphone again 20-70 mV rms to 28 s.
  (Word timestamps from the transcriber are unreliable in this file; times are from
  the level trace.)
- Result [M1]: the speakerphone microphone's speech goes out on pins 4-5, same pair
  as the handset. With the 02:15 music recording, both directions of a speakerphone
  outside call are on 4-5, none of it on 7-8 (01:57).

## 2026-12-06 02:20 dialling out on Line A (first outgoing call captured)

`captures/2026-12-06_022000_line10_dial-out-on-line-A_101-listen-test_handset.*` (60 s,
probes back on pins 1-2). Station 10 (BIS-34D), Line A already selected (83 = 2), lifts
the handset, dials 101 (house PBX listen test, checked in sagitta's
sea-hercules-ansible/CLAUDE.md before dialling). Chris: "heard dial tone then the three
tones", "and I heard the DTMF signals".

      3.98 s  status 0043 -> 0143 (off hook)  -> 93 = 1 (own busy lamp), 83 = 2 -> 3
      7.13 s  status low byte 48 for 175 ms   (key 1)
      8.20 s  status low byte 53 for 200 ms   (key 0)
      9.40 s  status low byte 48 for 150 ms   (key 1)
     22.48 s  status 0143 -> 0043 (on hook)   -> 93 = 0, 83 = 3 -> 2

- The control unit sends the set nothing at all between off hook and on hook: no word
  for dial tone, for each digit, for the far end answering or for its tones. No alert
  words in the whole capture. [M1]
- So dial tone is the line's own audio passed through, and the DTMF Chris heard is
  made by the control unit from the key codes and put on the line (the set sends only
  key codes; its audio pairs carry no tone generator of its own as far as seen). [I]
- An outgoing call is the same lamp sequence as answering one: 2 -> 3 and back.
- No Line A button code in this capture: the line was already selected.

## 2026-12-06 02:23 Last Number Redial and Saved Number Redial (default buttons)

`captures/2026-12-06_022302_line10_last-number-redial_saved-number-redial_line-A.*`
(100 s). Station 10 (BIS-34D), Line A selected throughout, handset. Default buttons per
the admin manual [D]: Last Number = code 64 (lamp 91), Saved Number = code 5C (lamp 92).
Chris ran more calls than the six steps asked for; what he heard on each is still to
be recorded. Each call = off hook (93 = 1, 83 2 -> 3) ... on hook (93 = 0, 83 3 -> 2).

    call  off-on hook (s)  keys sent by the set
     1    14.7-20.8        1 0 1
     2    23.3-29.6        64 (Last Number) at 25.06
     3    32.2-37.6        1 0 2          (key 2 = low byte 50)
     4    39.5-43.2        5C (Saved Number) at 41.18
     5    49.5-57.7        5C at 51.13, 64 at 53.46
     6    63.5-67.9        64 at 64.91
     7    68.9-73.0        1 0 1
     8    74.6-76.3        64 at 75.33
     9    80.7-87.3        64 at 81.61, 5C at 83.86
    10    88.9-94.8        1 0 2
    11    95.8-(end)       capture ended at 100 s before any key

- Chris: "everything you said did work and I heard the tones being dialed. no lights tho". So both buttons redial audibly (DTMF heard in the handset), and the
  default button assignment from the manual holds on this set. [M1]
- The control unit answered none of these button presses: no lamp on 91 or 92, no
  alert word, nothing during the redial itself. The set sends one button code (75-150
  ms) and the control unit does the rest internally (stores digits, outpulses them on
  the line). [M1]
- (Short gap in decoded polls around 80.5 s: the decoder re-listed every address
  there; no words lost that matter.)

## 2026-12-06 02:26 Outside Auto Dial: programming (`*90` + number) and use

`captures/2026-12-06_022613_line10_program-outside-auto-dial-star90-101_then-use-it.*`
(75 s). Station 10 (BIS-34D). Button = code 74 (lamp A2), the manual's default Outside
Auto Dial button [D]. Chris: "it dialed 101, no lights or beeps really".

      6.26 s  T/P to P (0443): 81 = 1, line lamps 83/85/87/89 = 6, reminder 83 every 5.125 s
     12.21 s  button 74
     18.26 s  keys 4B 5A 53 (* 9 0), then 22.59 s keys 48 53 48 (1 0 1)
     25.69 s  T/P to centre (0043)
     26.89 s  button 74 pressed ON HOOK -> 18 = 4, 8E = 1 (speakerphone switched on by
              the control unit), 93 = 1, 83 = 3 (Line A taken), program lamps cleared
     37.24 s  status 0843 for 0.5 s (T/P touched T briefly)
     38.69 s  handset lifted -> 18 = 5, 8E = 0;  39.34 s on hook -> 93 = 0, 83 = 2
     42.04-43.06 s  off hook and on hook again (no keys)
     54.56 s  T/P to P again; 59.84 s button 74; 63.91/65.84/66.96 s button 78 (Line B)
              three times -> 85 = D, 4, 6 (ring option cycle, back where it started);
              69.06 s button 74; 70.34 s * 9 0, 72.81 s 1 0 1. Capture ended in P.

- Programming is silent as before: the control unit sends nothing for the button, the
  code or the stored digits, and lights no lamp. [M1]
- New: using the Auto Dial button on hook makes the control unit switch the set's
  speakerphone on (18 = 4, 8E = 1) and take the line by itself (on-hook dialling).
  Lifting the handset moves the call to it (18 = 5, 8E = 0). [M1]
- Dial pad codes seen: * = 4B, 9 = 5A, 0 = 53, 1 = 48.

## 2026-12-06 02:29 Call Pickup, first attempt: my steps answered the call instead

`captures/2026-12-06_022903_line10_call-pickup_intercom-hash3-11_while-line-A-rings.*`
(50 s; `ring_merlin.sh 141` at 02:29:09.0). Manual [D]: Call Pickup = `#3` + intercom
number of the ringing phone (or a button programmed `*85`).

      4.45 s  83 = 6, ring 8F at 4.70 and 9.80 s
     10.45 s  handset lifted with Line A selected -> 93 = 1, 83 = 3: the call is ANSWERED
     21.18 s  Intercom (69) -> 83 = 3 -> 2 -> 0 (Line A released, no hold), 81 = 1 -> 3
     26.85 s  keys 5B 58 48 48 (# 3 1 1)
     32.43 s  81 = 3 -> 2 -> 0 with the set still off hook (control unit ends the
              intercom attempt 4.2 s after the last digit)
     36.55 s  on hook -> 93 = 0, 83 = 2

- Not a pickup test: lifting the handset answered Line A (it was the selected line),
  and Intercom then dropped it. Redo with Intercom pressed before lifting.
- Still useful: dial pad # = 5B, 3 = 58; a failed pickup (nothing ringing) ends with
  the Intercom lamp going 3 -> 2 -> 0 while off hook; what Chris heard: to ask.

## 2026-12-06 02:30 Call Pickup, working (`#3` + 11)

`captures/2026-12-06_023043_line10_call-pickup_intercom-first_hash3-11_while-line-A-rings.*`
(50 s; `ring_merlin.sh 141` at 02:30:49.0). Chris: "got the hold music nice".

      4.39 s  83 = 6; ring 8F at 5.36 and 10.46 s
     13.04 s  Intercom (69), on hook -> 83 = 6 -> 4 (still ringing, no longer the
              selected line), 81 = 2
     14.04 s  handset lifted -> 93 = 1, 81 = 2 -> 3 (Line A keeps ringing, not answered)
     17.46 s  keys 5B 58 48 48 (# 3 1 1), last key released 19.44 s
     19.51 s  81 = 3 -> 2 -> 0, then 83 = 4 -> 1 -> 3, all inside 100 ms: the control
              unit drops the intercom, selects Line A and connects the call
     31.66 s  on hook -> 93 = 0, 83 = 2

- Call Pickup on the wire is just a line switch made by the control unit: Intercom
  lamp off, the ringing line's lamp to 3. No alert word, nothing special. [M1]
- The pickup acts 75 ms after the last digit is released (no timeout needed).
- Caveat: Line A also rings at station 10, so this is pickup of a call that the
  picking set could have answered directly; a call ringing only elsewhere is untested.

## 2026-12-06 02:33 Send Message from the attendant set to station 11

`captures/2026-12-06_023311_line10_send-message-to-11_on-then-off.*` (50 s). Station 10
(BIS-34D). Manual [D] p. 35: touch Send Message, then the Intercom Auto Dial button of
the station; a red light comes on beside that button; repeat to turn off.

     16.87 s  handset lifted (Line A: 93 = 1, 83 = 3)
     18.84 s  Send Message (7C); no reply from the control unit
     22.29 s  Auto Dial 11 (55) -> 94 = 2 fifty ms later (red beside Auto Dial 11)
     27.89 s  on hook
     37.76 s  94 = 2 -> 0 with NO key from station 10: cleared from elsewhere
              (presumably the Message button at station 11; to confirm with Chris)
     43.21 s  Send Message (7C), on hook; 44.56 s Auto Dial 11 (55) -> 94 = 2
     46.09 s  Auto Dial 11 (55) alone, on hook: nothing sent back before the capture
              ended at 50 s

- Send Message is a silent prefix like Conference/Drop; the only word to the
  attendant set is the red lamp (value 2) on the target's Auto Dial lamp, which
  therefore shows two things at once: green = busy, red = message waiting. [M1]
- The control unit clears that red lamp when the message is turned off at the other
  set. Works on hook and off hook. No alert word to the attendant.
- Bench state at the end: message light for station 11 is ON (94 = 2).
- Chris, afterwards: "yeah it showed up. no sound tho". Read as: the Message light
  did come on at station 11 (10-button), silently: his next message, "and last lone
  press did beep", answers my third question, so these are answers to the three
  questions about the 02:33 capture. The lone Auto Dial 11 press on hook at 46.09 s
  beeped station 11 (Manual Signaling, as measured earlier). Manual [D]: only the attendant can send; other
  sets can only turn their own Message light off.
- What station 11's set is told (its Message lamp address) is not captured: the tap is
  on jack 10.

## 2026-12-06 02:35-02:37 Message Waiting seen from the receiving set (tap moved to jack 11)

Re-cabled by Chris: tap now between jack 11 and the 10-button set; BIS-34D plugged
straight into jack 10 (attendant). (`captures/2026-12-06_023529_tap-check_after-swap_idle.*`
was a 6 s check during an intermediate arrangement: BIS-34D on the tap, status 0043.)

`captures/2026-12-06_023736_line11-10button-on-tap_message-waiting-from-attendant_on_clear-at-set_on_off.*`
(60 s). Chris: "light followed along each step".

      5.69 s  8F = 1                      attendant: Send Message + Auto Dial 11
      9.59 s  set sends 4D (Message) -> 8F = 0 fifty ms later
     13.36 s  8F = 1                      attendant sets it again
     18.21 s  alert 0005 and 86 = 8 for 175 ms (a Manual Signaling beep from station
              10: an Auto Dial 11 press without the Send Message prefix)
     19.74 s  8F = 0                      attendant turns it off
     44.7 s on: no replies, then status 0043 from 55.8 s: the 10-button set was
              unplugged and a display set plugged into the tap (bench state to confirm)

- Address 8F is the Message lamp: 1 = lit. That closes one of the unknown scan
  addresses. No alert word accompanies it (silent, as Chris heard). [M1]
- The set's Message button only reports code 4D; the control unit decides to clear the
  lamp (and the attendant's red Auto Dial lamp, seen at 02:33).
- On an ordinary station the Auto Dial 10 lamp (86) shows 8 while station 10 signals it.

## 2026-12-06 02:42 Administration: call restriction of station 11 (last capture of the night)

`captures/2026-12-06_024237_line10_admin_call-restriction-of-station-11_cycle-three-states_retry.*`
(65 s; a first attempt was cancelled at Chris's request and left no file). Station 10
(BIS-34D), Admin switch on Admin. Manual [D] p. 23: select the station, touch Restrict
(left Intercom) repeatedly; green on = no restriction, green flashing = toll restricted,
green off = no outside calls.

      7.15 s  T/P to P: 81 = 1, line lamps 6, reminder 83
     12.15 s  Administer (7C) -> 81 = 3, A1 = 2, line lamps 6 -> 4 -> 0, then 81 = 2
     15.47 s  Auto Dial 11 (55) -> 94 = 1, line lamps 83/85/87/89 = 1 (its lines), 81 = 3
     17.47 s  left Intercom (69) -> 81 = 2   red only, green off
     20.47 s  left Intercom (69) -> 81 = 6   red + green slow flash
     24.97 s  left Intercom (69) -> 81 = 3   red + green steady
     28.42 s  T/P to centre: lamps restored, A1 = 0, 94 = 0

- The restriction status is shown with lamp codes already known (3, 2, 6); no new
  code. The control unit answers each press within 50 ms; no alert word. [M1]
- Order: on -> off -> flashing -> on, i.e. unrestricted -> outward restricted ->
  toll restricted -> unrestricted (meanings per the manual [D]). Chris first reported
  flashing before off, then confirmed the capture's order is right.
- Station 11 ends unrestricted (81 = 3 at the last press).

## 2026-12-06 02:45 end of session: bench state left behind

Chris called the call-restriction capture the last one. Left as follows (none of it
harmful; listed so the next session does not trip over it):

- Tap on jack 10 with the BIS-34D; 10-button set on jack 11 (to confirm at next start).
  Scope probes on pins 1 and 2.
- 410 Admin/Normal switch: on Admin for the last capture; set back to Normal.
- Station 10 personalized ring: Chris thinks it was put back to the default (choice
  4); my last capture of it showed choice 5, so check PPP in the next ring word
  (8F = choice 4, AF = choice 5).
- Paging group 70: stations 10, 11, 13 (default 11, 12, 13).
- Station 10 Outside Auto Dial button (74) holds 101; station 10 has an Auto Dial 11
  button from `*611`; station 11 has DND and Auto Dial 10 on two buttons (see 00:xx
  entries).
- Station 11: unrestricted; message light off at the end of the 02:37 capture.


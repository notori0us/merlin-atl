# Lab log 2026-12-05b: night, 22:22 to 23:59 (tap on jack 11: hold, incoming calls, transfer, intercom, ring options, personalized ring, hold reminder)

- Covers: 2026-12-05 22:22 to 23:59. First half of the night session that continues past
  midnight in `2026-12-06a`. BIS-34D on the tap at jack 11 (classic 34-button set at
  22:36), a 10-button set on jack 10; Line A on the gateway from 23:27.
- Split from NOTES.md lines 461-645 on 2026-12-07, text unchanged. Old line N of NOTES.md
  is line N - 419 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- Alert notation: entries up to 23:37 write alert words as `08=F`, `09=7`, `0B`. The 23:39
  entry replaces this with 8-bit alert codes (8F ring, 97 transfer ring, 83 reminder, 0E
  intercom ring, BE two-beep). Later entries still write `08F`, `097`, `083` for the same
  words.
- 23:32: the capture's file name says "unanswered-return", but station 10 took the line at
  35.97 s and what it did until 45 s "was not described". The clean case of an unanswered
  transfer returning to its sender is `2026-12-06a` 00:30.
- 23:32, "the figure repeats inside one command" (one `09=7`, heard as "short long, gap,
  short long, gap"): `2026-12-06f` 22:40 (take 2) measures one figure per alert word; the
  repeat every 5.125 s is the control unit sending the word again. What Chris heard here
  from one word is left unexplained.
- 23:39, "05 unknown": 05 is the Manual Signaling beep (`2026-12-06a` 00:19, 00:24).
- 23:47 and 23:49 cite their files with a wildcard (`2347*`, `2349*`). The files are
  `2026-12-05_234746` and `2026-12-05_234909`. The 23:47 file name says "unanswered"; the
  call was answered at 35.1 s.
- 23:53, "the top three bits of the alert code are the station's ring choice": what those
  bits do to the sound is measured at `2026-12-06f` 23:02 (take 5) and `2026-12-06g` 23:29
  to 23:44.
- 23:59, reminder "60.1 s after Hold", second one "due ~163 s": `2026-12-06c` 18:33 shows
  it repeats every 62.8 s (first one 62.05 s after Hold there); `2026-12-06f` 22:49 and
  22:58 give 58.82 s and 62.60 s. The delay is not constant.
- 23:37, [D] "unanswered transfers return ... after 3 rings by default": measured at
  `2026-12-06c` 17:23 and 17:35.
- Bench-state remarks ("Privacy left on", "Line A ... left at No Ring", "Voice
  Announcement Disable may still be on"): void after any power-off of the control unit
  (`2026-12-06d` 20:48).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L461-645, unchanged -->
## 2026-12-05 22:22 capture: tap moved to jack 11 (ordinary station), BIS-34D on the tap

`captures/2026-12-05_222201_jack11_bis34d_plug-in_handset_intercom-both-ways_top-buttons_p-switch.*`,
150 s, 5118 polls, no CRC failures. A 10-button set directly on jack 10.

- Line silent until 21.45 s, then the power-up sequence (`0000`, `1000`, `9000` x12):
  the 410 came up about 21 s into the recording (to confirm with Chris).
- 37.05 s BIS-34D answers `0043`; `80/90/A0/00=0`, `83=2`, scan (same list as jack 10).
- 54.3 s own handset: `83=3` only. No own busy lamp at this position.
- Station 10 off hook (59.9, 67.4, 68.1, 74.1 s): `86=1`, Line A `83` 2 -> 3 -> 1, red
  marker to Line B (`85=2`). Reversed on hang-up.
- 76.37 s station 10 calls 11 (Chris: voice announcement): `18=1`, `81=4` then 6,
  `8E=1`, `86=8`, `83=0`. All reversed at 82.9 s.
- 84.3 s own handset, 85.3 s Intercom (`69`): `83=0`, `81=1` then 3. Dialled 1 (`48`),
  0 (`53`): no control traffic at all in response. Hung up 93.2 s.
- Step 6 (top buttons of the 12-button columns) does not appear in the capture.
- 104.5 s P: `0443`, same sequence as at jack 10 (`81=1`, lines 6, `08=3`).
- 139.2 s station 10 off hook again; 141.05 s `83=5`, held to the end of the capture.
  New lamp value. Chris: he had put Line A on hold at station 10; the lamp there
  flashed green quickly, and on station 11 it flashed at a middle speed. So value 5 =
  "held at another station". Chris also confirmed he skipped step 6.

## 2026-12-05 22:29 capture: hold on Line A from 11 and from 10; all buttons at jack 11

`captures/2026-12-05_222909_jack11_bis34d_hold-line-a-from-11-then-from-10_top-buttons.*`,
90 s, 3600 polls, no CRC failures.

- 4.6 s station 11 off hook (`83=3`). 7.5 s Hold (`0163`): `83` 3 -> 7 -> 3 -> 1 -> 8 in
  100 ms. 12.8 s hang up: `85=2` (red marker to Line B), `83` stays 8.
- 17.9 s station 10 off hook on Line B (`86=1`, `85=1`, marker to `87`); 19.6 s it took
  the held Line A: `83=1`. 24.1 s hung up, all back to idle.
- 27.0 s station 10 off hook on Line A (`83=1`); 28.67 s it pressed Hold: `83=5`.
  30.8 s station 10 hung up (`86=0`), `83` stays 5. Chris: the lamp was green, mostly on
  with brief blinks (a wink).
- 32.9 s station 11 off hook (on Line B), 34.1 s pressed Line A (`68`): `83` 5 -> 1 -> 3.
  Retrieved the held line. 38.9 s hang up.
- 47.7-61 s: every one of the 34 programmable buttons pressed in the usual order; codes
  identical to jack 10. Reactions only from the line buttons, Intercom (`69`, `61`) and
  Privacy (`72`, `8A=1`). The 24 buttons in the two 12-button columns, and 71/70/60,
  got no response at this ordinary station.
- Privacy lamp `8A` left at 1: Privacy is on at station 11.

## 2026-12-05 22:36 capture: classic 34-button (non-display) on jack 11

`captures/2026-12-05_223640_jack11_classic34_plug-in_handset_top-button-each-column.*`,
60 s, 2400 polls, no CRC failures.

- 6.82 s first reply `0042`: same idle code as both 10-button sets. Only the BIS-34D
  (display) idles at `0043`.
- Handset `0142`, `83=3`. Column tops: `7A` (Line D marker), `72` (Privacy, `8A=1`),
  `67`, `7F` (no reaction at this ordinary station). Same codes as the BIS-34D.
- Chris (22:40): the classic (membrane-button) sets give a faint whine from their
  speaker when plugged in and idle; the BIS sets do not. Turning the set's volume down removes it
  (Chris), so it enters ahead of the volume control and comes out of the speaker. Source
  (set, line, or our tap) not investigated. First
  check: does it persist with the set plugged straight into a jack, no tap or scope?
- All four of Chris's set models have now been on the tap. Privacy left on at
  station 11 again (`8A=1`).

## 2026-12-05 23:27 capture: incoming call on Line A (rung from the PBX), BIS-34D on jack 11

`captures/2026-12-05_232746_jack11_bis34d_incoming-call-line-a_ring_answer_hold_retrieve_hangup.*`,
90 s, 3600 polls, no CRC failures. 410 line jack A on GXW4216 port 9 (ext 141). Call
placed with `tools/ring_merlin.sh 141` (new; Asterisk CLI originate to PJSIP/141, hold
music on answer, no caller ID), sent 23:27:55.2.

- 6.457 s `08=F` (word `108f`), 6.482 s `83=6`. `08=F` again at 11.582 and 16.707 s:
  every 5.125 s. No other new words during ringing.
- 17.98 s handset up (`0143`): `83=3`. No further `08`.
- 21.13 s Hold (`0163`): `83` 3 -> 7 -> 3 -> 1 -> 8. 24.6 s hang up, marker to Line B.
- 27.2 s handset up (on Line B, `85=3`), 29.2 s Line A (`68`): `85` -> 0, `83` 8 -> 1 -> 3.
- 37.06 s hang up: `83=2`.
- To ask Chris: what the ring sounded like and how many rings he heard (3 commands).

## 2026-12-05 23:32 capture: incoming call, Transfer to 10, call comes back

`captures/2026-12-05_233244_jack11_bis34d_incoming-call_answer_transfer-to-10_unanswered-return.*`,
120 s, 4801 polls, no CRC failures. Call via `ring_merlin.sh 141` at 23:32:57.5.

- 10.40 s `83=6`, 10.85 s `08=F`, again 15.95 s (5.1 s apart). Lamp led the ring by
  0.45 s this time (ring followed lamp by 25 ms in the 23:27 capture).
- 16.6 s answer (`83=3`). 20.70 s Transfer (`0162`): `83` 3 -> 7 -> 5 -> 8.
- 23.7 s `48` (1), 24.2 s `53` (0): no control traffic. 27.9 s hang up; marker to Line B.
- 35.97 s station 10 off hook and on Line A (`86=1`, `83=1`).
- 43.10 s `83=5`; 44.22 s `83=4`, `85=0`, `83=6`; 44.70 s `09=7` (word `1097`), once.
  45.4 s station 10 on hook (`86=0`).
- 46.8 s answer at 11 (`83=3`), 54.3 s hang up.
- Chris: the transferred call rang with a different ring; first described as "short
  long short", then corrected to "short long, gap, short long, gap". One `09=7` command
  only, answered 2.1 s later, so the figure repeats inside one command. So
  `09=7` = transfer ring. (What station 10 did between 28 and 45 s was not described.)
- Chris, after the unrecorded extra call: the display "shows nothing useful".
- Chris then asked for one more call without recording, to watch the display
  (23:34:47).

## 2026-12-05 23:37 capture: intercom calls 10 -> 11 from each Intercom button

`captures/2026-12-05_233718_jack11_bis34d_intercom-from-10_right-button-then-left-button.*`, 45 s,
no CRC failures. Chris: both calls were voice-announced.

- Calls at 13.2 s and 22.6 s are identical on the wire: `18=1`, `81=4`, `8E=1`, `86=8`,
  `83=0`, `81=6`; all reversed on hang-up. No `08`/`09`/`0B` command. The two Intercom
  buttons on the calling set do not select ring vs voice (my guess was wrong; Chris
  told me to read the manuals instead of guessing).
- Manual [D]: ring vs voice is a setting of the *receiving* set, "Voice Announcement
  Disable": in program mode (T/P to P) the Intercom green light on = voice calls
  permitted; touch Intercom to turn it off and intercom calls ring instead (service
  manual txt line ~1800, "applies only to certain feature cartridges"; listed as an FP2
  feature in the admin manual p. 13). This matches the `81=1` we see on entering
  program mode. Also [D]: unanswered transfers return to the sender with a distinctive
  ring after 3 rings by default (admin manual, `*21`-`*29`, `*20` = off).

## 2026-12-05 23:39 capture: Voice Announcement Disable on station 11, ringing intercom call

`captures/2026-12-05_233922_jack11_bis34d_voice-announce-disable_intercom-ring-from-10_restore.*`,
60 s, no CRC failures.

- 5.0 s P (`0443`): usual entry, `81=1`. 7.32 s Intercom (`0469`): `81=0`. 14.9 s centre.
- 19.8 s station 10 off hook; 24.95 s its intercom call arrives: `81=4`, `83=0`, `81=6`.
  No `18=1`, no `8E=1`, `86` stays 1 (not 8).
- 25.672 s word `100e` (address 00, value E); again 30.796, 35.921, 41.046 s (5.125 s
  apart), each preceded 25 ms earlier by `0000`/`1000`. Chris: "a beep.... beeep.. every
  5s", later made precise: a single beep, repeated until pickup. One beep per `0E`.
- 41.35 s station 11 handset up: `81=3`. 48.9 s hang up.
- The restore step (P, Intercom, centre) is not in the capture: Voice Announcement
  Disable may still be on at station 11 unless Chris did it after the 60 s.
- Reading: alerts are 8-bit codes in words 0x00XY (8F ring, 97 transfer ring, 83
  reminder, 0E intercom ring, BE two-beep, 05 unknown). Table added to PROTOCOL.md.

## 2026-12-05 23:47 capture: Line A on Delayed Ring at station 11, incoming call

`captures/2026-12-05_2347*_jack11_bis34d_line-a-delayed-ring_incoming-call_unanswered.*`,
50 s, no CRC failures. Chris had set Line A to Delayed Ring on station 11 beforehand.
Call via `ring_merlin.sh 141` at 23:47:56.9. Chris: "delayed ring worked great".

- 8.487 s call arrives: `83=6` for 25 ms, then `83=4` (green slow flash, no red) and the
  red marker moves to Line B (`85=2`). No alert code.
- 13.8-14.9 s Chris lifted the handset: it took Line B (`85=3`), not the ringing line,
  as the admin manual's troubleshooting table says for delayed/no-ring lines.
- 17.387 s (8.9 s after arrival): `85=0`, `83=6` (marker back on Line A); 18.112 s first
  `08F`, then 23.237, 28.361, 33.486 s (5.125 s apart). So the delay from lamp to first
  ring was 9.6 s, i.e. the set joins in on the third ring cycle.
- 35.1 s answered (`83=3`), 39.3 s hung up.

## 2026-12-05 23:49 capture: Line A on No Ring at station 11, incoming call

`captures/2026-12-05_2349*_jack11_bis34d_line-a-no-ring_incoming-call_unanswered.*`,
50 s, no CRC failures. Call via `ring_merlin.sh 141` at 23:49:20.2, left unanswered.

- 8.401 s call arrives: `83=6` for 25 ms, `83=4`, marker to Line B (`85=2`): the same
  first three words as Delayed Ring.
- Nothing more for 32.5 s: no alert code, lamp stays 4.
- 40.925 s caller gives up: `83=0`, `85=0`, `83=2`.
- Bench state: Line A on station 11 is left at No Ring until Chris presses it once more
  in program mode.
- `ALERT-SOUNDS.md` written by a research agent the same evening: 15 documented set
  sounds, with a to-capture checklist. Its doc quotes are [D]; its code matches are
  "plausible" only.

## 2026-12-05 23:53 capture: personalized ring, Speaker x8 in program mode, station 11

`captures/2026-12-05_235336_jack11_bis34d_personalized-ring_speaker-x8-in-program-mode.*`, 100 s, no CRC
failures. Chris: "ring changed each time".

- 10.1 s P. Reminder `083` at 10.67 and 15.79 s.
- Speaker (`044c`) at 17.7, 23.0, 27.9, 32.7, 38.1, 43.3, 48.3, 53.3 s. Immediately after
  each press the 410 sent a reminder with a new code, and repeated it about 3.2 s later:
  `0A3`, `0C3`, `0E3`, `003`, `023`, `043`, `063`, and after the eighth press `083` again.
- So the top three bits of the alert code are the station's ring choice (default 4),
  the low five bits the alert type. Eight presses went all the way round: station 11 is
  back on its default ring.
- 58.3 s centre.

## 2026-12-05 23:59 capture: hold reminder, station 11

`captures/2026-12-05_235934_jack11_bis34d_restore-ring_incoming-call_hold_hang-up_wait-for-hold-reminder.*`,
150 s, no CRC failures. Call via `ring_merlin.sh 141` at 00:00:02.1.

- 25.26 s call arrives with `83=6` and `08F` at once (25.4, 30.5, 35.6 s): Line A on
  station 11 was back on Ring by then.
- 39.5 s answered, 43.1 s Hold (`83` 3 -> 7 -> 3 -> 1 -> 8), 44.4 s hung up.
- 103.302 s word `0096`, once: 60.1 s after Hold. Chris: "a single reminder ring, short,
  after a minute. not a beep." Alert type 16 with ring choice 4.
- The capture ended before a second reminder (due ~163 s) or the far end hanging up.


# Lab log 2026-12-06e: evening, 20:55 to 22:14 (display, T22, T19, T7, tones on pins 4-5, DTMF)

- Covers: 2026-12-06 20:55 to 22:14. Tap on line 10 (BIS-34D). 20:55 to 21:21: data pair
  (display census, T22, clock buttons, T19, T7). From 21:25: AD3 on pins 4-5 (dial tones,
  busy tone, ringing tone, announce beep, DTMF). In NOTES.md every entry from 21:00 to the
  end of the night is a `###` heading under the `##` heading of 20:55. The last bullet
  (22:14, a silent first microphone recording) leads into `2026-12-06f`.
- Split from NOTES.md lines 2705-3001 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 2670 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- Order: the 20:55 and 21:00 entries and the undated display research stand before the
  20:57 capture.
- Heading times that are not the file's time stamp: "21:32" is `2026-12-06_213658` and
  "21:34" is `2026-12-06_213847`. (The times of 22:01 and 22:04 were corrected to the file
  clock, as the 22:09 entry says.)
- 21:02, whether `#60 *90 101` was stored: it was (21:11).
- 21:06 and 21:11, a second press of the pause/stop Auto Dial button while stopped "still
  untested": tested at `2026-12-06g` 23:56 to 00:04 (takes 13 to 15). A second press sends
  the remaining digits.
- 21:34, DTMF "a fixed minimum of about 75-80 ms" [I]: 22:04 finds "there is no 80 ms
  minimum tone length in the generator". Whether hand-keyed digits have a minimum is
  undecided.
- 21:34, whether the ringing-tone cadence free-runs: `2026-12-06f` 22:37 (sync take). The
  caller's ringing tone and the ring at the called set run on two separate timers.
- 22:01, the line A / line C pitch difference "could equally be warm-up / power-cycle
  drift": 22:09 (one recording) shows it belongs to the line; all four lines are measured
  at `2026-12-06g` 23:48 (take 11).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L2705-3001, unchanged -->
## 2026-12-06 20:55 display question: census of control addresses sent to the BIS-34D

All 58 capture files with the BIS-34D on the tap (`*bis34d*`, `*line10*`), every
decodable control word, address field counted: fillers (10), alert words (00-0E), 18,
19, 80/90/A0, lamp addresses 81-8A, 8E, 8F, 91-9C, A1-AC. Nothing else: no address in
20-7F or B0-FF has ever been sent to this set, and bits 13-14 are never set outside
the not-answering flag. So if the display is driven over this link, nothing we have
done so far has triggered it. A research agent is reading the manuals for what
should. [M]

### 2026-12-06 21:00 BIS-34D display: what Chris sees [M, Chris's observation]

The display on the BIS-34D on line 10 shows the time of day and nothing else so far. It
is set with small buttons along the top of the set ("1980s clock buttons"). Together with
the 20:55 address census (no control word to any unknown address in 58 captures) this
fits a clock that lives in the set [I]; whether the control unit can ever write to it is
still open (research agent running).

### 2026-12-06 display research (agent report; documentation, not bench facts)

- None of our four Feature Package 2 era documents mentions a display set at all. The
  FP2 Administration Manual p. 32 knows only the standard and deluxe 34-button sets; the
  1985 Service Manual lists only 7305 H01 and H02. [D]
- The display set is documented from System 25 R1V2 ("7305H04C ... V2 only",
  `s25.txt` line 15763) and Merlin II Feature Module 2 onward. [D]
- System 25 describes the display as 16 characters, 5x7 dot matrix, with a "Local" mode
  for clock, calendar, timer and alarm (Set, Fwd, Rev, Time/Timer, Start, Stop buttons;
  `s25.txt` lines 1689-1694, 2572-2574), and separately "the system then displays the
  appropriate information" for call handling (line 1617). [D]
- Merlin II "System Features" pp. 2-46 to 2-55 (read through a web summariser, wording
  unchecked): idle display shows time/day/date; intercom caller number, programming
  help, messages come from the control unit. [D, unverified wording]
- Verdict [I]: on a 410 with FP2 expect a clock only and no display traffic. Rests on
  silence and dates, no explicit statement. Wire format of display data: no source.
- Not retrieved: Merlin Plus R2 User's Guide (999-500-148) BIS-34D chapter.
- Bench idea: press the clock buttons (Set/Fwd/Rev/Time-Timer/Start/Stop) during a
  capture to see whether they are reported in the status word at all.

### 2026-12-06 20:57 capture: T22 first attempt, not as scripted [M]

`2026-12-06_205741_line10-bis34d_t22_...` (filename describes the plan, not what happened).
- 5.7-20.3 s T/P at P; `#60 *90 101` dialled WITHOUT Administer first (no 7C). No control
  word at all in reply. Whether anything was stored is untested.
- T/P back to centre at 20.3 s and never returned to P; everything after was ordinary use:
  button 54 (own Auto Dial 10) twice -> alert 05 + 00=5, 93=8 while held (as seen before);
  Speaker (18=4, 8E=1, 83=3), 54 again (alert 01), then `*66` dialled onto line A, Speaker
  off; later 7C, 74, 6C, 55 -> 94=2 and it stayed (looks like Send Message to station 11;
  line 11's Message lamp is probably on; not checked).
- Cause: my steps called buttons "button 10..13" without saying where they are. No T22
  result from this capture.

### 2026-12-06 21:02 capture: T22a System Speed Dial #60 stored in administration [M]

`2026-12-06_210216_line10-bis34d_t22a_admin_hash60-star90-101_system-speed-dial`.
T/P to P, Administer (A1=2, line lamps 4 then 0, 81=2 as usual), then `#60 *90 101`:
**no control word for any of the nine keys**, no alert. Administer again, T/P centre.
So System Speed Dial entry is silent on the link; whether it was stored is to be shown
by using it (next capture). Side note: lamp 94=2 (message sent to 11, Chris confirms
line 11's Message lamp is on) is written 0 about 2 s after entering P and restored to 2
about 0.9 s after leaving.

### 2026-12-06 21:04 capture: T22b button programming on the BIS-34D, all silent [M]

`2026-12-06_210404_line10-bis34d_t22b_program_...`. T/P at P 2.0-54.2 s, no Administer.
Keys seen: 54 `*66`; 5D `*95` (the `#60` was NOT dialled, so this button is unfinished);
65 `*90 1 Hold 0 Drop 1` (codes 48 63 53 6B 48); 66 `*90` + 17 digits (all 17 reported).
- **No control word for any programming key**, including the 17th digit: only the usual
  program-mode lamps and alert 83 every 5.125 s. A refusal, if any, is invisible here.
- After T/P to centre: button 54 pressed on hook and with Speaker on line A gave no
  control word, whereas at 20:57 the same button gave alert 05 / 00=5 / 93=8. So the
  `*66` reprogramming took effect [I from the changed behaviour]. 5D gave nothing either
  (unfinished programming). 55 pressed three times on hook: nothing.

### 2026-12-06 21:06 capture: T22c using the programmed buttons [M]

`2026-12-06_210659_line10-bis34d_t22c_...`.
- Programming 5D `*95 #60`: all keys seen, no control word (as 21:04).
- **System Speed Dial button (5D)** pressed three times on hook: no control word, nothing
  happened (Chris agrees). Cause unknown: `#60` may not have been stored at 21:02, or
  `*95` may need something else. Untested: dialling `#60` by hand.
- **Outside Auto Dial with pause and stop (65)** on hook at 26.9 s: 18=4, 8E=1, 83=3
  within 250 ms, exactly as a plain Outside Auto Dial (E3). Pause and Stop cause no
  control word; they live in the control unit's dialling on the line. Chris heard it dial.
  The planned second press of 65 did not happen: the next key was Speaker (45.2 s).
- **17-digit button (66) was pressed by mistake at 47.6 s**: 18=4, 8E=1, 83=3; Speaker off
  at 51.6 s, so line A was held for 4.0 s while 1234567890... was being sent to the house
  PBX. Whether the PBX completed any call is NOT checked yet (needs Chris's OK to read the
  PBX call log). How many digits the 410 stored/sent is unknown.
- **Loudspeaker Page button (54)**: with Intercom only selected on hook (81=2): no control
  word. With Intercom live (81=3, by Speaker at 64.2 s or by handset at 83.1 s): **lamp
  93=1**, no 18 change, no alert; lamp back to 0 when the call ends. So the control unit
  accepts the page and lights the button; with no paging equipment nothing is heard.
- Recording ended with the handset lifted on line A (83=3 at 89.9 s).

- 21:10 Chris: he saw the Loudspeaker Page button's lamp light (matches 93=1). The
  17-digit dial was cut off by him; PBX call log deliberately not checked.

### 2026-12-06 21:11 capture: T22d `#60` by dial pad works; `*95` button does not [M]

`2026-12-06_211107_line10-bis34d_t22d_...`.
- On hook, `# 6 0` (5B 59 53): 175 ms after the third key 18=4, 8E=1, 83=3, i.e. the same
  words as Outside Auto Dial. **So the silent `#60 *90 101` at 21:02 was stored**, and
  System Speed Dial by code works from the BIS-34D. Chris heard the tester at 101 answer.
- 5D (programmed `*95 #60` at 21:06) pressed at 16.6 s and 54.3 s: no control word.
  Chris: nothing happened. Why the button form does nothing is open.
- 65 (pause/stop Auto Dial) pressed at 24.2 s and, after Speaker off at 35.2 s, again at
  39.2 s: each time a fresh start (18=4, 8E=1, 83=3). A second press while stopped was
  not made in either run, so "reactivating after Stop" is still untested.

### 2026-12-06 21:13 capture: BIS-34D clock buttons are not reported [M]

`2026-12-06_211336_line10-bis34d_display-clock-buttons-pressed-left-to-right`. Chris
pressed the four buttons along the top once each: Set, Start/Fwd, Stop/Rev,
Time-Timer/Exit (his reading of the labels; same names as System 25 `s25.txt` lines
1689-1694). **All 1200 status words in the 30 s are 0043** and no control word beyond the
idle scan. The clock/timer is local to the set: its buttons never reach the control unit,
and (20:55 census) the control unit has never written to the display on this 410.

### 2026-12-06 21:15 capture: T19 short off-hook flicks on ringing and held calls [M]

`2026-12-06_211530_line10-bis34d_t19_flick-on-ringing-line-a_...`. Three test calls to 141.
- **Ringing call, off hook for 100 ms (2.94-3.04 s) and 125 ms (25.36-25.49 s)**: lamp
  83 = 6 -> 3 about 75 ms after the on-hook report, then 3 -> 2 after another 175 ms.
  The call is answered and then ended; ringing stops (Chris: "a quick one killed it").
  So an off-hook report is acted on however short it is; what ends the call is the
  ordinary hang-up that follows.
- **Idle, off hook 50-75 ms** (4.26 s; and with line A on hold, on line B at 50.6 and
  58.4 s): selected line 2 -> 3 -> 2, i.e. the line is seized for about 175-200 ms.
- **Held call (83=8) with handset down**: flicks seize the next idle line (B) only; the
  held line stays at 8. The held call was lost only after line A was pressed on hook
  (key 68 at 59.08 s: 85=0, **83=A**) and a one-poll off-hook report (59.834-59.859 s)
  followed: 83=A -> 3 -> 2, retrieved and hung up.
- **Lamp code A lasted 0.85 s here** (59.159-60.009 s): a held line that has been
  selected with its button while on hook. Hypothesis [I]: A = red (2) + green rapid
  flash (8), "my held call, selected". Chris was not asked what the lamp looked like.
- Asymmetry: 50 ms on hook during a call is ignored (18:23), but one poll of off hook
  is enough to answer or seize.
- Still not done: off hook just before a transfer ring arrives.

### 2026-12-06 21:21 capture: T7 Recall with a second set bridged on the line [M]

`2026-12-06_212132_line10-bis34d_t7_call-101-on-line-a_line11-bridges_recall-on-line10`.
Done twice in the 45 s. Line 10 called 101 on line A (83=3). Line 11 joining: 94=3
(11 busy, on top of the message-sent red), then 83 = 3 -> 6 -> F. (First time line 11
touched line B for 1.4 s before A: 85=1 then 0.)
- **Recall (4E) at 20.83 s and 35.83 s: no control word in reply**, lamp stays F. Same
  as the unbridged case (18:19): the flash goes to the line only.
- 3.05 s and 2.48 s after Recall: 94=2, 83 = F -> 6 -> 3, i.e. line 11 left the call.
  Whether Chris hung line 11 up or the set dropped by itself is not known from this tap.
- Chris: "recall basically flashed and hung up" and both handsets then heard dial tone (the ATA holding the call on the flash, as at 18:19).
- One corrupt burst at 12.33 s, the moment line 11 went off hook; decode noise, ignored.

### 2026-12-06 21:25 audio capture: dial tones and a DTMF digit on pins 4-5 [M]

Probes moved by Chris for audio: 1+ pin 4, 2+ pin 5, ground and minus leads pin 6, tap
still on jack 10 (BIS-34D). `2026-12-06_212551_line10-bis34d_pins4-5_tones_...`
(.wav/.npz/.png, 50 kS/s). Levels are peak volts of each component, pin 4 minus pin 5.
- **Outside dial tone (line A)**: 350.0 + 439.9 Hz, 186 and 187 mV. This is the
  GXW4216's dial tone passed through the 410, not a 410 tone.
- **DTMF "5" as heard at the set**: 768.6 + 1332.2 Hz (nominal 770 / 1336, -0.2 % and
  -0.3 %), 40 and 57 mV, about 0.85 s long. Chris: the tone lasts as long as the key is held; he held this
  one long on purpose (his report; minimum length for a short tap not measured). The dial tone stops when the digit starts.
- About 3 s after the digit: two bursts of 480 + 620 Hz, 83 mV each (most likely the
  gateway's reorder after the incomplete number [I]).
- **Intercom dial tone (410's own)**: one steady tone at **355.1 Hz with odd harmonics
  only**, 91 mV fundamental, 27.5 mV at 1065 Hz (30 %), 13.4 mV at 1776 Hz (15 %),
  nothing at 710 Hz: a low-pass filtered square wave. Steady, no cadence, 5.8 s recorded.
- Going off hook puts a 0.2 s thump of about 0.4 V rms (low frequency) on the pair.
- Idle pair: 2.71 V DC on each pin, 1.6 mV rms noise.

### 2026-12-06 21:28 audio capture: what an intercom caller hears, pins 4-5 [M]

`2026-12-06_212819_line10-bis34d_pins4-5_tones_intercom-call-11_group-page-70_intercom-call-15-empty-jack`.
- Intercom digits make **no DTMF** in the caller's ear; the intercom dial tone (355.1 Hz)
  stops at the first digit.
- **Voice-announce call to 11**: one beep of **651.1 Hz**, 67 mV, 3rd harmonic 16 mV, no
  2nd (square-ish again), **0.32 s long**, starting 1.04 s after the dial tone stopped
  (that gap includes Chris's second key), then an open path.
- **Group page 70**: nothing at all after the dial tone stops (silent for 8 s).
- **Intercom call to 15 (nothing plugged in)**: **488.3 Hz**, 98 mV, 3rd harmonic 26 mV,
  cadence **0.525 s on / 0.52 s off** (period 1.047 s, i.e. 21 polls on, 21 off), seven
  bursts recorded. Starts 0.53 s after the last digit. This is the 410's busy tone.
- All three 410 tones are odd-harmonic (filtered square) and fit one divider chain [I]:
  3906.25 Hz / 11 = 355.11, / 8 = 488.28, / 6 = 651.04 (measured 355.1, 488.3, 651.1).

### 2026-12-06 21:32 audio capture: intercom ringing tone as the caller hears it [M]

`..._line10-bis34d_pins4-5_tones_intercom-ringback-to-11-announce-off_three-short-dtmf-5`
(the DTMF taps were not done in this one; filename says more than it holds). Line 11 had
Voice Announcement Disable set by Chris beforehand (User's Guide p. 20).
- Call from 10 to 11: dial tone stops, 0.255 s later the **ringing tone: 434.1 Hz**
  (long FFT of one burst), 83 mV, 3rd harmonic 25 mV, odd harmonics only,
  **1.05 s on, period 4.21 s** (onsets 3.09, 7.285, 11.495 ... 32.53 s; 42 polls on in
  168). Eight bursts, level sagging slowly from 83 to 70 mV over 30 s.
- Fits the same divider chain: 3906.25 / 9 = 434.03 Hz [I].

### 2026-12-06 21:34 audio capture: ringing tone again, and three short DTMF taps [M]

`..._line10-bis34d_pins4-5_tones_redo_intercom-ringback-to-11-announce-off_three-short-dtmf-5`.
- Ringing tone: same as 21:32 (434 Hz, 84 mV; onsets 7.895, 12.08, 16.29, 20.495 s =
  period 4.20 s; on 1.035-1.055 s). First burst 0.37 s after the dial tone stopped
  (0.255 s at 21:32). CORRECTION (Chris): the dial tone stops at the FIRST digit, so
  that gap is mostly the time he took to press the second 1. It says nothing about
  whether the cadence free-runs; that needs the data pair recorded alongside.
- **Three quick taps of 5 on line A: DTMF bursts of 80, 80 and 77.5 ms** (band-pass
  700-1450 Hz envelope, 2.5 ms steps), 0.71 and 0.76 s apart, 46 and 33 mV components.
  Three equal lengths from hand taps suggest a fixed minimum of about 75-80 ms (3 polls)
  rather than Chris's finger [I]; key hold times were not recorded (probes on audio).
  With 21:25 (0.85 s for a long press): tone lasts max(about 80 ms, key held) [I].
  Chris doubts a minimum: speed-dialled digits sound shorter to him than these taps.
  Unresolved; measure the stored-number digit length next (dial `#60`).

### 2026-12-06 21:40 Chris: why programming is lost at power-off

Chris: the Feature Package 2 cartridge has an on-board battery that keeps the memory,
and the one in this unit is aged; that is why all programming is lost at every
power-off (20:42 / 20:48). [Chris's statement; battery not inspected or measured.]
**Design decision: the emulators must NOT copy this.** A healthy system keeps its
programming through a power cut; treat the wipe as a fault of this bench unit.

### 2026-12-06 22:01 audio capture: all twelve DTMF keys on dead line C [M]

`..._line10-bis34d_pins4-5_tones_all-12-dtmf-keys-on-dead-line-c_speed-dial-hash60`
(the `#60` part was not reached; filename says more than it holds). Line C has nothing
plugged in; the handset still hears the 410's DTMF there. Peak mV per component.

| Key | Low Hz | High Hz | Length ms |
|---|---|---|---|
| 1 | 697.5 | 1215.6 | 325 |
| 2 | 697.3 | 1336.7 | 192 |
| 3 | 697.9 | 1485.6 | 143 |
| 4 | 771.0 | 1215.0 | 140 |
| 5 | 771.1 | 1336.7 | 192 |
| 6 | 771.1 | 1485.3 | 215 |
| 7 | 853.2 | 1215.0 | 218 |
| 8 | 853.3 | 1336.7 | 248 |
| 9 | 853.2 | 1485.3 | 303 |
| * | 943.9 | 1215.6 | 242 |
| 0 | 943.6 | 1336.7 | 295 |
| # | 943.6 | 1485.3 | 325, 370 (two bursts) |

- Low group about 37-43 mV, high group 53-56 mV (high group about 2.5-3 dB stronger).
- Against nominal (697/770/852/941, 1209/1336/1477): low +0.06 to +0.3 %, high +0.5 %,
  +0.05 %, +0.56 %.
- **Digit 5 on line C is 771.2 + 1336.7 Hz, but on line A (21:25 and 21:34, three
  bursts) it was 768.5 + 1332.1 Hz: 0.34 % lower on both tones.** The sample clock is
  not the cause (gateway dial tone reads 350.0 / 439.9). Hypothesis [I]: each line
  circuit has its own DTMF generator with its own timing element. CAVEAT: the 410 was
  powered off during the break between those recordings (Chris), so the shift
  could equally be warm-up / power-cycle drift. Needs a control: 5 on line A and 5 on
  line C in one recording.
- `#`: Chris pressed it four times (the first surprised him by doing nothing); two
  bursts are on the recording. Hypothesis [I]: `#` starts a dial code, so every other
  press is swallowed. Not checked on the data pair.
- A 50 ms + 120 ms noise burst at 0.57-0.77 s is the line-select / off-hook transient,
  not a digit.

- 22:03 `..._tones_speed-dial-hash60-dials-101-on-speaker`: nothing useful; `#60` did
  nothing because the 410 had been powered off in the break (stored number lost). Chris
  was given the steps to store `#60 *90 101` again (not recorded).

### 2026-12-06 22:04 audio capture: speed-dialled digits are short [M]

`..._line10-bis34d_pins4-5_tones_speed-dial-hash60_then-5-on-line-a_then-5-on-line-c`.
`#60` (re-stored by Chris after the power-off) was used twice (dialling starts 4.56 s
and 19.84 s), speaker on line A.
- **Stored digits 1-0-1: bursts of 75 / 55 / 62.5 ms and 67.5 / 67.5 / 65 ms**, onsets
  107, 103 and 104, 108 ms apart. So automatic dialling is about 65 ms tone + 40 ms gap,
  roughly 105 ms per digit (about 4 polls). Burst edges are +-5 ms (dial tone
  underneath in the first run).
- **So there is no 80 ms minimum tone length in the generator** (Chris was right). The
  80 ms from three hand taps at 21:34 is either his finger or a minimum that applies to
  hand-keyed digits only; undecided.
- Frequencies from such short bursts are only good to a few Hz; not used.
- Two hand-keyed 5s at 25.02 s (167 ms) and 27.31 s (85 ms): both 771.1 + 1336.7 Hz,
  and no dial tone before either. Meant as line A then line C, but the missing dial tone
  says neither was on a live line A, so **the line A / line C pitch control is still
  not done**. Both match the 22:01 line C figure exactly.

### 2026-12-06 22:09 audio capture: same DTMF key on line A and on line C, one recording [M]

`2026-12-06_220903_line10-bis34d_pins4-5_tones_5-on-line-a-with-dial-tone_then-5-on-dead-line-c`.
The control that was missing (times in the three entries above corrected to the
filenames' clock).
- 5 on **line A** (dial tone before it, 1.42-1.785 s): **768.5 + 1332.1 Hz**, 40 / 57 mV.
- 5 on **line C** (silent line, 10.91-11.36 s): **771.3 + 1336.9 Hz**, 40 / 57 mV.
- Nine seconds apart, same power-up: so the 0.36 % difference belongs to the line, not
  to warm-up. Both tones shift by the same ratio, as one clock per line would give.
  Hypothesis [I]: one DTMF generator per line circuit, each with its own (non-crystal)
  timing element; or the generator is pulled by the load of a connected line (less
  likely). Lines B and D not measured.
- Levels are the same on both lines.

- 22:14 first microphone recording of the ring (laptop mic, `pw-record`, ring by
  `ring_merlin.sh 141`): silent, the Framework's microphone privacy switch was off.
  File deleted. Chris is fetching a Blue Yeti USB microphone for the set-sound recordings.


# Lab log 2026-12-06f: night, 22:16 to 23:20 (microphone recordings of the set sounds, takes 1 to 8)

- Covers: 2026-12-06 22:16 to 23:20. Laptop microphone beside the set. From take 1 a wire
  recording runs alongside: pins 4-5 in take 1 and the sync take, the data pair from take
  2 on. Line 10 = BIS-34D on the tap, line 12 = BIS-10. Continues in `2026-12-06g`.
- Split from NOTES.md lines 3002-3289 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 2963 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- Order and times: take 6 (heading "23:05", files `2026-12-06_230454`) stands before take
  5 ("23:02", files `2026-12-06_230207` and `2026-12-06_230208`). Heading times later than
  the file stamp: "22:31" (`2026-12-06_223016`), "22:58" (`2026-12-06_225745`), "23:05"
  (`2026-12-06_230454`), "23:12" (`2026-12-06_230946`), "23:18" (`2026-12-06_231452` and
  `2026-12-06_231453`).
- File names written with a placeholder: `2216xx` is `2026-12-06_221602`; `2233xx` is
  `2026-12-06_223345`; `2237xx` is `2026-12-06_223735` (microphone) and
  `2026-12-06_223736` (pins 4-5); `2258xx` is `2026-12-06_225745` (22:57, not 22:58).
- 22:23, the key click "is the mechanical key, not an electronic chirp": 23:02 (take 5)
  finds the stronger click locked to the poll timing, "a click the SET makes" [I].
- 22:23, ring timbre "Exact model ... not worked out": 23:02 (take 5: three 200 ms slots
  built from tones L, M, H) and `2026-12-06g` 23:29 to 23:44 (two halves of 0.6 s).
- 22:40 (take 2), "the ring-choice field selects the timbre and 0 means plain tone" [I]:
  contradicted by 23:02 (take 5), where ring choice 0 with type 03 is L L L with the 20 Hz
  structure, not a plain tone.
- 22:40 (take 2), "The reminder (type 03) is the transfer figure (type 17) with the first
  short burst missing": restated at `2026-12-06g` 23:29 to 23:44. The type selects what
  happens in the first 0.6 s; the ring choice fills the second 0.6 s.
- 23:05 (take 6), "no Hold marker was pressed": checked on 2026-12-07 for the index, the
  data file `2026-12-06_230454` has status `0063` (Hold, on hook) from 1.200 to 1.350 s.
  The clock offset in the entry comes from the two 8F rings and does not depend on it.
- 23:18 (take 8): the data file `2026-12-06_231453` ends with T/P at P from 34.2 s (status
  `0443`), which the entry does not mention (checked on 2026-12-07).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L3002-3289, unchanged -->
### 2026-12-06 22:16 microphone: outside-call ring of the BIS-34D, laptop mic (rough) [M]

`2026-12-06_2216xx_mic-laptop_line10-bis34d_outside-ring-line-a_unanswered.wav` (laptop
built-in mic at input volume 1.00; **clipped**, 8 % of samples in a burst at full scale,
so levels and harmonics are not usable). Ring by `ring_merlin.sh 141`, unanswered, other
sets unplugged by Chris.
- Seven ring bursts, about 1.15-1.2 s long, one every 5.1 s on average (burst edges
  are unreliable here; alert word 8F repeats every 5.125 s on the data pair).
- The ring is a warble: the dominant pitch moves between about 767 Hz and 685 Hz with a
  50 ms repeat (20 Hz); the spectrum shows lines 20 Hz apart around 700-780 Hz.
- To redo with the Yeti at lower gain for a clean reference sample.

### 2026-12-06 22:23 microphone: BIS-34D ring, key click, program reminder (laptop mic) [M]

Yeti USB microphone was not seen by the laptop (no USB enumeration); Chris: use the
laptop mic, clean versions of the sounds to be rebuilt later by analysis. Laptop mic
input at 0.30, `pw-record` 48 kHz mono, no clipping (peak 0.11 of full scale).
`2026-12-06_222345_mic-laptop_redo_line10-bis34d_outside-ring_hold-key-chirp-x3_program-reminder-x2.wav`
(the 22:22:42 take before it has three rings and one more event; the redo is the one to use).
- **Outside ring (alert 8F)**: seven bursts, onsets 4.04, 9.16, 14.37, 19.48, 24.64,
  29.76, 34.87 s = **period 5.12-5.21 s, each 1.20-1.27 s long**. The first three are
  about 10 dB louder than the last four in the recording: Chris changed the set's volume
  during the take, so levels in this file are not comparable.
- Ring timbre: spectral lines 20 Hz apart (698, 737, 757, 777, 817, 857 Hz, strongest
  737 and 777) and a third-harmonic group near 2253-2293 Hz; the dominant pitch tracks
  717 -> 761 Hz in a pattern repeating every 50 ms. So: a square-ish tone near 750 Hz
  warbled at 20 Hz. Exact model (two alternating tones or frequency modulation) not
  worked out.
- **Hold key pressed three times on hook** (42.19, 42.87, 43.54 s): each a pair of
  broadband clicks 35 ms and 25 ms long, 70 ms apart, no tonal content: this is the
  mechanical key, not an electronic chirp, at least for Hold on hook.
- **Program reminder (alert 83)**: two bursts at 50.91 and 56.02 s (5.11 s apart),
  **0.605 s long**, same warble spectrum as the ring (738/757/778 Hz lines), about 9 dB
  below the quiet rings. T/P switch clicks at 49.89 and 58.77 s.

### 2026-12-06 22:27 microphone: BIS-10 on line 12 alone, right next to the laptop [M]

`2026-12-06_222723_mic-laptop_line12-bis10-only_outside-ring_hold-key-x3_program-reminder-x2.wav` (laptop mic at 0.30, volume control untouched during the take, no clipping in the
sounds; one start-up pop). Only line 12 (BIS-10) plugged in.
- **Outside ring**: eight bursts, onsets 3.25, 8.31, 13.47, 18.59, 23.75, 28.87, 34.02,
  39.14 s: **1.22 s long every 5.12 s** (period scatter 5.06-5.16 from 5 ms steps), level
  steady (rms 36-39 on a 1000 = full-scale scale).
- Spectrum: lines at 698, 738, 758, 777 Hz (20 Hz apart; 758 strongest), the same set of
  lines as the BIS-34D at 22:23. Both models make the same ring.
- **Hold pressed three times** (43.18, 44.26, 45.38 s): 25-35 ms clicks, no tone.
- **Program reminder**: three bursts at 48.96, 54.07, 59.19 s (5.11 s apart), **0.59 s
  long**, same spectrum as the ring, rms 12.1 = **10 dB below the ring** at the same
  volume setting.

### 2026-12-06 22:31 microphone: intercom ring and transfer ring at the BIS-10 [M]

`2026-12-06_223016_mic-laptop_line12-bis10_intercom-ring-from-10_then-transfer-ring-from-10.wav` (laptop mic 0.30 next to line 12; caller set plugged back in, taken to be line 10;
line 12 set to Voice Announcement Disable by Chris beforehand, not verified on the wire).
- **Intercom ring (alert 0E)**: four bursts at 10.66, 15.78, 20.89, 26.05 s (5.12-5.16 s
  apart), **0.60 s long, a steady 758 Hz tone with no 20 Hz side lines** (3rd harmonic
  at 2273 Hz, 11-19 %). So the "beep" is the ring's tone without the warble.
- Outside ring while the call came in on line A: 29.12 s (1.20 s, warble lines 698/738/
  758/777) and 34.26 s (1.195 s; this one shows mainly 758 and 738 Hz, not explained;
  line 10 was ringing in the room as well).
- **Transfer ring (alert 97)**: three times, at 38.36, 43.48, 48.64 s (5.12-5.16 s
  apart): **a short burst of 0.18-0.19 s, a gap of 0.41 s, then a long burst of
  0.59-0.64 s**, both with the ring's warble spectrum.
- Levels: intercom ring rms 15, transfer ring 10, outside ring 10 here against 36-39 in
  the 22:27 take; whether the volume control was moved between takes is not known, so
  do not compare levels across files.

### 2026-12-06 22:33 take 1: microphone + audio pair 4-5 together, sounds made by line 10 [M]

Chris's idea: record the wire alongside the microphone. Mic file
`2026-12-06_2233xx_mic-laptop_take1-with-pins4-5_line10-bis34d_hold-click_intercom-ring-from-12_program-reminder_outside-ring_transfer-ring-from-12.wav`,
audio-pair file `2026-12-06_223345_pins4-5_take1-with-mic_...` (.wav/.npz/.png). Laptop
next to line 10 (BIS-34D, on the tap, Voice Announcement Disable set by Chris, ringer
volume at maximum); line 12 (BIS-10) was the caller. Mic clock runs about 3.4 s ahead of
the AD3 clock (the AD3 tool starts later).
Mic timeline (s): Hold click 6.42; **intercom ring** 10.38, 15.59, 20.70 (0.63-0.655 s,
steady 758 Hz, rms 46-52); **program reminder** 26.40, 31.51 (0.595 s, warble, rms 10,
i.e. about 14 dB below the intercom ring at the same volume setting); **outside ring**
46.39, 51.46 (1.225 s, warble, rms 47 and 33); **transfer ring** 57.66+58.27,
62.73+63.33, 67.89+68.49 (0.22 s burst, 0.39 s gap, 0.625 s burst; rms 27-30); handset
clicks 69.9-70.0.
- **Pins 4-5 are silent (1.5 mV rms) through every one of these sounds.** The only
  activity is 0.9 s of line audio at 66.5-67.4 s AD3 time, when line 10's handset was
  lifted on the transferred call. So rings and beeps are made inside the set and never
  appear on the conversation pair. (Pins 7-8 not probed in this take.)

### 2026-12-06 22:37 sync take: caller's ringing tone (pins 4-5 of line 10) against the ring at line 12 (mic) [M]

Chris's idea. Files `2026-12-06_2237xx_mic-laptop-at-line12_sync_line10-calls-12_clap_...wav`
and `..._line10-pins4-5_sync_line10-calls-12_clap_...` (.npz). Line 10 lifted on Intercom,
one clap at the mouthpiece, dialled 12 (announce off at 12), four rings, hung up.
- Clock alignment: off-hook click 8.635 s mic / 5.765 s AD3, clap 12.48 s mic / 9.578 s
  AD3: **mic = AD3 + 2.90 s** (the two pairs agree to 30 ms). The louder mic transient
  at 15.49 s is something near the laptop, not the clap (pairing it would put the ring
  before the dialling).
- In mic time: dial tone ends (first digit) 17.71; **ringing-tone bursts at line 10
  start 18.41, 22.62, 26.82, 31.03 (1.055 s long, period 4.205 s)**; **rings at line 12
  start 18.795, 23.955, 29.065, 34.175 (0.62-0.645 s long, period 5.11-5.16 s)**.
- **So the tone the caller hears and the ring at the called set are not in step**: they
  start within 0.4 s of each other (ring 0.385 s after the tone) and then drift apart,
  4.2 s against 5.1 s. Two separate timers in the control unit. This settles the
  question left open at 21:34.

### 2026-12-06 22:40 take 2: microphone + data pair together, sounds made by line 10 [M]

Mic `2026-12-06_224021_mic-laptop_take2-with-data-pair_line10-bis34d_...wav`, data
`2026-12-06_224021_take2-with-mic_line10-bis34d_...` (.txt/.csv). Power had been cut
before this take; Chris set Voice Announcement Disable again on both sets. Laptop next
to line 10 (BIS-34D), line 12 the caller, ringer volume as in take 1 (maximum).
- Clock alignment from the Hold press: key 63 first reported at 0.661 s (data), click
  at 3.524 s (mic): **mic = data + 2.87 s** (+-15 ms). T/P switch clicks give 2.78-2.81
  (the click precedes the contact).
- Alert words to line 10 and the sound that followed (sound onset minus word, after
  alignment; burst lengths from the mic; rms on a 1000 = full-scale scale):

| Word | Code | Sent at (s) | Sound starts after | Sound | rms |
|---|---|---|---|---|---|
| intercom ring | 0E | 10.261, 15.386, 20.511 | +0.015, +0.002, -0.011 s | one 0.635 s burst, steady 758 Hz | 33-36 |
| program reminder | 83 | 25.635, 30.760 | **+0.611, +0.598 s** | one 0.59 s burst, warble | 8.7 |
| outside ring | 8F | 43.159, 48.284 | -0.027, 0.000 s | one 1.24-1.26 s burst, warble | 39-44 |
| transfer ring | 97 | 54.459, 59.584, 64.708 | +0.003, -0.010, -0.024 s | 0.22 s burst, silence to +0.60 s, then 0.61-0.63 s burst, warble | 24-27 |

- So the set starts sounding within one poll of receiving the word, and each word
  gives exactly one figure; the 5.125 s repeat is the control unit re-sending.
- **The reminder (type 03) is the transfer figure (type 17) with the first short burst
  missing and 13 dB quieter**: silence for 0.6 s, then the 0.6 s burst. [M for the
  timing; "same figure" is my reading.]
- Fits the existing code model (PPP TTTTT): the beep 0E has PPP = 0 and is the steady
  tone; 83, 8F, 97 have PPP = 4 and are warbled, so the ring-choice field selects the
  timbre and 0 means plain tone [I]. Type 03 has bit 2 clear and is the quiet one,
  as the "bit 2 = full alert" idea predicts.
- Lamp side of the same take, for the record: intercom call from 12 arriving: 95=1,
  81=4 then 6; transfer from 12: 83=5 while 12 held it, then 4 -> 6 with word 97.

### 2026-12-06 22:49 take 3: signal beep, call waiting, hold reminder off hook; mic + data pair [M]

Data `2026-12-06_224935_take3-with-mic_line10-bis34d-alone_...`, mic
`2026-12-06_224934_mic-laptop_take3-with-data-pair_...wav`. Line 10 (BIS-34D) alone,
line 12 unplugged. Analysed by a subagent with `tools/timeline.py` / `tools/mic_events.py`;
alert list and hook state spot-checked by me in the data file.
- Clock: mic = data + 2.917 s from five key clicks (spread 10 ms over 113 s, no drift).
- **The handset was never on hook between 16.3 s and 119.3 s** (status 0143 throughout),
  so the hold reminder and the line B call reached an off-hook set. Chris meant to hang
  up after Hold; he heard both sounds.

| Word | Sent (s) | Sound | Level vs 8F |
|---|---|---|---|
| 05 signal beep (own Auto Dial button, key 54 held 0.875 s) | 5.956; stop word 0x1000 at 6.806 | steady 757.6 Hz, on about 0.06 s after the word, off 0.07-0.09 s after the stop word, 0.85-0.88 s long: the tone lasts as long as the key | -3.5 dB |
| 8F outside ring | 13.931 | one 1.204 s warble | 0 |
| 8B call waiting (line B rang while off hook on A; 85=4 0.6 s earlier) | 30.305, once | **one 1.204 s warble, same as 8F but 10 dB quieter** | -10 dB |
| **92** (new code) hold reminder to an off-hook set, 58.82 s after Hold | 103.351, once (as 09=2) | **one 0.198 s warble burst**, quiet | -10 dB |

- **92 is 96 with bit 2 cleared**: the subdued form of the hold reminder, as the "bit 2
  = full alert" rule predicts; every bit-2-clear code measured so far (83, 8B, 92) is
  10-13 dB down. The on-hook 96 was not recorded with the microphone.
- 8B was sent once only; line B's lamp 85=4 ran 29.7-62.2 s and no 8F was ever sent for
  it (the set stayed off hook).
- Each alert word is preceded 25 ms earlier by a 0000 word.
- Key presses make two clicks about 70 ms apart, both at the press.
- `tools/timeline.py` ends with an IndexError on the blank last line of a capture;
  output before that is complete (to fix).

### 2026-12-06 22:58 take 4: hold reminder with the handset down (96); mic + data pair [M]

Data `2026-12-06_2258xx_take4-with-mic_line10-bis34d-alone_..._hold-reminder-on-hook`,
mic `..._mic-laptop_take4-with-data-pair_...wav` (a first start at 22:57 was stopped at
Chris's request and its partial mic file deleted). Line 10 alone.
- Hold marker 5.072 s; 8F at 6.772 s (mic 9.67 s, so mic = data + 2.90 s); answered
  8.647; Hold 10.797 (83 = 7, 3, 1, 8 by 11.022); **on hook 11.746** (status 0043 this
  time), marker to line B (85=2).
- **Alert 96 at 73.394 s, once**: 62.60 s after the Hold key, 61.65 s after the hang-up.
  No lamp change with it.
- Sound: mic 76.27 s (onset within 25 ms of the word), **one warble burst about 0.27 s
  long** (event detector at threshold 0.003; the 0.198 s for code 92 at 22:49 was
  measured at half height, so the two lengths are not strictly comparable), rms 20.8
  against 23.0 for the 8F ring in the same take = **-0.9 dB, i.e. full level**.
- With 22:49: on hook the reminder is 96 (full level); off hook it is 92 (10 dB lower).
  Same short figure, bit 2 decides the level. Confirms Chris's point that the earlier
  take was an off-hook case.

### 2026-12-06 23:05 take 6: subdued intercom beep (0A) and announced-transfer ring (93); mic + data pair [M]

Data `..._take6-with-mic_line10-bis34d_hold-click_subdued-intercom-beep-from-12_announce-on_announced-transfer-from-12`,
mic `..._mic-laptop_take6-with-data-pair_...wav`. Chris: "messed up the script a little";
the sequence below is read from the data pair (no Hold marker was pressed). Clock from
the two 8F rings: mic = data + 3.00 s (+-0.02).
- 8F at 6.150 s, line 10 answers 7.975 s. Line 12 calls 10 on intercom while 10 is off
  hook with announce off: 95=1, 81=4, **0A at 18.424 s, once** (0000 at 23.524 s).
  **Sound: one steady 758 Hz burst, 0.625 s, starting within 50 ms of the word, rms 7.5
  against 35.9 for the 8F ring in this take = -13.6 dB.** It comes from the set's own
  sounder (the laptop microphone hears it), not only the earpiece.
- T/P to P at 31.9 s: 83 at 32.849 s, sound 0.63 s later, 0.61 s, rms 6.2 (-15 dB);
  Intercom (69) pressed, 81=1 = announce allowed.
- Second call: line 12 answered (61.8 s) and first transferred it plainly: 97 at 65.697
  and 70.822 s, sounds 0.265 s + gap + 0.66 s, rms 19-21 (-5 dB). Line 12 then took it
  back (72.8 s) and transferred with announcement: 18=1, 81=4, 8E=1 at 76.15-76.35 s,
  **93 at 76.972 s, once** (0.83 s after the speaker opened).
  **Sound of 93: the transfer figure (0.21 s burst, then a 0.61 s burst starting 0.60 s
  after the first), rms 6.8 = -14.4 dB.** When line 12 hung up (18=5 at 85.621 s) the
  full 97 followed at 86.196 and 91.321 s (rms 19-25).
- The 650 Hz announce beep through the speaker was not picked out by the event detector
  at threshold 0.003 (not looked for further).
- Summary of the bit-2 pairs by microphone: 8F/8B -10 dB; 96/92 -9 dB; 97/93 about
  -9.5 dB (93 against 97 in this take); 0E/0A about -12 to -13 dB (0E from take 2, so
  across files); 83 (no loud partner seen) -13 to -15 dB.

### 2026-12-06 23:02 take 5: all eight personalized rings (program reminder sweep); mic + data pair [M]

Data `2026-12-06_230208_take5-with-mic_line10-bis34d_hold-click_program-mode_speaker-x8_all-personalized-rings`,
mic `2026-12-06_230207_mic-laptop_take5-with-data-pair_...wav`. Procedure User's Guide
p. 19. Analysed by a subagent (scratch scripts `ring8_*.py` in the session scratchpad,
not kept); its numbers are quoted here, not re-derived by me.
- The Hold marker fell before the data capture started. Clock from the eight Speaker
  key clicks: mic = data + 2.958 s (spread 2 ms). Each key press gives a weak click and
  75-80 ms later a stronger one; the strong one is locked to the poll timing to 2 ms,
  so it looks like a click the SET makes (an electronic key click), not the key
  mechanics [I]. If the weak click is the true press the offset is 2.88 s.
- Data: T/P at P 1.595-44.868 s. Reminder words every 5.125-5.175 s; **each Speaker
  press also triggers an immediate reminder word 75-100 ms after the key**, with the
  new code. Order seen: 83, A3, C3, E3, 03, 23, 43, 63, 83 (PPP 4,5,6,7,0,1,2,3,4).
  17 words, 17 sounds.
- Every ring: sound starts 0.58-0.63 s after the word (type 03), one burst of about
  0.60 s with no gaps, made of **three 200 ms slots**. Each slot is one of two tones:
  **L about 545 Hz or H about 1090 Hz** (an octave apart), both with a strict 50.11 ms
  (19.96 Hz) periodic structure. Ring 4 is different: a third tone **M about 740 Hz**
  in all three slots (the warble measured all evening; period 50.16 ms).

| PPP | Code (type 03) | Slot 1 / 2 / 3 |
|---|---|---|
| 0 | 03 | L L L |
| 1 | 23 | H L L |
| 2 | 43 | L H L |
| 3 | 63 | H H L |
| 4 | 83 | M M M (default) |
| 5 | A3 | H L H |
| 6 | C3 | L H H |
| 7 | E3 | H H H |

- Reading [I]: PPP bit 0 = pitch of slot 1, bit 1 = slot 2, bit 2 = slot 3 (0 = L,
  1 = H); seven of eight fit, and ring 4 (which would be L L H) is special-cased as the
  default mid-pitch ring. No bit changes the 20 Hz rate or the length.
- Within one 50 ms period: H looks like a 1090 Hz carrier with deep 20 Hz amplitude
  modulation; M like 738 Hz for about 43 ms then about 806 Hz for about 7 ms; L
  undecided. A laptop mic in a room cannot settle the exact waveform; spectral line
  lists are in the subagent report (H: 1098/1078/1058...; L: 559/519/539...; M:
  738/817/698/857...). Levels re ring 4: H slots about +4.6 dB, L slots about -2.4 dB
  (may be the mic/sounder response).
- Open: exact waveform per period (needs a probe on the sounder or a synchronous
  average); whether the three-slot scheme scales to the longer 8F ring (six slots?) and
  the transfer figure; the 0.1 % period difference between M and H/L.

### 2026-12-06 23:12 take 7: signal beep on hook (05) and off hook (01), announce beep by mic; mic + data pair [M]

Data `..._take7-with-mic_line10-bis34d_hold-click_signal-beep-on-hook_signal-beep-off-hook_announce-beep-from-12-x2`,
mic `..._mic-laptop_take7-with-data-pair_...wav`. Hold marker: key 63 at 6.834 s, mic
click 9.68 s (mic = data + about 2.85 s; which click of the pair is unknown, +-0.08 s).
- **05** (own Auto Dial button, key 54 held 8.909-9.809 s, on hook): word 0005 at 8.984,
  0000 at 9.859; mic: steady 758 Hz, 1.045 s by the event detector, rms 15.4.
- **01** (same button with the handset lifted, key held 13.984-15.034 s): word 0001 at
  14.059, 0000 at 15.084; mic: steady 758 Hz, 1.075 s, rms 3.6 = **12.6 dB below 05**.
  From the set's sounder while off hook. Lamp 93=8 while the key is held in both cases.
- **Voice-announce calls from 12** (18=1, 81=4 then 6, 8E=1, 95=8 at 24.26 s and 36.53 s;
  no alert word, as known): in a 620-680 Hz band the mic shows a 50 ms blip, then about
  0.45 s later a **0.30-0.35 s beep**, very quiet (about 37 dB below a ring). Chris
  afterwards: its loudness is set by the BIS-34D's speakerphone volume control, which
  was low; the ringer volume control does not affect it. Agrees with the 651 Hz, 0.32 s beep measured
  on the wire at 21:28.
- Before each announce, line 12 touched line A for 1.5-2.6 s (95=1, 83=1) and let go.

### 2026-12-06 23:18 take 8: announce beep with the speakerphone volume turned up; mic + data pair [M]

Data `..._take8-with-mic_line10-bis34d_hold-click_announce-beep-from-12-x2_speaker-volume-up`,
mic `..._mic-laptop_take8-with-data-pair_...wav`. No Hold key in the data file (marker
missed), so the clocks are aligned only by the usual 2.9 s (+-0.1).
- Two voice-announce calls from 12: 18=1, 81=4, 8E=1 at 6.49-6.54 s and 15.99-16.04 s
  (81=6 0.1 s later); closed at 12.07 and 20.17 s. No alert word.
- Mic: **beeps at 9.60 s and 19.12 s, each 0.345 s, 651 Hz with a 3rd harmonic at
  1953 Hz** (18-38 % on this mic), rms 5.2 = about 17 dB below a full ring with the
  speakerphone volume at about three quarters (Chris). Each starts roughly 0.2 s after
  the 18=1 word. Same beep as on the wire at 21:28 (651.1 Hz, 0.32 s).
- After that Chris called 12 from 10 (keys 1, 2 at 23.5-23.9 s): the two loud 758 Hz
  bursts at mic 26.79 and 31.95 s are line 12's intercom ring heard across the bench.

- 23:20 Chris, by ear at the BIS-34D: the announce beep (intercom call with announce)
  comes out of the speakerphone loudspeaker; the intercom ring (announce off, alert 0E)
  comes "from the terminal", i.e. the set's ringer. Two separate sound outputs, matching
  the two volume controls and the wire data (announce = audio on pins 7-8 with 18=1 and
  no alert word; ring = alert word, nothing on any audio pair). [Chris's observation]


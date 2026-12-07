# A-6: how to generate the Merlin's sounds ourselves

Offline analysis, 2026-12-07 (night). Covers `OPEN.md` A-6, and A-7 and B-33 as far as
the existing recordings go; touches A-1 and B-12. No bench work, nothing played aloud:
every result below is numeric. Nothing in `captures/` was changed.

Tags: [M] measured in two or more recordings, [M1] once, [I] inference, [D] document,
[?] unknown.

## 1. Result in short

- **Set ringer.** Three pitches, each a square-ish wave: M 757.58 Hz [M], H 1077.6 Hz
  [M], L 538.8 Hz (= H / 2 [I]; read directly: 537.2 to 538.0 Hz). The "warble" is
  **on/off keying**: the tone is switched fully on for half a period and off for the
  other half. It is not frequency shift keying [M]. The period depends on the pitch:
  50.158 ms for M (19.937 Hz), 50.111 ms for H and L (19.956 Hz) [M], and the waveform
  repeats exactly from one period to the next, so tone and keying come from one
  counter chain [M]. One period is 38 cycles of M, 54 of H, 27 of L [I].
- **The patent's generator (15 kHz clock, / 20, 20 Hz) does not fit as written.** M fits
  a 15 151.5 Hz clock / 20, but H is not that clock / 14 (1082.25 Hz; measured 1077.6,
  -0.43 %), and the keying period is not the same for all pitches as a common 20 Hz
  would make it. What fits everything is half-periods of **660, 464 and 928
  microseconds** (165, 116, 232 ticks of 4 us) and a keying half-period of 38, 54 or 27
  of those half-periods [I]. The patent's architecture (three pitches half an octave
  apart, on/off modulation near 20 Hz, 600 ms prefix, three 200 ms slots) holds [M].
- **Control-unit tones.** 355.130, 434.048, 488.304, 651.072 Hz = one clock of
  3906.434 Hz divided by 11, 9, 8, 6, each to better than 1 ppm; the clock is
  3906.25 Hz + 47 ppm. A-7 holds [M for the ratios, I for the clock]. Square wave
  through a one-pole low-pass at 1.83 kHz. The cadences are not whole numbers of polls.
- **DTMF.** Every key's two tones are in an exact ratio of small integers: rows = clock /
  115, 104, 94, 85, columns = clock / 66, 60, 54 [M]. The clock is 80 kHz nominal [I] and
  differs per line circuit (-0.09 % to +0.27 %).
- **Synthesiser**: `tools/synth_sounds.py`; examples in `sounds/`. Against 43 recorded
  alerts (20 codes): pitches within 0.6 %, warble period within 100 ppm, slot pattern
  right in every case, burst edges within 5 to 37 ms (the room's tail; 1 to 4 ms on
  the BIS-10 beside the microphone). D6 and BE are
  predictions only.
- **Not reproduced: the sounder's timbre.** The room microphone cannot give it.

## 2. Method, and how to re-run it

Two tools were added (both read-only on `captures/`, numpy only):

    .venv/bin/python tools/sound_analysis.py warble     # section 3.2, 3.3
    .venv/bin/python tools/sound_analysis.py lines      # section 3.2
    .venv/bin/python tools/sound_analysis.py beeps      # section 3.1
    .venv/bin/python tools/sound_analysis.py bursts     # section 3.4
    .venv/bin/python tools/sound_analysis.py selftest   # section 3.3 (method check)
    .venv/bin/python tools/sound_analysis.py flips      # section 3.5
    .venv/bin/python tools/sound_analysis.py cu         # section 4
    .venv/bin/python tools/sound_analysis.py dtmf       # section 5
    .venv/bin/python tools/sound_analysis.py validate   # section 6
    .venv/bin/python tools/synth_sounds.py examples sounds     # the files in sounds/
    .venv/bin/python tools/synth_sounds.py describe D6         # decode of any code

(`validate` takes about two minutes. Set `PYTHONDONTWRITEBYTECODE=1` or delete
`tools/__pycache__` afterwards.)

Where each alert word is in a microphone file: data-pair time of the word
(`python3 tools/alert_grid.py --alerts captures/<id>_<label>.txt`) plus the clock offset
of `captures/INDEX.md`. The table is `TAKES` in `tools/sound_analysis.py`. Offsets are
good to 0.05 s only, so every sound is aligned on its own onset.

Estimators (all in `tools/sound_analysis.py`):

| Quantity | How | Checked on |
|---|---|---|
| Steady pitch | peak of a Hann-windowed FFT over the whole beep, parabolic interpolation | gateway dial tone on the pair reads 439.94 and 350.04 Hz: about 1e-4 |
| Warble period | fold the sound at trial periods (16x oversampled); the period with most power in the folded average; "quality" = that power / total | synthesised warbles: within 60 ppm (3 us) |
| Synchronous average (B-33) | the folded average at that period | section 3.2 |
| Pitch inside a warble | autocorrelation peaks at lags 1 to 12 cycles, signal above 1.5 kHz only (harmonics) | section 3.3: exact on clean synthesis, up to 0.5 % off through an artificial reverberation |
| Burst edges | half height of the rms (4 ms window for close recordings, 30 ms in `validate` so the warble gaps are bridged) | synthesis: +8 ms from the 30 ms window, same for both sides |
| Slots | strongest of three bands per 50 ms (L 480-620, M 690-830, H 1020-1160 Hz) | as `mic_slots.py` |

Recordings used: microphone takes 2, 3, 4, 5, 6, 7, 9b, 10b (paired with the data pair),
and the unpaired `222723`, `223016`, `223735` (BIS-10 beside the laptop) and `223345`
for timing. Audio pair: `212551`, `212819`, `213658`, `213847`, `223736`, `234806`,
`235254` (pins 4-5), `013204`, `020015` (pins 7-8), `220146` (DTMF). Ids without a date
are 2026-12-06.

## 3. The set's ringer

### 3.1 The steady beep (0E, 0A, 05, 01)

| Take | Code | Hz | Harmonics 2 to 9, dB re fundamental |
|---|---|---|---|
| 2 | 0E | 757.58, 757.60, 757.68 | -37 -18 -46 -30 -50 -24 -50 -34 (first beep) |
| 6 | 0A | 757.54 | -38 -25 -42 -20 -56 -28 -65 -28 |
| 3 | 05 | 757.63 | -12 +8 -34 -14 -36 -8 -33 -12 |
| 7 | 05 | 757.56 | -22 -7 -32 -19 -38 -16 -38 -22 |
| 7 | 01 | 757.61 | -29 -12 -33 -13 -47 -16 -51 -20 |

- Pitch 757.60 Hz, spread 0.14 Hz (1.8e-4) over seven beeps [M]. The spread is larger
  than the estimator's error, so the set's clock wanders a little [I]; a quartz-locked
  tone would not.
- Odd harmonics dominate (even ones 12 to 38 dB below their odd neighbours in most
  takes): a square-like drive [M]. The **levels** of harmonics 3, 5, 7 change by up to
  26 dB from one microphone position to the next (third harmonic from -25 to +8 dB), so
  they are the room and the microphone, not the sounder. The averaged waveform of the
  beep looks like a rounded sawtooth, which is one position's phase response, not a
  finding.
- Length of 0E, close recordings: 0.583 to 0.589 s, eleven beeps on two sets
  (`223016`, `223735`, `223345`) [M]. Take 2 (set farther away) reads 0.58 to 0.61 s.
  This is neither 12 warble periods (0.602 s) nor 11.5 (0.577 s); the synthesiser uses
  0.587 s as measured [?: why].

### 3.2 The warble is on/off keying (B-33)

The waveform repeats exactly: autocorrelation at one period is 0.998 to 1.000 for M, H
and L, and the folded average holds 0.99 or more of the power in clean rings. A tone
that ran free of the keying could not do that for H and L (simulated: quality 0.09 and
0.41).

Synchronous average of one period, close recording (BIS-10, `222723`): the tone is on
for about half the period and nearly silent for the other half (53 % of the period
above half height; the rest is the room's tail). The BIS-34D takes show the same with
more reverberation. In all of them the cycles keep the same length through the on
part: no second pitch appears.

Spectral lines around the carrier (the period's harmonics; rms over recordings, dB
re the strongest), against 100 % on/off keying at 50 % duty:

| Offset from carrier line | -7 | -5 | -3 | -2 | -1 | 0 | +1 | +2 | +3 | +5 | +7 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Model | -21 | -18 | -13 | none | -4 | 0 | -4 | none | -13 | -18 | -21 |
| M, BIS-10 close, one ring | -13 | -12 | -9 | -23 | -4 | 0 | -3 | -26 | -19 | -17 | -16 |
| M, ten rings, six takes | -17 | -17 | -10 | -17 | 0 | -4 | -6 | -13 | -10 | -11 | -21 |
| H, nine segments | -26 | -23 | -20 | -18 | -7 | 0 | -1 | -22 | -18 | -21 | -30 |
| L, eight segments | -11 | -21 | -15 | -18 | -2 | 0 | -1 | -15 | -13 | -19 | -17 |

Odd offsets strong, even offsets weak: the mark of a 50 % on/off gate [M]. Single lines
move by up to 11 dB between positions (the carrier line of M is 0 dB in take 2 and
-11 dB in take 4), which is why earlier readings of "the" frequency from a spectrum
peak differed.

This replaces the coarse description in `SOUNDS.md` 1.3 ("M like 738 Hz for 43 ms then
about 806 Hz for 7 ms", "L undecided"): 738 Hz is the line one below the carrier
(37 x 19.94 Hz), not a second pitch.

### 3.3 Pitches and periods

| | M | H | L |
|---|---|---|---|
| Warble period, ms (segments) | 50.1577, sd 0.0012 (9) | 50.1114, sd 0.0048 (9) | 50.1099, sd 0.0009 (7) |
| = Hz | 19.937 | 19.956 | 19.956 |
| Pitch, harmonic band, Hz | 756.6, sd 1.9 | 1076.9, sd 0.9 | 537.3, sd 0.9 |
| Pitch, fundamental band (room-biased) | 751.9, sd 3.3 | 1083.8, sd 2.1 | 540.1, sd 2.4 |
| Steady beep | 757.60 | - | - |
| Cycles per period (period x pitch) | 38.00 (steady pitch) | 53.97 | 26.92 |
| Model | 757.576 Hz, 50.160 ms | 1077.586 Hz, 50.112 ms | 538.793 Hz, 50.112 ms |
| Period error | -45 ppm | -12 ppm | -42 ppm |
| Pitch error (harmonic band) | -0.13 % | -0.06 % | -0.28 % |

- The period difference M minus H/L is 47 us (model 48 us); it is seen inside single
  takes (take 5: 83 against 03 and E3; take 9b: the M and L parts of one 2F ring), so
  it is not drift [M].
- Method check (`selftest`): on clean synthesis the pitch estimator returns 757.58,
  1077.59, 538.81 Hz; through a crude artificial reverberation 760.3, 1077.2, 536.6 Hz.
  So a pitch read inside a warble is good to about 0.5 % in a room. M's known value
  (757.6) is recovered as 756.6: the same size of error. **L's -0.28 % is inside that
  error**; "L = H / 2" rests on the period (27.00 cycles) and is [I]. A second
  estimator (the same autocorrelation on the on-half of the folded average only;
  throw-away script, not kept) gave 758.2, 1077.5 and 538.0 Hz.
- The fundamental band is pulled by the room and the sounder: it reads H as 1082 to
  1091 Hz. That is where the 1090 and 545 Hz of `SOUNDS.md` come from.
- BIS-10 (`222723`): period 50.155 ms, about 55 ppm from the BIS-34D [M1, one file].

### 3.4 Envelope timing

Close recordings, half-height lengths (`bursts`):

| Sound | Measured, s | Model | Model, s |
|---|---|---|---|
| 8F, BIS-10, eight rings | 1.180 to 1.182 | 24 periods, last off-half silent = 23.5 | 1.1788 |
| 83, BIS-10, three | 0.580 | 11.5 periods | 0.5768 |
| 97 first part, BIS-10 and BIS-34D, six | 0.175 to 0.189 | 3.5 periods | 0.1756 |
| 97, start of second part after start of first, six | 0.597 to 0.604 | 12 periods | 0.6019 |
| 97 second part, five | 0.578 to 0.590 | 11.5 periods | 0.5768 |
| 0E, eleven | 0.583 to 0.589 | measured figure used | 0.587 |

So a ring starts with an on-half and each part ends with a silent off-half [M]. Slot
boundaries (H to L in 2F, 23, 37) fall on the 50 ms frame grid in every recording
(section 6); whether a slot is exactly four warble periods (200.4 or 200.6 ms) or a
200.0 ms timer cannot be told at this resolution [I for "four periods"].

**B-12** (first burst of the transfer ring): code 37 in take 10b reads 0.186, 0.218,
0.201 s (30 ms window, `validate`); code 97 reads 0.197 to 0.222 s by the same method,
and 0.175 to 0.189 s in the close recordings. The two codes do not differ; both are the 200 ms
(four-period) prefix. The 0.30 to 0.35 s for code 37 in `SOUNDS.md` is not reproduced
[M for 97, M1 for 37: one take, line 12 ringing nearby].

### 3.5 An unexplained detail: single periods upside down

In `222723` (BIS-10) rings 1, 3, 5, 7 of eight each contain four or five warble periods
that match the others only when shifted by 618 to 673 us (half a cycle of M is 660 us:
the waveform inverted, correlation up to 0.99), with the 50.155 ms grid untouched;
rings 2, 4, 6, 8 have none (`flips`). The affected periods sit later in each affected
ring (period 6, 9, 12, 13 onwards), and those four rings also start about 50 ms late
against the others (ring spacing alternates 5.162 and 5.112 s). A per-period
correlation (throw-away script) shows the same kind of thing on the BIS-34D (8B in
take 3, 97 in takes 2 and 6, 83 in takes 5 and 6, 8F in take 6) [M]. Inaudible. Cause [?]: something makes the output start an on-half at the
other polarity now and then. It shows that "every period identical" is the usual case,
not a law. Not modelled.

### 3.6 Patent model, quantitatively

US 4,477,697 [D]: 750 Hz = 15 kHz / 20; 530 and 1060 Hz; amplitude modulation at 20 Hz;
10 Hz envelope clock derived from the 20 Hz.

| Test | Result |
|---|---|
| Pitches against the patent's | M +1.01 %, H +1.66 %, L +1.66 % |
| One clock, dividers 20 / 14 / 28 | M needs 15 151.6 Hz, H needs 15 086 Hz: 0.43 % apart, five times the pitch error of H. Rejected |
| One 20 Hz for all pitches | periods differ by 47 us (0.094 %), measured to 3 us. Rejected |
| Modulation rate | 19.937 Hz (M), 19.956 Hz (H, L): -0.31 %, -0.22 % from 20 Hz |
| Kind of modulation | amplitude, 100 %, 50 % duty: as the patent says |
| Frame | 600 + 3 x 200 ms nominal; measured 601.9 ms prefix: fits 12 warble periods |

What does fit [I]: tone half-periods of 660.0, 464.0 and 928.0 us and a keying
half-period of 38, 54 and 27 tone half-periods (25.080, 25.056, 25.056 ms). From the
two periods alone, H's half-period over M's is 0.70304 (0.70296 to 0.70313); 116 / 165
= 0.70303. A 4 us tick (250 kHz; dividers 330, 232, 464 for a full cycle) is the
simplest grid; 64 : 45 on a 10.31 us tick is at the edge of the error and cannot be
excluded. Keying counted in tone half-cycles, and the slight wander of the pitch,
would suit a small processor or a counter chain on a non-quartz clock; that is a guess
[?].

### 3.7 The alert code as the patent's ring word (A-1)

The synthesiser decodes any code by A-1's table (`describe`). All 20 recorded codes
come out with the right figure (section 6), including 37 with a 200 ms prefix. The
decode adds nothing new to A-1's evidence for the unrecorded codes:

| Code | Rendered as | Rests on |
|---|---|---|
| D6 | L (538.8 Hz) warbled, 200 ms, full volume | A-1, plus: SHORT uses the STEADY pitch table |
| BE | 100 ms tone, 100 ms gap, 100 ms tone, warbled, full volume; **pitch unknown** ("special"), M used as a placeholder | the same; the two beeps agree with what Chris heard |

## 4. Control-unit tones (pins 4-5 and 7-8)

| Tone | Hz (bursts) | Clock / n | Error | Fundamental, mV | Harmonics 3, 5, 7, % |
|---|---|---|---|---|---|
| Dial | 355.130 (10) | 3906.434 / 11 | under 1 ppm | 89.6 to 97.4 | 30.0, 14.6, 8.7 |
| Ringback | 434.048 (17) | / 9 | under 1 ppm | 92.0 to 100.1 | 27.8, 13.1, 7.7 |
| Busy | 488.304 (11) | / 8 | under 1 ppm | 98.0 (`212819`), 92.0 (`235254`) | 26.7, 12.1, 7.1 |
| Announce beep, pins 4-5 | 651.073 (2) | / 6 | under 1 ppm | 67.4, 68.5 | 23.9, 10.5, 5.9 |
| Announce beep, pins 7-8 | 651.072, 651.071 | / 6 | | 66.3, 64.9 | 22.9, 9.9, 5.6 |
| Error tone [M1] | 434.05 and 651.07 | / 9, / 6 | | 93.5 and 91.9 | 27.9; 23.5 |

- **A-7**: against 3906.25 Hz all four read +47 ppm; with the clock fitted (3906.434 Hz)
  the residuals are under 1 ppm. No other clock between 1.5 and 20 kHz that is not a
  multiple of it comes within 0.2 %. The ratios 11 : 9 : 8 : 6 are [M]; "3906.25 Hz =
  1 MHz / 256, 47 ppm high" is [I] (47 ppm is a normal quartz error, and the capture
  clock is in it too).
- **Waveform**: no even harmonics (under 0.7 %), odd ones below a square wave's by an
  amount that fits **one RC low-pass at 1.83 kHz**: rms error 0.16 dB, worst 0.53 dB,
  over all clean bursts and all four pitches [M].
- **Levels** are spectral amplitudes of the fundamental. The same tone differs by
  up to 9 % between calls (ringback 92 to 100 mV, busy 92 and 98 mV), so relative
  levels are: dial, ringback, busy, error equal within 1 dB; the beep about 2.7 dB
  lower.
- **Cadence** (onset to onset, first burst of a run left out): ringback 4.2076, 4.2082,
  4.2075 s (three recordings); busy 1.0516 and 1.0533 s; error tone changes every
  0.2625 s (5 ms steps). One unit of 0.2630 s fits all: ringback 4 on of 16, busy 2 on
  2 off, error 1 and 1 [M]. On-times: ringback 1.0525 to 1.056 s, busy 0.5265 to
  0.5305 s, beep 0.313 to 0.317 s (0.320 used). **The unit is not a whole number of
  25.00 ms polls**: the ringback period is 168.30 polls, not 168 [M]. Where 0.2630 s
  comes from is [?] (1027 cycles of the tone clock).
- The first burst of a run is 2 to 24 ms shorter than the rest (ringback 1.0315,
  1.0415, 1.0505 s; busy 0.503, 0.509 s) [M]: the tone path seems to open up to one
  poll after the cadence starts [I].

## 5. DTMF

Line C, `220146` (per-key table: `sound_analysis.py dtmf`). The ratio of the two tones
of every key equals a ratio of two small integers to five digits (worst 2e-5):

| | col 66 (1209) | col 60 (1336) | col 54 (1477) |
|---|---|---|---|
| **row 115 (697)** | 1.74242 | 1.91664 | 2.12965 |
| **row 104 (770)** | 1.57578 | 1.73332 | 1.92592 |
| **row 94 (852)** | 1.42424 | 1.56666 | 1.74073 |
| **row 85 (941)** | 1.28788 | 1.41666 | 1.57407 |

| Tone | Measured, line C | Against nominal | Hz x divider | 80 kHz / divider | Against nominal |
|---|---|---|---|---|---|
| 697 | 697.54 | +0.08 % | 80 218 | 695.65 | -0.19 % |
| 770 | 771.14 | +0.15 % | 80 198 | 769.23 | -0.10 % |
| 852 | 853.18 | +0.14 % | 80 199 | 851.06 | -0.11 % |
| 941 | 943.66 | +0.28 % | 80 211 | 941.18 | +0.02 % |
| 1209 | 1215.27 | +0.52 % | 80 208 | 1212.12 | +0.26 % |
| 1336 | 1336.70 | +0.05 % | 80 202 | 1333.33 | -0.20 % |
| 1477 | 1485.36 | +0.57 % | 80 209 | 1481.48 | +0.30 % |

- One clock and seven integer dividers reproduce all seven tones to 81 ppm rms [M].
  The clock is 80 207 Hz on line C. "80 kHz nominal" is [I]; so is whether the dividers
  are 115 ... 54 or a multiple of them on a faster clock.
- The uneven errors against nominal (+0.05 % to +0.57 %) are the dividers' rounding
  plus the clock offset, which explains the note under `SOUNDS.md` R7.
- Per line (key 5, `234806`): clock 79 926 Hz (A, -0.093 %), 79 953 Hz (B, -0.059 %),
  80 218 Hz (C, +0.273 %), 80 005 Hz (D, +0.006 %); the ratio is 1.73333 on all four
  [M for A and C, M1 for B and D]. Within line C the clock moves from press to press:
  697.41 to 697.64 Hz, 1214.99 to 1215.57 Hz (0.03 to 0.05 %). A generator per line on a
  non-quartz clock [I].
- Levels on pins 4-5, line C: rows 37.2, 39.4, 41.0, 42.9 mV; columns 53.0, 55.8,
  56.0 mV; the high tone is 1.8 to 3.6 dB stronger. Purity: second and third harmonic
  -40 to -43 dB: clean sines [M].
- The fourth column (1633 Hz) was never observed; the synthesiser's divider 49 for it
  is a guess [?].

## 6. Validation of the synthesiser

`sound_analysis.py validate`: each of 43 recorded alerts (20 codes, 8 takes) against the
synthesis of its code, both measured by the same functions.

| Code | n | Worst burst-edge error, ms | Slot frames different, of 24 | Pitch error, % | Warble period error, ppm |
|---|---|---|---|---|---|
| 8F | 6 | 37 | 0 0 0 0 0 0 | M -0.17 | M -57 |
| 8B | 1 | 27 | 0 | M -0.06 | |
| 2F | 3 | 5 | 0 0 0 | H -0.03, L -0.25, M +0.03 | H +13, L -38, M -33 |
| 97 | 6 | 35 | 2 1 1 2 2 2 | M -0.12 | M +1 |
| 93 | 1 | 34 | 2 | M +0.09 | M -9 |
| 37 | 3 | 31 | 2 2 2 | H -0.15, L -0.12, M -0.57 | H +16, L -34 |
| 83 | 5 | 34 | 1 1 2 2 2 | M +0.03 | M -17 |
| 03 | 1 | 22 | 3 | L -0.28 | L -36 |
| 23 | 3 | 24 | 4 1 1 | H +0.01, L +0.03 | H -25, L -38 |
| 43 | 1 | 14 | 3 | H +0.09, L -0.42 | H -9, L -71 |
| 63 | 1 | 9 | 0 | H +0.03, L -0.27 | L -39 |
| A3 | 1 | 32 | 3 | H +0.03, L -0.32 | H +43, L -27 |
| C3 | 1 | 18 | 2 | H +0.03, L -0.17 | H -4, L -32 |
| E3 | 1 | 10 | 2 | H +0.04 | |
| 96 | 1 | 34 | 2 | M -0.11 | |
| 92 | 1 | 19 | 1 | M +0.06 | M +98 |
| 0E | 3 | 14 | 1 1 4 | M -0.01 | steady |
| 0A | 1 | 31 | 2 | M 0.00 | steady |
| 05 | 2 | 62 (onset: key click) | 4 3 | M 0.00 | steady |
| 01 | 1 | - | 4 | M 0.00 | steady |

Reading the table:

- **Burst edges**: every recorded burst is 5 to 37 ms longer than the synthesised one.
  That is the room's decay at half height, not the set: the BIS-10 recordings of
  section 3.4 agree with the model to 1 to 4 ms. The 5 ms cases are take 9b (set
  nearest the microphone).
- **Slot frames**: the differing frames are the frame after the end of a burst (tail)
  and, in take 5, a later key click; no frame inside a figure has the wrong pitch.
- **Pitch**: within 0.6 %, which is the estimator's error in a room (section 3.3). The
  worst (M in code 37, take 10b) is measured on a 200 ms burst with another set
  ringing.
- **Warble period**: within 100 ppm (5 us); the microphone clock and the estimator each
  account for about 50 ppm.
- **Spectrum**: line positions agree (same period, same carrier line). Line levels
  and harmonic levels are not compared: they differ between two recordings of the
  same sound by more than between recording and synthesis (sections 3.1, 3.2).
- 05 and 01 are synthesised at the length the key was held, so their length proves
  nothing.

**Control**: the signature (per 50 ms frame which band holds the energy, plus warbled
or steady) of each recording was compared with the synthesis of all 15 code families.
43 of 43 recordings are nearest to their own code; own-code distance 0.00 to 0.18,
nearest other code 0.10 to 0.33, and the nearest other is a plausible neighbour
(8F and 97, 2F and 37, 0E and 05, 23 and 63, 83 and 96). So the comparison does tell
codes apart. It does not use level, so the quiet forms (8B, 93, 92, 0A, 01) are not
told from their full forms; `SOUNDS.md` R1 has those levels from within-take
comparisons.

Tones and DTMF: the rendered files, read back, give 355.130 Hz with harmonics 29.4,
14.7, 8.7 % (recorded 30.0, 14.6, 8.7); 651.072 Hz with 24.2, 10.4, 5.7 % (23.9, 10.5,
5.9); ringback bursts 1.053 s every 4.207 s (1.0525, 4.2076); busy 0.527 s every
1.052 s (0.527, 1.0516); key 5 on line A 768.54 + 1332.13 Hz (768.52 + 1332.10).

## 7. Provenance

| Claim | Tag |
|---|---|
| M = 757.6 Hz; odd harmonics dominate | [M] seven beeps, three takes |
| Warble = 100 % on/off keying at 50 %, no frequency shift | [M] close BIS-10 recording and line pattern in five positions |
| Period 50.158 ms (M), 50.111 ms (H, L); waveform periodic | [M] 25 segments, six takes |
| H = 1077.6 Hz, +-1 | [M] nine segments, three takes |
| L = 538.8 Hz | [I] from 27 cycles per period; direct reading 537.2 to 538.0, +-0.5 % |
| Half-periods 660 / 464 / 928 us on a 4 us grid; keying = 38 / 54 / 27 half-cycles | [I] |
| Ring = 12 + 3 x 4 periods; starts on, ends with a silent off-half | [M] for the recorded figures; [I] as a rule and for "4 periods" against "200 ms" |
| 0E beep 0.587 s | [M]; reason [?] |
| First burst of 37 = that of 97 (0.2 s) | [M1] for 37 |
| Alert code = patent ring word | still [I] (A-1); D6, BE unrecorded |
| Single inverted periods | [M]; cause [?] |
| Tone ratios 11 : 9 : 8 : 6, one clock 3906.434 Hz | [M] |
| That clock = 1 MHz / 256 | [I] |
| RC low-pass 1.83 kHz | [M] as a fit to harmonics 3, 5, 7; the circuit is [I] |
| Cadence unit 0.2630 s, not poll-locked | [M]; error tone [M1] |
| DTMF dividers 115, 104, 94, 85 / 66, 60, 54 | [M] as ratios; absolute values and 80 kHz [I] |
| Per-line DTMF clock | [M] A and C, [M1] B and D |

## 8. What the existing recordings cannot give

- **The sounder's timbre and the drive waveform** (duty cycle, edges, the sounder's
  resonance). Harmonic levels move by tens of dB with the microphone position. Needs
  a probe on the sounder (D-18) or a recording in a dead space with a flat microphone.
- **Absolute and relative loudness** of L, M, H and of the codes across files (B-41).
- **D6, BE, the "special" pitch, any code not sent by the 410** (B-11, H-5).
- **L's pitch to better than 0.5 %** and whether its on-half holds 13, 13.5 or 14
  cycles; one L slot recorded close and dry would settle both.
- **Whether a slot is four warble periods or 200 ms**, and why the steady beep is
  0.587 s: needs the word time to 1 ms (microphone and data pair on one clock) or a
  probe.
- **The set's clock** (quartz, resonator or RC): the pitch wander of 2e-4 suggests not
  quartz; a ten-minute recording of repeated beeps would show drift.
- A membrane set's ringer: none recorded.

## 9. Recipe for an emulator

Set emulator, ringer (one output pin, timer in microseconds):

| Item | Value |
|---|---|
| M | toggle every 660 us (757.58 Hz) |
| H | toggle every 464 us (1077.59 Hz) |
| L | toggle every 928 us (538.79 Hz) |
| Warble | drive for 38 (M), 54 (H), 27 (L) toggle times, then mute for the same: 25.080 or 25.056 ms each. Restart the tone at the start of every on-half |
| Unit | one warble period P = 50.160 ms (M) or 50.112 ms (H, L) |
| LONG (bits 1,0 = 1,1) | prefix 12 P of M-time, then slots of 4 P each. Prefix by bits 4,3: 0,0 silence; 0,1 M for 12 P; 1,0 M for 4 P then silence; 1,1 M 2 P, gap 2 P, M 2 P, silence (unrecorded). Slots: bit 5, 6, 7 = slot 1, 2, 3, 0 = L, 1 = H; the value 1,0,0 (bit 7 only) = M M M. Always warbled |
| SHORT (1,0) | the prefix only; bit 7 = warbled; pitch M for all recorded codes. Unwarbled with prefix 0,1 (0E, 0A): steady M for 587 ms |
| STEADY (0,1) | steady M from the word until the stop word 00 (starts within 60 ms, ends 70 to 90 ms after the stop word, `SOUNDS.md` R1) |
| Bit 2 | 1 = full volume, 0 = 9 to 13 dB lower (10 used) |
| Repeats | none in the set: the control unit resends the word every 5.125 s |

Control-unit emulator, tones (one timer at 1 MHz / 256 = 3906.25 Hz, or toggle times
in microseconds):

| Tone | Divider | Toggle every | Cadence (unit 263.0 ms) | Level on the pair |
|---|---|---|---|---|
| Dial | 11 | 1408 us | steady | 91 mV fundamental |
| Ringback | 9 | 1152 us | 4 on, 12 off (1.052 s of 4.208 s) | 93 mV |
| Busy | 8 | 1024 us | 2 on, 2 off | 92 to 98 mV |
| Error | 9 and 6 | 1152 / 768 us | 1 and 1, no gap | 93 mV |
| Announce beep | 6 | 768 us | once, 320 ms | 67 mV (2.7 dB lower) |

Square wave, 50 % duty, then one RC low-pass at 1.83 kHz (for example 8.66 kOhm and
10 nF) before the level setting.

DTMF: two sines, f = 80 000 / n Hz with n = 115, 104, 94, 85 (rows 697 to 941) and 66,
60, 54 (columns 1209 to 1477); low tone 37 to 43 mV, high tone 53 to 56 mV on the
pair (high 2 to 3.5 dB stronger); harmonics below -40 dB. Hand-keyed: as long as the
key; stored digits 65 ms on, 40 ms off (`SOUNDS.md` 3). A real 410 is off by -0.1 to
+0.3 % per line; exact nominal DTMF would also be accepted by any receiver, so this
matters only for "sounds the same".

## 10. Contradictions with existing documents (for integration)

| Where | Says | This analysis |
|---|---|---|
| `SOUNDS.md` 1.1 rule 2, 1.2, R1 | L about 545 Hz, H about 1090 Hz | H 1077.6 Hz, L 538.8 Hz; the old figures are spectrum peaks pulled by the room |
| `SOUNDS.md` 1.1 rule 2, 1.3 | "warbled at 20 Hz"; M as 738 Hz for 43 ms then 806 Hz for 7 ms; H amplitude modulated; L undecided | all three are on/off keyed at 50 %; 19.937 Hz (M), 19.956 Hz (H, L) |
| `SOUNDS.md` 1.1 rule 7, `OPEN.md` A-1, A-6 | tones "counted down from 15 kHz"; "1 to 3 % above the patent's" | +1.0 % (M), +1.7 % (H, L); a 15 kHz-type clock with / 20, / 14, / 28 does not fit H or the periods |
| `SOUNDS.md` 1.2, R1 (code 37), `OPEN.md` B-12 | first burst of 37 is 0.30 to 0.35 s | 0.18 to 0.22 s, the same as 97 |
| `SOUNDS.md` R1 (0E) | 0.60 to 0.655 s | 0.583 to 0.590 s close to the set |
| `OPEN.md` A-1 (D6) | "about 0.2 s near 545 Hz" | 538.8 Hz under the same hypothesis |
| `SOUNDS.md` 2, rule and table | cadences are whole numbers of 25 ms polls; ringback "42 of 168 polls", 4.21 s | 4.2076 s = 168.30 polls; unit 0.2630 s; not poll-locked |
| `SOUNDS.md` 2, table | announce beep on pins 7-8: 650.2 Hz | 651.07 Hz in both recordings (`013204`, `020015`), as on pins 4-5 |
| `SOUNDS.md` 2, table | ringback 83 mV sagging to 70 mV in 30 s; error tone 84 and 91 mV | fundamental 92 to 94 mV through 30 s of `213658`; error tone 93.5 and 91.9 mV (possibly a different measure of level) |
| `tools/README.md`, `audio_tones.py` | no tool gives the exact tone frequencies | `sound_analysis.py cu` does |

Files added: `tools/synth_sounds.py`, `tools/sound_analysis.py`, `sounds/` (35 `.wav`
and `README.md`, 6.7 MB, not in `.gitignore`), this report.

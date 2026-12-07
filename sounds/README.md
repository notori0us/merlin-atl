# sounds/

Synthesised sound, made by `tools/synth_sounds.py` on 2026-12-07 (OPEN.md A-6). **Nothing
here is evidence**: recordings live in `captures/`, and the synthesiser refuses to write
there. The model, its fit errors and what it cannot reproduce are in
`notes/analysis-2026-12-07/A-6_sound-synthesis.md`.

Regenerate everything (overwrites the `.wav` files, not this file):

    .venv/bin/python tools/synth_sounds.py examples sounds

All files: 48 kHz, 16-bit mono, 50 ms of silence before and after the sound.
None of them has been listened to (rendered at night); they were checked numerically
only (report, section 6).

**Timbre.** Alert files are a band-limited square wave (odd harmonics at 1/n). The real
sounder's timbre is not reproduced: the microphone recordings give the harmonics only
through the room. Pitches, warble and timing are the model's.

**Level.** Alert files: full-volume codes peak at 0.42 of full scale, quiet forms are
10 dB lower (measured: 9 to 13 dB). Tone and DTMF files: 250 mV on the audio pair = full
scale, so levels between those files are the measured ones.

"matched" = the code or tone has a recording and the file was compared with it
(report, section 6). "PREDICTION" = no recording exists; the file is what the model says.

## Alert words (set ringer)

M = 757.58 Hz, H = 1077.59 Hz, L = 538.79 Hz. "warbled" = the tone switched fully on
and off, half and half, every 50.160 ms (M) or 50.112 ms (H, L). Times from the start
of the figure.

| File | Code | Status | What is in it |
|---|---|---|---|
| `alert_8F_matched.wav` | 8F | matched | M warbled 1203.8 ms (24 periods; the last off-half is silent, so 1178.8 ms sound) |
| `alert_8F_matched_three-rings-5.125s.wav` | 8F | matched | the same three times, 5.125 s apart (the control unit's repeat) |
| `alert_8F_matched_timbre-beep-take2.wav` | 8F | matched (pitch, timing); timbre = one microphone position | as 8F with `--timbre beep-take2`: harmonics 3, 5, 7, 9 at -15.0, -28.7, -22.3, -35.0 dB (the steady beep of take 2). Room and position are in those figures |
| `alert_8B_matched.wav` | 8B | matched | the 8F figure, 10 dB lower |
| `alert_2F_matched.wav` | 2F | matched | M warbled 601.9 ms, H 200.4 ms, L 400.9 ms |
| `alert_97_matched.wav` | 97 | matched | M warbled 200.6 ms, silence to 601.9 ms, M warbled 601.9 ms |
| `alert_93_matched.wav` | 93 | matched | the 97 figure, 10 dB lower |
| `alert_37_matched.wav` | 37 | matched | M warbled 200.6 ms, silence to 601.9 ms, H 200.4 ms, L 400.9 ms |
| `alert_83_matched.wav` | 83 | matched | silence 601.9 ms, M warbled 601.9 ms, 10 dB lower |
| `alert_03_matched.wav` `23` `43` `63` `A3` `C3` `E3` | 03 ... E3 | matched | silence 601.9 ms, then three warbled slots of 200.4 ms: L L L, H L L, L H L, H H L, H L H, L H H, H H H; 10 dB lower |
| `alert_96_matched.wav` | 96 | matched | M warbled 200.6 ms (four periods) |
| `alert_92_matched.wav` | 92 | matched | the 96 figure, 10 dB lower |
| `alert_0E_matched.wav` | 0E | matched | steady M, 587 ms |
| `alert_0A_matched.wav` | 0A | matched | the 0E beep, 10 dB lower (measured 12 to 13 dB) |
| `alert_05_matched.wav` | 05 | matched (pitch); length is the key press | steady M, 1.0 s chosen (the real one lasts until the stop word) |
| `alert_01_matched.wav` | 01 | matched (pitch) | as 05, 10 dB lower (measured 12.6 dB) |
| `alert_D6_PREDICTION.wav` | D6 | **prediction** | L warbled 200.4 ms. Rests on A-1 plus the assumption that the SHORT envelope uses the patent's STEADY pitch table |
| `alert_BE_PREDICTION.wav` | BE | **prediction** | 100.3 ms tone, 100.3 ms silence, 100.3 ms tone, warbled. **The pitch is a placeholder (M)**: the patent calls it "special" and gives no figure |
| `alert_1F_PREDICTION.wav` | 1F | **prediction** | the patent's "priority" prefix (100 ms M, gap, 100 ms M, silence to 601.9 ms), then L L L. Never seen on the wire |
| `alert_0D_PREDICTION.wav` | 0D | **prediction** | STEADY, full volume, steady M, 1.0 s. Never seen on the wire |
| `alert_85_PREDICTION.wav` | 85 | **prediction** | STEADY with the modulation bit: M warbled, 1.0 s. Never seen on the wire |

Any other code: `.venv/bin/python tools/synth_sounds.py alert XX -o FILE.wav`
(`describe XX` prints the decode without writing a file).

## Control-unit tones (audio pair, pins 4-5)

Square wave of 3906.434 Hz / n through a one-pole low-pass at 1.84 kHz, fundamental at
the measured level. Cadence unit 0.26298 s.

| File | Status | What is in it |
|---|---|---|
| `tone_dial_matched.wav` | matched | 355.13 Hz (n = 11), 91.5 mV, 3 s steady |
| `tone_ringback_matched.wav` | matched | 434.05 Hz (n = 9), 93 mV, 1.052 s on per 4.208 s, three periods |
| `tone_busy_matched.wav` | matched | 488.30 Hz (n = 8), 95 mV, 0.526 s on, 0.526 s off, four periods |
| `tone_error_matched.wav` | matched (one recording) | 434.05 and 651.07 Hz alternating every 0.263 s, 93.5 and 92 mV, 3.2 s |
| `tone_beep_matched.wav` | matched | announce beep 651.07 Hz (n = 6), 67.4 mV, 0.320 s |

## DTMF

Sine pairs, clock / divider (rows 115, 104, 94, 85; columns 66, 60, 54), levels of
line C.

| File | Status | What is in it |
|---|---|---|
| `dtmf_123456789star0hash_lineC_matched.wav` | matched | all twelve keys with line C's clock (80 204 Hz), 200 ms on, 100 ms off |
| `dtmf_5_lineA_matched.wav` | matched | key 5 with line A's clock (79 928 Hz): 768.54 + 1332.13 Hz, 500 ms |
| `dtmf_stored-number-timing_1234567_lineC.wav` | matched (timing of stored digits); the digits are arbitrary | 65 ms on, 40 ms off |

# Lab log 2026-12-06g: night, 2026-12-06 23:29 to 2026-12-07 00:04 (ring choice 1 on the wire, takes 9 to 15, hardware evaluations)

- Covers: 2026-12-06 23:29 to 2026-12-07 00:04. Takes 9, 9b, 10 and 10b (personalized ring
  1: alert codes 23, 2F, 37), take 11 (DTMF key 5 on four lines; intercom error tone),
  take 12 (busy tone from a Do Not Disturb set), takes 13 to 15 (Outside Auto Dial with
  pause and stop). Two research-agent reports without a time stand between the takes:
  "ESP32-C3-DevKitM-1 v1.0 evaluation" and "hardware options for the emulators"; they are
  documentation, not bench facts. The entries from take 10 on were written during or after
  the audits of 2026-12-06, whose NOTES.md line numbers hold up to old L3383 only.
- Split from NOTES.md lines 3290-3545 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 3251 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- 23:29 (take 9): the file name says "with-data-pair"; there is no data file. The odd
  first ring is explained at 23:33 (line 12 ringing at the same moment). The two-halves
  reading [I] is confirmed on the wire at 23:33 and extended to type 17 at 23:43 / 23:44.
- 23:43 (take 10): the microphone file `2026-12-06_234331` is silent (microphone muted).
  Take 10b has both files.
- 23:52 (take 12), "matches the 22:0x tone captures": the announce beep on the caller's
  pair was measured at 21:28 (`2026-12-06_212819`, in `2026-12-06e`); the captures of
  22:01 to 22:09 are DTMF. The label "with-dnd-on" holds for the second call only, as the
  entry says.
- 23:56 (take 13), what the two presses after Stop did: take 14 (00:00) has no second
  press in the status words; take 15 (00:04) shows that a second press about 0.9 s after
  the Stop sends the remaining digits and the call completes. Why the line was released in
  take 13 stays open.
- 00:00 (take 14): the file name says "press-once-after-stop"; no such press is in the
  capture. On "93=1 with an Auto Dial start was not in the 21:06 capture" [?]: the same
  93=1 is in `2026-12-06a` 02:26 (Outside Auto Dial on hook), where 93 is the set's own
  busy lamp; button 54 had been reprogrammed at `2026-12-06e` 21:04, and the control unit
  was without power again before `2026-12-06e` 22:01 and before `2026-12-06f` 22:40. [I,
  the index author's reading on 2026-12-07; not tested on the bench.]

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L3290-3545, unchanged -->
### 2026-12-06 23:29 take 9: outside ring with personalized ring 1 (mic only) [M]

Mic `2026-12-06_232905_mic-laptop_take9-with-data-pair_line10-bis34d_hold-click_choose-ring-1_outside-ring-x3.wav`.
**No data-pair file**: the AD3 was not connected ("No connected device found"), so ring
numbers below are read from the sound, not from the wire. New tool `tools/mic_slots.py`
prints the strongest band (L 480-620, M 690-800, H 1020-1160 Hz) per 50 ms step.
- Program mode: one reminder MMM (ring 4) at 6.80 s, then after the Speaker presses
  reminders at 10.50, 11.95, 17.05 s reading **HHHH LLLLLLLL = H L L = ring 1** (five
  presses from 4: 5, 6, 7, 0, 1, as planned).
- **Outside ring (8F) in ring 1**, five rings at 26.70, 31.85, 37.00, 42.15, 47.25 s,
  1.25-1.30 s each: **about 0.60 s of the mid tone M, then 0.20 s H, then about 0.45 s
  L.** (The first ring reads M again in its last part; unexplained, possibly line 12
  ringing at the same moment in ring 4.)
- Reading [I]: the long ring is two halves of 0.6 s: a first half that is always the mid
  tone (about 740 Hz), and a second half that is the three personalized slots. With
  ring 4 both halves are M, which is why the default ring sounded like one 1.2 s
  warble. This lines up with the other figures measured tonight: the reminder (type 03)
  is "nothing for 0.6 s, then the second half"; the transfer ring (type 17) is "0.2 s,
  silence to 0.6 s, then the second half". So the type bits seem to select what
  happens in the first 0.6 s (full / first 0.2 s only / nothing) and the PPP bits fill
  the second 0.6 s. To confirm on the wire with a data capture, and for 97 in ring 1.

### 2026-12-06 ESP32-C3-DevKitM-1 v1.0 evaluation (research agent; documentation, not bench facts)

Chris asked for an evaluation of the board he has. Agent's conclusions (sources: ESP32-C3
datasheet v2.5, board schematic V1.0, ESP-IDF v5.3 docs; items it marked unverified
stay unverified):
- Board: ESP32-C3-MINI-1, one RISC-V core 160 MHz, 4 MB flash; micro-USB goes to a
  CP2102N on GPIO20/21 (native USB not wired on v1.0); RGB LED on GPIO8, Boot on GPIO9.
  15 header GPIOs, 8 free without caveats (0, 1, 3, 4, 5, 6, 7, 10), 10 with 18/19.
  RMT 2 TX + 2 RX, LEDC 6 channels, 1 I2S, 1 general SPI, ADC1 on GPIO0-4, **no DAC**.
- Line protocol: RMT can send the 24-bit NRZ frame bit-exact and decode a received one
  from run lengths, but RMT's end-of-frame signal comes too late to time the 90 us
  reply; a fake set would time its reply from the first edge of the control frame
  (edge ISR + 600 us + 90 us) and pre-encode the status word. UART unusable (no
  start/stop bits). SPI needs oversampling. No documented interrupt-latency bound,
  worse with Wi-Fi on.
- Line interface (suggestions): fail-safe RS-485-type receiver or comparator; the driver
  levels (3.15 / 1.5 V around 2.3 V, with a high-impedance state) do not match a 3.3 V
  RS-485 driver; an analog switch between two buffered rails with inhibit as high-Z is
  closer. 3 GPIOs per port.
- Tones: LEDC or sigma-delta PWM + RC filter for rings and square-wave tones; I2S DAC
  for DTMF or voice.
- Verdict: **fake set: workable with the radio off, unproven with Wi-Fi on; fits the
  pins only with LED/key expanders. Mini control unit: marginal (one hardware-timed
  port, more only by external multiplexing).** For exact timing the agent prefers an
  RP2040/RP2350 (one PIO state machine per port), or an ESP32-S3 if staying with
  ESP-IDF. Main risk named: the real units' tolerance for reply delay and levels is
  unmeasured.

### 2026-12-06 23:33 take 9b: outside ring in ring 1, mic + data pair: confirmed on the wire [M]

Data `2026-12-06_233356_take9b-with-mic_line10-bis34d-alone_hold-click_reminder-x2_outside-ring-x3_ring-choice-1`,
mic `..._mic-laptop_take9b-with-data-pair_...wav`. Line 12 unplugged. (Hold marker fell
before the data capture began; clocks aligned by the ring words: mic = data + 4.40 s.)
- Program reminder words: **0x0023** at 2.774 and 7.898 s (PPP = 1, type 03). Sound:
  H for 0.2 s then L for 0.45 s, starting 0.6 s after the word.
- Outside ring words: **0x002F** at 22.298, 27.398, 32.522 s (5.100-5.124 s apart):
  **PPP = 1, type 0F. So the outside ring does carry the station's ring choice**
  (PROTOCOL.md had this as expected but not captured).
- Sound of 2F, three times identical: **M 0.60 s, H 0.20 s, L 0.45 s** (1.25-1.30 s).
  The odd first ring at 23:29 does not recur with line 12 unplugged, so that was line
  12's own ring overlapping.
- This confirms the two-halves structure: first 0.6 s fixed mid tone, second 0.6 s the
  personalized slots.

### 2026-12-06 hardware options for the emulators (research agent follow-up; documentation, not bench facts)

Chris: long-term the mini Merlin is to be a custom PCB made and assembled by an online
PCB service; he asked "do we need a Pico?" and for out-of-the-box options. Agent's answer
(prices and part status as it found them; items it marked from memory are unverified):
- **Fake set: no Pico needed to start**; the owned ESP32-C3-DevKitM-1 v1.0 will do with
  the radio off. Zero-risk first step: listen only (decode polls, track lamps) beside a
  real set. Reply timing rests on interrupt latency, and the 410's tolerance for a late
  reply is unmeasured.
- **Mini control unit: a Pico-class board is the right buy** (RP2040 8 PIO state
  machines, RP2350 12, about one port each, timing in hardware; the C3 does one port).
- Ranked: 1. Raspberry Pi Pico 2 W or Pico W (PIO examples in pico-examples; RP2040 is
  JLCPCB part C2040, an Extended part; hardware design guide published); 2. plain Pico;
  3. RP2040 for the lines + an ESP32 module for Wi-Fi/VoIP (module brings antenna and
  certification; two firmwares); 4. ESP32-S3-DevKitC-1 (4+4 RMT channels, same driver
  as the C3, timing still interrupt-bound); 5. the owned C3.
- No ready-made breakout fits the line levels. Simplest breadboard circuit suggested:
  two buffered reference rails (3.15 V, 1.5 V; dual op-amp), a 74HC4053 analog switch
  (select = TX data, inhibit = high-impedance), a comparator or RS-485 receiver for RX
  with about 1 k series resistors. 3 GPIOs. To be checked on the scope.
- Around it: PWM + RC + small amp (or I2S amp) for rings and tones; for a control unit
  an isolated 48 V supply with positive to ground, fused per port, analog switches or a
  crosspoint for audio; HT16K33 or shift registers for lamps and keys.
- Measure before a PCB: reply-delay window and poll-period tolerance; level and
  common-mode tolerance and who supplies the idle bias; CRC-error behaviour; set supply
  current; audio pair bias, impedance and levels; what a set needs from a control unit
  (fillers, phase bit, scan, start-up).

### 2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M]

Line 10 (BIS-34D) still on personalized ring 1; line 12 (BIS-10, ring 4) answered an
outside call on line A and transferred it to 10 (Transfer, 1 0, hang up).
Take 10 `2026-12-06_234331_take10-with-mic_...`: the laptop microphone was muted (mic
file silent); the data-pair file is good. Take 10b `2026-12-06_234457_take10b-with-mic_...`
with mic `..._mic-laptop_take10b-with-data-pair_...wav`: both good. Mic = data + 2.81 s.
- Both takes: outside ring word **2F** (once, before line 12 answered), then transfer
  ring word **0x0037** three times, 5.124-5.175 s apart (10: 16.771, 21.896, 27.021;
  10b: 14.143, 19.267, 24.442). **So type 17 also carries the station's ring choice**
  (PPP = 1), as type 0F and 03 do.
- Sound of 37, three times alike: **M for 0.30-0.35 s, silence to +0.60 s, then H 0.2 s
  and L 0.5 s** (ends about +1.3 s). The second half is the same H L L as the reminder
  and the outside ring in ring 1; the first burst stays the mid tone. Confirms the
  scheme: type picks the first 0.6 s (0F full mid tone, 17 a short mid burst, 03
  nothing), PPP fills the second 0.6 s.
- The first burst measures 0.30-0.35 s here against 0.22 s for 97 earlier tonight;
  50 ms steps and room echo make this coarse, not a finding.
- The outside ring in 10b (mic 11.85 s) reads M, H, then M again: line 12 was ringing
  at the same moment in ring 4 and covers line 10's low slots, the same overlap as in
  the 23:29 take.
- End of 10b: one corrupt poll at 59.39 s (capture end), ignore.

### 2026-12-06 23:48 take 11: DTMF key 5 on lines A, B, C, D in one recording (pins 4-5) [M / M1]

`2026-12-06_234806_line10-bis34d_pins4-5_take11_dtmf-key-5-on-lines-a-b-c-d` (.wav/.npz/.png),
line 10 (BIS-34D) handset, probes on pins 4 and 5. `tools/dtmf_bursts.py`:

| Burst | Line (by order pressed) | Length | Low | High | vs line C |
|---|---|---|---|---|---|
| 8.54 s | A (live) | 0.61 s | 768.5 Hz | 1332.1 Hz | -0.36 % / -0.37 % |
| 15.43 s | B (live) | 0.90 s | 768.9 Hz | 1332.5 Hz | -0.31 % / -0.34 % |
| 22.30 s | C (dead) | 1.01 s | 771.3 Hz | 1337.1 Hz | reference |
| 28.08 s | D (dead) | 1.01 s | 769.2 Hz | 1333.4 Hz | -0.27 % / -0.28 % |

- A and C repeat the earlier figures to 0.1-0.2 Hz (A 768.5 + 1332.1, C 771.3 + 1336.9
  at 22:04), so the measurement repeats and the differences between lines are real. [M]
- B and D are each one burst. [M1] In each line the low and high tone are off by the
  same fraction, which is what one oscillator per line with its own tolerance would
  give; live or dead line does not decide it (D is dead and is not C's pitch). [I]
  Nominal key 5 is 770 + 1336 Hz; all four are within 0.3 %.
- Each lift first gave 0.5-1.5 s of the gateway's 350 + 440 Hz dial tone (the set
  selects line A on lifting) until the line button was pressed; on C and D it then went
  silent before the digit.
- Level: low about 41 mV, high about 58 mV on every line.
- After the four digits (33-37 s) the recording holds something outside the plan: 356 Hz
  intercom dial tone, then 434 Hz + harmonics for about 2 s, and another lift with
  outside dial tone at 37 s. Not analysed; what Chris did there is not recorded.

### 2026-12-06 23:48 (same take 11) new tone: intercom error tone, two tones alternating [M1]

Chris (told afterwards): at the end of take 11 he pressed Intercom, then 5, and "intercom
gave an error tone we might not have heard before". In the recording (pins 4-5):
- 33.2-34.0 s: intercom dial tone 355 Hz (0.8 s).
- 34.000-36.005 s (until he hung up): **434 Hz and 651 Hz alternating with no gap,
  0.26 s each** (434 for 0.245-0.265 s, 651 for 0.260 s; four full cycles of 0.525 s
  seen). Precise: 433.3 and 650.1 Hz over a 2 s window that mixes both, so read them as
  the known 434.1 and 651.1 Hz tones (the ringing-tone pitch and the announce-beep
  pitch, divisors 9 and 6 of 3906.25 Hz [I]). Level about 84 mV (434) and 91 mV (651)
  peak fundamental, 68-70 mV rms, same as the other 410 tones; each a filtered square
  wave (3rd harmonics 1302 and 1953 Hz).
- The tone began at once on the single digit 5 (no second digit waited for): 5 is not
  the first digit of any intercom number on a 410 (10-19) or of 6 (pickup) / 7 (page) /
  8 (signal?) [the list of valid first digits is from the manuals, not tested here].
- Timing against the busy tone (0.525 s on, 0.52 s off): each tone here lasts half a
  busy burst, so the error tone switches at twice the busy tone's rate. [I: same timer]
- This is the 410's intercom "error" (reorder) tone. One recording. The data pair was
  not captured (probes on 4-5), so which control words accompany it is unknown.

### 2026-12-06 23:52 take 12: intercom call to a Do Not Disturb set, busy tone (pins 4-5) [M1]

`2026-12-06_235254_line10-bis34d_pins4-5_take12_intercom-to-12-with-dnd-on_busy-tone`.
Before it Chris programmed `*71` on a button of line 12 (BIS-10) and switched it on
(User's Guide p. 11, p. 15). Caller: line 10 (BIS-34D) handset.
- **First call in the take (3.47 s): not busy.** Intercom dial tone 355 Hz for 0.64 s,
  0.81 s silence, then the **651 Hz announce beep (0.33 s)** at 4.92 s and an open, quiet
  path for 7.6 s until hang-up. That is a voice-announced call going through: Chris
  (afterwards) had forgotten to switch Do Not Disturb on at line 12 for this call, and
  switched it on before the second. So the take holds both cases, off and on.
- **Second call (13.32 s): busy.** Dial tone 2.80 s, 0.16 s silence, then **488 Hz,
  0.51-0.54 s on / 0.51 s off**, four bursts until hang-up. Same pitch and timing as
  the busy tone from the empty jack 15 (488.3 Hz, 0.525 on / 0.52 off). So a Do Not
  Disturb set gives the caller the ordinary busy tone. [M1]
- The announce beep on the caller's pair 4-5 in the first call matches the 22:0x tone
  captures (the caller hears the beep too).

### 2026-12-06 23:56 take 13: Outside Auto Dial with pause and stop, second press (pins 4-5) [M1]

`2026-12-06_235655_line10-bis34d_pins4-5_take13_outside-auto-dial-with-pause-and-stop_second-press-after-stop`.
Chris gave his own phone number as a test target for this (permission for ring tests,
2026-12-06). Button (6th up, left column of line 10, BIS-34D) programmed `*90` + three
digits, Hold (pause), three digits, Drop (stop), four digits (User's Guide p. 13).
Probes on pins 4-5, so key presses are not in this take; times of presses are inferred.
- 10.16 s line seized (click), outside dial tone. 13.47 s, 3.3 s after seizing: first
  three digits, **60-65 ms on, about 45 ms off (105-110 ms per digit)**.
- **Pause: 1.65 s** from the end of digit 3 (13.745) to the start of digit 4 (15.395)
  (manual: 1.5 s). Then digits 4-6, same timing. Then nothing: the **Stop** held.
- 19.67 s: a click and the pair goes quiet for 0.75 s; 20.50 s: a new seizure click and
  **dial tone again** for 6 s. So the line was released and taken again: the first six
  digits were thrown away by the gateway.
- 26.675 s: **the last four digits are sent** (4 0 7 2 decoded: 772+1211, 941+1333,
  850+1211, 695+1332), on the fresh dial tone. So the stored digits after Stop do go
  out on a later press, but here on a new call, so no call was placed. Chris: "didn't
  work, maybe stop killed the line?"
- 31.05 s click, 31.86-33.6 s short seizure, then idle.
- Open: what was pressed at 19.67 s and 26.67 s. If 19.67 s was the second press of the
  Auto Dial button, then on hook a press after Stop drops and re-takes the line (as a
  fresh Auto Dial would) and the continuation needs a different action; if it was
  something else, the continuation at 26.67 s is the real resume. Needs the same test
  on the data pair (key codes) to tell. [?]

- Chris (afterwards, on take 13): "I pressed it twice btw after it had hung up". So he
  pressed the Auto Dial button twice after the Stop. The pair shows the line up and
  silent from 15.7 to 19.67 s (after the digits a dialled line has no dial tone, which
  may be what sounded like "hung up" [I]); the two presses then fit 19.67 s (line
  released 0.75 s and re-taken, dial tone, no digits) and 26.67 s (last four digits).
  Whether the 410 released the line by itself at 19.67 s or the first press did it
  cannot be told from this pair. To redo on the data pair with one press only.

### 2026-12-07 00:00 take 14: programming the pause/stop Auto Dial, then one press (data pair) [M]

`2026-12-07_000014_line10-bis34d_take14_program-auto-dial-pause-stop_press-once_wait_press-once-after-stop`,
90 s, line 10 (BIS-34D), probes on pins 1-2. The filename's "press once after stop" did
not happen (below).
- Programming, T/P already at P at the start (status 0443): keys 65 (the button, 6th up
  left column) at 3.66 s, then 4B 5A 53 (`*90`), 51 48 58 (5 1 3), **63 (Hold = pause)**,
  51 53 50 (5 0 2), **6B (Drop = stop)**, 49 53 4A 50 (4 0 7 2), T/P to centre at
  18.03 s. Fifteen keys, all as instructed; no control word during them (program lamps
  only). New dial-pad codes confirmed by position in a known number: 3 = 58, 4 = 49,
  7 = 4A.
- 21.354 s: button 65 pressed on hook: 18=4, 8E=1, **93=1**, 83=3 within 275 ms (line A
  taken, speaker on). 93=1 with an Auto Dial start was not in the 21:06 capture (18=4,
  8E=1, 83=3 only); 93 is the lamp of button 54. [?]
- 21.45-36.50 s: **no key at all.** No second press of 65 is in the status words.
- 36.503 s: T/P to P (0443): 18=5, 8E=0, 93=0, program lamps: the call was ended by the
  switch. 38.6 s back to centre; 83=8 then A; Line A (68) pressed at 40.0 s; off hook
  40.48-41.23 s; idle.
- Chris: "same didn't work". From the wire the second press never reached the set's
  status word in this take, so the after-Stop question is still open. To ask Chris what
  he did between 21 and 36 s.

### 2026-12-07 00:04 take 15: second press after Stop sends the rest; call completes (pins 4-5) [M1]

`2026-12-07_000407_line10-bis34d_pins4-5_take15_outside-auto-dial-pause-stop_one-press_then-one-press-after-stop`.
Between takes 14 and 15 Chris tried it unrecorded and reported that pressing the button
a second time "did it" (he had not realised a second press was needed; take 14 has
only one). Same stored number as take 14, line 10 (BIS-34D) on hook, speaker.
- 1.98 s line A seized, dial tone. 5.290 s (3.3 s after seizing, as in take 13): digits
  1-3, 60-70 ms on, 42-45 ms off.
- Pause 1.65 s (5.565 -> 7.215 s), digits 4-6 (7.215-7.487 s), then the Stop.
- **8.353 s a small click on the pair, 8.450 s digits 7-10** (4 0 7 2: 771+1213,
  942+1333, 850+1211, 696+1333; first 92 ms, the rest 58-63 ms). So the second press
  came about 0.9 s after digit 6 and the **remaining digits start about 0.1 s after
  it** (if the click is the press; the key itself is not on this pair [I]).
- The line stayed up throughout: no release, no new dial tone. The release and re-take
  at 19.67 s in take 13 therefore was not caused by a press after Stop as such; take 13
  had a 4 s wait first. Whether the 410 gives up a stopped Auto Dial after about 4 s,
  or that first press did something else, is open. [?]
- 9.4-13.3 s and 16.5 s on: far-end audio (ringing tone, then speech-like sound from
  21.6 s): the call went through to Chris's phone.
- Pause 1.65 s measured three times now (takes 13, 15); manual says 1.5 s. [M]


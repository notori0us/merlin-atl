# Merlin ATL wire protocol

The link between a classic AT&T Merlin control unit and its voice terminals ("sets"):
pins, levels, frames and the meaning of every control and status word. State:
2026-12-07, checked against all 124 decoded captures. This file is the authority for
the wire. What the control unit does feature by feature is in `BEHAVIOUR.md` (sections
A-H as in `SCENARIOS.md`), sounds in `SOUNDS.md`, open questions in `OPEN.md`, emulator
design in `DESIGN.md`, the bench in `BENCH.md`.

**The protocol in one paragraph.** The set is a dumb terminal. Every 25 ms the control
unit sends it one 16-bit word and the set answers with one 16-bit word saying which
switches and which key are down right now. The control unit decides what that means
and answers with commands: set this lamp, play this alert, switch the loudspeaker.
Lamps are resent in a continuous scan, so a set that missed a word is right again
within 2.2 s. Speech, tones and DTMF are analog on two other pairs and are made or
switched in the control unit. The set keeps no state that matters.

Contents: 1 conventions, 2 physical layer, 3 link layer, 4 control word, 5 status word.

## 1. Conventions

- **Tags:** [M] measured (capture or date given), [M1] measured once, [I] inference,
  [D] manual or patent, not checked here, [?] unknown.
- **Citations:** captures by timestamp id, e.g. `2026-12-06_190225` (see
  `captures/INDEX.md`); the dated log by day and time (see `notes/INDEX.md`).
- **Bits:** pin 2 higher than pin 1 = 0, pin 1 higher = 1; first bit sent = most
  significant. The CRC cannot rule out the inverted reading, but this one reproduces
  the 1990 patents' example frame (0x0005, check 0x14) [M + D].
- **Notation:** `83=3` = control word with address 83, value 3. `alert 97` = control
  word 0x0097 (0x1097 with the phase bit; captures print the phase bit, so `108f` and
  `008f` are the same command).
- **Old forms** in the log, in capture names and in `SCENARIOS.md`: alert words were
  first read as address + value. `08=F` or `08F` = alert 8F, `08=3` or `083` = alert
  83, `08B` = alert 8B, `09=7` or `097` = alert 97, `09=2` = alert 92, `0B=E` = alert
  BE, `00=5` or `005` = alert 05, `001` or "address 01" = alert 01, `00=0` or `000` =
  the word 0x0000.
- **Sets:** line 10 (BIS-34D, the attendant position), line 11 (10-button), line 12
  (BIS-10); a classic 34-button set has also been on the tap. All four models speak
  the same protocol [M].

## 2. Physical layer

**Rule:** four pairs on an 8-position jack: a three-level differential data pair, a
48 V supply pair, and two floating audio pairs.

| Pins | Role | Carries | Tag |
|---|---|---|---|
| 1, 2 | Data pair | the polled 40 kb/s link, both directions | [M] |
| 3 | -48 V | set power (2.3). Never connect a signal lead here | [M] DMM, 2026-12-04 and 2026-12-07, jack 10 |
| 6 | Ground | supply return and reference of the data pair | [M] |
| 4, 5 | Conversation pair | one 2-wire both-way speech circuit, live only while this set is on a call (handset or speakerphone): far party, own microphone, dial tone, the 410's tones to a caller, DTMF. Never ring or alert sounds | [M] |
| 7, 8 | Paging pair | audio the control unit sends to the loudspeaker unasked: announce beep and voice of a voice-announced intercom call, group pages; and the hands-free reply while the set's Microphone button is on. Silent during a speakerphone call on an outside line | [M1] per case |

### 2.1 Data pair

Three states: driven one way, driven the other way, idle (both wires equal). Plain
NRZ, one level per bit cell.

| Quantity | Measured | US 4,454,383 [D] |
|---|---|---|
| Idle level against pin 6 | no set: 1.66-1.76 V through the scope, 1.83-1.85 V on a meter (the scope loads the 410's weak bias) [M]; with a set 2.35 V on both (the set raises it) [M] | about 2.4 V |
| Driven levels | control unit 3.05 / 1.6 V (3.2 / 1.45 V into an empty jack); set 3.15 / 1.55 V [M1] | 3.1 / 1.7 V: current source and sink per wire, clamped through two diodes to a 2.4 V rail; about 22 mA in a transition |
| Bit time | 25 us (40 kb/s) [M] | 40 kb/s |
| Frame | 24 bits, 600-603 us [M] | 0.6 ms |
| Gap before the reply | 80 to 105 us in every unflagged reply [M]; 115 to 170 us in five of the seven replies with a top bit (3.4) | 75 us (three bit times) |
| Poll period | 25.00 ms [M] | about 25.3 ms |
| Back to idle after a frame | about 50 us [M1] | - |
| Receiver | control unit: not measured [?]. Set, levels at the tap: control frames whose weakest bit cell was 0.65 to 0.79 V were answered normally (15 frames), among them two in which all 24 cells were under 1.0 V (0.79-0.87 V in `2026-12-06_203952`, 0.69-0.98 V in `212132`) [M]; two whose first cells were at 0.24 and 0.44 V drew status bits 15 and 14 [M1 for that lower bound; census, 3.4]; nothing seen between 0.56 and 0.65 V | logic beyond +/-1.2 V differential, quiescent within +/-0.5 V |
| Termination | set, unplugged, pins 1-2: 299 to 307 ohm on three models [M]. Control unit, unpowered: an unstable 400-734 ohm [M] | 300 ohm at each end |

A plug-in (`2026-12-06_190225`, 6.75 s) and an unplug (`2026-12-05_134154`, 125.40 s)
each held both data pins near -5 V for 50 to 70 ms, polls riding on top (extremes
-7.7 V and +4.9 V on pin 2, single samples; edges within one 2.5 us sample, so the
true peaks may be higher) [M1 each]. Five other plug and unplug events stayed within
0.6 to 3.3 V. One re-cabling with the tap off the control unit reached +10.8 V on
both pins (`2026-12-06_023736`, header only) [M1].

### 2.2 Audio pairs

- Both float against the power pair (0 V on a DMM with no set; transformer coupling
  [I]). DC levels read through the scope are set by the scope inputs and are not
  absolute (4-5: 2.45-2.71 V; 7-8: 0.28 or 2.3 V) [M]. Who supplies the bias: [?].
- The steps are real: both wires of 4-5 rise about 0.6 V for as long as the set is on
  a call; both wires of 7-8 rise about 0.2 V for the length of an announcement [M].
- Levels on 4-5 [M]: speech 10-70 mV rms (peaks 0.3 V), hold music 24-71 mV rms, the
  410's tones 67-98 mV peak, DTMF about 40 + 57 mV peak, line dial tone 186 mV peak
  per tone. Off-hook thump 0.4 V rms for 0.2 s; answer transients to +/-2 V.
- Levels on 7-8 [M1]: beep 125 mV peak to peak, announcement to 0.6 V peak to peak,
  hands-free reply 20-70 mV rms (1 mV with the Microphone button off). With both ends
  talking only 0.2-0.4 s bursts passed (voice-switched [?]).
- By meter and resistor, BIS-34D on jack 10, 2026-12-08 (`notes/2026-12-08a`) [M1]: no
  DC across either pair, idle or on a call (4 mV at most); against pin 6 both sit at
  2.3 to 2.4 V, a level that wanders by 0.1 V, and the set supplies it (0 V on the jack
  until the set is plugged in). At 350 and 440 Hz the conversation pair looks like 180
  to 200 ohm into the 410 (outside call) and 720 to 750 ohm into the set (handset up);
  magnitudes only, no phase, nothing above 440 Hz. Unplugged BIS-34D at DC: 4-5 about
  940 ohm, 7-8 about 221 kohm, the same both ways and with the handset up or down.
- Unpowered resistances into the 410 [M, DMM]: 3-6 1.7 kohm, 4-5 62 ohm, 7-8 55 ohm,
  pin 1 to pins 3 and 6 6.7 Mohm, pin 1 to the audio pairs open.

### 2.3 Power and the unplugged set [`notes/2026-12-07c`]

- BIS-34D on jack 10, a 5.15 ohm sense resistor in pin 3, current and the voltage on
  the set's side of the resistor read in the same pass [M: two passes for the
  current, within 3 %]:

  | State | Current | Pins 3-6 at the set |
  |---|---|---|
  | no set | 0 | -48.19 V (-48.31 V an hour earlier) |
  | idle, on hook | 22.1 mA | -47.32 V |
  | handset off hook | 26.2 mA | -47.22 V |
  | speakerphone on | 31.2 mA | -47.06 V |
  | program mode (lamps flashing) | 26 to 34 mA | -47.18 to -46.92 V |
  | self-test at T | 66 to 70 mA | -46.06 to -45.97 V |

- About 1.0 W idle, 3.1 W in self-test. Speaker and ringer volume change the load:
  the BIS-34D's speakerphone row is near minimum volume (-46.76 V at maximum against
  -47.06 V), so its true peak is not yet measured [?].
- The other models, same hookup, currents and voltages from two separate passes [M1]:

  | State | 10-button | BIS-10 |
  |---|---|---|
  | idle, on hook | 15.0 mA, -47.57 V | 15.6 mA, -47.62 V |
  | handset off hook | 16.5 mA, -47.54 V | 18.7 mA, -47.48 V |
  | speaker on, minimum to maximum volume | 19 to 28 mA, -47.45 to -47.18 V | 23 to 37 mA, -47.32 to -46.88 V |
  | self-test at T | 30 to 33 mA, -47.18 to -47.05 V | 30 to 34 mA, -47.04 to -46.91 V |
- The feed: between idle and self-test the voltage falls 1.3 V for 46 mA, 29 ohm with
  the resistor, so about 23 ohm for the 410 with cords and tap (22 ohm in a pass
  without the resistor) [M]. The first 22 mA cost 0.2 to 0.4 V more than that slope
  gives, so it is not a plain resistance from zero [M1]; what is in the feed is [?].
- Unplugged set by meter, pins 1 or 2 to pin 6: 21.5 kohm (BIS-34D), 22.5 kohm
  (BIS-10), 7.9 Mohm (10-button). Pins 3-6: no plain resistance, different on each
  model (capacitor charging; 4.8 kohm after discharge on the 10-button; open on the
  BIS-10).

## 3. Link layer

**Rule:** every 25.00 ms, per port, the control unit sends a 24-bit control frame and
the set answers about 90 us later with a 24-bit status frame. A frame is 16 data bits
plus a CRC-8. No start or stop bits: the step from idle starts a frame, the bit count
ends it. A jack is polled whether or not a set is there [M].

### 3.1 Check field

CRC-8, polynomial 0x9B (x^8 + x^7 + x^4 + x^3 + x + 1), init 0xFF, final XOR 0xFF, no
reflection, over the 16 data bits, MSB first, same in both directions. No mismatch in
722,380 decoded frames [M]. Code: `crc8()` in `tools/decode_atl.py`. Vectors:

    0x0100 -> 0x58   0x1100 -> 0xA3   0x0000 -> 0x4E   0x1000 -> 0xB5   0x0005 -> 0x14
    0x0043 -> 0xB0   0x0042 -> 0x2B   0x008F -> 0xAB   0x8100 -> 0x77   0x9100 -> 0x8C

### 3.2 What the set does with a frame [D, US 4,454,383; not tested]

It samples at six times the bit rate; drops the frame if the line is quiet at bit 14
or 16, is not quiet three bit times after bit 24, or the CRC fails; and keeps its
receiver off for 10 ms after replying, so a poll less than about 11 ms after the last
one is not heard. Tolerances of either side are not measured [?].

### 3.3 Port life cycle

**Rule:** a port is in one of three states. *No set:* fillers only. *Set answering:*
attach sequence once, then the lamp scan for ever. *Set stopped answering:* the
unanswered word is repeated with bit 15 for 10-12 polls, then the port falls back to
"no set".

| Event | What the control unit sends | Tag |
|---|---|---|
| Power-on | 0x0000, pause of 0.65-0.68 s, 0x1000, fillers. A set already attached answers from the first word | [M] 4 of 5 captures |
| Power-on, no set | as above, but 0x1000 is repeated 12 times as 0x9000; then fillers; `19=0`, `18=5` once, 4.95 s after the 0x0000 | [M] `2026-12-05_133529`, `222201` |
| Power-on, set attached | fillers only until 6.45, 6.52 and 6.74 s after the 0x0000, then the attach sequence (in two of the three, `19=0`, `18=5` about 1 s earlier). T/P at P does not shorten it | [M] `2026-12-05_002832`, `2026-12-06_204241`, `204825` |
| Set first answers | within 50 ms: `80=0`, `90=0`, `A0=0`, 0x0000, selected-line lamp (`83=2`), `18=5`, `19=0`, then the scan; the first ten words back to back | [M] all four models |
| ... with T/P at P | the same, then at once the program-mode lamps and alert 83 | [M] `2026-12-06_190225` |
| ... with T/P at T | fillers only while the switch stays at T; attach sequence 50 ms after it leaves | [M] `2026-12-06_190225` |
| Set stops answering | the unanswered word again with bit 15, 12 polls (10 decoded in one capture); then the next three scan words, `19=0`, `18=5`, fillers only | [M] 3 unplugs, below |

Unplug detail, side by side [M]:

| Capture | Flagged words | Then |
|---|---|---|
| `2026-12-05_134154` (BIS-10) | 10 decoded (0x9100 x2, 0x8100 x8); the 3 poll slots before them are lost in the unplug transient | `8E=0`, `8F=0`, 0x0000, `19=0`, `18=5` |
| `2026-12-06_190225`, first | 12: the unanswered `9C=0` as 0x89C0 x8, 0x99C0 x4 | `8A=0`, `88=0`, `86=0`, `19=0`, `18=5` |
| `2026-12-06_190225`, second | 12: the unanswered filler as 0x8100 x11, 0x9100 x1 | `A8=0`, `A9=0`, `AA=0`, `19=0`, `18=5` |

Corrections to earlier readings: the old reference gave "about 3 s" from power-on to
the first lamp words; the capture it came from shows 6.45 s. It also read `8E`, `8F`,
`00` after an unplug as a fixed closing sequence; they are the next scan words. One
oddity [M1]: in `2026-12-06_204825` the pause was 1.66 s and the second word was
0x0000 again.

### 3.4 Top bits

- **Control bit 15** = "my last poll was not answered" [I from M]: the runs above.
  A flagged word is the previous address and value again with the current phase bit;
  the scan then catches up by leaving out fillers [M].
- Outside those runs, seven answered control words in four captures carry bit 15 with a
  valid CRC [M, raw-checked]: 0x8100, 0x8A80, 0x9100 twice, 0x9920, and 0xD920 twice
  (also bit 14). Each drew a status word with bit 14 (0x4043, 0x4042, 0x4143 or, with
  bit 15 too, 0xC042), seven of seven.
- Status bits 15 and 14 together (0xC043 once, `2026-12-06_023736`; 0xC042 twice,
  `2026-12-06_173954`) answered the only three control frames that were damaged on the
  wire, 50 to 75 us late in `173954` [M]. Control bit 14 followed 0xC042 both times,
  not 0xC043 [M1]. Never seen: control bit 14 alone, status bit 15 alone [M].
- Handling the bench tap makes these exchanges: moving the breadboard and scope leads
  gave 58 irregular frames and two bit-15 / bit-14 exchanges in five seconds, moving
  the cords at the set, the tap and the control unit gave none [M1:
  `2026-12-07_205933`, `notes/2026-12-07c`]. So the flags in idle captures are most likely
  the tap's doing [I].
- Before each first flagged word the control unit's own frame was weak on pin 1, and
  the set's reply to it was valid at the tap (5 of 5) [M]; why that leads to bit 15 is
  [?]. The meaning of all this is a hypothesis [I]: retransmission flags of the link
  patent, `OPEN.md` A-2. Census: `notes/analysis-2026-12-07/A-4b_flag-bit-census.md`.
- Control bit 13 and status bits 13, 12 and 9 have never been set [M].

## 4. Control word (control unit to set)

    bit  15            14   13   12      11 ........ 4    3 .. 0
         unanswered    ?    0    phase   address          value

**Rule:** address + 4-bit value. Addresses 80-AF are lamps, 18 switches the
loudspeaker, 10 is the filler, and a word with address high nibble 0 is an alert code.
Nothing else is ever sent [M].

- **Phase bit (12)** flips every 20 polls (500 ms) in every word, fillers included: a
  1 Hz square wave [M]. It is the timebase of the slow flash: the green lamp of
  values 4, 6, D and F is lit while the bit is 1 (two videos, within 30-50 ms) [M].
- **Filler** = `10=0` (0x0100 / 0x1100). At idle every other poll is a filler, so
  commands go out every 50 ms; when reacting, the control unit sends one command per
  poll and the fillers give way [M].
- **Reaction time:** 50 ms (two polls) after a change first shows in the status word,
  sometimes 25 or 75 ms [M].

### 4.1 Address map and lamp scan

| Address | Meaning | Tag |
|---|---|---|
| 00-0F | not an address: word 0x00XY is alert code XY (4.4); 0x0000 = stop / no alert | [M] |
| 10 | filler | [M] |
| 18 | loudspeaker control (4.3) | [M] |
| 19 | always 0, in every scan; no known job | [?] |
| 80, 90, A0 | value 0, once each at attach and on entering program mode, just before the lamps are resent ("clear lamp block" [I]) | [M] |
| 81-8A | lamps of the ten buttons beside the dial pad (all models) | [M] |
| 8E | Speakerphone lamp, 1 = on | [M] |
| 8F | Message lamp, 1 = lit | [M1] `2026-12-06_023736` |
| 91-9C | lamps of the first 12-button column (34-button sets) | [M] 93-9C, [I] 91, 92 |
| A1-AC | lamps of the second 12-button column | [M] A1, [I] A2-AC |

- **Scan order:** A1..AC, 91..9C, 8A 88 86 84 82 89 87 85 83 81, four empty slots,
  8E, one empty slot, 8F, 00, 18, 19, and again. 39 words in 44 slots of 50 ms: one
  pass = 2.200 s [M: 14 passes in `2026-12-06_211336`]. A change is also sent at once,
  out of order.
- The same scan goes to every model and station; a 10-button set gets the words for
  lamps it does not have [M]. Oddity [M1]: the two passes of `2026-12-06_153158` have
  a filler where the 0x0000 word belongs.
- **Lamp address rule:** within a column, addresses count up from the bottom button;
  beside the dial pad, odd = column 1, even = column 2 [M]. Button positions: table
  in 5.2. Never yet seen non-zero: 84, 91, 92, A2-AC.
- No word has ever gone to 11-17, 1A-7F, 8B-8D, 9D-9F or AD-FF, so this 410 never
  writes to the BIS-34D's display (a clock kept in the set); the display format
  cannot be learned from this control unit [M census, I].

### 4.2 Lamp values

**Rule:** the value is a code, not four bits. Red marks "mine / selected", green
shows activity. Bit 1 = red steady, added to a green pattern: 3 = 2 + 1, 6 = 2 + 4,
A = 2 + 8 [M]; C to F are a family of their own. The word is static; the set makes
the rhythms, the slow flash in step with the phase bit [M]. Looks and rates below
were measured from video on 2026-12-07 (`notes/2026-12-07c`) where tagged [V].

| Value | Red | Green | Used for | Tag |
|---|---|---|---|---|
| 0 | off | off | idle | [M] |
| 1 | off | steady | in use elsewhere; a station's busy lamp; a feature that is on; 8E, 8F; in administration: selected station, its lines, group members | [M] |
| 2 | steady | off | this set's selected line (the "red marker"); Administer; attendant: message sent to that station | [M] |
| 3 | steady | steady | selected line in use by this set; both lines of a conference; Line Request placed on a busy line; busy + message sent [M1] | [M] |
| 4 | off | slow flash, 0.5 s on / 0.5 s off [V] | a call ringing or waiting that is not the selected one; Intercom lamp when an intercom call arrives; program mode: line set to No Ring | [M] |
| 5 | off | wink (mostly on, brief blinks off) | line held or being transferred at another station | [M] |
| 6 | steady [V] | slow flash, as 4 [V] | ringing and selected: lifting the handset answers it; program mode: line set to Ring | [M] |
| 8 | off [V] | rapid flash, 100 ms period [V] (50 / 50 ms [D]) | line held by this set; Auto Dial lamp of a station calling, paging or signalling this set | [M] |
| D | on, with a blink off of 30-60 ms every 0.40 s (a wink) [V] | slow flash, as 4 [V] | program mode: line set to Delayed Ring | [M] wire, [M1] look |
| F | 0.5 s on / 0.5 s off, lit while the phase bit is 0 [V] | 0.5 s on / 0.5 s off, lit while red is dark [V] | own line with another station bridged on (3, 6, F and back) | [M] wire, [M1] look |
| 7 | ? | ? | 25-100 ms step when Hold or Transfer is pressed, always from 3: then 3 after Hold, 5 after Transfer (27 of 27). Perhaps red + wink, 2 + 5 [I]; two video frames showed both lamps lit | [M] wire, [?] look |
| A | steady [V] | rapid flash, as 8 [V] | a held line selected with the handset down, for as long as that lasts (5.5 s seen); 25 ms step when a held line joins a conference (8, A, 3) | [M] wire, [M1] look |
| 9, B, C, E | | | never sent | [?] |

- Rates from 30 frame-a-second video [M1]: slow flash 1.000 s, rapid flash 100 ms
  (on / off split not resolved), wink 0.40 s with the dark part one or two frames.
  US 4,560,837 [D] names flutter 50 / 50 ms (hold), wink 350 on / 50 off, flash
  500 / 500 ms, and a ring flash of 1.2 s on / 4 s off that this 410 does not use for
  a ringing line (it shows the 0.5 s flash). Value 5's wink is not filmed.
- In administration mode the Intercom lamp 81 shows the selected station's
  restriction (3 none, 2 no outside calls, 6 toll) and Auto Dial lamps show
  button-free state (8 ringing, 4 no ring, 1 normal) [M]. Sequences per feature:
  `BEHAVIOUR.md` B, C, F, G.

### 4.3 Address 18, loudspeaker control

**Rule:** 18 says what the loudspeaker plays; the handset path follows the hook
switch inside the set [I]. Lamp 8E follows it: 0 with 5, 1 otherwise.

| Value | Loudspeaker | Tag |
|---|---|---|
| 5 | off (idle, or handset call) | [M] |
| 4 | speakerphone: the call on pins 4-5; with the handset up as well, both play | [M] |
| 1 | voice announce: pins 7-8, with the control unit's beep, talk-back by Microphone button | [M] |
| 3 | group page: as 1 but no beep is sent | [M] |

- Speaker key (4C) toggles 5 and 4. Handset hung up with the speaker on: `18=5` then
  `18=4` 25 ms later, the call stays on the speaker. Handset lifted on a speaker call:
  the control unit sends `18=5`, `8E=0` unasked [M: `2026-12-06_181731`].
- On-hook dialling (Auto Dial button, `#60`): the control unit sends `18=4`, `8E=1`
  175-275 ms after the key [M].
- Announce or page ends, or is answered by lifting the handset: `18=5`, `8E=0`. A page
  to a set on a handset call uses the same words and the call goes on [M].
- Values 0, 2, 6-F never sent [M].

### 4.4 Alert words

    alert code = P P P T T T T T    PPP = ring choice 0-7 (default 4), TTTTT = alert type

**Rules** [M unless tagged]:

1. One word, one sound figure, starting within one poll. The set never repeats by
   itself; the control unit resends the word. Exception: 05 and 01 are a steady tone
   until the next 0x0000.
2. Timing: the control unit keeps a free-running tick of 41 polls (1.025 s). A ringing
   alert goes out on a tick: the first of a run on the next tick, the repeats on every
   fifth tick after it (5.125 s = 205 polls). The tick slips late by 1 to 3 polls now
   and then and never back, so gaps of 5.05 to 5.2 s occur (mean 5.134 s). Measurements:
   `notes/analysis-2026-12-07/A-3_timing-study.md`.
3. Every alert word is preceded one poll earlier by 0x0000 (368 of 368).
4. The type picks the figure; bit 2 of the type picks the level. Bit 2 set = full
   level, used when the set is idle; bit 2 clear = the same figure 9-13 dB quieter,
   used when the set is off hook or its speaker is busy. Pairs: 8F / 8B, 97 / 93,
   96 / 92, 0E / 0A, 05 / 01. The reminder 03 exists only in the quiet form.
5. Ring types (03, 0F, 17) carry the station's personalized ring in PPP; the control
   unit stores the choice, the set stores nothing. Beeps carry PPP 0. D6 and BE have
   fixed PPP values (D6 did not follow a changed ring choice).
6. What the figures are: `SOUNDS.md` section 1. Hypothesis only [I]: the code is the
   ring data word of US 4,477,697 bit for bit; see `OPEN.md`.

| Code (ring 4) | Type | Sent | Used for | Sound | Tag |
|---|---|---|---|---|---|
| 8F (2F in ring 1) | 0F | every 5.125 s | outside call ringing | long ring, 1.2 s | [M] |
| 8B | 0B | once | call waiting: second outside call while off hook | the same, quiet | [M] |
| 97 (37 in ring 1) | 17 | every 5.125 s | transferred call ringing; also a transfer returning to its sender | short, gap, long | [M] |
| 93 | 13 | once, 0.2-0.95 s after the announce opens | announced transfer, while the speaker carries the announcement; 97 follows when the announcer hangs up | the same, quiet | [M] |
| 83 (all eight rings seen) | 03 | every 5.125 s while T/P is at P; one extra word 75-100 ms after each Speaker press | program-mode reminder; stops in administration mode | 0.6 s ring after 0.6 s of silence, quiet | [M] |
| 96 | 16 | hold reminder: first 57.9-62.6 s after Hold, then every 62.8 s (2513 polls); otherwise once | hold reminder (set on hook); Line Request: line now free; sender of a transfer when Transfer Return is off | short ring, 0.2 s | [M] |
| 92 | 12 | once (58.8 s after Hold) | hold reminder, set off hook | the same, quiet | [M1] |
| D6 | 16, PPP 6 | once per refused key, 75 ms after it | administration refusal | short low ring: 0.21 s, about 535 Hz, warbled | [M] |
| BE | 1E, PPP 5 | once | System Reset confirmation | two beeps (Chris), not recorded | [M1] |
| 0E | 0E | every 5.125 s | intercom call to a set with Voice Announcement Disable | 0.6 s beep | [M] |
| 0A | 0A | once | intercom call that cannot be announced to a busy set | the same, quiet | [M] |
| 05 | 05 | once; 0x0000 when the sender lets go | Manual Signaling to a set that is on hook | beep as long as the key is held | [M] |
| 01 | 01 | as 05 | the same, set off hook or on the speaker | the same, quiet | [M] |
| 00 | - | before each alert; in each scan; at power-on and attach; alone (below) | stop / no alert | - | [M] |

- A Speaker press in program mode does not restart the reminder's 5.125 s grid [M].
- A lone 0x0000 (no alert after it, not the scan's own) is sent on the first tick
  after the set goes off hook, and one ring period after a once-only 8B, 93 or 0A,
  where the repeat would have been; off the tick, it opens the lamp words of an
  arriving or returning transfer or an intercom ring, and ends a signal beep [M].
- The hold reminder is not on the tick and is not timed from the hang-up. It is one
  series per station, not per held line, and its times lie on a grid of 2513 / 12 =
  209.4 polls (5.234 s) that carries over from one hold to the next [M: `2026-12-07_201449`,
  `202102`]; the first reminder is 11 to 12 grid steps after Hold (eleven of eleven).
  Reading [I]: a free-running 5.234 s beat, reminder on the twelfth beat
  (`BEHAVIOUR.md` R10; `OPEN.md` A-16). Delays after Hold [M]: 60.1 s (`2026-12-05_235934`), 62.05 s (`2026-12-06_183326`), 62.60 s
  (`2026-12-06_225745`), and 58.82 s for code 92 (`2026-12-06_224935`).
- Three set sounds have no alert word: the key click, the self-test ring at T, and
  the announce beep (audio from the control unit on pins 7-8).

## 5. Status word (set to control unit)

    bit  15   14   13 12   11       10       9    8          7 ........ 0
         ?    ?    0  0    T/P = T  T/P = P  0    off hook   key code, or idle code

**Rule:** three switch bits and one key code, all levels: they hold while the switch
or key is held and repeat on every poll. The same word format and key codes on all
four models, in every mode [M].

- Bit 8: handset off the cradle (the Speaker key does not set it). Bit 10: T/P at P.
  Bit 11: T/P at T. They combine freely, e.g. 0x0543 = off hook + P [M].
- **Idle code** (no key): 0x43 on the BIS-34D, 0x42 on the other three models [M]. Bit
  0 probably means "display fitted" [I]. It is the only thing that tells models apart,
  and the control unit's traffic does not change with it [M].
- One key at a time is all that has been seen; two keys at once are untested [?].

### 5.1 Timing and debounce

| What | Observed | Tag |
|---|---|---|
| Key press | shows for 75-225 ms typically; a 75 ms press (three polls) was acted on | [M] |
| Going on hook during a call | 50 ms ignored; 200 ms ends the call; the lamp word follows the report by 200-225 ms | [M] `2026-12-06_182348` |
| Going off hook | one poll (25 ms) is acted on: a 100 ms lift answers a ringing call, a 50-75 ms lift seizes the selected line | [M] `2026-12-06_211530` |
| T/P leaving P | often passes through T for 75-500 ms; nothing is sent for it | [M] |
| Worn P contact (BIS-10) | bit 10 chattered for seconds; program mode was still entered | [M1] |

### 5.2 Key codes

Lamp buttons as "code [lamp address]", columns top to bottom. Functions are the
attendant set's defaults (Administration Manual pp. 19-22 [D]); other stations and
reprogrammed buttons differ (`BEHAVIOUR.md` F). The 10-button sets have the first two
columns only. An asterisk marks a lamp address never yet seen lit.

| Beside the dial pad, col 1 | col 2 | 12-button col 1 | 12-button col 2 |
|---|---|---|---|
| 7A [89] Line D | 72 [8A] Privacy / Line H | 67 [9C] Auto Dial 19 | 7F [AC*] Auto Dial 29 |
| 79 [87] Line C | 71 [88] Line G | 5F [9B] Auto Dial 18 | 77 [AB*] Auto Dial 28 |
| 78 [85] Line B | 70 [86] Line F | 57 [9A] Auto Dial 17 | 6F [AA*] Auto Dial 27 |
| 68 [83] Line A | 60 [84*] Line E | 56 [99] Auto Dial 16 | 6E [A9*] Auto Dial 26 |
| 69 [81] Intercom | 61 [82] Intercom (second) | 5E [98] Auto Dial 15 | 76 [A8*] Auto Dial 25 |
| | | 66 [97] Auto Dial 14 | 7E [A7*] Auto Dial 24 |
| | | 65 [96] Auto Dial 13 | 7D [A6*] Auto Dial 23 |
| | | 5D [95] Auto Dial 12 | 75 [A5*] Auto Dial 22 |
| | | 55 [94] Auto Dial 11 | 6D [A4*] Auto Dial 21 |
| | | 54 [93] Auto Dial 10 (own station) | 6C [A3*] Auto Dial 20 |
| | | 5C [92*] Saved Number | 74 [A2*] Outside Auto Dial |
| | | 64 [91*] Last Number | 7C [A1] Send Message / Administer |

"Auto Dial nn" = Intercom Auto Dial for station nn; its lamp is that station's busy
lamp. On an ordinary station button 70 [86] is Auto Dial 10 by default [I from M].

| Fixed button | Code | | Dial pad | col 1 | col 2 | col 3 |
|---|---|---|---|---|---|---|
| Conference | 6A | | row 1 | 1 = 48 | 2 = 50 | 3 = 58 |
| Drop | 6B | | row 2 | 4 = 49 | 5 = 51 | 6 = 59 |
| Transfer | 62 | | row 3 | 7 = 4A | 8 = 52 | 9 = 5A |
| Hold | 63 | | row 4 | * = 4B | 0 = 53 | # = 5B |
| Speaker | 4C | | | | | |
| Message | 4D | | | | | |
| Recall | 4E | | | | | |

All [M]. Dial pad code = 0x48 + 8 x (column - 1) + (row - 1), a raw matrix position
[I]. Low bytes never sent by any set: 44-47, 4F, 73, 7B [M].

### 5.3 Never reported: local to the set

The control unit sees nothing of, and sends nothing for [M]:

- the HFAI and Microphone buttons (so also the hands-free microphone gating);
- the BIS-34D's four clock buttons (`2026-12-06_211336`) and its display;
- the volume controls and the key click;
- the self-test at T beyond bit 11: the set flashes all lamps and rings by itself,
  even before the control unit has initialised it.

Everything else lives in the control unit: stored numbers, ring choice, restrictions,
feature toggles, pulse or tone dialling (`BEHAVIOUR.md` E to G) [M].

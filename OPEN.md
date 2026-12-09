# OPEN.md: open questions, ideas and decisions

The one list; nothing open is kept anywhere else. One line per item. The measured
detail behind an item is in the document that owns the subject (`PROTOCOL.md`,
`BEHAVIOUR.md`, `SOUNDS.md`) or in the log (`notes/INDEX.md`); captures are cited by id
(`captures/INDEX.md`). What may be done on the bench: `BENCH.md`, "Rules".

**Short version (2026-12-07, 22:30).** Passive capture is closed; the evening session
(`notes/2026-12-07c`) settled B-11 (D6), B-16 and B-17 (lamp looks, except value 7),
B-22 (supply current), B-26 and A-16 (the 5.234 s beat) and B-42 (the tap makes the
flag bits). Most of what is left needs a driven set or a decision.

- Decided 2026-12-07 (D-22): the 410 is emulated first, with SIP for the outside
  lines; Merlin sets as SIP phones are parked (D-19). Opened by it: how audio is
  switched inside the box (D-23, decided 22:48: fully digital).
- Waiting for Chris: the order of the build phases (D-1), whether and when to drive a
  set (D-2), hardware purchases (D-3), pulling the cartridge and a brief power cut
  (D-9, D-15), the cartridge battery (D-10), the two hypotheses (D-11), the bench
  state (D-12), opening a set (D-18),
  listening to the synthesised sounds (D-21).
- Two untested hypotheses from cross-reading, both [I]: the alert code is the ring
  word of US 4,477,697 (A-1); bits 14 and 15 are a retransmission scheme (A-2). The
  census of 2026-12-07 found nothing against A-2 but could not test it; the sound
  analysis found the 20 recorded codes consistent with A-1 and the patent's tone
  generator, as written, wrong.
- Three offline studies of 2026-12-07 closed A-4, A-4b, A-6, A-7 and most of A-3: ring
  timing is a 1.025 s tick (`BEHAVIOUR.md` R6); every sound has a generator recipe and
  a software synthesiser (`SOUNDS.md` R8). Left over: the timer behind the hold
  reminder and Transfer Return (B-25, B-26, A-16), weak frames on pin 1 (B-42, A-17),
  the sounder's timbre and some ring-timing detail (B-33, B-43, B-44, H-14).
- Cheapest next bench items: B-11 (two unrecorded sounds, now with predictions to
  compare), B-42 (passive check of the tap cord), B-8, B-10, B-12, B-30, B-44.
- Only a driven line can answer: timing tolerances, unseen lamp values and alert
  codes (H-2 to H-5).

Ids are stable. B = needs the bench as it is; H = needs something that drives the
line, or hardware not on the bench; A = analysis of what is in the folder; D =
decisions for Chris; C = closed. New items take the next free number. A closed item is
struck through, keeps its id and moves to section 6 with a date and a pointer. "From"
gives the knowledge-audit number (O-, X-), the gap-list number (T) or the take.

## 1. Two hypotheses awaiting verification

Both are [I] and live only here; other documents carry at most a one-line pointer.
Whether to accept them, and at which tag, is D-11.

### A-1. The alert code is the ring data word of US 4,477,697, bit for bit [I]

Hypothesis: bit 0 of the alert code is the patent's M0, bit 7 is M7. The patent's
fields [D] (`patents/US4477697A.txt`, paragraphs on FIG. 4 and FIG. 5):

| Bits | Field |
|---|---|
| M0, M1 | envelope: 0,0 OFF; 1,0 STEADY; 0,1 SHORT (prefix only); 1,1 LONG (prefix + suffix) |
| M2 | volume: 1 full, 0 lower |
| M3, M4 | prefix: D0 none; D1 (M3) medium tone 600 ms, "outside"; D2 (M4) medium tone first 200 ms, "inside"; D3 (both) 100 ms tone, 100 ms gap, 100 ms tone, "priority" |
| M5-M7, LONG | three 200 ms suffix slots, 0 = low, 1 = high; 0,0,1 = medium in all three |
| M5-M7, SHORT | M5, M6 select "frequencies other than the medium frequency"; M7 = modulation |
| M5-M7, STEADY | M5/M6: 0/0 medium, 0/1 low, 1/0 "special", 1/1 high; M7 = 20 Hz modulation |

| Code | Decode under the hypothesis | Measured (`SOUNDS.md`, section 1 and R1) |
|---|---|---|
| 8F | LONG, full, D1, M M M | one warbled burst, about 1.2 s |
| 2F | LONG, full, D1, H L L | M 0.6 s, H 0.2 s, L 0.45 s |
| 8B | LONG, lower, D1, M M M | the 8F figure, 10 dB down |
| 97 | LONG, full, D2, M M M | 0.22 s, silent to 0.60 s, then 0.6 s |
| 37 | LONG, full, D2, H L L | M 0.18 to 0.22 s [M1], silent to 0.60 s, H 0.2 s, L 0.5 s (added after the audit; the first reading of 0.30-0.35 s is not reproduced, `SOUNDS.md` R1) |
| 93 | LONG, lower, D2, M M M | the 97 figure, about 9.5 dB down |
| 83, A3, C3, E3, 03, 23, 43, 63 | LONG, lower, D0, suffix = bits 7-5 | silent 0.6 s, then three slots: bit 5 slot 1, bit 6 slot 2, bit 7 slot 3; 83 = M M M |
| 0E | SHORT, full, D1, medium, unmodulated | 0.587 s steady 758 Hz, no 20 Hz lines |
| 0A | SHORT, lower, D1, medium, unmodulated | the same, 12 to 13 dB down |
| 96 | SHORT, full, D2, modulated | one warbled burst of 0.2-0.27 s |
| 92 | SHORT, lower, D2, modulated | 0.198 s warble, about 10 dB down |
| 05 | STEADY, full, medium, unmodulated | steady 758 Hz until the stop word |
| 01 | STEADY, lower | the same, 12.6 dB down |
| D6 | SHORT, full, D2, low (if the STEADY table applies), modulated | not recorded. Prediction: about 0.2 s at the L pitch, 538.8 Hz ("near 545 Hz" before the pitches were re-measured), warbled. Manual: "single, low-pitched ring" [D] |
| BE | SHORT, full, D3, "special", modulated | not recorded; "two beeps" (Chris 2026-12-05). Prediction: 100 ms tone, 100 ms gap, 100 ms tone; pitch unknown |
| 00 | OFF | the stop word |

The sound analysis of 2026-12-07 (`notes/analysis-2026-12-07/A-6_sound-synthesis.md`
3.6, 3.7, 6) tested the hypothesis on the recordings. It stays [I].

| | Finding |
|---|---|
| For | a synthesiser that decodes the code by the table above renders all 20 recorded codes with the right figure: 43 of 43 recordings are nearest to their own code. Code 37 has the same 0.2 s prefix as 97 [M1]. The modulation is amplitude, 100 %, at 50 % duty, and the frame fits 600 + 3 x 200 ms (12 + 3 x 4 warble periods), as the patent says [M] |
| Against the patent as written (the generator, not the bit mapping) | no single clock divided by 20, 14 and 28 gives the measured M and H; there is no common 20 Hz (19.937 Hz for M, 19.956 Hz for H and L); the tones are +1.0 % (M) and +1.7 % (H, L) above the patent's [M] |
| Not explained by it | the 0E beep is 0.587 s, neither 12 warble periods nor 11.5 [?] |
| Adds nothing | for D6, BE and every unrecorded code: the predictions are the table's own |

Weak points: the M5/M6 frequency table is given for STEADY only, so D6 and BE rest on
an extra assumption; the patent's "inside call" prefix D2 is the 410's transfer ring
and short reminder; FIG. 3 to 5 are not in `patents/fig/`; the comparison of the
recordings does not use level, so bit 2 is not tested by it.

D6 was recorded on 2026-12-07 (take 16, captures `2026-12-07_202933` / `202934`): three rings of 207 to 210 ms, carrier 535.1 to 535.6 Hz (estimator spread about 1 Hz; the same method reads the M reminder as 758.0 Hz against 757.6), warbled at 20 Hz; predicted 200.4 ms at 538.8 Hz, warbled. The first prediction of the hypothesis tested on a code it was not built from, and it includes the extra assumption about the tone table: length, pitch class and warble agree; the pitch is 0.6 % low, inside what L is known to. Level not compared. A-1 stays [I] with this in its favour [M1].

To verify: record BE (B-11) and compare with the predictions (`SOUNDS.md` R8);
read FIG. 3 to 5; send unseen codes to a driven set (H-5); B-12. The decode of the 20
recorded codes against their sound is done (above). From O-49, O-72; frozen handoff
2.3.

### A-2. Bits 15 and 14 in both directions are a retransmission scheme [I]

Hypothesis: control bit 15 = "no valid reply to my last poll" (the accepted reading at
unplug and power-up), status bit 15 = "your last frame was bad", bit 14 = acknowledges
the other side's flag. This would be the scheme the link patent describes without
giving the encoding. Census of all 124 captures, 2026-12-07
(`notes/analysis-2026-12-07/A-4b_flag-bit-census.md`, which has the detail): outside the
power-up and unplug runs the bits occur in 4 captures, 8 exchanges, all on the wire with
valid check bytes [M, raw-checked]:

| Capture | Line | Control word | Status word | Context |
|---|---|---|---|---|
| `2026-12-06_023736` | 1141-1143 | `0100` cut by a 15 us dropout, then `8100` | `c043`, `4043` | display set being plugged in; the one flagged first reply in seven attaches, so plug-in is not a class of its own |
| `2026-12-06_140832` | 77 | `8a80` (the previous `1a80` again, with bit 15) | `4043` | idle scan |
| `2026-12-06_173954` | 1330 | `9100` | `4042` | idle |
| `2026-12-06_173954` | 1339-1341 | `9920`, `d920`, `d920` (sent as `1920` one poll earlier). The first two are printed as undecodable: their first cells are at 0.24 and 0.44 V, under the decoder's 0.8 V threshold [M1, raw] | `c042`, `c042`, `4042` | idle; nothing was plugged |
| `2026-12-06_212132` | 500 | `9100` after a weak but complete filler that the set answered normally | `4143` | line 11 going off hook |

| Question | For | Against | Tag |
|---|---|---|---|
| Does every answered control word with bit 15 draw status bit 14? | 7 | 0 | [M] |
| Does status bit 15 (always with bit 14) answer only a control frame damaged on the wire, and every such frame? | 3 | 0 | [M] 2 captures |
| Does control bit 14 follow a reply with status bit 15? | 2 | 1 (`0xC043` at plug-in was followed by `8100`) | [M1] |
| Is a flagged control word the previous address and value again, with the current phase bit? | 7, and all five runs | 0 | [M] |

- Stays [I]: the meaning of the bits, and that this is the patent's scheme. No control
  experiment exists: nothing has driven the line, withheld a frame or corrupted one.
- Against "no valid reply" as written: in 5 of 5 places the reply before the first
  flagged control word is valid at the tap [M]. What the five share is that the control
  unit's own frame just before was weak on pin 1 (0.70 to 1.08 V in the weakest cell) [M].
  Why that leads to bit 15 is [?]; a series fault on pin 1 between control unit and tap
  would explain it [I] (B-42).
- The 21 "damaged control frames" of the decoded files are no counter-evidence: they
  are complete frames at reduced pin 1 level, answered normally (A-17).

To verify: B-42 (passive), then H-3. From O-39, O-48.

## 2. Needs the bench as it is (B)

| Id | Open | What would settle it | From |
|---|---|---|---|
| B-1 | Standard Features personality: the 410 without the cartridge | D-9, then captures of intercom, ring and lamps | O-1, T23 |
| B-2 | Brief power cut with the 10-button set attached ("peculiar ringing" [D]) | D-15, then data pair and microphone during a short cut | O-2, T24 |
| B-3 | Conference after Transfer. (The wait before the 3 -> 8 step of a held conference is answered: the lamp scan delivers it, `BEHAVIOUR.md` R10) | one capture | O-3, T9 |
| B-4 | Administration refusals other than "line in use" (code D6) | captures of refused steps that need no `*99` | O-4, T15 |
| B-5 | Does the self-test at T need the link? | hold T with pins 1-2 open at the breadboard; changes wiring, ask Chris | O-5, T18 |
| B-6 | Off hook just before a transfer ring arrives | one capture | O-6, T19 |
| B-7 | Stored numbers: the `*95` + `#60` button does nothing; Transfer and flash characters; 16-digit limit (17 accepted); `#60 *90` in P without Administer | re-read both guides on `*95`; a data-pair and a pins 4-5 capture each | O-7, T22 |
| B-8 | Does the 410 give up a stopped Auto Dial after about 4 s, or did the late press release the line? Delay from second press to digits | data pair: press, wait 10 s, press; repeat at 2 s | takes 13, 15 |
| B-9 | Lamp 93 = 1 at an on-hook Auto Dial in take 14, absent at 21:06. Likely line 10's own busy lamp on button 54, reprogrammed at 21:04 [I] | an on-hook Speaker press at defaults (93 = 1 expected) | take 14 |
| B-10 | Intercom error tone [M1]: which control words, which first digits; same sound as Intercom 99 on 2026-12-06 01:05? | data pair of Intercom + 5 and + 99; a second pins 4-5 recording | take 11 |
| B-11 | D6 recorded 2026-12-07 20:29 (take 16, `notes/2026-12-07c`): 0.21 s, about 535 Hz, warbled, as predicted. Still not recorded: two beeps BE (seen only at System Reset), whose pitch (the patent's "special") is unknown; self-test ring; a membrane set's ring; busy for own number; the pager's side of a loudspeaker page; hold-music path | microphone with data pair, close to the set; pins 4-5 for tones. D6 and BE also test A-1: compare with the predictions in `SOUNDS.md` R8 and `sounds/` | O-25 |
| B-12 | First burst of the transfer ring in code 37. Re-measured 2026-12-07 with one method: 0.186 to 0.218 s, the same as code 97; the 0.30-0.35 s is not reproduced. Still [M1]: one take, with line 12 ringing nearby (`SOUNDS.md` R1) | one quiet take of code 37 with the other sets unplugged | takes 2, 10, 10b; A-6 report 3.4 |
| B-13 | Never captured: `*76`, `##`, `*92`, `*73` / `*74`, `*32` seen from the set, `#*` on a button-free set | one capture each | O-8, T2 |
| B-14 | Call Pickup of a call ringing only elsewhere; conference with an intercom party; transfer to a busy station; live calls on Lines C, D | captures; C and D need two more gateway ports | O-9 |
| B-15 | Toll restriction: third and later digits; tones judged by ear only | dial attempts on pins 4-5 | O-10, T6 |
| B-16 | ~~What lamp value A looks like~~ answered 2026-12-07: red steady, green rapid flash; a state, not a step (`PROTOCOL.md` 4.2). Left: what value 7 looks like | slow-motion video of several Hold presses (the wink's dark part overlaps the 50 ms about one press in four), or a driven set (H-5) | O-11, T19 |
| B-17 | Lamp cadences: measured 2026-12-07 from two videos for values 3, 4, 6, 8, A, D, F (`PROTOCOL.md` 4.2). Left: the on / off split of the 100 ms rapid flash, the exact dark time of the wink, value 5 | slow-motion video, or a photodiode on the AD3 beside the data pair | O-12 |
| B-18 | Two keys at once; status bit 9 | a two-key capture | O-14 |
| B-19 | A test call never showed on line 11 while it was off hook on Intercom (`2026-12-06_170827`) | repeat once | O-16 |
| B-20 | Audio pairs. Done 2026-12-08 for the conversation pair with the BIS-34D (`PROTOCOL.md` 2.2, `notes/2026-12-08a`): dry pair, bias from the set, about 190 ohm into the 410 and about 730 ohm into the set at 350 and 440 Hz. Left: the set as the source (microphone) and speakerphone; an intercom call; 1 to 3 kHz and phase; the other set models; the paging pair's impedance, and how a set with 221 kohm across pins 7-8 sends the hands-free reply | a steady source at the set (a tone into the handset) and on the paging pair; resistors of 150 to 680 ohm | O-30 |
| B-21 | Source of the whine from the membrane sets' speakers | plug one straight into a jack, no tap or scope | O-31 |
| B-22 | Electrical loose ends: resistances 3-4, 3-7, 4-7; pin 6 to mains earth; tap cords straight or reversed; breadboard rows; supply current of the 10-button set and the BIS-10; the -45.55 V read once for an idle BIS-34D (does not fit the 22 ohm feed). Done 2026-12-07: BIS-34D supply current and feed resistance, set-side resistances (300 ohm on pins 1-2), `PROTOCOL.md` 2.3 | meter; a sense resistor in pin 3 as on 2026-12-07 (the Fluke 117's current fuse is blown) | O-32 |
| B-23 | Empty selection list: marker moved to Intercom after the next call (18:51) or at once (20:29) | repeat, note whether a call was up | O-17, T13 |
| B-24 | Line selection entry ended after one line was pressed three times | repeat with a deliberate double press | O-18 |
| B-25 | Transfer Return: 12.7 to 18.4 s at count 3. It is a timer (it repeats within one capture [M1]), not on the 1.025 s tick, not a whole number of ring periods, not timed from the hang-up; the spread between captures is unexplained. (The "26 s once" is withdrawn: `BEHAVIOUR-SEQUENCES.md` C.6) | several runs at one count in one capture; A-16 | O-19, T11 |
| B-26 | Narrowed 2026-12-07 evening (`notes/2026-12-07c`, captures `2026-12-07_200644`, `201449`): one reminder series per station, not per held line, and a second Hold does not restart it [M1]; a retrieve and a new Hold do [M1]; the 15 x 4.19 s beat is refuted and a beat of 2513 / 12 polls (5.235 s) fits (A-16). The repeat take `2026-12-07_202102` confirmed the 5.235 s grid on two more intervals, so the grid is [M]; left: where the beat comes from, and whether it runs when nothing is held. Before: Hold reminder: what times it, and why it repeats every 62.8 s. Not the hang-up [M1], not the 1.025 s tick, no multiple of a known period; each first reminder is shorter than the repeat (`BEHAVIOUR-SEQUENCES.md` C.3) | two holds started at different moments in one capture; A-16 | O-20, T10 |
| B-27 | Power-up: the log's 3.7 s to the first lamp words (`2026-12-05_002832`) reads 6.45 s in the file (re-read 2026-12-07), like the 6.6 to 6.8 s of the two later captures; where 3.7 s came from is unexplained. The 0x9000 words are the unanswered 0x1000 again with bit 15, like every other flagged run (A-2 census) [M]. The 1.66 s pause seen once | `PROTOCOL.md`, "Port life cycle"; one more power-up with a stopwatch | O-22, X-10 |
| B-28 | Unplug: ten flagged polls decoded (`2026-12-05_134154`, poll slots lost in the transient) or twelve (`2026-12-06_190225`, twice). Both are measured | one clean unplug per set model | X-9 |
| B-29 | `8A=1` for one second while leaving administration (`2026-12-06_011212`) | repeat | O-23 |
| B-30 | Who heard "BEEP.... BEEEP" in T4; why one 97 word sounded "short long, gap, short long" on 2026-12-05 | ask Chris once | O-24 |
| B-31 | Are alert sounds really absent from pins 7-8? | repeat take 1 with the probes on 7-8 | O-26 |
| B-32 | Shortest hand-keyed DTMF digit; why two of four `#` presses gave no tone | data pair and pins 4-5 in two takes of the same tapping | O-27 |
| B-33 | Waveform of the ring tones. Answered 2026-12-07 by synchronous average: 100 % on/off keying, pitches and periods in `SOUNDS.md` 1.1. Left: the sounder's timbre and the drive waveform (duty cycle, edges, resonance), which the room microphone cannot give | a probe on the sounder (D-18), or a recording in a dead space with a flat microphone (H-10) | O-28; A-6 report 8 |
| B-34 | Hands-free on pins 7-8 with both ends talking | a scripted two-talker recording | O-29 |
| B-35 | "Other" jack pin map (parked, D-7) | continuity on an unplugged set, then DC by meter, then scope on safe pins | O-33 |
| B-36 | Which settings are lost at power-off, one by one; state of the cartridge battery | D-10. Low value: a fault, not behaviour | O-34 |
| B-37 | Line 12's line assignment and programming were never looked at | administration read-back | O-35 |
| B-38 | Recall with a second set bridged: did line 11 hang up, or was it dropped? | ask Chris, or repeat with the tap on line 11 | O-36, T7 |
| B-39 | Line 10's busy lamp on line 11 moved 86, 8A, 86; the marker on Line C at 19:05 | re-read the captures near 17:08 and 19:15 for a power-up or programming keys | O-15 |
| B-40 | Did `#24` redial in `2026-12-06_154242`? `SCENARIOS.md` row D11 has no capture | ask Chris; one capture | captures audit |
| B-41 | No level has been compared across microphone files, so the loudness of L, M and H against each other and of the codes across files is unknown; the synthesiser's validation does not use level | one take with every alert and fixed controls | log 22:23; A-6 report 8 |
| B-42 | Tested 2026-12-07 evening (`notes/2026-12-07c`, capture `2026-12-07_205933`): moving the breadboard tap and the scope leads produced 58 irregular frames and two bit-15 / bit-14 exchanges within five seconds; moving the set's cord at either end and the tap's cord at the control unit produced none [M1]. So the tap on the breadboard is where frames are damaged [I]; left: breadboard against scope leads, and whether the weak pin 1 frames go away with a soldered tap. Before: Why the control unit's pin 1 level sags for single frames (weakest cell under 1.1 V in 1,383 of 359,625 answered frames, in clusters), and whether its receiver misses the reply at that moment (A-2) | passive, no driving, needs Chris: one capture while the tap cord on the control-unit side is moved or reseated, one with the probes on the other side of that cord. If flags and weak frames follow the cord, the series-fault explanation holds | census 3.6, 5 |
| B-43 | Why some warble periods come out upside down [?]: in `2026-12-06_222723` rings 1, 3, 5, 7 of eight hold four or five inverted periods each and start about 50 ms late (ring spacing alternates 5.162 and 5.112 s); rings 2, 4, 6, 8 have none [M1 by tool; seen on the BIS-34D too, by a script that was not kept]. Inaudible (`SOUNDS.md` 1.3) | a close microphone take with the data pair, to see whether the late start is in the alert word; keep the per-period script this time; a probe on the sounder (D-18) | A-6 report 3.5 |
| B-44 | Close, dry recordings the analysis asks for: one L slot (L's pitch to better than 0.5 %; 13, 13.5 or 14 cycles in the on-half); ten minutes of repeated beeps (does the set's clock drift: quartz or not) | microphone beside the set, other sets unplugged; the reminder in ring choice 0 gives L, Manual Signaling or the intercom ring gives beeps | A-6 report 8 |

## 3. Needs driving the line, or hardware not on the bench (H)

Nothing here starts before the written plan of D-2 is agreed, except H-1 (a scope
hookup, itself to be agreed) and H-8 to H-10 (documents, purchases).

| Id | Open | How | From |
|---|---|---|---|
| H-1 | Recall flash length, ring detection, loop-current cut on the outside-line side. Not needed for the emulator since D-22 (outside lines are SIP); kept as knowledge of the 410 | scope on a line jack; ringing voltage exceeds the AD3 range, so a divider and a written hookup | O-37, T7 |
| H-2 | Link tolerances: reply-delay window, poll period, levels and common mode, the source impedance of each side's idle bias (both ends supply it [D]; levels are in `PROTOCOL.md` 2.1) | a device that drives the pair | O-38 |
| H-3 | Meaning of bits 14 and 15 (A-2); behaviour on a CRC error | corrupt or withhold single frames; the census (section 5) states what A-2 predicts for each | O-39 |
| H-4 | Hook-switch threshold between 50 and 200 ms; shortest key press the 410 accepts | a fake set | O-40, T19 |
| H-5 | Sweep a set: lamp values 9, B, C, E and 7; every alert code (A-1); addresses 00-7F, B0-FF, 19, 18, 80 / 90 / A0 | a home-made control unit on one set (PLAN phase 6); the AD3-outputs variant falls under the same rule | O-13, O-41 |
| H-6 | The driver design on paper: powering a set without the 410, levels, test ladder | this is the written plan D-2 needs; input in `DESIGN.md` | O-42 |
| H-7 | Listen-only decoder on the owned ESP32-C3 (PLAN phase 5) | receiver half of the line interface; hookup written down first | O-43 |
| H-8 | Display wire format; not learnable from this 410 | a System 25 V2 or Merlin II control unit, or documents | O-44 |
| H-9 | Equipment-bound features: Hands-Free Unit, Headset Adapter, General Purpose Adapter, Type II and III cartridge functions, a 5-button set, Models 206 / 820, a second tap | purchases | O-45 |
| H-10 | A better microphone (the Blue Yeti did not enumerate); online recordings (none found). The sounder's timbre needs a flat microphone in a dead space, or a probe (B-33) | D-13 | O-46 |
| H-11 | Does anything beyond bit 0 of the idle code tell the 410 the set model? | a fake set with other idle codes | O-14 |
| H-12 | What a set needs from a control unit to work at all | first rung of driving a set | log, hardware options |
| H-13 | Is the 1.025 s alert tick one clock for the whole control unit or one per station? One tap cannot tell | two stations tapped at once (the second tap is in H-9) | timing study 1.4 |
| H-14 | Is a ring slot four warble periods (200.4 or 200.6 ms) or a 200.0 ms timer, and why is the 0E beep 0.587 s? The clock offset between microphone and data pair is good to 0.05 s only | the alert word and the sound on one clock to 1 ms (microphone into a scope channel beside the data pair), or a probe on the sounder (D-18) | A-6 report 3.4, 8 |

## 4. Analysis of what is in the folder (A)

A-1 and A-2 are in section 1.

| Id | Open | From |
|---|---|---|
| A-3 | Left by the timing study (`notes/analysis-2026-12-07/A-3_timing-study.md`): what makes the 1.025 s tick slip late (program load is [I]); whether the slips at ring codes C3, E3, 03, 23 are more than chance; the cause of 58 lone 0x0000 words; which other lamp changes are left to the scan as the conference hold is. The two timers are B-25, B-26, A-16; the tick's scope is H-13 | O-21, O-47 |
| A-5 | Replay every capture through the simulator; proof-read every `SCENARIOS.md` row against its capture. Started 2026-12-08: `emu/replay.py` feeds each capture's status words to the emulated control unit and compares lamp, audio and alert events; 77 of 126 replayable captures come out the same after the second sitting (`emu/REPLAY-SCORE.md`). Left: going through the 49 that differ; the 11 link captures (power-up, plug, unplug), covered by unit tests only; the proof-read of `SCENARIOS.md` | O-51 |
| A-8 | ~~Lamp cadence against the phase bit~~ answered 2026-12-07: the slow flash is the phase bit (green lit while it is 1); wink and rapid flash are the set's own (`PROTOCOL.md` 4, 4.2) | O-54 |
| A-9 | Documents not yet read or obtained: the table in `SOURCES.md` | O-55 |
| A-10 | Manual contradictions: quick reference p. 40 against p. 25 on paging-group lamps; "every minute" against 62.8 s | O-56 |
| A-11 | Second-hand claims kept [?]: adjunct port on an outside line or as modem dial-in; tone on an adapter phone during the set's call; Basic / Join switch | O-58 |
| A-12 | ~~Tool faults that can mislead (`dtmf_bursts.py`, `timeline.py`, decoder artefacts)~~ fixed 2026-12-07; what remains (bad defaults `--ch 1`, `--range 5`; clock offset not stored) is in `tools/README.md` | captures audit 3 |
| A-13 | "A new address 01 also appeared" in `2026-12-04_235323` is not supported by the file; alert 01 itself is solid | captures audit 1.3.3 |
| A-16 | Hypothesis [I]: hold reminder and Transfer Return are counted on a second, free-running, slower beat. Tested 2026-12-07 evening (`notes/2026-12-07c` 20:14): the 15 x 4.19 s form is refuted twice over (a reminder after a retrieve and re-hold fell 16.24 such beats after the previous one; two first reminders came 4.7 and 4.9 s short of the repeat, more than one such beat). A beat of 2513 / 12 polls = 5.235 s (five "slow seconds" of 1.047 s) fits both: 12.99 beats between the two reminders, and every first interval on record (57.9 to 62.6 s) lies between 11 and 12 beats [M1 for the fit; the reading stays I]. Confirmed by a take with the prediction fixed beforehand (`2026-12-07_202102`): 12.99 and 14.00 beats between reminders of three separate holds, first intervals 11.18 to 11.93 beats; the grid is [M], "counts twelve beats from Hold" is [I]. Transfer Return at count n fits "between n - 1 and n beats after the last digit" in 6 of the 7 timing-study cases (one at count 3 took 3.5) [I]. Also not 15 cycles of the 4.2076 s ringing-tone cadence (63.11 s against 62.82 s). Left: a second take; Transfer Return on the same beat (B-25) | timing study 4.2 |
| A-17 | The decoder's 0.8 V threshold hides weak but valid control frames: 17 answered frames in 11 captures have a cell under it and are printed as bit strings or "stray bursts", two flagged words among them. At 0.3 V all but two answered control frames in the collection decode. Decide: change the default of `tools/decode_atl.py`, and re-decode or not (the stored `.txt` files are evidence and were not touched) | census 3.5, 5 |
| A-18 | Sets with idle code 0x43 (display sets) reply 115 us after the control frame, instead of the 80 to 105 us of every unflagged reply, when they set bit 14 alone (3 of 3, three captures [M]); the 10-button set did not (90 and 92.5 us [M1]). Why is open; a driven line could ask (H-2, H-3) | census 3.6 |
| A-19 | Left by the sound analysis, answerable from the folder or by thought: where the tones' cadence unit of 0.2630 s comes from (not a whole number of polls; 1027 cycles of the tone clock is a guess [?]); whether the ringer's grid is the 4 us tick or 64 : 45 on a 10.31 us tick (at the edge of the error); what kind of generator counts its keying in tone half-cycles on a clock that wanders (a small processor or a counter chain is a guess [?]) | A-6 report 3.6, 4 |
| A-20 | The sound report and its tools disagree in small figures: low-pass 1.83 kHz, fit 0.16 dB rms (report, `sound_analysis.py cu`) against 1.84 kHz, 0.24 dB (`synth_sounds.py --help`, `sounds/README.md`); line C's DTMF clock 80 207 Hz (seven tones) and 80 218 Hz (key 5) in the report against 80 204 Hz in `sounds/README.md`; the 0E beep 0.583 to 0.589 s over eleven beeps (report) against "0.584-0.590 s, ten beeps" (comment in `synth_sounds.py`). Decide which the synthesiser should use and make them agree | integration 2026-12-07 |
| A-21 | Seen while building the emulator, not counted [M1 each, decoded lines only]: after a status change the lamp scan stops for 100 to 200 ms (fillers only) and the last word of the reaction is sent two or three times (`2026-12-04_235829`; `2026-12-05_133529` 20.76 s; `2026-12-06_183326` 6.09 and 7.59 s; `2026-12-06_230208` 1.60 s); the hang-up at 9.76 s in `183326` shows neither. To do: count over all captures with a script, then state the rule or drop it. Second look 2026-12-08 with `tools/scan_gaps.py`, which follows the scan order through all decoded captures (gap between consecutive scan words against 2 polls per slot): after a burst of N command words the scan is late by about N polls and makes up only one or two slots by sending scan words back to back (1689 single and 41 double early steps against 622 lone late steps with no command word between); the delays do not reduce to one rule yet. The emulator limits its catch-up to two slots and repeats nothing (`emu/README.md`); its scan-carried words are therefore up to a second off | emulator build 2026-12-08 |
| A-22 | On entering program mode `19=0`, `18=5` go out just before `80=0`, `90=0`, `A0=0` (`2026-12-05_235336` at 10.2 s, `2026-12-06_230208` at 1.7 s; the emulator sends them and the replay matches). `BEHAVIOUR.md` R11 and Seq F.1 list the clear words only. To do: check the other program-mode entries, then add it to R11 | emulator build 2026-12-08 |
| A-23 | Choices the emulator had to make where nothing is captured (table in `emu/README.md`, "Where the documents leave a choice"): the marker after a call on a line chosen by hand; a Delayed or No Ring call on a line that is not selected; a call arriving while a held line is selected on hook; Speaker on hook with no selected line; what happens to the calls of a set that is unplugged; in which order a station lamp and the line lamps go when another station hangs up. Added with the rest of the features: a transfer to a jack with no set or to a busy station; whether the hold reminder runs on after a transfer has returned; what a joining set is sent when it bridges; Do Not Disturb switched on while a call rings; the party left behind when an intercom call ends; a page when a member's speaker is taken; the factory content of paging groups 71 to 79; which ring the self-test at T plays. Several are in the captures already and only need looking up; the rest are two-station bench takes | emulator build 2026-12-08 |

## 5. Decisions for Chris (D)

Decided rows stay so nobody reopens them by accident.

| Id | Decision | State | From |
|---|---|---|---|
| D-1 | Order of the work after the reorganisation | Partly decided 2026-12-07 (D-22): the control-unit emulator comes first. The order of `PLAN.md` phases 5 to 9 within that is still a recommendation | O-60 |
| D-2 | Whether and when to drive a real set; approval of the written hookup | **Agreed in principle 2026-12-08 (Chris)**, lifting his "not now" of 2026-12-06: first the scope-drive test of `DRIVE-AD3-DRAFT.md` with the 410 powering the set, then one breadboard port on a Pico. Each hookup still gets its own go; the draft itself is not reviewed (`notes/2026-12-08a`) | O-61 |
| D-3 | Hardware purchases | 2026-12-08 (Chris): two Pico 2 W ordered; owns a Pi 5 and other Pis, a Korad 30 V 5 A supply. MVP as he stated it: an emulated 410 with two sets (stations 10 and 11), audio, one SIP line, hosted on lyra at first. Order of work decided: scope-drive test, one breadboard port without audio, then a two-port PCB with audio. First parts list given, not all checked against datasheets; whether ordered: not recorded (`notes/2026-12-08a`) | O-62 |
| D-4 | Two emulators, software models first | Decided 2026-12-06 02:00 | O-63 |
| D-5 | Emulators do not copy the loss of programming at power-off | Decided 2026-12-06 21:40 | O-64 |
| D-6 | `*99` and `*4n` are not run | Decided | O-66 |
| D-7 | "Other" jack parked | Decided 2026-12-06; B-35 when reopened | O-65 |
| D-8 | Not reading the house PBX call log for the 17-digit test dial | Stands unless Chris asks | O-67 |
| D-9 | Pull the cartridge for T23 (power off first) | Open | O-70 |
| D-10 | Inspect or replace the cartridge's memory battery | Open | O-71 |
| D-11 | Accept A-1 and A-2 into the reference, and at which tag | Open | O-72 |
| D-12 | Bench state: is line 11 plugged in (Do Not Disturb at line 12 is off, Chris 2026-12-06 23:55) | Ask, or read the lamps at the next start (`BENCH.md`) | X-50 |
| D-13 | Laptop microphone or better gear | Laptop microphone for now (Chris 2026-12-06 22:23) | O-69 |
| D-14 | Option switch 1 down (Admin), switch 6 up (Area Code) | Decided 2026-12-06 20:22 | O-68 |
| D-15 | The brief power cut of T24 (wipes the programming) | Open | T24 |
| D-16 | How to state ten or twelve polls, 3.7 s or 6.6 s | Settled: both counts are given (B-28); the 3.7 s is not in the file (B-27) | audit 5.6 |
| D-17 | A take launcher that starts recordings and places the test call | Needs Chris's say-so before it is written | captures audit 4 |
| D-18 | Opening a set (photograph the board, probe the sounder) | Open; never asked. A probe on the sounder would settle B-33, B-43 and H-14 | handoff 6 |
| D-19 | Idea: "micro merlin (SIP phone to a single merlin line, simplified feature set)" | Noted for the future by Chris 2026-12-07 (in the session); not a phase. Parked behind the 410 emulation by D-22. `DESIGN.md` section 1 | session |
| D-20 | Refresh the snapshot on sagitta after the 2026-12-07 compression and rewrites | Done 2026-12-07 (Chris agreed): full copy without `.venv`, every file checked by SHA-256; the snapshot of before is kept beside it as `~/workspace/merlin-atl.old-2026-12-07` (5.7 GB, nothing in it that the new one lacks) until Chris removes it | session 2026-12-07 01:10 |
| D-21 | Listen to the synthesised sounds in `sounds/` beside the real set: do the "matched" files sound right apart from the timbre? They were rendered at night and checked numerically only; nothing was played aloud | Open; Chris, by ear, at a bench session | A-6 report 1, 6 |
| D-22 | Which project comes first: re-creating the 410 and its equivalents, or Merlin sets as SIP phones for daily use on a wider network | Decided 2026-12-07 19:25 (Chris): "focus first on pure emulation (so SIP just for outside lines) unless the merlin set as a sip phone is the best way to understand the protocol". The condition does not apply [I]: what is unknown on the wire is learned by driving one set, which both projects share. No real line circuits; the SIP phone is parked (D-19) | `notes/2026-12-07b`, 19:25 |
| D-23 | How audio is switched in the emulated control unit | **Decided 2026-12-07 22:48: fully digital.** A codec on every station's audio pairs; connecting, mixing, tones, conference and paging in software. The analogue alternative (pairs bridged, codecs only at the SIP lines) was weighed and dropped: it would need the 410's internals traced, which Chris does not want to do. Still needed for the front end: B-20 | `notes/2026-12-07c`, 22:48 |
| D-24 | The software emulators (`emu/`, built 2026-12-08 from `EMULATOR-PLAN.md`): Chris tries them and says what looks, sounds or behaves wrong, with every feature of `BEHAVIOUR-SEQUENCES.md` B to G in since the second sitting of 2026-12-08 | Open; nothing in `emu/` is a project decision, its build choices are listed in `emu/README.md` as reversible | emulator build |

## 6. Closed

| Id | Was | Closed | Answer |
|---|---|---|---|
| ~~C-1~~ | ~~DTMF pitch on lines B and D~~ | 2026-12-06 23:48 | take 11; `SOUNDS.md`, section 3 |
| ~~C-2~~ | ~~Do Not Disturb busy tone~~ | 2026-12-06 23:52 | take 12: the ordinary busy tone [M1]; `SOUNDS.md`, section 2 |
| ~~C-3~~ | ~~Transfer ring in another ring choice~~ | 2026-12-06 23:44 | takes 10, 10b: code 37 |
| ~~C-4~~ | ~~Outside ring in another ring choice~~ | 2026-12-06 23:33 | take 9b: code 2F |
| ~~C-5~~ | ~~Resume after Stop in a stored number~~ | 2026-12-07 00:04 | take 15: a second press sends the rest [M1]; rest is B-8 |
| ~~C-6~~ | ~~"Alternating tones" for an invalid intercom number~~ | 2026-12-06 23:48 | take 11: the error tone [M1]; rest is B-10 |
| ~~C-7~~ | ~~Remaining DTMF digits; "80 ms minimum"~~ | 2026-12-06 22:04 | all twelve measured; no minimum in the generator; rest is B-32 |
| ~~C-8~~ | ~~`tools/timeline.py` IndexError~~ | 2026-12-06 22:55 | fixed; other faults A-12 |
| ~~C-9~~ | ~~Display traffic to the BIS-34D~~ | 2026-12-06 21:13 | none on this 410; `PROTOCOL.md`; format is H-8 |
| ~~C-10~~ | ~~What the audio pairs carry; address 18~~ | 2026-12-06 18:17 | `PROTOCOL.md`, "Physical layer", "Address 18" |
| ~~C-11~~ | ~~Addresses 00, 01; word 0x0005~~ | 2026-12-06 00:24 | alert words 05 / 01; `PROTOCOL.md`, "Alert words" |
| ~~C-12~~ | ~~Transfer return "at count + 2 ring periods"~~ | 2026-12-06 17:35 | refuted; `BEHAVIOUR.md` R10; rest is B-25 |
| ~~C-13~~ | ~~Which option switch is which~~ | 2026-12-06 20:17 | `BEHAVIOUR.md` K; `BENCH.md` |
| ~~C-14~~ | ~~Paging group 70 membership~~ | 2026-12-06 20:00 | default 11, 12, 13 all along; closed by Chris |
| ~~C-15~~ | ~~Caller's ringing tone and called set's ring in step?~~ | 2026-12-06 22:37 | no, two timers; `SOUNDS.md` |
| ~~C-16~~ | ~~Which programming functions are captured~~ | 2026-12-06 | all but B-13; `SCENARIOS.md` F, G |
| ~~C-17~~ | ~~Handoff leads: System 25 section, link patent, check algorithm, pinout~~ | 2026-12-04 | `SOURCES.md`, handoff status |
| ~~A-14~~ | ~~`BEHAVIOUR-SEQUENCES.md` still prose by section~~ | 2026-12-07 01:10 | rewritten as tables, one row per case; section 0 keeps only the measurements behind R1 to R11; section numbers unchanged. Old text: `backups/2026-12-07_0058_...tar.gz` |
| ~~A-15~~ | ~~Compress the 5.7 GB of raw `.csv` captures in place~~ | 2026-12-07 01:10 | agreed by Chris; 124 files to `.csv.zst`, 5.74 GB to 0.79 GB, each verified byte for byte; `captures/INDEX.md`, "The raw sample files" |
| ~~A-4~~ | ~~Is every alert word preceded by 0x0000 one poll earlier? The lone 0x0000 5.1 s after 0A~~ | 2026-12-07 | yes, 368 of 368; the lone 0x0000 is a ring tick with the alert left out, the same after 8B and 93, and lone zeros are common; `PROTOCOL.md` 4.4; `notes/analysis-2026-12-07/A-3_timing-study.md` section 7. Rest (58 unexplained) is A-3 |
| ~~A-4b~~ | ~~Flag-bit census for A-2: every frame with bit 14 or 15, three polls each side, "stray burst" lines included~~ | 2026-12-07 | done; `notes/analysis-2026-12-07/A-4b_flag-bit-census.md`; result in A-2; rest is B-42, A-17, A-18 |
| ~~A-6~~ | ~~Rebuild clean set sounds from the recordings; test the patent's generator model (15 kHz clock, 20 Hz modulation)~~ | 2026-12-07 | done, numerically only: `notes/analysis-2026-12-07/A-6_sound-synthesis.md`, `tools/synth_sounds.py`, examples in `sounds/`; recipe in `SOUNDS.md` R8. The patent's architecture holds, its 15 kHz divider and common 20 Hz do not (`SOUNDS.md` 1.1 rule 7). Rest is B-33, B-43, B-44, H-14, A-19, A-20, D-21 |
| ~~A-7~~ | ~~The 3906.25 Hz divider idea for the 410's tones (divide by 11, 9, 8, 6) [I]; one DTMF generator per line circuit [I]~~ | 2026-12-07 | the ratios 11 : 9 : 8 : 6 on one clock of 3906.434 Hz are [M]; that clock being 1 MHz / 256 stays [I]. DTMF: integer dividers and a clock per line are [M] (lines B and D [M1]); "one generator per line circuit" and the 80 kHz stay [I]. `SOUNDS.md` sections 2 and 3; A-6 report 4, 5. Rest is A-19 |

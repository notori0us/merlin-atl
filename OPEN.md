# OPEN.md: open questions, ideas and decisions

The one list; nothing open is kept anywhere else. One line per item. The measured
detail behind an item is in the document that owns the subject (`PROTOCOL.md`,
`BEHAVIOUR.md`, `SOUNDS.md`) or in the log (`notes/INDEX.md`); captures are cited by id
(`captures/INDEX.md`). What may be done on the bench: `BENCH.md`, "Rules".

**Short version (2026-12-07).** Passive capture is nearly complete, so most of what is
left is small.

- Waiting for Chris: the order of the build phases (D-1), whether and when to drive a
  set (D-2), hardware purchases (D-3), pulling the cartridge and a brief power cut
  (D-9, D-15), the cartridge battery (D-10), the two hypotheses (D-11), the bench
  state (D-12), opening a set (D-18), refreshing the sagitta snapshot (D-20).
- Two untested hypotheses from cross-reading, both [I]: the alert code is the ring
  word of US 4,477,697 (A-1); bits 14 and 15 are a retransmission scheme (A-2).
- Cheapest next bench items: B-11 (two unrecorded sounds), B-8, B-10, B-12, B-30.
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
| 37 | LONG, full, D2, H L L | M 0.30-0.35 s, silent to 0.60 s, H 0.2 s, L 0.5 s (added after the audit) |
| 93 | LONG, lower, D2, M M M | the 97 figure, about 9.5 dB down |
| 83, A3, C3, E3, 03, 23, 43, 63 | LONG, lower, D0, suffix = bits 7-5 | silent 0.6 s, then three slots: bit 5 slot 1, bit 6 slot 2, bit 7 slot 3; 83 = M M M |
| 0E | SHORT, full, D1, medium, unmodulated | 0.6 s steady 758 Hz, no 20 Hz lines |
| 0A | SHORT, lower, D1, medium, unmodulated | the same, 12 to 13 dB down |
| 96 | SHORT, full, D2, modulated | one warbled burst of 0.2-0.27 s |
| 92 | SHORT, lower, D2, modulated | 0.198 s warble, about 10 dB down |
| 05 | STEADY, full, medium, unmodulated | steady 758 Hz until the stop word |
| 01 | STEADY, lower | the same, 12.6 dB down |
| D6 | SHORT, full, D2, low (if the STEADY table applies), modulated | not recorded. Prediction: about 0.2 s near 545 Hz, warbled. Manual: "single, low-pitched ring" [D] |
| BE | SHORT, full, D3, "special", modulated | not recorded; "two beeps" (Chris 2026-12-05) |
| 00 | OFF | the stop word |

Weak points: the M5/M6 frequency table is given for STEADY only, so D6 and BE rest on
an extra assumption; the patent's "inside call" prefix D2 is the 410's transfer ring
and short reminder; FIG. 3 to 5 are not in `patents/fig/`; measured tones are 1 to 3 %
above the patent's.

To verify: record D6 and BE (B-11); check the decode against all 22 alert bytes in
`captures/*.txt`; read FIG. 3 to 5; send unseen codes to a driven set (H-5); B-12.
From O-49, O-72; frozen handoff 2.3.

### A-2. Bits 15 and 14 in both directions are a retransmission scheme [I]

Hypothesis: control bit 15 = "no valid reply to my last poll" (the accepted reading at
unplug and power-up), status bit 15 = "your last frame was bad", bit 14 = acknowledges
the other side's flag. This would be the scheme the link patent describes without
giving the encoding. The log had filed these frames as glitches; all have valid CRCs
[M, lines re-checked 2026-12-07]:

| Capture | Line | Control word | Status word | Context |
|---|---|---|---|---|
| `2026-12-06_023736` | 1142-1143 | `c043` in the control slot (the set's reply after a garbled control frame), then `8100` | `4043` | display set just plugged in |
| `2026-12-06_140832` | 77 | `8a80` (the previous `1a80` again, with bit 15) | `4043` | idle scan |
| `2026-12-06_173954` | 1330 | `9100` | `4042` | idle |
| `2026-12-06_173954` | 1339-1341 | two undecodable frames, then `d920` (sent as `1920` 75 ms earlier) | `c042`, `c042`, `4042` | |
| `2026-12-06_212132` | 500 | `9100` after a corrupted exchange | `4143` | line 11 going off hook |

Every answered control word with bit 15 drew status bit 14. Status bit 15 came only
after an unreadable control frame and in a first reply after plug-in. Control bit 14
came once, after two status words with bit 15.

To verify: the census A-4b, then H-3. No control experiment exists. From O-39, O-48.

## 2. Needs the bench as it is (B)

| Id | Open | What would settle it | From |
|---|---|---|---|
| B-1 | Standard Features personality: the 410 without the cartridge | D-9, then captures of intercom, ring and lamps | O-1, T23 |
| B-2 | Brief power cut with the 10-button set attached ("peculiar ringing" [D]) | D-15, then data pair and microphone during a short cut | O-2, T24 |
| B-3 | Conference after Transfer; why the 3 -> 8 step of a held conference waits 0.85 to 2.0 s | one capture; more runs against phase bit and scan position (A-3) | O-3, T9 |
| B-4 | Administration refusals other than "line in use" (code D6) | captures of refused steps that need no `*99` | O-4, T15 |
| B-5 | Does the self-test at T need the link? | hold T with pins 1-2 open at the breadboard; changes wiring, ask Chris | O-5, T18 |
| B-6 | Off hook just before a transfer ring arrives | one capture | O-6, T19 |
| B-7 | Stored numbers: the `*95` + `#60` button does nothing; Transfer and flash characters; 16-digit limit (17 accepted); `#60 *90` in P without Administer | re-read both guides on `*95`; a data-pair and a pins 4-5 capture each | O-7, T22 |
| B-8 | Does the 410 give up a stopped Auto Dial after about 4 s, or did the late press release the line? Delay from second press to digits | data pair: press, wait 10 s, press; repeat at 2 s | takes 13, 15 |
| B-9 | Lamp 93 = 1 at an on-hook Auto Dial in take 14, absent at 21:06. Likely line 10's own busy lamp on button 54, reprogrammed at 21:04 [I] | an on-hook Speaker press at defaults (93 = 1 expected) | take 14 |
| B-10 | Intercom error tone [M1]: which control words, which first digits; same sound as Intercom 99 on 2026-12-06 01:05? | data pair of Intercom + 5 and + 99; a second pins 4-5 recording | take 11 |
| B-11 | Sounds not recorded: refusal ring D6; two beeps BE (seen only at System Reset); self-test ring; a membrane set's ring; busy for own number; the pager's side of a loudspeaker page; hold-music path | microphone with data pair; pins 4-5 for tones. D6 and BE also test A-1 | O-25 |
| B-12 | First burst of the transfer ring: 0.22 s (code 97) or 0.30-0.35 s (code 37)? | one quiet take, both codes, one method. A-1 predicts 0.2 s | takes 2, 10, 10b |
| B-13 | Never captured: `*76`, `##`, `*92`, `*73` / `*74`, `*32` seen from the set, `#*` on a button-free set | one capture each | O-8, T2 |
| B-14 | Call Pickup of a call ringing only elsewhere; conference with an intercom party; transfer to a busy station; live calls on Lines C, D | captures; C and D need two more gateway ports | O-9 |
| B-15 | Toll restriction: third and later digits; tones judged by ear only | dial attempts on pins 4-5 | O-10, T6 |
| B-16 | What lamp value A looks like (0.85 s in `2026-12-06_211530`) | Chris watches while pressing a held line's button on hook | O-11, T19 |
| B-17 | Lamp flash cadences: none measured (patent candidates: `SOURCES.md`) | phone video, or a photodiode on the AD3 beside the data pair; A-8 | O-12 |
| B-18 | Two keys at once; status bit 9 | a two-key capture | O-14 |
| B-19 | A test call never showed on line 11 while it was off hook on Intercom (`2026-12-06_170827`) | repeat once | O-16 |
| B-20 | Audio pairs: who supplies the DC bias, impedance, levels | meter with a set on a call; scope with a known load | O-30 |
| B-21 | Source of the whine from the membrane sets' speakers | plug one straight into a jack, no tap or scope | O-31 |
| B-22 | Electrical loose ends: resistances 3-4, 3-7, 4-7; pin 6 to mains earth; tap cords straight or reversed; breadboard rows; set supply current; the patent's 300 ohm against the unstable 1-2 reading | meter. Supply current needs a written hookup and Chris's agreement | O-32 |
| B-23 | Empty selection list: marker moved to Intercom after the next call (18:51) or at once (20:29) | repeat, note whether a call was up | O-17, T13 |
| B-24 | Line selection entry ended after one line was pressed three times | repeat with a deliberate double press | O-18 |
| B-25 | Transfer Return: 3 s spread at one count; 26 s once; does the first ring wait for the ring cadence? | several runs at one count in one capture; A-3 | O-19, T11 |
| B-26 | Hold reminder: timed from Hold or from hang-up; why it repeats every 62.8 s | runs with different Hold-to-hang-up gaps | O-20, T10 |
| B-27 | Power-up: the log's 3.7 s to the first lamp words (`2026-12-05_002832`) reads 6.45 s in the file (re-read 2026-12-07), like the 6.6 to 6.8 s of the two later captures; where 3.7 s came from is unexplained. Purpose of the 0x9000 words; the 1.66 s pause seen once | `PROTOCOL.md`, "Port life cycle"; one more power-up with a stopwatch | O-22, X-10 |
| B-28 | Unplug: ten flagged polls decoded (`2026-12-05_134154`, poll slots lost in the transient) or twelve (`2026-12-06_190225`, twice). Both are measured | one clean unplug per set model | X-9 |
| B-29 | `8A=1` for one second while leaving administration (`2026-12-06_011212`) | repeat | O-23 |
| B-30 | Who heard "BEEP.... BEEEP" in T4; why one 97 word sounded "short long, gap, short long" on 2026-12-05 | ask Chris once | O-24 |
| B-31 | Are alert sounds really absent from pins 7-8? | repeat take 1 with the probes on 7-8 | O-26 |
| B-32 | Shortest hand-keyed DTMF digit; why two of four `#` presses gave no tone | data pair and pins 4-5 in two takes of the same tapping | O-27 |
| B-33 | Exact waveform of the ring tones | synchronous average of the microphone data (A-6); probing the sounder is D-18 | O-28 |
| B-34 | Hands-free on pins 7-8 with both ends talking | a scripted two-talker recording | O-29 |
| B-35 | "Other" jack pin map (parked, D-7) | continuity on an unplugged set, then DC by meter, then scope on safe pins | O-33 |
| B-36 | Which settings are lost at power-off, one by one; state of the cartridge battery | D-10. Low value: a fault, not behaviour | O-34 |
| B-37 | Line 12's line assignment and programming were never looked at | administration read-back | O-35 |
| B-38 | Recall with a second set bridged: did line 11 hang up, or was it dropped? | ask Chris, or repeat with the tap on line 11 | O-36, T7 |
| B-39 | Line 10's busy lamp on line 11 moved 86, 8A, 86; the marker on Line C at 19:05 | re-read the captures near 17:08 and 19:15 for a power-up or programming keys | O-15 |
| B-40 | Did `#24` redial in `2026-12-06_154242`? `SCENARIOS.md` row D11 has no capture | ask Chris; one capture | captures audit |
| B-41 | No level has been compared across microphone files | one take with every alert and fixed controls | log 22:23 |

## 3. Needs driving the line, or hardware not on the bench (H)

Nothing here starts before the written plan of D-2 is agreed, except H-1 (a scope
hookup, itself to be agreed) and H-8 to H-10 (documents, purchases).

| Id | Open | How | From |
|---|---|---|---|
| H-1 | Recall flash length, ring detection, loop-current cut on the outside-line side | scope on a line jack; ringing voltage exceeds the AD3 range, so a divider and a written hookup | O-37, T7 |
| H-2 | Link tolerances: reply-delay window, poll period, levels and common mode, who supplies the idle bias | a device that drives the pair | O-38 |
| H-3 | Meaning of bits 14 and 15 (A-2); behaviour on a CRC error | corrupt or withhold single frames | O-39 |
| H-4 | Hook-switch threshold between 50 and 200 ms; shortest key press the 410 accepts | a fake set | O-40, T19 |
| H-5 | Sweep a set: lamp values 9, B, C, E and 7; every alert code (A-1); addresses 00-7F, B0-FF, 19, 18, 80 / 90 / A0 | a home-made control unit on one set (PLAN phase 6); the AD3-outputs variant falls under the same rule | O-13, O-41 |
| H-6 | The driver design on paper: powering a set without the 410, levels, test ladder | this is the written plan D-2 needs; input in `DESIGN.md` | O-42 |
| H-7 | Listen-only decoder on the owned ESP32-C3 (PLAN phase 5) | receiver half of the line interface; hookup written down first | O-43 |
| H-8 | Display wire format; not learnable from this 410 | a System 25 V2 or Merlin II control unit, or documents | O-44 |
| H-9 | Equipment-bound features: Hands-Free Unit, Headset Adapter, General Purpose Adapter, Type II and III cartridge functions, a 5-button set, Models 206 / 820, a second tap | purchases | O-45 |
| H-10 | A better microphone (the Blue Yeti did not enumerate); online recordings (none found) | D-13 | O-46 |
| H-11 | Does anything beyond bit 0 of the idle code tell the 410 the set model? | a fake set with other idle codes | O-14 |
| H-12 | What a set needs from a control unit to work at all | first rung of driving a set | log, hardware options |

## 4. Analysis of what is in the folder (A)

A-1 and A-2 are in section 1.

| Id | Open | From |
|---|---|---|
| A-3 | Timing study over all captures: alert word against lamp word; one 5.125 s grid across calls?; transfer-return, hold-reminder and conference-hold delays; reminder repeat after Speaker in P (3.2 s or 5.125 s) | O-21, O-47 |
| A-4 | Is every alert word preceded by 0x0000 one poll earlier? The lone 0x0000 5.1 s after 0A | O-50 |
| A-4b | Flag-bit census for A-2: every frame with bit 14 or 15, three polls each side, "stray burst" lines included | O-48 |
| A-5 | Replay every capture through the simulator; proof-read every `SCENARIOS.md` row against its capture | O-51 |
| A-6 | Rebuild clean set sounds from the recordings; test the patent's generator model (15 kHz clock, 20 Hz modulation) | O-52 |
| A-7 | The 3906.25 Hz divider idea for the 410's tones (divide by 11, 9, 8, 6) [I]; one DTMF generator per line circuit [I] | O-53 |
| A-8 | Lamp cadence against the phase bit (with B-17) | O-54 |
| A-9 | Documents not yet read or obtained: the table in `SOURCES.md` | O-55 |
| A-10 | Manual contradictions: quick reference p. 40 against p. 25 on paging-group lamps; "every minute" against 62.8 s | O-56 |
| A-11 | Second-hand claims kept [?]: adjunct port on an outside line or as modem dial-in; tone on an adapter phone during the set's call; Basic / Join switch | O-58 |
| A-12 | ~~Tool faults that can mislead (`dtmf_bursts.py`, `timeline.py`, decoder artefacts)~~ fixed 2026-12-07; what remains (bad defaults `--ch 1`, `--range 5`; clock offset not stored) is in `tools/README.md` | captures audit 3 |
| A-13 | "A new address 01 also appeared" in `2026-12-04_235323` is not supported by the file; alert 01 itself is solid | captures audit 1.3.3 |

## 5. Decisions for Chris (D)

Decided rows stay so nobody reopens them by accident.

| Id | Decision | State | From |
|---|---|---|---|
| D-1 | Order of the work after the reorganisation | Open; `PLAN.md` phases 5 to 9 are a recommendation | O-60 |
| D-2 | Whether and when to drive a real set; approval of the written hookup | Not now (Chris 2026-12-06, in the session, not in the log). Needs H-6 first | O-61 |
| D-3 | Hardware: owned ESP32-C3 first, a Pico-class board for the control unit, later a PCB | PCB is Chris's wish; the rest is agent advice (`DESIGN.md`); nothing bought | O-62 |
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
| D-18 | Opening a set (photograph the board, probe the sounder) | Open; never asked | handoff 6 |
| D-19 | Idea: "micro merlin (SIP phone to a single merlin line, simplified feature set)" | Noted for the future by Chris 2026-12-07 (in the session); not a phase. `DESIGN.md` section 1 | session |
| D-20 | Refresh the snapshot on sagitta: it was copied before the 2026-12-07 compression and table rewrite, so it still holds the 5.7 GB of `.csv`; the `.csv.zst` files on lyra have no second copy | Open; touches another host, so Chris to say | session 2026-12-07 01:10 |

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

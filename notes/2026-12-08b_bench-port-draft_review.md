# 2026-12-08b: review of BENCH-PORT-DRAFT.md

Independent review, paper only. No hardware touched, no hardware tool run. Datasheets
were opened this time (table in section 3). The draft was not edited.
Tags as in the project; "computed" = my own arithmetic from the draft's part values.

## 1. Verdict

- **No, not as it stands.** One check is missing that protects a set from reversed
  48 V (F1), and the line driver as specified (74ACT125 in DIP-14) is not a part anyone
  makes today (F2).
- The electrical design itself holds: I recomputed send levels, thresholds, bias and
  feed and got the draft's numbers. The comparator and Pico claims match the datasheets.
- Change first: F1 (one meter reading), F2 (choose the buffer part), F3 and F4 (laptop
  sleep, earthed supply), then the corrections F5 to F11 in the text and the ladder.

## 2. Findings

### F1. BLOCKER: nothing proves which breakout terminal reaches the set's pin 3

- Draft: section 4 and rung 4 read polarity "at the jack" with the meter, then a set is
  plugged in. D1 guards against swapped supply leads only.
- Fact: on an 8-position jack the mirror image swaps 3 with 6 (and 1-8, 2-7, 4-5). A
  breakout labeled the other way round, or a reversing cord, puts supply plus on the
  set's pin 3 and minus on pin 6: 48 V reversed into the set. Rung 4 cannot see this;
  it only checks our strip against the breakout's labels. `BENCH.md` section 3 and
  `OPEN.md` B-22 both record "cords straight or reversed, breadboard rows: not
  confirmed [?]". Whether a set survives reversed 48 V is [?] (the BIS-10 read open on
  pins 3-6 in one lead direction, `notes/2026-12-07c` 19:56, which may or may not be a
  protection diode).
- Fix: before rung 4, plug the breakout that will be used, through the cord that will
  go to the set, into a 410 station jack with no set. Mark the terminal that reads
  -48 V and the one it is read against. The feed strip must put the same sign on the
  same two terminals. Add as rung 3c; stop if the marks do not match the labels 3 and 6.

### F2. SHOULD FIX (buying): the 74ACT125 does not exist in DIP as a current part

- Draft: 3.2 and section 10, "74ACT125 (ACT, not HC, AC or AHC), DIP-14".
- Fact: TI's SN74ACT125 (SLVSKF7, Nov 2025) comes in TSSOP-14 and WQFN-14 only. The DIP
  versions (onsemi 74ACT125PC, MC74ACT125NG) are obsolete, sold from old stock through
  resellers (distributor listings, not a datasheet).
- Options, one to be chosen before ordering:

  | Option | Good | Bad |
  |---|---|---|
  | SN74ACT125PWR on a TSSOP-14 to DIP adapter | the part the draft's numbers are for | soldering 0.65 mm pitch |
  | Old-stock DIP 74ACT125 | drops in | obsolete, reseller stock; that maker's datasheet not opened |
  | SN74AHCT125N (DIP, active) | TTL inputs (VIH 2.0 V), drops in | weaker: tested at 8 mA only (we draw 10), output resistance up to 70 / 45 ohm, so 2.90 / 1.64 V worst case (1.26 V) instead of 3.07 / 1.58 [computed]; clamp rating 20 mA against 50 mA, see F5 |
  | SN74ACT244N (DIP-20, two enables of four buffers) | ACT drive, fits the two-enable scheme | TI status "Last"; output clamp rating 20 mA |

- The draft's "not AHC" is right; AHCT and HCT have TTL inputs and would switch, but the
  resistor values would have to be re-picked from a rung 2 measurement.

### F3. SHOULD FIX: the laptop going to sleep is the "USB pulled with 48 V on" case

- Draft: section 7 "lyra sleeps or the bridge dies: fillers; a steady alert is stopped".
  3.5 lists USB pulled as "not known to be harmless [?]" with the rule "48 V off first".
- Fact: lyra on battery sleeps on idle ("Standby, then hibernate",
  `laptop-setup/power/CLAUDE.md`), and rule 10 keeps it on battery. Rung 13 asks for one
  hour idle. If the port's 5 V goes away in sleep (not checked on this laptop) the Pico
  and U1 lose power with the set still fed, with nobody having touched a cable.
- What the set then sees [computed, I]: each wire tied through 180 ohm and U1's output
  diode to the dead 5 V rail, so both wires sit near 0.6 to 1 V. The set feeds about
  0.1 mA per wire through its 21.5 kohm bias. US 4,454,383 FIG. 2 has series diodes
  (206, 207, 212, 213) between the line and the transmitter, so an idle transmitter
  cannot source into our dead rail [D, if the real set is built like the patent].
  Probably harmless; the draft's 0.5 V figure is about right.
- Fix: the bridge holds a sleep inhibitor (`systemd-inhibit --what=sleep:idle`) for as
  long as the port is open, and rung 0 checks it. Add to rung 3: USB cable left in and
  the laptop suspended, wires recorded. Change the stop procedure to "`X` (polls off),
  then SW1 off": as written, "SW1 off first" sends polls into an unpowered set at the
  end of every session (seen once on the 410 without harm [M1], otherwise [?]).

### F4. SHOULD FIX: with an earth-referenced supply the fuse is not in the fault path

- Draft: section 4, checks 1 and 2; "If not [open], it cannot be used ... while lyra
  charges or the AD3 is on."
- Fact: if the supply's minus is tied to earth inside the supply (a link on a bench
  supply, a three-wire adapter), then any earth on lyra closes plus, pin 6, board GND,
  USB, lyra, earth, minus. That loop does not pass through F1, which sits after the
  supply. The Korad can deliver 5 A into it.
- Fix: make checks 1 and 2 hard stops, not conditions. Add to the rules: nothing earthed
  on lyra during a session (no charger, monitor, dock, wired Ethernet), as
  `DRIVE-AD3-DRAFT.md` section 4 already says. Korad: set the limit to 0.10 A before
  connecting anything, enable its output with SW1 off, read the voltage, then SW1.

### F5. SHOULD FIX: clamp currents in a plug transient are about twice the draft's

- Draft: 3.4 and section 7: at -7.7 V "46 mA into a U1 output through Rd", at +10.8 V
  "26 mA through Ru"; "rated about 50 mA".
- Fact [computed]: all four outputs have a diode to each rail, so both resistors on a
  wire conduct in either direction.

  | Wire at | Through Rd | Through Ru | Per wire | Both wires | Rating (TI, absolute maximum) |
  |---|---|---|---|---|---|
  | -7.7 V | 47 mA | 39 mA | 86 mA | 171 mA out of the GND pin | 50 mA per output, 200 mA GND pin |
  | -5 V for 50 to 70 ms | 29 mA | 24 mA | 53 mA | 105 mA | as above |
  | +10.8 V | 34 mA | 28 mA | 62 mA | 124 mA into the 5 V rail | as above |

  The 50 mA figure is right for TI's part, but it is a damage limit, not a working
  rating, and the capture's peaks "may be higher" (`PROTOCOL.md` 2.1). With an AHCT125
  or ACT244 the limit is 20 mA and every row exceeds it.
- Not in the draft: the positive case pushes up to 124 mA into the USB 5 V rail, more
  than the board draws, so the rail rises; the Pico's VSYS limit is 5.5 V. How much
  current that one +10.8 V event could supply is [?] (header only, M1).
- Not in the draft: the same path opens with no plugging at all if the set's pin 6
  contact is open while pin 3 is made (loose terminal, broken cord conductor). The
  set's supply current then returns through its data pins and U1's diodes.
- Fix: correct the numbers; keep SW1-off-first; add "tug test on terminal 6" to rung 4;
  U1 in a socket with spares as planned. No clamp part is proposed here: the draft's
  reason for leaving one out (an easier path for the set's pins) stands.

### F6. SHOULD FIX: LED2 is drawn on the set side of Rf, so the current meter reads high

- Draft: 3.1 schematic; 3.2 "Fluke across it: mV / 22 = mA"; rung 6 "22 mA = 0.49 V".
- Fact: as drawn the LED branch joins after Rf (the drawing is ambiguous: its vertical
  line lands on the Rf symbol). Its 2.2 mA then flows through Rf: 0.53 V idle instead
  of 0.49 V, 0.38 V instead of 0.33 V [computed]. A 10 to 15 % error on the reading
  B-22 is waiting for.
- Fix: join LED2 + R18 between D1 and Rf, and say so in words. It still shows the
  set's stored charge after SW1 opens. Read Rf with the Fluke first (5 % part). F1 adds
  3.7 ohm cold to the feed (Littelfuse 218, 160 mA): feed is about 26 ohm, not 22.

### F7. SHOULD FIX: two expected values in the ladder would trip their own stop rules

| Rung | Draft expects | Actual [computed] | Why |
|---|---|---|---|
| 2 | idle 1.65 V, stop if off by more than 0.15 V | 1.48 V with the AD3 on | each scope input is 1 Mohm to ground against our 113 kohm bias. By meter alone (rung 1): 1.64 V |
| 8 | stop if a wire is above 3.3 V | 3.38 / 1.74 V at a 5.5 V rail | a USB-C port may give 4.75 to 5.5 V, not 5.25 (secondary source, section 3) |

Full range of the driven level, 4.75 to 5.5 V, TI's worst-case output resistance
(33 / 21 ohm), 1 % resistors [computed]: 2.85 / 1.53 V (1.32 V) to 3.45 / 1.71 V
(1.74 V), middle 2.19 to 2.58 V. The 410 gives 3.05 / 1.6 V [M1]; a set is known to
answer down to 0.65 to 0.79 V [M]; above the set's own 3.15 / 1.55 V nothing is known
[?]. Fix: rung 2 expects 1.48 V; rung 1 notes the rail and rung 8 is not started above
5.3 V without Chris's word.

### F8. SHOULD FIX: the serial link can start polls by accident

- Draft: section 5: one-letter commands (`G` starts polling), "serial port as a plain
  file".
- Fact: a tty opened as a plain file has echo on by default; every `P` line the Pico
  sends comes back to it as input. ModemManager 1.24 is installed on lyra (inactive
  now); when running it may write to a new ttyACM port.
- Fix: the bridge sets the port raw with echo off before the first read; commands are
  whole words with the sequence number (`GO 1234`), and the firmware ignores a line it
  cannot parse completely.

### F9. SHOULD FIX: the engine sends bit-15 words to the set by itself

- Draft: rung 14 keeps damaged frames and bits 14, 15 (H-3) for "later, each with its
  own agreement".
- Fact: `ControlUnit::receive()` with `None` for one poll starts the flagged run: the
  last word again with 0x8000 for up to 12 polls (`cu/mod.rs`, `flag_left`). One bad
  reply in rung 12 does it. Real sets have answered such words on the 410 (seven of
  seven, status bit 14 [M]), so this is not new to a set, but it is H-3 traffic.
- Fix: say so in rung 12 and let Chris agree to it there, or have the bridge repeat the
  last good reply for a single miss during the first runs.

### F10. SHOULD FIX: Rf in a short, and the fuse's rating

- Draft: section 4: "105 W for the milliseconds of a dead short"; fuse "rated for 60 V
  DC or more".
- Fact (Littelfuse 218 table): at 10 times rating the fuse takes 20 to 300 ms. A 0.5 to
  1 A adapter limits the short to 3 to 6 times rating: 0.15 to 10 s, during which Rf
  carries 5.5 to 22 W. An adapter that cuts out and retries may never open the fuse.
  The series has a 250 V AC rating only; no DC rating is given.
- Fix: Rf 22 ohm 5 W wirewound. Either name a fuse with a DC rating or drop that
  requirement in section 10.

### F11. SHOULD FIX: step 2b details

- Scope: `BENCH.md` section 2 says channel 2's leads were left reversed tonight ("to be
  swapped back, not confirmed"). With that, pair voltage is ch1 + ch2, not ch1 - ch2 as
  section 6 says. Check on test A0.
- Level: two dial-tone frequencies at 131 mV rms each peak at 0.37 V, above the draft's
  own 0.3 V limit. Play one tone at a time or raise the limit knowingly.
- R1: with the Triad SP-70 named in the log (72 and 92 ohm windings) R1 is 26 ohm for
  the conversation pair, a value not in the parts list; on the paging pair the source
  is 164 ohm with R1 = 0, not the 410's 55 ohm.
- Hazard not listed: the RCA shell and T1's primary are laptop ground, which is pin 6.
  Either one touching terminal 3 shorts the feed through the laptop, as a scope ground
  lead does.
- 48 V or DC into the headphone jack: only through T1's insulation (SP-70: 1500 V test,
  150 V DC working). No other path found. The pairs carry no DC across them [M1], so
  the secondary sees none.
- Levels, impedances and the dummy set agree with the log (190 ohm, 720 to 750 ohm,
  186 mV peak, 125 mV and 0.6 V peak to peak, 221 kohm). The draft's own remark stands:
  Chris decided "bench step no audio" at 23:13; 2b needs his yes.

### Notes

| # | Subject | Finding |
|---|---|---|
| N1 | Load of the set | FIG. 2 of the patent isolates an idle transmitter from the line with series diodes, and the receiver network is "large compared to 300 ohms". On paper the powered set is 300 ohm plus its bias [D]. Supports 3.3; rung 8 still measures it |
| N2 | Pico pins in reset | not floating: output off, input off, pulled low through 36 to 113 kohm (RP2350 9.3). Without R5, R6 both drivers would be on. With 4.7 k the enables sit at 2.9 V or more, above the 2.0 V threshold [computed] |
| N3 | USB plugged in with 48 V on | 5 V is there before 3V3, so both enables are low for the regulator's start-up: both wires 2.25 V, 14 mA per pair, differential 0. Harmless, but not in 3.5 |
| N4 | Firmware | set GP2, GP3 high before making them outputs; a single enable low holds one polarity |
| N5 | Threshold | 0.86 V confirmed. With 1 % resistors, 3.2 to 3.4 V and the LM393's offset: 0.80 to 0.93 V [computed]. No hysteresis: expect chatter on slow edges; sampling mid-cell covers it |
| N6 | Comparator speed | 1.3 us typical at 5 mV overdrive, 0.3 us for a large step; here the overdrive is 0.5 V. Fine against 25 us. The reported gap has 3.1 us steps and reads about 1 us long |
| N7 | Comparator inputs below ground | under -0.3 V "output can be incorrect", no damage up to 50 mA. During a transient the firmware sees garbage, as expected |
| N8 | U1 supply current | four enable inputs at 3.3 V add up to 1.5 mA each (datasheet); irrelevant, but rung 1 will show it |
| N9 | "A Pico pin above 3.4 V" | with the Pico powered its pins stand 5.5 V; unpowered 3.63 V. Pull-ups on 5 V by mistake would likely not kill it; keep the rung 1 check |
| N10 | Tag: edges | "the 410's edges are within one 2.5 us sample [M]": that sentence in `PROTOCOL.md` 2.1 is about the plug transient's samples. All that is known is under 2.5 us; "100 times faster" is not supported |
| N11 | Tag: resistors | "150 ohm (the ones on order)": the log says chosen, "whether ordered: not stated [?]" |
| N12 | Tag: lamps | "the attach sequence clears the lamps [M]": the words are [M], "clear lamp block" is [I] (`PROTOCOL.md` 4.1) |
| N13 | Idle level with a set | computed with 21.5 kohm (BIS sets). The 10-button set, the likely "least-missed" one for rung 5, reads 7.9 Mohm unpowered; its powered bias is [I] |
| N14 | Breakout | "owned: one of the tap's two" takes the tap apart, and step 1 needs the tap |
| N15 | SW1 | small toggles are commonly rated 28 to 30 V DC; a 60 V DC rating narrows the choice. At 70 mA this is a NOTE |
| N16 | Scope lead on pin 3 | the AD3 input limit is 50 V; an adapter that reads above 50 V unloaded leaves no margin. Check 3 should stop there |
| N17 | Engine | needs an allocator (`alloc`), otherwise as the draft says |

### Checked and found right

- Send levels, all rows of 3.3, the level pairs for rung 14, the 163 ohm / 2.29 V
  source, the 62 ohm figure for the 410, both-enables-low, swapped Ru / Rd [computed].
- Threshold 0.86 V, comparator input levels, the 113 kohm to 1.65 V bias, idle 2.24 to
  2.34 V with a 21.5 kohm set, the 410's 57 to 115 kohm bias estimate [computed].
- Feed: 46.8 and 45.7 V at the set, Rf powers, LED current, the 1 kohm test load.
- LM393 on 5 V: unpowered inputs do not feed back (inputs stand 36 V whatever the
  supply), common-mode range and the one-input rule as the draft says.
- Timing: 320 kHz gives 8 ticks per bit and 8000 per poll exactly; 544 samples cover
  frame, a 170 us gap and the reply with 0.33 ms to spare; 15 ms of slack is
  conservative (18 ms by the draft's own table). Linux latency itself: [?] until rung 12.
- Engine: `send()` and `receive()` take and return ten `Option<u16>`, `None` during the
  26-poll power-on pause; `Bench::step()` is the loop quoted; `line_ring(usize)` exists;
  the bare-metal target checked is `thumbv7em`, not the Pico 2's.
- Cited project figures: levels, gap, termination, currents, feed resistance, hot-plug
  counts, audio levels, the -24 V System 25 feed (`manuals/s25.txt`, ATL power feed).

## 3. Datasheet figures verified

| Part | Figure | Datasheet value | Draft | Right? |
|---|---|---|---|---|
| SN74ACT125 | input high threshold | VIH 2.0 V, VIL 0.8 V | 2.0 V | yes |
| | supply | 4.5 to 5.5 V | 5 V | yes |
| | output drop | VOH min 3.7 V at -24 mA, VOL max 0.5 V at 24 mA (4.5 V): 33 / 21 ohm worst | 10 to 25 ohm; worst row 27 / 15 | a little optimistic |
| | output clamp current | IOK +/-50 mA, IO +/-50 mA, VCC or GND pin +/-200 mA, absolute maximum | "about 50 mA" | yes, but a damage limit |
| | unpowered | no power-off isolation listed; output limit VCC + 0.5 V | "outputs clamp to the dead rail" | consistent |
| | packages | TSSOP-14, WQFN-14 | DIP-14 | no |
| SN74AHCT125 | drive, clamp, package | 3.94 V at -8 mA, 0.36 V at 8 mA; IOK +/-20 mA, IO +/-25 mA; PDIP active | not in draft | - |
| SN74ACT244 | clamp, package | IOK +/-20 mA; PDIP-20, status "Last" | not in draft | - |
| LM393 | input range | 0 to VCC - 1.5 V at 25 C, VCC - 2.0 V over temperature | "about 1.5 V below its supply" | yes (25 C) |
| | one input out of range | allowed if the other is inside; inputs to 36 V without damage | same | yes |
| | negative input | -0.3 V limit, 50 mA; "output can be incorrect" | "harmless" | yes, add wrong output |
| | response time | 1.3 us typ (5 mV overdrive), 0.3 us (large step) | none given | - |
| | output | 0.4 V max at 4 mA | pulled to 3V3 by 4.7 k | yes |
| | offset, bias | 5 mV max, 25 nA typ, 250 nA max | not used | - |
| Pico 2 W | VBUS pin | the micro-USB 5 V, direct | same | yes |
| | 3V3 pin | load under 300 mA; regulator in power-save mode by default, more ripple at light load | "ripple from memory" | ripple moves the threshold by a quarter of itself: negligible |
| | VSYS | 1.8 to 5.5 V | not used | see F5 |
| RP2350 | pin state at reset | output off, input off, pulled low (36 to 113 kohm) | "floats" | no, see N2 |
| | 5 V on a pin | 5.5 V max with IOVDD present, 3.63 V without | "may damage" | cautious |
| | erratum E9 (A2 chips) | input enabled and mid-level: about 120 uA holds the pin near 2.2 V; pull-up works; 8.2 kohm or less to ground overcomes it | "pull-ups not affected" | yes |
| Littelfuse 218, 160 mA | resistance, I2t | 3.7 ohm cold, 0.144 A2s | not given | - |
| | opening times | 150 %: 60 min or more; 210 %: 120 s; 275 %: 0.6 to 10 s; 400 %: 0.15 to 3 s; 1000 %: 20 to 300 ms | "milliseconds" at 14 times | tens to hundreds of ms |
| | voltage | 250 V AC, 35 A breaking; no DC rating | "60 V DC" | not available in this series |
| Triad SP-70 | all | 600 : 600 ohm, 72 / 92 ohm, 50 mW, 300 Hz to 100 kHz +/-3 dB, 3 mA DC, 1500 V test | log: 600:600, 300 Hz to 100 kHz | yes |
| USB 5 V | range | 4.75 to 5.5 V at the connector (stated in a TI port-controller datasheet) | 4.75 to 5.25 V | upper end low for USB-C |

Sources:

- https://www.ti.com/lit/ds/symlink/sn74act125.pdf (SLVSKF7, Nov 2025; sections 5.1, 5.3, 5.5, 11)
- https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf (SCLS264R)
- https://www.ti.com/lit/ds/symlink/sn74act244.pdf (SCAS517G)
- https://www.ti.com/lit/ds/symlink/lm393.pdf (SLCS005AH, Apr 2025; sections 5.1, 5.2, electrical tables and their note 1)
- https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf (pinout and power chain sections)
- https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf (9.3, 14.9.1, pin tables, appendix D.5.1)
- https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/0218080MXP_Fuse_(Littelfuse).pdf (Littelfuse 218 series, revised 08/26/20; a mirror, Littelfuse's own site refused the fetch)
- https://catalog.triadmagnetics.com/Asset/SP-70.pdf
- https://www.ti.com/document-viewer/TPS25821/datasheet/power-supply-recommendations-slvscr14792 (the USB voltage sentence, from a search summary; the USB specification itself was not opened)

## 4. Not checked

- Whether lyra's USB-C port drops 5 V in standby or hibernate, and what it presents on
  the line when off.
- The USB specifications themselves; the Pico's crystal tolerance; which RP2350
  stepping the ordered Pico 2 W boards carry.
- Datasheets of the obsolete DIP 74ACT125 parts and of onsemi's current ones.
- The typical output resistance of the SN74ACT125 (the curves are pictures).
- Any Korad document: whether its output floats, and how it behaves at switch-on.
- Any real 48 V adapter, switch, 1N400x or resistor datasheet (no part is named).
- Whether a set has reverse-polarity protection, what it tolerates on its data pins,
  and everything else the draft marks [?] about the sets.
- `DRIVE-AD3-DRAFT.md` was read as context, not reviewed.
- Linux scheduling and USB latency: an assumption until rungs 0 and 12.

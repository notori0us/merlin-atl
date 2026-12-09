# BENCH-PORT-DRAFT.md: one breadboard station port on a Pico 2 W

**Status: DRAFT by an agent, 2026-12-08; revised the same day after an independent
review (`notes/2026-12-08b_bench-port-draft_review.md`) and the parts selection
(`BENCH-PORT-PARTS.md`). Still a draft. Not agreed by Chris. Nothing may be connected
or powered on the basis of this file until Chris has agreed (`BENCH.md` rule 2,
`OPEN.md` D-2). It is input for H-6, not H-6 itself.** Paper work only: no hardware
was touched, no hardware tool was run.

Tags: [M] measured, [M1] measured once, [D] documentation, [I] inference, [?] unknown.
Facts about the sets and the 410 are from `PROTOCOL.md` unless another file is named.
"Computed" = arithmetic for this draft. Datasheet figures are those the review (its
section 3) and the parts file read: marked [D rev] and [D parts]. Anything still from
memory says "not opened".

Steps (Chris, 2026-12-08, `notes/2026-12-08a`): 1 scope-drive test from the AD3
(`DRIVE-AD3-DRAFT.md`, not redesigned here); 2 this port: power and poll one real set
with no 410; 2b voice tests on the same setup (confirmed by Chris); 3 a two-port PCB
(out of scope).

## Changes after review

| Finding | What changed | Section |
|---|---|---|
| F1 which terminal is the set's pin 3 | new rung 3c (reference reading on the 410) and rung 4 compares our feed with it at the set end of the cord; hard stop. The review's own fix holds only for a straight cord, so the comparison is made at the set end | 4, 8 |
| F2 no 74ACT125 in DIP | U1 is SN74ACT244N, two buffers in parallel per output; levels recomputed, Ru and Rd unchanged | 3.1 to 3.3, 10 |
| F3 laptop sleep | bridge holds a sleep inhibitor; suspend test in rung 3; normal stop is `STOP`, then SW1 | 3.5, 5, 8 |
| F4 earthed supply bypasses the fuse | isolation checks are hard stops; nothing earthed on lyra; Korad switch-on order | 4, 7, 8 |
| F5 clamp currents | numbers corrected for both resistors and the ACT244's 20 mA rating; the bench rule and what stays open for the PCB | 3.4, 4, 7, 9 |
| F6 LED2 through Rf | LED2 joins between D1 and Rf; fuse resistance counted in the feed | 3.1, 4 |
| F7 ladder values | rung 2 expects 1.48 V with the scope on; rail range to 5.5 V; rung 8 not started above 5.3 V | 3.3, 8 |
| F8 serial link | port raw, echo off; whole-word commands with the sequence number; unparsable lines ignored | 5 |
| F9 engine sends bit-15 words | bridge holds one missed reply in the first runs; named in rung 12 | 5, 8 |
| F10 short circuit, fuse rating | Rf 5 W; short case redone for the 0.375 A adapter; no DC rating asked of the fuse | 4, 10 |
| F11 step 2b | SP-70 figures, R1 = 22 ohm, one tone at a time, scope polarity check, RCA shell hazard | 6, 7 |

## 1. Answer in short

- The sketch (3-state buffers and resistors to send, two comparators to receive, a
  floating 48 V supply with plus on pin 6) holds up; the review recomputed it and got
  the same numbers. Changed from the sketch: the buffer part, resistor values, the
  receiver network, where the bias comes from, how the reply is sampled, and where
  48 V is allowed to be.
- Send: SN74ACT244N, 180 ohm up, 150 ohm down per wire: 3.09 / 1.57 V around 2.33 V
  at a 5.00 V rail [computed; 410: 3.05 / 1.6 V, M1]. The driver is softer than the
  410's (160 ohm against about 62 ohm [I]) and follows the USB rail.
- Receive: each comparator trips at 0.86 V differential (0.80 to 0.93 V with
  tolerances); the same resistors are the weak idle bias.
- 48 V never enters the breadboard, and no set cord or feed wire is moved while LED2
  is lit. No clamp is fitted on the port.
- First power-up at 24 V from the Korad: it has a current limit and a display.
- The Pico keeps the 25.00 ms grid. The engine on lyra has 15 ms of slack per poll.
- Not settled by this bench: hot-plug at the port (section 9, item 1).

## 2. What the bench must answer

| # | Question | Id | Answered by |
|---|---|---|---|
| 1 | What a set needs to work at all (phase bit, fillers, scan, attach) | H-12 | step 1 rungs 2 to 6; step 2 repeats it without the 410 |
| 2 | The set's own idle level with no control unit; what it does unpolled | H-2, H-12 | step 1 rung 2; step 2 rung 5 (meter) |
| 3 | Level a set needs and tolerates on pins 1-2 | H-2, `DESIGN.md` 6 row 3 | low side: step 1; step 2 rung 14 with resistor pairs |
| 4 | Is the powered set a 300 ohm load | H-2 | step 1 rung 3; step 2 rung 8 |
| 5 | Set's reply level and delay into our end | H-2 | step 2 rungs 8, 9 |
| 6 | Poll-period tolerance of a set | H-2, `DESIGN.md` 6 row 2 | step 2 rung 14 |
| 7 | A damaged frame: what the set does; bits 14, 15 | H-3 | step 2 rungs 12b, 14 (set side only) |
| 8 | Unseen lamp values, alert codes, addresses | H-5 | step 1 rungs 9, 10 or step 2 rung 14 |
| 9 | Supply: does our feed run a set; peak current at full volume; fuse | C1, B-22, `DESIGN.md` 6 row 5 | step 2 rungs 4 to 6, 13 |
| 10 | Does a set run from 24 V | `DESIGN.md` 8 | step 2 rung 5 |
| 11 | Can lyra keep the poll loop over USB | C2, C5 | step 2 rungs 0, 12 |
| 12 | Audio pairs: set as source, speakerphone, 1 to 3 kHz, paging pair, hands-free reply | B-20, `DESIGN.md` 6 row 6 | step 2b |
| 13 | Rapid-flash split, wink of value 5, value 7 | B-17 | side product of step 2 with a camera |

Not answered here: the reply-delay window a 410 accepts (H-2) and the 410's hook and
key thresholds (H-4). Both need a fake set on the real 410.

Step 1 must hand over: (a) the set's idle level and behavior with no polls; (b) the
lowest amplitude that draws clean replies; (c) wire level against amplitude (is the
powered set 300 ohm); (d) reply level and gap into a plain 300 ohm end; (e) whether
fast edges bother the set; (f) which of phase bit, fillers, scan and attach the set
needs; (g) what the set does with both wires near 0 V. (c) decides the resistors in
3.3, (a) the bias, (f) what the Pico sends when lyra is quiet.

## 3. The circuit for step 2

### 3.1 Schematic

    SEND   U1 = SN74ACT244N (DIP-20), 5 V. Two groups of four buffers; each group has
           one enable (low = on). Two buffers in parallel per output (inputs tied to
           the same level, outputs joined), so no buffer is spare.

    GP2 EN1# --+--[R5 4.7k]-- 3V3        GP3 EN0# --+--[R6 4.7k]-- 3V3
               +-- 1OE# (pin 1)                     +-- 2OE# (pin 19)

    group 1  1A1, 1A2 = 5 V    1Y1 + 1Y2 --[Ru1 180]--- W1
             1A3, 1A4 = GND    1Y3 + 1Y4 --[Rd2 150]--- W2
    group 2  2A1, 2A2 = 5 V    2Y1 + 2Y2 --[Ru2 180]--- W2
             2A3, 2A4 = GND    2Y3 + 2Y4 --[Rd1 150]--- W1

    W1 ---+-------------------+------ breakout J1 terminal 1 (jack pin 1)
          |                   |
      [Rt1 150]            C1 2.2 nF (optional, 3.2)
      [Rt2 150]               |
          |                   |
    W2 ---+-------------------+------ J1 terminal 2 (jack pin 2)

    EN1# low: group 1 lifts W1 and lowers W2 -> pin 1 higher = bit 1
    EN0# low: group 2 lifts W2 and lowers W1 -> pin 2 higher = bit 0
    both high: all outputs off = idle

    U1 pins (standard '244 layout, from memory: check the datasheet before wiring):
    1A1-1A4 = 2, 4, 6, 8; 1Y1-1Y4 = 18, 16, 14, 12; 2A1-2A4 = 11, 13, 15, 17;
    2Y1-2Y4 = 9, 7, 5, 3; GND 10, VCC 20.

    RECEIVE   U2 = LM393P, 5 V supply, open-collector outputs pulled to 3V3

    W1 --[R7 47k]---+-- U2a (+)      U2a out --+--[R15 4.7k]-- 3V3
                    +--[R8 180k]-- GND         +-- GP4 RX1  (high: pin 1 above pin 2 by 0.86 V)
    W2 --[R9 47k]---+-- U2a (-)
                    +--[R10 180k]-- 3V3

    W2 --[R11 47k]--+-- U2b (+)      U2b out --+--[R16 4.7k]-- 3V3
                    +--[R12 180k]-- GND        +-- GP5 RX0  (high: pin 2 above pin 1 by 0.86 V)
    W1 --[R13 47k]--+-- U2b (-)
                    +--[R14 180k]-- 3V3

    SUPPLIES   5 V = Pico VBUS (USB), 3V3 = Pico 3V3 OUT, GND = Pico GND
    C2, C3 100 nF at U1 and U2; C4 10 uF on 5 V; LED1 + R17 1k on GP6 (status)

    FEED   on its own terminal strip TB1, not on the breadboard (section 4)

    J2 plus (center) -----------------+------------------- J1 terminal 6 --- one wire --- board GND
                                      |
                                    LED2
                                   R18 22k
                                      |
    J2 minus --[F1]--[SW1]--[D1]------+----[Rf 22]-------- J1 terminal 3

LED2 and R18 join between D1 and Rf, so their 2 mA does not pass through Rf (F6).
J1 terminals 4, 5, 7, 8: nothing in step 2. No 5 V signal goes to a Pico pin.

### 3.2 Parts and what each is for

| Part | Value | Job in plain words | Reasoning |
|---|---|---|---|
| U1 | SN74ACT244N | switches that connect a resistor to 5 V or to ground, or let go | the 74ACT125 is not made in DIP [D rev, D parts]. "ACT": inputs read 2.0 V as high, so a 3.3 V Pico pin drives them [D parts]. Output resistance at most 31 ohm high side, 18 ohm low side per buffer [D parts, computed from VOH / VOL]; two in parallel: at most 16 / 9 ohm. Paralleling buffers of one package with common input and enable is sound [I, not opened]; it halves the unknown in the level and the clamp current per output |
| Ru1, Ru2 | 180 ohm 1 % | set how high the lifted wire goes | 3.3 |
| Rd1, Rd2 | 150 ohm 1 % (Chris's pick; whether ordered is not in the log) | set how low the lowered wire goes | 3.3 |
| Rt1, Rt2 | 150 ohm 1 % in series = 300 ohm | our end's termination; the set's driver works into it when it replies | 300 ohm at each end [D patent]; set end 299 to 307 ohm [M] |
| R5, R6 | 4.7 k to 3V3 | hold both enables off while the Pico is in reset, booting or crashed | a Pico pin in reset is pulled low through 36 to 113 kohm [D rev]: without these both groups would be on. With them the enables sit at 2.9 V or more [computed], above 2.0 V |
| C1 | 2.2 nF C0G, optional | slows our edges to about 0.5 us | the 410's edges are only known to be under 2.5 us [M]; ours would be a few ns. Whether a set minds: [?], handover (e). Fit it from the start |
| U2 | LM393P | two comparators: "pin 1 is clearly higher", "pin 2 is clearly higher"; neither = idle | open-collector outputs pull to 3.3 V directly. On 5 V because its inputs work up to 1.5 V below the supply [D rev] |
| R7 to R14 | 47 k and 180 k, 1 % | shift each comparator's inputs apart so it trips only beyond a set difference; limit current into U2 | 3.4 |
| R15, R16 | 4.7 k to 3V3 | pull-ups for the comparator outputs | 0.7 mA; LM393 holds 0.4 V at 4 mA [D rev] |
| J2 | 2.1 mm DC socket to screw terminals | takes the adapter's plug; center is plus [D parts], checked by meter | section 4 |
| F1 | 160 mA time-lag, 5 x 20 mm | backstop against a short of the feed | section 4 |
| SW1 | toggle | 48 V on and off without pulling plugs | 28 V DC rated part accepted: it breaks 70 mA [I] |
| D1 | 1N4007 | blocks the feed if the supply is wired backwards | costs 0.7 V |
| Rf | 22 ohm 5 W wirewound | copies the 410's feed slope, limits short-circuit current, and is the current meter (Fluke across it: mV / Rf = mA; read Rf itself first, it is a 5 % part) | 410 feed 22 to 23 ohm [M] |
| LED2, R18 | LED + 22 k 0.25 W | lit = 48 V is live, or the set's capacitor still holds charge | 2 mA, 0.1 W [computed] |

### 3.3 Send levels

Vcc = the 5 V rail; Ru and Rd include the buffers (taken as 8 and 5 ohm for a pair
[I]; between 0 and 16 / 9 ohm [D parts]); RL = load across the pair.

    I = Vcc / (Ru + RL + Rd)    high wire = Vcc - I x Ru    low wire = I x Rd

| Case | RL | Current | High / low wire | Differential | Middle |
|---|---|---|---|---|---|
| Set + our 300 ohm, 5.00 V | 150 | 10.1 mA | 3.09 / 1.57 V | 1.52 V | 2.33 V |
| same, buffers 0 / 0 or 16 / 9 ohm | 150 | 10.4 / 9.9 mA | 3.12 / 1.56 or 3.06 / 1.58 V | 1.56 / 1.49 V | 2.34 / 2.32 V |
| same, rail 4.75 V | 150 | 9.6 mA | 2.94 / 1.49 V | 1.45 V | 2.22 V |
| same, rail 5.25 V | 150 | 10.7 mA | 3.25 / 1.65 V | 1.60 V | 2.45 V |
| same, rail 5.5 V | 150 | 11.2 mA | 3.40 / 1.73 V | 1.67 V | 2.57 V |
| No set, or Rt missing | 300 | 7.8 mA | 3.54 / 1.21 V | 2.33 V | 2.37 V |
| 410, set attached | | | 3.05 / 1.6 V [M1] | 1.45 V | 2.33 V |
| 410, empty jack | | | 3.2 / 1.45 V [M1] | 1.75 V | |

All rows but the last two are computed. Ru and Rd stay at 180 and 150 ohm: the
datasheet resistance moves the level by 0.03 V at most.

- Full range with a 4.75 to 5.5 V rail [D rev, USB-C], 1 % resistors and the buffer
  range: 2.91 / 1.50 V (1.41 V) to 3.45 / 1.71 V (1.74 V), middle 2.20 to 2.58 V. A set
  answers down to 0.65 to 0.79 V [M]; above its own 3.15 / 1.55 V nothing is known [?].
  Rung 1 reads the rail; above 5.3 V rung 8 waits for Chris's word. The PCB wants a
  regulated driver rail.
- The 410 rows give its stiffness: 300 x (1.75 / 1.45 - 1) = about 62 ohm [I from M1].
  Ours is 160 ohm behind 2.33 V [computed]. The patent's set isolates its idle
  transmitter with series diodes and has a receiver network "large compared to 300
  ohms" [D patent, per the review], so on paper the powered set is 300 ohm. Rung 8
  reads it.
- Power: 10 mA at 2.4 % duty. Four inputs at 3.3 V add up to 1.5 mA each to U1's
  supply current [D rev]. Nothing gets warm.
- Both enables low at once: each wire at 2.26 V, 15 mA per path [computed]. Harmless.
- Levels for rung 14, into 150 ohm [computed]: 560 / 510 ohm = 0.61 V; 390 / 360 =
  0.82 V; 300 / 270 = 1.02 V; 240 / 200 = 1.24 V; 130 / 110 = 1.86 V.

### 3.4 Receive threshold, idle bias, abnormal voltages

For U2a: (+) = V1 x k, (-) = V2 x k + 3.3 x (1 - k), k = 180 / 227. The output goes
high when V1 - V2 > 3.3 x 47 / 180 = **0.86 V**, whatever the common level. With 1 %
resistors, 3V3 at 3.2 to 3.4 V and 5 mV of offset: 0.80 to 0.93 V [computed, review].
No hysteresis: an edge may chatter; the firmware reads the middle of each cell.

| Check | Value | Against |
|---|---|---|
| Set's reply | +/-1.6 V [M1] into the 410 | 0.86 V is about half |
| Patent's control unit | logic beyond 1.2 V, quiet within 0.5 V [D] | 0.86 V lies between |
| Comparator speed | 0.3 to 1.3 us [D rev] | 25 us bit |
| Inputs at idle (2.35 V) | 1.86 and 2.55 V [computed] | range ends at 3.5 V on a 5 V supply, 3.25 V at 4.75 V [D rev] |
| Inputs with a wire at 3.15 V | 2.50 and 3.18 V | one input may leave the range if the other stays inside [D rev] |
| Load on each wire | 227 k to GND and 227 k to 3V3 = 113 k to 1.65 V | the 410's bias works out as 57 to 115 k to 1.86 V [I from M] |
| Idle, no set | 1.64 V by meter; 1.48 V with the AD3's 1 Mohm inputs on [computed] | 410, no set: 1.66 to 1.85 V [M] |
| Idle, set attached | 2.24 to 2.34 V if the set alone gives 2.35 to 2.47 V through 21.5 k (BIS sets) [I]. The 10-button set reads 7.9 Mohm unpowered [M]; its powered bias is [?] | 2.35 V with the 410 [M] |
| A wire at -48 V (a slip) | 1 mA into each U2 input; 0.3 A into U1 | U2 survives (50 mA allowed [D rev]); U1 and Rd do not. Guard: 48 V is not on the breadboard |

Plug transients (F5). Every U1 output has a diode to each rail, so both resistors on
a wire conduct [computed, as the review]:

| Wire at | Per wire | Both wires | Per U1 output (two per resistor) | Rating [D rev] |
|---|---|---|---|---|
| -5 V for 50 to 70 ms [M1] | 53 mA | 105 mA from GND | 14 / 12 mA | 20 mA per output, absolute maximum |
| -7.7 V, single samples [M1] | 86 mA | 171 mA | 23 / 19 mA | as above |
| +10.8 V [M1] | 62 mA | 125 mA into the 5 V rail | 17 / 14 mA | as above; the rail would rise, Pico limit 5.5 V [D rev] |

Paralleled outputs bring two of the three under the damage limit; none is inside a
working rating, U2 reads garbage meanwhile, and what the set's pins take is [?]. So
the bench does not let it happen: section 4, rule 3. Open for the PCB: section 9.

If handover (a) shows the set alone idles far from 2.35 V, add one resistor from the
middle of Rt1 / Rt2 to a 2.35 V divider; the place is free.

### 3.5 What the set sees when things stop [all I]

| State | Driver | Pair |
|---|---|---|
| Pico in reset, BOOTSEL, or firmware not started | off (R5, R6) | idle, terminated, no polls. A powered set with no polls has not been observed [?]; handover (a) |
| Firmware running, lyra quiet | polls go on | fillers (section 5) |
| Firmware hung in mid-frame | one polarity held, 10 mA DC | a frame that never ends; the set should drop it [D patent]. The watchdog resets the Pico, then as row 1 |
| USB plugged in with 48 V on | both groups on until 3V3 is up | both wires 2.26 V, differential 0, for the regulator's start-up. Harmless |
| USB pulled, or lyra asleep with its port off, 48 V on | U1 unpowered; outputs clamp to the dead 5 V rail | both wires pulled to 0.5 to 1 V through 180 ohm; the set feeds about 0.1 mA per wire. Probably harmless [I, review]; handover (g). Guards: sleep inhibitor (section 5), 48 V off before the cable |

## 4. Power, fuse, ground

| Subject | Design | Reasoning |
|---|---|---|
| Supply | Mean Well GST18U48-P1J: 48 V +/-2 %, 0.375 A, class II, two-prong, 2.1 x 5.5 mm plug with center plus, hiccup overload protection [D parts]. Plus to terminal 6, minus through F1, SW1, D1, Rf to terminal 3 | the 410 gives -48.2 V on pin 3 against pin 6 [M] through about 23 ohm [M] |
| Feed resistance | Rf 22 + F1 3.7 ohm cold [D rev] = about 26 ohm, plus D1's 0.7 V | a little softer than the 410 |
| Voltage at the set | 46.7 V idle (22 mA), 45.5 V in self-test (70 mA) [computed from M currents] | 410: -47.32 and about -46.0 V [M] |
| Dead short at the jack | asks 1.8 A; the adapter gives at most its overload level (rated 0.375 A; trip level not read) and goes into hiccup. Rf: 3.1 W at 0.375 A, 5.5 W at 0.5 A [computed] | Rf is 5 W, so it holds for as long as it takes to see LED2 blink. F1 sees about 2 to 3 times its rating in bursts and may never open (275 %: 0.6 to 10 s [D rev]) |
| F1's real job | the Korad (5 A): 24 V into a short is 0.9 A, 30 V is 1.1 A, 6 to 7 times rating: opens in under 3 s [D rev], Rf at 18 to 29 W meanwhile | the Korad's 0.10 A limit is the first guard; F1 covers a wrong limit setting. The fuse series has a 250 V AC rating and no DC rating [D rev]; at 48 V and under 2 A none is asked for [I] |
| F1 and switch-on | the set's capacitor [M: "capacitor charging"] charges through 26 ohm; the fuse's 0.144 A2s [D rev] allows about 3000 uF [computed] | the adapter may hiccup once at switch-on [I] |
| What the fuse does not do | protect U1, U2 or the set's electronics | |
| Where 48 V lives | J2, F1, SW1, D1, Rf, LED2 on terminal strip TB1; one insulated wire to J1 terminal 3, one to terminal 6. Terminal 3 has no other wire and gets tape over its screw | the old rule, made physical: nothing on pin 3 except the feed |
| Ground | board GND to J1 terminal 6 by one screwed wire. Pico GND, USB shield, lyra, AD3 ground and minus leads, later the RCA shell, all are pin 6 | pin 6 is the reference of the data pair [M]. The supply must float: its plus becomes ground |
| Is that sound | yes, if the supply's output has no path to earth and nothing else on the bench is earthed. If the supply's minus were earthed, any earth on lyra would close a loop that does not pass through F1 (F4) | hard-stop checks below |
| AD3 and Pico share ground twice | through lyra's USB and at pin 6 | a small loop; harmless at these levels [I] |
| The 410 | never connected to the port or its set. It is used once, alone, for the reference reading of rung 3c | two supplies on one pin 6; its pin 6 against earth is unmeasured (B-22) |

Checks with the Fluke. A failed check 1 or 2 is a hard stop: that supply is not used.

1. Korad, off: ohms from each output post to its earth post: open. No link fitted.
2. Adapter, not on the mains: ohms from each mains prong to center and to sleeve: open.
3. Adapter on the mains, nothing connected: 47 to 49 V DC [D parts], center plus. Stop
   above 50 V (the AD3 inputs end there). AC volts from the plug to lyra's USB shell:
   tens of volts on a 10 Mohm meter is the normal leak of a class II adapter
   (0.25 mA at most [D parts]).
4. Join the DC side with the adapter off the mains, then plug it in.

Rules, every session:

1. lyra on battery, and nothing earthed on it: no charger, monitor, dock or wired
   Ethernet (`BENCH.md` rule 10; `DRIVE-AD3-DRAFT.md` section 4).
2. On: USB first, then SW1. Normal end: `STOP` (polls off), then SW1 off, then
   anything else. Emergency: SW1 off at once.
3. **No contact in the set's path is made or broken while LED2 is lit**: the set's
   cord at either end, the wires on terminals 3 and 6, any jumper on W1 or W2. SW1
   off and LED2 dark first. This is what keeps the transients of 3.4 off the bench:
   they need a live supply and a contact that moves. A loose terminal 6 with terminal
   3 made is the same fault with no plugging at all, so both screws get a tug test
   (rung 4).
4. Korad: limit set to 0.10 A before anything is connected; output enabled with SW1
   off; voltage read; then SW1.

**Which terminal is the set's pin 3 (F1).** A mirrored breakout label or a reversing
cord swaps 3 with 6 and would put 48 V backwards into a set; D1 cannot see that, and
whether a set survives it is [?]. The cords are "straight or reversed: not confirmed"
(`BENCH.md` 3). So the feed is compared with the 410 at the set's end of the cord, on
the same probe: rung 3c reads the 410 through the set's cord on one of the tap's
breakouts; rung 4 reads our feed through J1, the same cord and the same breakout. The
same terminal must be negative both times. No set is plugged in before that.

**24 V first.** System 25 feeds this set family from -24 V [D, `manuals/s25.txt`, ATL
power feed], so a set probably runs on 24 V [I]. The Korad takes the adapter's place
at TB1. It buys a current limit and a current reading on the first power-up of a
40-year-old set from our own source, at half the voltage. For the PCB: 22 mA at 24 V
means a linear regulator in the set and a 24 V port supply may do; about 44 mA means
constant power [I]. Risk: a set that misbehaves on low voltage [?]. Then 30 V, then
the adapter.

## 5. Pico firmware in outline

Pins: GP2, GP3 out (enables), GP4, GP5 in (comparators), GP6 LED1. Radio off. GP2 and
GP3 are set high before they are made outputs.

| Piece | Shape |
|---|---|
| PIO clock | 320 kHz = 8 ticks per 25 us bit. One poll = 8000 ticks exactly: 25.00 ms to the crystal's accuracy, no jitter from the CPU or USB |
| State machine 1, send | takes 24 two-bit pin patterns from its FIFO (10 = bit 1, 01 = bit 0, 11 = off; the CPU has added the CRC), puts one out every 8 ticks, sets 11, raises a flag at the start, counts the rest of the 8000 ticks, repeats. An empty slot (grid kept, no frame) is a word of 11s: the engine's power-on pause needs it |
| State machine 2, receive | started by the flag: samples GP4 and GP5 every tick for 1.7 ms (544 samples), DMA to memory: our own frame (0.6 ms), the gap (80 to 105 us, up to 170 us [M]), the reply (0.6 ms), 0.33 ms to spare |
| Decode, CPU | the method of `tools/decode_atl.py`: find our frame and compare it with what was sent (driver, wiring and comparators checked every poll); find the reply's first edge; read 24 cells at their middles; CRC. A cell is 1, 0, quiet, or both (fault). The reported gap has 3.1 us steps and reads about 1 us long |
| Watchdog | hardware, 100 ms; after any reset the firmware does not poll until told |

Timing budget per poll [I, measured in rungs 0 and 12]:

| Time | Event |
|---|---|
| 0 / 0.60 ms | frame starts / ends |
| 0.68 to 0.77 ms | reply starts |
| 1.28 to 1.37 ms | reply ends |
| 1.70 ms | sampling ends; decode, report queued on USB |
| about 3 ms | lyra has the report (USB full speed, 1 ms frames) |
| about 5 ms | engine stepped, next word back at the Pico |
| 20.0 ms | commit point: the word for the next poll is loaded, or a substitute |
| 25.00 ms | next frame |

USB: CDC serial (`/dev/ttyACM0`), text lines. The bridge sets the port raw with echo
off before its first read (with echo on, every report would come back to the Pico as
input). Commands are whole words and carry the sequence number; the firmware ignores
any line it cannot parse completely (F8; ModemManager may also write to a new port).

| Direction | Line | Meaning |
|---|---|---|
| Pico to lyra | `P seq sent reply gap flags` | every poll: counter, word sent, status word or `----`, gap in us, flags (substituted, own frame not seen, reply bad CRC, reply short, both comparators) |
| lyra to Pico | `WORD seq word` / `SKIP seq` | word, or empty slot, for poll `seq` |
| lyra to Pico | `GO seq` / `STOP seq` | start polling / stop and release the pair |
| lyra to Pico | `FILL seq word` | stand-alone: repeat this word, with or without the phase bit, no host loop; rungs 2 to 10 |
| lyra to Pico | `RAW seq` | send the raw samples of the next poll |

The engine (`merlin-emu/crates/engine`, `no_std` with `alloc`) already has the right
cut: `ControlUnit::send()` returns one word per port, `receive()` takes one reply per
port. `Bench::step()` joins them to software sets; the bridge is the same loop with
the Pico in place of port 0's `SetModel`:

    words = cu.send()            # None for a port = empty slot (power-on pause)
    write WORD or SKIP for words[0]
    report = read P              # blocks about 25 ms
    replies[0] = report.reply    # None if no valid reply
    replies[1..] = software SetModels (a station 11 to call from)
    cu.receive(replies)

A new host binary (proposed `crates/benchport`, std) holds this loop, a keyboard
command for `cu.line_ring(0)` and a log writer in the `.txt` format of
`tools/README.md`. It holds a sleep inhibitor (`systemd-inhibit --what=sleep:idle`)
while the port is open (F3). The engine itself is not changed.

One missed reply makes the engine resend its last word with bit 15 for up to 12 polls
(`cu/mod.rs`): H-3 traffic, though sets have answered such words on the 410 (seven of
seven [M]). In the first runs the bridge therefore repeats the last good reply for a
single miss and logs it; two misses in a row go through. Rung 12b switches that off
with Chris's agreement (F9).

| Case | The Pico | The engine |
|---|---|---|
| Word missing at the commit point | sends a filler with the last phase bit, keeps the late word for the next poll, flags the report | is not stepped for that poll: its clock slips 25 ms |
| No word for 40 polls (1 s) | sends 0x0000 (ends a steady alert 05 or 01 [M]), `18=5` (loudspeaker off [M]), then fillers, flipping the phase bit itself every 20 polls; lamps stay; LED1 blinks | on return starts cold: the attach sequence resends every lamp [M] |
| `STOP`, or after any reset | releases the pair, no polls | - |

Whether a set keeps its lamps on fillers alone is handover (f).

## 6. Step 2b: voice tests

Step 2 runs throughout: the set connects its speaker only when address 18 says so
[M], and the handset path is taken to follow the hook switch [I].

    lyra headphone jack --RCA-- T1 pins 1, 2 (primary)    T1 pin 3 --[R1 22]-- J1 terminal 4 (or 7)
    (one channel; shell = lyra ground = pin 6)            T1 pin 4 ----------- J1 terminal 5 (or 8)

    AD3 as BENCH.md section 5: 1+ on pin 4 (7), 2+ on pin 5 (8), minus leads and ground
    on pin 6, capture_audio.py --range 50. Pair voltage = ch1 - ch2. Channel 2's leads
    were left reversed on 2026-12-08 (BENCH.md section 2): test A0 checks the sign
    with one wire of the dummy set grounded.

| Part | Job | Value |
|---|---|---|
| T1 | passes sound, blocks DC: the pair sits at 2.3 to 2.4 V against pin 6 with no DC across it [M1], and the headphone ground is pin 6 | Triad SP-70: 600 : 600 ohm, windings 72 and 92 ohm, 300 Hz to 100 kHz +/-3 dB, 50 mW, 1500 V test [D parts]. Its pins fit the breadboard across the center gap |
| R1 | makes our source look like the 410 on the conversation pair | 22 ohm (a spare Rf): 22 + 72 + 92 = 186 ohm against the 410's 180 to 200 ohm on an outside call [M1]. Paging pair: R1 shorted, source 164 ohm; the 410 reads 55 ohm DC unpowered [M], at speech frequencies [?]. The set's paging input is high [M1], so the level is not affected [I] |
| Dummy set | checks levels before a set hears them | five 150 ohm in series = 750 ohm (BIS-34D, handset up: 720 to 750 ohm [M1]) |

Levels. Pair voltage = headphone voltage x 730 / (730 + 186) = 0.80 x [I from M1].

| Target on the pair | From | Headphone output |
|---|---|---|
| 30 mV rms | speech, 10 to 70 mV rms [M] | 38 mV rms |
| 131 mV rms, one tone | one tone of the line dial tone, 186 mV peak [M] | 164 mV rms |
| 44 mV rms at 651 Hz, pins 7-8 | announce beep, 125 mV p-p [M1] | about 44 mV rms |
| 212 mV rms, pins 7-8 | announcement, to 0.6 V p-p [M1] | about 212 mV rms |

Limit: 0.3 V peak on the conversation pair (speech peaks [M]). One tone at a time:
two tones at 131 mV rms peak at 0.37 V. Volume settings come from A0, not from a guess.
0.3 V on 600 ohm is 75 uW, far under T1's 50 mW.

| Test | Hookup and state | Recorded | Answers |
|---|---|---|---|
| A0 | T1, R1, dummy set; no set, no 48 V. Tones 350, 440, 1000, 2000, 3000 Hz | level against volume setting; T1's response (3 dB down at 300 Hz); scope sign | calibration |
| A1 | pins 4-5, handset up. The same tones, wire 4 to the set lifted and then on (method of 2026-12-08) | pair level both ways; Chris: heard, how loud | the set's impedance at 1 to 3 kHz (B-20); is our level right |
| A2 | T1 out; a resistor across 4-5: 200 ohm, then 750, then none. A steady tone from a phone at the mouthpiece | pair level with each load | handset microphone level and source impedance (B-20) |
| A3 | T1 back, tone in while the mouthpiece tone plays | both on the pair | both directions on one pair; what the codec side has to separate |
| A4 | `18=4` (Speaker key through the engine), handset down; A1 and A2 again | as A1, A2 | speakerphone levels (B-20) |
| A5 | meter, 4-6 and 5-6, on hook and off | the 0.55 V step [M1 on the 410] | whether the set makes it alone |
| A6 | pins 7-8, `18=1` and `8E=1` sent by hand, then `18=3`, then `18=5`. 651 Hz at 44 mV, then up | pair level; Chris: heard on the loudspeaker in which states | paging input level; that 18 gates it |
| A7 | as A6 with `18=1`, Microphone button on, Chris speaks. Loads on 7-8: T1 with lyra playing silence, then 150 ohm, 750 ohm, none | reply level with each load (on the 410: 20 to 70 mV rms, 1 mV with the button off [M1]) | how a set that reads 221 kohm unplugged [M1] sends the hands-free reply (B-20) |
| A8 | A7 with the 651 Hz tone playing | both on the pair | voice switching [?] |

The PCB gets from this: codec levels for both pairs, termination values, and whether
the paging pair needs a both-way circuit.

## 7. Fault cases

All outcomes [I]; none was tried.

| Slip | What sees what | Outcome | Guard |
|---|---|---|---|
| Supply leads swapped at TB1 | terminal 3 would be +48 V | D1 blocks; set gets nothing | rung 4 |
| Breakout labels mirrored, or cord not as assumed | 48 V backwards into the set | [?]; may destroy the set | rungs 3c and 4, hard stop |
| Supply minus earthed and something earthed on lyra | a loop through lyra that bypasses F1; the Korad can give 5 A | burnt USB ground or lead | checks 1, 2; rule 1; Korad limit set first |
| Terminal 3 shorted to terminal 6 | section 4 | adapter hiccups, Rf warm; on the Korad the limit, then F1 | LED2 blinks or goes dark |
| -48 V on a data wire | 0.3 A into U1; 1 mA into U2 | U1 and Rd burn | 48 V is not on the breadboard; U1 socketed, spares |
| A scope lead, ground lead, RCA shell or T1 primary lead on terminal 3 | all of these are pin 6: the feed is shorted through the AD3 or lyra | as the short above, with the current in a signal ground | tape on terminal 3; `BENCH.md` rule 1 |
| Set cord or a feed wire moved with LED2 lit; terminal 6 loose | 3.4: 50 to 90 mA per wire through U1's diodes and the set's data pins; up to 125 mA into the 5 V rail | U1 at or over its limit; the set's side [?] | rule 3; tug test in rung 4 |
| Board ground wire off terminal 6 | Pico and set share no reference | garbage frames; under 1 mA in U1's diodes | a screwed wire |
| Rt1 / Rt2 missing | 3.54 / 1.21 V with a set | above anything a set has been seen to get [?] | rung 1: 300 ohm across W1-W2 |
| Ru and Rd swapped | 3.40 / 1.88 V, middle 2.64 V [computed] | off-center, harmless | rung 2 |
| W1 and W2 swapped | every bit inverted | no inverted frame passes the CRC (all 65,536 words, `DRIVE-AD3-DRAFT.md` 3.3): the set ignores us | rung 2 |
| Both enables low; one stuck low | 2.26 V on both wires; or 10 mA DC | harmless; no polls | own-frame check; watchdog |
| USB pulled or lyra asleep, 48 V on | 3.5, last row | wires at 0.5 to 1 V | sleep inhibitor; rule 2 |
| Bridge dies | section 5 | fillers; a steady alert is stopped | Pico fallback |
| A stray byte on the serial port | section 5 | ignored | whole-word commands |
| An unknown word | `DRIVE-AD3-DRAFT.md` 8, item 2 | may not stop by itself | 0x0000, then SW1 |
| Comparator pull-ups on 5 V by mistake | 5 V on a Pico input | inside its 5.5 V limit while the Pico is powered [D rev] | rung 1 |
| 2b: a T1 secondary lead on terminal 3 | -48 V through R1 into an audio pin of the set | may damage the set's audio circuit | tape on terminal 3 |
| 2b: volume at maximum | 1 V or more on the pair | loud; +/-2 V transients have been on the pair [M] | A0 first |
| The 410 on the port | two supplies on pin 6 | unknown | never |

## 8. Test ladder

One "go" from Chris per rung. Rules of section 4 throughout. From rung 2 the AD3
records the pair (`BENCH.md` section 5 hookup) and the capture is decoded before the
next rung. Stop means: SW1 off, then look.

| # | Rung | Connected | Expected | Stop if |
|---|---|---|---|---|
| 0 | Offline: bridge and engine against a software stand-in for the Pico; firmware frames against `atl_frames.py`; the sleep inhibitor holds | nothing | lockstep holds; a late word costs one filler; lyra does not suspend | any mismatch |
| 1 | Board alone, USB on, firmware idle | Pico, U1, U2, resistors | by meter: 5 V rail (noted; 4.75 to 5.5 V); 300 ohm across W1-W2 with USB off; both enables 2.9 V or more; W1, W2 about 1.64 V; GP4, GP5 low | GP4 or GP5 above 3.4 V; wires not equal |
| 2 | Frames into two 150 ohm across W1-W2, `FILL 0100` | as 1 + AD3 | decoded words = sent, 25.00 ms, levels of table 3.3 for the rail of rung 1 (3.09 / 1.57 V at 5.00 V), idle 1.48 V with the scope on; own frames seen | levels off by more than 0.15 V; a frame not sent |
| 3 | Stops, each while recording: reset button, BOOTSEL, bridge killed, USB pulled, lyra suspended by hand with the cable in | as 2 | table 3.5; fallback of section 5; what lyra's port does asleep [?] | a wire outside 0 to 5 V |
| 3b | Threshold: Ru / Rd changed to 560 / 510, then 300 / 270 | as 2 | 0.61 V not seen, 1.02 V seen | the trip point is not between them |
| 3c | Reference: 410 jack 10 with no set, the set's cord, one of the tap's breakouts as probe. Meter only | 410, cord, probe breakout; none of our parts | -48 V between the terminals labeled 3 and 6; the negative terminal marked on the breakout | - (a reading, noted) |
| 4 | Feed alone: Korad isolation check, 24 V, limit 0.10 A, TB1, J1 with the 1 kohm load on terminals 3 and 6; then J1, the same cord, the same probe breakout. Tug test on J1 terminals 3 and 6 | no set, no board, no 410 | 24 mA on the Korad; LED2 lit, SW1 switches it; at the probe the terminal marked in 3c is negative, about 23 V | **the marked terminal is not the negative one: hard stop, no set until resolved**; the Korad not floating |
| 5 | Set on the feed alone at 24 V. Pins 1, 2 open. Least-missed set first, not the BIS-34D | set, TB1, J1, Korad | 15 to 45 mA [I]; pins 1-6 and 2-6 by meter (handover (a)); T/P at T: lamps flash, it rings [M on the 410], limit raised to 0.15 A for that | current limit lit; smell; no life at all |
| 6 | The same at 30 V, then on the adapter (checks 2 to 4 first) | as 5 | adapter: 0.49 V across Rf idle for the BIS-34D (22 mA), 0.33 V for the others (15 mA) [from M]; 45 to 47 V at terminals 3-6 | above 80 mA idle; under 44 V |
| 7 | Board joined to terminals 1, 2, 6 with SW1 off. Then SW1 on, firmware idle | all | idle 2.2 to 2.4 V on both wires [I] (the scope pulls it down a little); nothing from the set | wires apart by more than 0.1 V; outside 1.3 to 3 V |
| 8 | First polls: `FILL 0100`, a few seconds. Rail above 5.3 V in rung 1: Chris's word first. If step 1 found a low level is enough, start with 300 / 270 | all | replies 0x0042 (0x0043 on the BIS-34D), gap 80 to 105 us [M on the 410]; wire level as table 3.3 | a wire above 3.5 V or under 1.3 V; replies with bits 15 or 14 that stay; anything Chris does not like |
| 9 | Fillers with the phase bit, 30 s; handset up and down; a few keys | all | bit 8; key codes of `PROTOCOL.md` 5.2; zero bad polls | as 8 |
| 10 | By hand, as `DRIVE-AD3-DRAFT.md` rungs 5 and 7: one lamp on and off; 0x0000 then alert 96; 05 then 0x0000 | all, ringer low | lamp; one short ring; a beep that stops | a sound that does not stop: 0x0000, then SW1 |
| 11 | Bridge stopped, then killed, during a lamp and during alert 05 | all | fallback: alert ends, fillers go on | the set left sounding |
| 12 | The engine, single misses held by the bridge: cold start, attach, lamp scan; line keys, hook, Speaker; `line_ring`, answer; a call from software station 11 | all | the set behaves as on the 410; substituted polls and held misses counted over 10 minutes | misses that grow |
| 12b | The same with misses passed to the engine: it will send bit-15 words (H-3). Chris agrees to that here | all | flagged runs end by themselves; the set answers them with bit 14 as on the 410 [M] | a flagged run that does not end |
| 13 | Supply current: speaker and ringer at full volume, ring, self-test; each set model; one hour idle | all, Fluke across Rf | B-22 closed; F1 holds; lyra stays awake | above 120 mA |
| 14 | Later, each with its own agreement: level pairs of 3.3; other middles; poll period; damaged frames; unseen codes (H-2, H-3, H-5) | all | unknown | as 8 |
| A0-A8 | Step 2b, section 6, after rung 12 | + T1, R1, RCA cable | section 6 | section 7 |

## 9. Open questions and risks

Biggest first.

1. **Hot-plug, open for the PCB.** Sets get plugged into live jacks in normal use; one
   plug-in and one unplug of seven pulled both data pins to -5 V on the 410 [M1 each],
   why is [?] (pin 3 mating before pin 6 would do it [I]). On this port that means 50 to
   90 mA per wire through driver diodes rated 20 mA per output (3.4). The bench forbids
   the event (rule 3); a product cannot. Before the PCB: more passive plug-in captures
   on the 410 with the current path in mind; then a choice of series resistance, a
   driver with a real clamp rating, or clamps at the port. No clamp is fitted here: on
   the wires it would give the set's pins an easier path still (the review agrees).
2. **The powered set's load and tolerance** [?]. Our driver is soft. If the set is not
   300 ohm or needs the 410's stiffness, the fix is two regulated rails and switches
   (`DESIGN.md` 5), not other resistors. Handover (c) should say first.
3. **A set fed and not polled, or with its data pins near 0.5 V** [?]. Both can happen
   here (3.5). Whether lyra's port keeps 5 V in standby is not checked (rung 3).
4. **Reversed 48 V into a set** [?]: unknown whether a set survives; rungs 3c and 4.
5. **USB 5 V as the driver rail**: 4.75 to 5.5 V moves the level by 15 % (3.3).
6. **Not opened:** the '244 pin numbers in 3.1, paralleling of ACT outputs, the
   adapter's overload trip level, any Korad document (floating output, behavior at
   switch-on), the SN74ACT244's typical output resistance, SW1's datasheet, the
   stepping of the ordered Picos. U1's N package is in "Last" status at TI [D parts]:
   fine for a bench, not for the PCB.
7. **Linux timing** [?]: 15 ms of slack is assumed; rung 12 counts the misses.
8. **24 V** [?]: the System 25 passage is about that system's feed.
9. **The engine on a real set**: it has only met its own set models and the captures.
10. **Audio**: one set model, magnitudes only; the paging source is 164 ohm, not 55.
11. Not decided: firmware language (the Pico 2 is not the bare-metal target
    `merlin-emu` checks today) and whether the bridge lives in `merlin-emu` or here.

### For the reviewer: mismatches in the project documents

- `DESIGN.md` (short version, sections 2, 8) and `PLAN.md` phase 6 still say driving a
  set is "not now" and nothing is built; `OPEN.md` D-2 and `CLAUDE.md` say otherwise.
  The `OPEN.md` short version still lists D-2 as waiting.
- `BENCH.md` rule 2 still forbids what steps 1 and 2 do; its equipment table lacks the
  Korad and the Picos and lists the cartridge as "Type II or III" (the log: aftermarket).
- `DESIGN.md` 8 gives the idle level with a set as 2.1 to 2.4 V; `PROTOCOL.md` 2.1 says
  2.35 V.
- `BENCH-PORT-PARTS.md` was written against the unrevised draft: differences are in
  section 10.

## 10. Parts for one port

Designators as in 3.1, 4 and 6. Part numbers are those of `BENCH-PORT-PARTS.md`; the
last column marks where this list differs from it.

| Ref | Part | Qty (+ spare) | Differs from the parts file |
|---|---|---|---|
| - | Raspberry Pi Pico 2 W with headers; micro-USB data cable | 1; 1 | cable not listed there |
| - | Breadboard, 830 points | 1 | |
| U1 | SN74ACT244N, DIP-20, in a DIP-20 socket | 1 (+1) | the SN74AHCT125N and DIP-14 sockets are not needed |
| U2 | LM393P, DIP-8, in a DIP-8 socket | 1 (+2) | |
| Ru1, Ru2 | 180 ohm 1 % 0.25 W | 2 | |
| Rd1, Rd2, Rt1, Rt2 | 150 ohm 1 % (Chris's bag) | 4 | |
| - | 150 ohm 1 %: load for rung 2 (2), dummy set (5), A7 load (1) | 8 | |
| R5, R6, R15, R16 | 4.7 kohm | 4 | |
| R7, R9, R11, R13 | 47 kohm 1 % | 4 | |
| R8, R10, R12, R14 | 180 kohm 1 % | 4 | |
| R17, LED1 | 1 kohm; LED | 1; 1 | |
| C1 | 2.2 nF C0G, 50 V | 1 | |
| C2, C3 | 100 nF ceramic | 2 | |
| C4 | 10 uF 16 V | 1 | |
| J1 | 8-position jack breakout with screw terminals | 1 | **to buy; not in the parts file.** The tap keeps both of its own |
| J2 | 2.1 mm DC socket to screw terminals | 1 | |
| - | Mean Well GST18U48-P1J, 48 V 0.375 A | 1 | |
| TB1 | screw-terminal strip, 6 positions | 1 | |
| F1 | 160 mA time-lag, 5 x 20 mm, with holder | 1 (+4) | no DC rating asked for |
| SW1 | toggle switch, 28 V DC or better | 1 | the draft's 60 V DC is dropped |
| D1 | 1N4007 | 1 | |
| Rf | **22 ohm 5 W wirewound, 5 %** | 1 (+1) | parts file: 2 W |
| R1 (2b) | 22 ohm, the same 5 W part | 1 | parts file suggests the 2 W part or 27 ohm |
| LED2, R18 | LED; 22 kohm 0.25 W | 1; 1 | |
| - | 1 kohm 2 W test load (24 V only) | 1 | |
| T1 (2b) | Triad SP-70 | 1 (+1) | |
| - (2b) | 200 ohm and 750 ohm 1 % loads for A2 (750 can be five 150s) | 1 each | 47 and 100 ohm are no longer used |
| - (2b) | RCA socket or a cut RCA cable to T1's primary | 1 | not listed there |
| - (rung 14) | 560, 510, 390, 360, 300, 270, 240, 200, 130, 110 ohm 1 % | 2 each | can wait |
| - | hook-up wire; two colors for the feed that the breadboard does not use; tape for terminal 3 | - | |

Not part of this port: the P6KE6.8CA clamps (step 1, AD3 outputs).

# BENCH-V2.md: the driven-set bench, goals to shopping list

**Status: DRAFT of 2026-12-09 (Claude, with the owner in session; each step checked by an
outside model, see section 9). It replaces the plan of `BENCH-PORT-DRAFT.md` where the two
differ and keeps that file's arithmetic where it says so. Not agreed as a hookup: nothing is
connected or powered on the basis of this file until the owner has agreed to the sitting
(`BENCH.md` rule 2, `OPEN.md` D-2).** Paper work only.

Tags: [M] measured, [M1] measured once, [D] datasheet or document, [I] inference, [?] unknown.
Measured facts about sets and the 410 are from `PROTOCOL.md` section 2.

## 1. Products the bench serves (owner, 2026-12-09)

1. **Mini 410.** Ten station ports (10 to 19). Outside lines are SIP over one Ethernet port.
   Audio switched digitally. A custom PCB in the end.
2. **Console adapter.** One or two ports. Drives a BIS-34D as a smart-home console: keys,
   lamps, speaker, ringer. The display is not needed for the first version. May also present
   the set as a single-line SIP phone.

Both use the same station port. The bench builds one such port on a breadboard.

## 2. Bench goals

| # | Goal | Done when |
|---|---|---|
| G1 | Proof of life | one real set, powered and polled by our hardware with no 410, runs scripted lamps, rings and calls from the engine for one hour with no growing count of missed polls |
| G2 | Port electrical inputs | measured, with margin: send level a set needs; whether our soft driver is enough; receive threshold; poll-period tolerance; edge-speed tolerance; a long cable; supply at 48 V and 24 V; peak current; what an unpowered set looks like across pins 3-6 at 1 mA (the "is this a set or an Ethernet port" signature) |
| G3 | Audio inputs | conversation pair and paging pair, both directions: level, impedance with phase over 300 to 3400 Hz, and how much of the 40 Hz poll rate leaks into each pair |
| G4 | No set at risk | every risky step has a stop rule and the owner's go; the least-missed set goes first, the BIS-34D last |
| G5 | Protocol experiments | unseen lamp values, alert codes, never-sent addresses, damaged frames. Finding the display is a bonus |
| G6 | Scaling | the firmware's timing design is the ten-port design (section 6); the bench proves one port of it |

Not on this bench, but before the PCB, on the real 410 with the existing passive tap:
20 to 30 plug and unplug captures (hot-plug), and one capture of two jacks at once.

## 3. What changed from BENCH-PORT-DRAFT.md

| Change | Why |
|---|---|
| The AD3 scope-drive step is dropped | the port ladder gives the same readings; the AD3 stays as recorder |
| First polls at the normal level, not low | 1.45 V is what the 410 sends; a low start sits near the level where sets stop answering |
| Receiver: lower input levels, hysteresis, explicit weak bias | the old network put an LM393 input at 3.18 V against a 3.25 V limit on a 4.75 V rail, and had no hysteresis |
| Feed: a 125 mA electronic limiter in series, with a bypass | the fuse does not protect a set (the old draft says so itself); the product needs a per-port limiter anyway |
| A bring-up firmware first; the engine bridge later | hardware bring-up must not wait for the bridge |
| Level margin, poll period, long cable, blackout recovery, a deliberate USB-pull: core rungs | they are PCB inputs |
| Audio driven from the AD3, with the impedance analyzer | phase is needed for a hybrid; no laptop volume guessing |
| Paging pair ranks equal with the conversation pair | product 2 lives on it |
| Signature of an unpowered set at 1 mA | detect-before-power, so Ethernet gear on a port is not fed 48 V across its 3-6 winding |
| A PCB driver candidate tried before the protocol sweep | section 4.6; it is a PCB input, the sweep is not |

## 4. The circuit

### 4.1 Send (unchanged from the old draft, section 3.1 and 3.3 there)

U1 SN74ACT244N on USB 5 V, two buffers in parallel per output. Bit 1: W1 to 5 V through
Ru 180 ohm, W2 to ground through Rd 150 ohm. Bit 0: the mirror. Idle: all outputs off.
Enables held off by 4.7 kohm to 3V3 while the Pico is in reset. Termination Rt1 + Rt2 =
150 + 150 ohm across the pair. C1 2.2 nF across the pair, on a jumper so it can be lifted.

Into the set's 300 ohm and ours: 3.09 / 1.57 V, 1.52 V differential, middle 2.33 V at a
5.00 V rail [computed; 410: 3.05 / 1.6 V M1]. Source stiffness as the old draft computes
it: 160 ohm against the 410's 62 ohm [I]. The level follows the USB rail (4.75 to 5.5 V
moves it 15 %); the AD3 records the wire in every rung, so every result is stated as the
level on the wire, not as a setting.

### 4.2 Receive (new values)

U2 LM393P on 5 V, outputs pulled to 3V3 by 4.7 kohm.

    U2a "pin 1 clearly higher" (RX1)          U2b "pin 2 clearly higher" (RX0): the mirror
    W1 --[68k]--+-- (+)                       W2 --[68k]--+-- (+)
                +--[150k]-- GND                           ...
                +--[270k]-- GND
                +--[2M = two 1M]-- output (hysteresis)
    W2 --[68k]--+-- (-)
                +--[150k]-- GND
                +--[270k]-- 3V3
                +--[2M = two 1M]-- GND (matches the hysteresis leg)

- Trip point 3.3 x 68 / 270 = 0.83 V differential, whatever the common level: both inputs
  have the same gain by construction (the same four resistors, one leg to 3V3 instead of
  ground, and 2 Mohm on each) [computed].
- Hysteresis about 0.11 V on the wire: 0.83 V rising, 0.72 V falling [computed by the
  outside check; rung 1c measures both]. More margin for weak replies if wanted: 330 kohm
  in place of 270 kohm gives 0.68 / 0.57 V.
- Highest input: a wire at 3.4 V gives 2.48 V at the (-) pin. LM393 limit Vcc - 1.5 V =
  3.25 V at a 4.75 V rail, 2.75 V over temperature [D, old review].
- A wire at -48 V by a slip: 0.7 mA into an input through 68 kohm. U2 survives.
- Load on each wire: about 81 kohm toward 0.6 V. The set's 21.5 kohm [M] is for the
  pair as a whole (its 300 ohm joins the two wires), so the receiver alone would pull a
  BIS set's idle level down to about 1.8 V.

Bias: Rb1, Rb2 = 120 kohm from each wire to 5 V. Computed idle: 2.36 V with no set and
close to no current drawn from a set that idles at 2.35 V [computed; outside check]. The
10-button set's powered bias is [?]; rung 5 reads each set alone.

### 4.3 Feed

On terminal strip TB1, never on the breadboard. Current flows from J2 plus into pin 6,
through the set, out of pin 3 and back to J2 minus through the path, D1, SW1 and F1.

    J2 plus (center) --------------------------------------------+--------+-- J1 terminal 6 --- board GND (one wire)
                                                                 |        |
                                                     D2 1N4007 (k)        LED2 (anode) + 22k
                                                                 |        |
    J2 minus --[F1 160 mA T]--[SW1, two poles in series]--(k)[D1 1N4007](a)-- path ---+--------+-- J1 terminal 3

    path A "as the 410":  Rf 22 ohm 5 W
    path B "limited":     U3 LM317HV as a two-terminal current limiter:
                          IN to the terminal 3 side; Rs from OUT to ADJ; ADJ to the D1 side;
                          a 1N4007 across U3 (anode ADJ, cathode IN); 12 ohm in series.

- D1: anode toward the path, cathode toward SW1. D2: anode on terminal 3, cathode on
  terminal 6 (reverse across the jack; it takes the kick when SW1 opens).
- LED2 and its 22 kohm sit directly across terminals 6 and 3, on the set side of the
  path. Lit means the jack is live or the set's capacitor still holds charge, on either
  path, and it bleeds that charge. Its 2 mA passes through the path, so 2 mA is taken off
  every current reading.
- SW1 is a two-pole toggle with both poles in series: the common toggles are rated 28 V
  DC per pole.
- U3: Rs 10 ohm gives 120 to 130 mA [D] (8.2 ohm gives about 150 mA if a set stalls at
  start-up; that still sits under F1).
  Rs and the 12 ohm are 1 W parts. U3's tab is its OUT pin, about 47 V below ground: it
  goes on a heatsink through an insulating pad, or the heatsink is treated as live. It
  must be the HV part: a plain LM317 is a 40 V part and fails in a 48 V short.
- Path B with D1 and F1 loses about 3 V at 20 mA and 4.5 V at 70 mA [I, outside check from
  memory; the datasheet gives the dropout as a curve only]. A dead short puts about 6 W
  in U3: it cuts out thermally within seconds, so short tests last a few seconds.
- One path at a time, on screw terminals, changed with SW1 off. **Path A with the Korad**
  (24 V and 30 V): the Korad's own limit, 0.10 to 0.15 A, is the limiter, and a set that
  draws constant power needs more current at 24 V than path B allows. **Path B with the
  48 V adapter** (Mean Well GST18U48-P1J, class II, 0.375 A, hiccup on overload [D]).
  Path A at 48 V only for the readings of rung 13, with its own go.
- J2's barrel is the -48 V side. The adapter is plugged into J2 before it goes on the mains.

Ground: pin 6 is logic ground, so the supply must float. Laptop on battery, nothing
earthed on it. Isolation checks, each a hard stop:

1. Korad, off: ohms from each output post to its earth post: open. No strap fitted.
2. Adapter, off the mains: ohms from each mains prong to center and to barrel: open.
3. Adapter on the mains, nothing connected: 47 to 49 V DC, center plus. Stop above 50 V.
4. Adapter output to mains earth (the outlet's ground): no DC path. A class II adapter
   still couples some tens of volts AC at microamps through its filter capacitor: harmless,
   but a possible source of hum in the audio sitting.

### 4.4 Rules kept

1. No contact in the set's path is made or broken while LED2 is lit.
2. On: USB, then SW1. Off: `STOP`, SW1, then anything else.
3. Terminal 3 carries only the feed wire and has tape over its screw.
4. Before any set is connected: the polarity at the set end of the actual cord is compared
   by meter with the real 410 through the same cord and probe breakout. Not the same
   terminal negative: hard stop.
5. The 410 is never connected to the port.
6. No clamp diodes on the data pair on this bench: a hard clamp gives the set's own pins
   an easier path in a plug transient (old review agreed). Rule 1 is the protection.

### 4.5 Audio hookup

AD3 W1 (signal) and ground into T1 primary (Triad SP-70, 600 : 600, 1500 V test [D]);
T1 secondary through R1 22 ohm to pins 4-5, or direct to pins 7-8. AD3 channel 1+ / 2+ on
the two wires of the pair, minus leads on pin 6. W1 never touches the set's side. Dummy
load of 750 ohm first. The laptop headphone output is the fallback source.

Before T1 or the scope goes on a pair of a set on our port: meter, DC from pins 4, 5, 7, 8
to pin 6 and across each pair, on hook and off (on the 410: 2.3 to 2.4 V to pin 6, 4 mV
across [M1]). T1 allows 3 mA of DC [D]; a 10 uF non-polar capacitor goes in series with
the secondary if either pair shows DC across it. W1 starts at 0 V offset, 1 kHz, 100 mV
rms; 0.3 V peak is the cap on what we put on a pair, not a stop on what a set sends.

### 4.6 PCB driver candidate (sitting S7)

U4 SN65HVD1785P (TI, DIP-8, active): RS-485 transceiver on 5 V, bus pins rated +/-70 V,
high impedance with the driver disabled or the chip unpowered (bus input current 125 uA
at most at 12 V), slew-limited edges 0.4 to 2.6 us [D, datasheet read 2026-12-09]. It takes
the place of U1, Ru and Rd: DE = "driving", D = the bit, a series resistor in each leg.
The code is NRZ, so DE changes only at the start and end of a frame.

From the datasheet's typical output (2.0 V into 54 ohm, 2.5 V into 100 ohm: about 3.5 V
behind 42 ohm [computed]), 1.45 V on the wire into 150 ohm needs about 87 ohm per leg.
Lightly loaded the output may sit nearer 4.5 V [I, outside check], which asks for 110 to
150 ohm: start at 150 ohm and come down on the dummy load. Its common level is its own, near Vcc / 2
[I]; the 410's is 2.33 V. Its receiver stays unused (RE# high); its input load on the pair
goes into the bias sum of 4.2. DE gets a 10 kohm pull-down so the driver stays off while
the Pico is in reset.

What this answers: whether one cheap part per port gives the PCB the level, the 48 V
survival and the unpowered-off state together. The surface-mount relative for the PCB is
THVD2410 (+/-70 V, 500 kb/s slew-limited, SOIC-8, active [D]).

## 5. Sittings and rungs

One go from the owner per sitting, plus a separate go where the table says **GO**. The AD3
records the data pair from rung 2 on and each capture is decoded before the next rung. Stop
always means SW1 off first. Sets in this order: 10-button (it already has a dead lamp),
BIS-10, 34-button, BIS-34D last. Nothing is put on pin 3 but the feed wire; the AD3 never
measures the 48 V side.

| Sitting | Rung | What | Expected | Stop if |
|---|---|---|---|---|
| **S0** no hardware | 0 | stage A firmware against a software stand-in; frames against `tools/atl_frames.py` | words equal, 25.00 ms | any mismatch |
| **S1** board alone | 1 | meter: rail, 300 ohm across W1-W2 unpowered, enables high, wires equal near 2.36 V | as computed | wires differ by 0.1 V |
| | 1c | receiver thresholds, differential: driver off, AD3 W1 sweeps one wire slowly around 2.35 V against the other held there; both directions, both comparators | 0.83 V rising, 0.72 V falling | no hysteresis; a trip outside 0.6 to 1.0 V |
| | 2 | frames into two 150 ohm; scope decodes | 3.09 / 1.57 V scaled by the rail; own frames seen | level off by 0.15 V |
| | 3 | stops while recording: `RESET`, `HANG`, BOOTSEL, USB pulled, laptop suspend; then USB plugged back in with the wires held at 2.35 V through 10 kohm from the Korad | driver off in every case; wires within 0 to 5 V | a wire outside 0 to 5 V |
| **S2** feed alone | 3c | reference: the real 410 alone, the set's cord, probe breakout, meter | which probe terminal is negative, marked | - |
| | 4 | our feed alone, path A, Korad isolation check, 24 V, 0.10 A limit, 1 kohm load; then through J1, the same cord and probe; tug test on terminals 3 and 6 | 24 mA; the marked terminal negative | **not the marked terminal: hard stop**; Korad not floating |
| | 4b | limiter: path B into a short at TB1, no set, Korad at 30 V | 120 to 130 mA [D]; U3 warms | above 150 mA |
| | 4c | signature, normal polarity only (pin 3 negative): each unplugged set, 10-button first, 5 V through 4.7 kohm across 3-6, voltage against time for 30 s; then a short; then an Ethernet port of a device that does not matter | a set is not a short; numbers per model | - |
| | 5 **GO** | first set on our feed alone: path A, Korad 24 V, limit 0.10 A (0.15 A for self-test), data pins open | 15 to 45 mA [I]; idle level on pins 1 and 2 by meter; self-test at T works | limit lit; smell; no life |
| | 5b | the same at 30 V | as 5 | as 5 |
| | 6 **GO** | the 48 V adapter: checks 2 to 4 of 4.3; path B; rung 4b repeated at 48 V with no set; then the set | 15 to 22 mA idle; 43 to 46 V at the set | above 40 mA idle; adapter not floating |
| | 6b | set alone, AD3 on pins 1 and 2 (against pin 6): SW1 on and off, five times, at 24 V and at 48 V; with the pins open and with 300 ohm across them | what the data pins do at power-on and power-off, never recorded before | a pin outside 0 to 5 V: **no board until understood** |
| **S3** first polls | 7 | board joined with SW1 off; then on, firmware stopped | idle 2.2 to 2.4 V both wires | wires apart by 0.1 V |
| | 8 **GO** | fillers at the normal level, a few seconds | replies 0x0042, gap 80 to 105 us | a wire above 3.5 V or under 1.3 V; flagged replies that stay |
| | 9 | phase bit, hook, keys | bit 8; key codes | as 8 |
| | 10 | one lamp; one short ring; a beep and its stop | as on the 410 | a sound that does not stop: 0x0000, then SW1 |
| | 10b | DC check of 4.5; then the audio pairs watched while polling, handset up and speaker on: 40 Hz and its harmonics on 4-5 and 7-8; listen | no worse than the 410 captures | - |
| | 11 | polls stopped for 10 s with 48 V on, then resumed; host killed during a lamp and during a beep | set recovers without a power cycle; fallback ends the beep | set left sounding |
| | 11b **GO** | USB pulled with the set powered, 10 s, back in. 10-button set only. Last rung of the sitting | wires between 0.3 and 1.2 V [I]; set recovers | a wire below 0 V; anything the owner does not like |
| **S4** engine | 12 | stage B: cold start, attach, lamp scan, line keys, hook, a call from a software station; ten slots scheduled, nine empty; 10 minutes | as on the 410; misses and worst slot slack logged | misses that grow |
| | 12b **GO** | misses passed to the engine (it sends bit-15 words) | flagged runs end by themselves | a run that does not end |
| | 12c | one hour of scripted traffic (lamps, rings, a call every few minutes) | G1 met | misses that grow |
| | 12d | rungs 8 to 10 and a ring at 24 V and 30 V (path A, Korad) | does a set work, ring and light fully on 24 V | limit lit |
| | 13 **GO** | path A at 48 V: current at full speaker and ringer volume, ring, self-test (meter across Rf); switch-on inrush on the AD3 across a 1 ohm resistor between J2 plus and the point where terminal 6 and board ground meet | sustained peak under 120 mA; the first milliseconds of capacitor charging may reach 1 to 2 A through 22 ohm | above 120 mA for longer than 50 ms |
| | 13b **GO** per set | each further set: back to path A on the Korad at 24 V, then rungs 5 to 10 and 12. No rung 11b on the BIS-34D | as the first set | as each rung |
| **S5** margins | 14 | level: resistor pairs for 1.24, 1.02, 0.82, 0.61 V, then 1.86 V; each pair first read on the dummy load, changed with SW1 off | lowest level with zero bad polls in 60 s, per set model | a wire above 3.5 V or under 1.3 V |
| | 15 | poll period 25.00 ms, then +/-1, 2, 5, 10 % | range a set accepts | - |
| | 16a | C1 lifted (fast edges), short cord; edges first read on the dummy load | zero bad polls | as 14 |
| | 16b | 30 m of Cat5e in the path: all eight pins checked for continuity and pairing, rung 4 repeated through it, then polls, a ring at full volume, 40 Hz leak again | zero bad polls; reply level at our end | as 14 |
| | 17 **GO** | damaged frames: bad CRC, short frame, late frame | set's reply bits 14 / 15 | - |
| **S6** audio (10-button first, then the BIS-34D) | A0 | T1, R1, dummy 750 ohm; AD3 sweep 300 to 3400 Hz, reference resistor about 600 ohm (four 150s) | T1's own response; sign of the scope channels | - |
| | A1-A5 | conversation pair: impedance sweep handset up, handset down, speakerphone; level into the earpiece against loudness; handset microphone level into 200 ohm, 750 ohm, open; both directions at once | codec levels; what a hybrid must balance | our stimulus above 0.3 V peak |
| | A6-A8 | paging pair: input level against loudness with address 18 states; hands-free reply level into loads; both at once | whether the pair needs a both-way circuit | as above |
| **S7** driver candidate | 20 | U4 of section 4.6 in place of U1: rungs 2, 3, 8, 12, 14 again | same behaviour; bus pins off when unpowered | as 8 |
| **S8** protocol, **GO** per class | 18 | unseen lamp values 7, 9, B, C, E; alert codes; then never-sent addresses, a few per take, filmed and recorded | unknown | a set that stops answering; a sound that does not stop |
| | 19 | the same address hunt on the BIS-34D for its display. Optional, last | unknown | as 18 |

## 6. Firmware and host

One code base, three stages. Language: Rust with `embassy-rp` on the RP2350, because the
engine is Rust `no_std` and product 2 wants the engine on the controller. The second Pico
is flashed as a debug probe (flash and logs without the BOOTSEL button) [I: that the
debug-probe firmware runs on a Pico 2 W was not checked].

| Stage | What it does | Needed for |
|---|---|---|
| A bring-up | stand-alone, typed commands over USB serial | S0 to S3, S5, S7, S8 |
| B bridge | lockstep with a host program that runs the engine | S4 |
| C stand-alone | the engine on the Pico, network on the radio | product 2; not on this bench |

Commands (stage A; every line names the port, stage B adds a sequence number):

| Command | Meaning |
|---|---|
| `START` / `STOP` | poll, or release the pair. After any reset the firmware is stopped |
| `PORTS mask` | which of the ten slots send; default port 0 only. Empty slots are not reported |
| `FILL p word` | repeat this word |
| `WORD p word` | send once, then back to the filler; while stopped: one single poll |
| `RAW p 24bits` | send exactly these bits, no CRC fix-up |
| `SHORT p n`, `LATE p us` | a frame of n bits; a frame delayed inside its slot |
| `PHASE auto / 0 / 1` | phase bit flipped every 20 polls, or held |
| `PERIOD ticks` | slot length; not under 2.0 ms |
| `RAWRX` | a frozen copy of the last poll's samples |
| `RESET`, `HANG` | reset now; stop feeding the watchdog (the Pico has no reset button) |
| stage B: `WORD p seq word`, `SKIP p seq` | the word, or an empty slot, for poll `seq` |

Report, one line per poll of an enabled port: port, sequence, word sent, reply or `----`,
gap, flags (substituted, miss, fallback, own frame not seen, bad CRC, short, both comparators).

Timing design, the same for one port and ten:

- PIO clock 400 kHz: ten ticks per 25 us bit, an exact divider from 150 MHz. A slot is
  1000 ticks = 2.50 ms; ten slots are one 25.00 ms frame. Port n polls in slot n. One poll
  needs 0.6 ms frame + up to 0.17 ms gap + 0.6 ms reply, so only one port is ever active.
- One PIO state machine sends and counts the slot itself, so the grid does not depend on
  the CPU. It starts the receive state machine through a PIO interrupt flag: no skew.
- Pin numbers for the board version: `BENCH-PCB.md` section 3 (since 2026-12-10 RX0 GP16,
  RX1 GP17, D GP18, DE GP19, EN0# GP21, EN1# GP22; the lower GPIO of each pair is RX0,
  D, EN0#).
- The receive state machine samples the two comparator outputs (adjacent pins) every tick
  for 1.7 ms into memory by DMA. The CPU decodes afterwards: it finds its own frame and
  compares it with what was sent, ignores 30 us after the frame ends, finds the reply's
  first edge, re-aligns on every edge, reads 24 cells, checks the CRC.
- Two state machines for any number of ports. On a ten-port board the send data and the
  two receive lines are shared and four select pins steer the driver enables and the
  receive multiplexers. On the bench the select pins exist in firmware only.
- Merlin on PIO block 1; block 0 stays free for the radio, which is not started in
  stages A and B. The status LED is on an ordinary pin.
- The poll loop never waits for USB. Reports go through a bounded buffer and are dropped
  when it is full. Only the poll loop feeds the 100 ms hardware watchdog.
- Stage B fallback: a word missing at the commit point becomes a filler and is flagged.
  One second without the host: alert-off, speaker-off, then fillers for as long as power
  lasts, with the phase bit kept flipping.

Host for stage B: a small program beside the engine (`crates/benchport` in the emulator
repository, std): engine `send()` to `WORD`, report to `receive()`, software sets on the
other ports, a log in the capture text format. It opens the port raw, holds a sleep
inhibitor (`--no-inhibit` for the suspend test of rung 3) and runs at raised priority.
A udev rule keeps ModemManager off the Pico and switches USB autosuspend off for it.

## 7. What the bench hands to the PCB (exit criteria)

| Input | From |
|---|---|
| Wire level range a set accepts, per model; is the soft driver enough; does the one-chip driver do | rungs 8, 14, 20 |
| Receive threshold and hysteresis that worked; reply level into our end | rungs 1c, 8 |
| Idle bias each set supplies when powered | rung 5 |
| Poll-period and edge tolerance; behaviour with 30 m of cable | rungs 15, 16 |
| Supply: works fully on 24 V or not; idle, peak and inrush current per model; limiter value | rungs 5, 6, 12d, 13 |
| Signature that tells a set from a short or an Ethernet port | rung 4c |
| What a set does unpolled, at power-on and power-off, after a blackout, with the driver unpowered | rungs 5, 6b, 11, 11b |
| Audio: Z(f) and levels both pairs both ways; 40 Hz leak | S6, rung 10b |
| Host link slack; missed polls per hour | rung 12 |
| Hot-plug currents; whether the 410 staggers its ports | the passive session on the 410 |

## 8. Shopping list

See `BENCH-V2-PARTS.md`.

## 9. Outside checks

Each step was sent, without names or file access, to Gemini 4 Neon (High) through the
`agy` CLI. What came back and what was done with it: `notes/2026-12-09a_bench-v2_neon-checks.md`.

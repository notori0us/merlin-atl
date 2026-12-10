# BENCH-PCB.md: the bench station port as a board

**Status: DRAFT 2026-12-10, written on lyra. Not reviewed, nothing ordered. Schematic
and a first board layout exist (section 5).** It turns the circuit of `BENCH-V2.md` section 4 into one through-hole board
that replaces the breadboard. Values and rules are those of `BENCH-V2.md`; where this
file differs, it says so under "Changes" and the owner has not agreed to them yet. The
sittings, rungs and safety rules of `BENCH-V2.md` are unchanged.

Decision this rests on (owner, 2026-12-10): build the bench port as a board, as a test
fixture, instead of on the breadboard. Reversible until the board is ordered.

## 1. What is on the board and what is not

On the board: the Pico 2 W in a socket, both drivers (U1 and U4, each in a socket and
each joined to the pair by jumpers), the receiver U2, bias, termination, a dummy set
load, C1, the station jack J1, pin headers for the AD3, a screw terminal for the audio
pairs.

Not on the board: the feed (F1, SW1, D1, path A, path B). It stays on terminal strip TB1
as in `BENCH-V2.md` 4.3. The 48 V reaches the board on one two-position screw terminal
(J3) and runs to jack pins 3 and 6 only. The audio transformer T1 also stays off the
board for this version.

## 2. Changes against BENCH-V2.md (each needs the owner's yes)

| # | Change | Why | Other way |
|---|---|---|---|
| C1 **agreed by the owner 2026-12-10** | J1 is a real 8-position jack on the board, so pin 3 (-48 V) is one short trace from J3 to J1 | no jack breakout and no loose W1/W2 wires | keep the screw-terminal breakout off the board and bring only W1, W2 and ground to it |
| C2 **agreed by the owner 2026-12-10, in the form of section 2.1** | D2 and LED2 + 22 kohm on the board, directly across jack pins 6 and 3, **and** the same pair kept on TB1 as `BENCH-V2.md` 4.3 draws it | section 2.1 | one place only |
| C3 | A dummy set load (150 + 150 ohm) on a jumper, and Rt on a jumper | rungs 1c, 2, 14 and 16a use a dummy load or want Rt lifted | clip-on resistors |
| C4 | A reset button on the Pico's RUN pin | the Pico has none | the `RESET` command only |
| C5 | U4's pins: DE on GP7, D on GP8 | new; `BENCH-V2.md` names no pins for U4 | any two adjacent free pins |
| C6 | DE pull-down 4.7 kohm, not 10 kohm | the datasheet allows up to 100 uA of input current [D]; through 10 kohm that is 1.0 V, above the 0.8 V input-low limit | 10 kohm as written, relying on the chip's own pull-down |

### 2.1 Lamp and diode in both places; a second board as the jack breakout

Agreed by the owner on 2026-12-10 after an agent review of the question (its claims are
[I] unless marked).

- **Two pairs.** D2b and LED2b + 22 kohm on the board across jack pins 6 and 3; D2 and
  LED2 + 22 kohm on TB1 as before. Why both:
  - J3 is a new place where the two feed wires can be swapped. With a diode at the jack
    the set sees about -0.7 V and F1, the Korad limit or U3 takes the fault. With the
    diode only on TB1 the set gets the full voltage reversed.
  - -48 V wire loose at J3: a board lamp alone goes dark while the loose end is live; a
    TB1 lamp alone goes dark while the set's capacitor holds charge with no bleed. Two
    lamps that disagree mean a loose wire.
  - SW1 is on the supply side of the path, so the kick of the supply leads appears across
    SW1 and not across D2. D2's real job is the reverse clamp, which belongs at the jack.
  - Rungs 4 and 4b run on TB1 with no jack, and rule 1 needs a lamp there.
- **Current readings.** Two lamps draw about 4.2 mA at 48 V and 2 mA at 24 V [computed];
  that is what is taken off a reading, not the flat 2 mA of `BENCH-V2.md` 4.3.
- **Board B, the jack breakout.** A second board is populated with only J1, J3, D2b,
  LED2b + 22 kohm, J4 and J5. It is the jack for every rung that wants a set alone with
  nothing on its data pins: rungs 4 (second half), 5, 5b, 6 and 6b. The full board
  (board A) joins at rung 7.
- **Rung 4c** (5 V through 4.7 kohm across pins 3-6) is not run through any board with
  LED2b fitted: its 22 kohm would add about 0.15 mA [computed]. It uses the tap's breakout.
- **Rung 13**: the 1 ohm resistor goes in the plus wire to J3; the TB1 lamp and diode stay
  on the J2 side of it.
- **Rule 3 of `BENCH-V2.md` 4.4** applies to J3: its -48 V screw carries only the feed
  wire and is covered (tape or a terminal cover) once the wire is in.

`BENCH-V2.md` itself is not edited for these; this section is the amendment.

## 3. Nets

Supplies: `5V` = Pico VBUS (pin 40), `3V3` = Pico 3V3 OUT (pin 36), `GND` = Pico grounds
= jack pin 6. `W1` = jack pin 1, `W2` = jack pin 2. `N48` = jack pin 3.

Pico pins [from memory of the standard pinout; the KiCad symbol confirms them]:

| GPIO | Pico pin | Net | Notes |
|---|---|---|---|
| GP0, GP1 | 1, 2 | UART header J6 | for the debug-probe Pico |
| GP2 | 4 | `EN1#` | 4.7 kohm to 3V3 |
| GP3 | 5 | `EN0#` | 4.7 kohm to 3V3 |
| GP4 | 6 | `RX1` | U2a output, 4.7 kohm to 3V3 |
| GP5 | 7 | `RX0` | U2b output, 4.7 kohm to 3V3 |
| GP6 | 9 | LED1 through 1 kohm to GND | status |
| GP7 | 10 | `DE` | 4.7 kohm to GND (C6) |
| GP8 | 11 | `D` | |
| RUN | 30 | SW2 to GND | reset button |
| the rest | | headers J12 and J7 | |

### 3.1 Send, driver 1 (U1 SN74ACT244N, DIP-20 socket)

Pin numbers checked against TI's SN74ACT244 datasheet, table 4-1, on 2026-12-10 [D]. Input-high level 2 V minimum [D], so 3.3 V logic drives the enables.

| U1 pin | Net |
|---|---|
| 20 VCC, 10 GND | 5V, GND; C2 100 nF across |
| 1 (1OE#) | `EN1#` |
| 19 (2OE#) | `EN0#` |
| 2, 4 (1A1, 1A2); 11, 13 (2A1, 2A2) | 5V |
| 6, 8 (1A3, 1A4); 15, 17 (2A3, 2A4) | GND |
| 18 + 16 (1Y1, 1Y2) | `Y1H`: Ru1 180 ohm to `U1W1` |
| 14 + 12 (1Y3, 1Y4) | `Y1L`: Rd2 150 ohm to `U1W2` |
| 9 + 7 (2Y1, 2Y2) | `Y2H`: Ru2 180 ohm to `U1W2` |
| 5 + 3 (2Y3, 2Y4) | `Y2L`: Rd1 150 ohm to `U1W1` |

JP1: `U1W1` to `W1`. JP2: `U1W2` to `W2`. Ru1, Ru2, Rd1, Rd2 sit in pin sockets (the
level steps of rung 14).

### 3.2 Send, driver 2 (U4 SN65HVD1785P, DIP-8 socket)

Pinout and levels checked against TI's SN65HVD17xx datasheet on 2026-12-10 [D]: D high with DE high drives A high and B low; input-high level 2 V minimum, low 0.8 V maximum; supply 4.5 to 5.5 V; DE left open disables the driver.

| U4 pin | Net |
|---|---|
| 8 VCC, 5 GND | 5V, GND; C5 100 nF across |
| 1 (R) | test pin only |
| 2 (RE#) | 5V (receiver off) |
| 3 (DE) | `DE`, 4.7 kohm to GND |
| 4 (D) | `D` (high = bit 1) |
| 6 (A) | Ra 150 ohm to `U4W1` |
| 7 (B) | Rbb 150 ohm to `U4W2` |

JP3: `U4W1` to `W1`. JP4: `U4W2` to `W2`. Ra and Rbb in pin sockets (82 to 150 ohm,
trimmed on the dummy load).

Only one driver's jumpers are fitted at a time. The silkscreen says so.

### 3.3 The pair

| Part | Between | Notes |
|---|---|---|
| Rt1 + Rt2, 150 + 150 ohm | `W1` and `W2` through JP5 | termination |
| Rdm1 + Rdm2, 150 + 150 ohm | `W1` and `W2` through JP6 | dummy set; JP6 off whenever a set is plugged in |
| C1 2.2 nF C0G | `W1` and `W2` through JP7 | edge slowing |
| Rb1, Rb2 120 kohm | `W1` to 5V, `W2` to 5V | bias; in pin sockets |

No clamp diodes on the pair (`BENCH-V2.md` 4.4 rule 6).

### 3.4 Receive (U2 LM393P, DIP-8 socket; C3 100 nF across pins 8 and 4)

| Node | U2 pin | Parts |
|---|---|---|
| `AP` (U2a +) | 3 | 68 kohm from `W1`; 150 kohm to GND; **270 kohm** to GND; 1 M + 1 M to `RX1` |
| `AN` (U2a -) | 2 | 68 kohm from `W2`; 150 kohm to GND; **270 kohm** to 3V3; 1 M + 1 M to GND |
| `RX1` | 1 | 4.7 kohm to 3V3; GP4 |
| `BP` (U2b +) | 5 | 68 kohm from `W2`; 150 kohm to GND; **270 kohm** to GND; 1 M + 1 M to `RX0` |
| `BN` (U2b -) | 6 | 68 kohm from `W1`; 150 kohm to GND; **270 kohm** to 3V3; 1 M + 1 M to GND |
| `RX0` | 7 | 4.7 kohm to 3V3; GP5 |

The four 270 kohm positions are in pin sockets (330 kohm is the lower-threshold option).

### 3.5 Jack, feed entry, audio

| Part | Nets |
|---|---|
| J1, 8-position modular jack, unshielded, through-hole | 1 `W1`, 2 `W2`, 3 `N48`, 6 GND, 4 `A4`, 5 `A5`, 7 `A7`, 8 `A8` |
| J3, two-position screw terminal, 5.08 mm | "6 / +" GND, "3 / -48" `N48` |
| D2b 1N4007 (C2; `D2` on the drawing) | anode `N48`, cathode GND |
| LED2b + 22 kohm (C2; `LED2`, `R17` on the drawing) | anode side GND, cathode side `N48` |
| J4, four-position screw terminal | `A4`, `A5`, `A7`, `A8` |

`N48` touches J3, J1 pin 3, D2 and the LED2 resistor, nothing else, and has no test pin.
Layout rule: 2 mm or more between `N48` copper and anything else wherever the jack's own
pin spacing allows; no ground pour near it; its screw is marked on the silkscreen. The
jack's contact numbering is checked by meter against the tap's breakout on the bare
board before anything is powered (a mirrored footprint would put -48 V on pin 6).

### 3.6 Headers for the AD3 and the meter (0.1 inch pins)

| Header | Pins |
|---|---|
| J5 "wire" | `W1`, GND, `W2`, GND |
| J8 "logic" | `EN1#`, `EN0#`, `RX1`, `RX0`, `DE`, `D`, U4 `R`, GND |
| J9 "receiver" | `AP`, `AN`, `BP`, `BN`, GND |
| J10 "supplies" | 5V, 3V3, GND, GND |
| J11 "audio" | `A4`, `A5`, `A7`, `A8`, GND |
| J6 UART | GP0, GP1, GND |
| J12, J7 | every Pico pin, one to one: J12 beside pins 1 to 20, J7 beside pins 40 to 21 (VSYS and ADC_VREF not brought out). These replace the planned spare-GPIO header |

Also: C4 10 uF on 5V; four M3 mounting holes. The prototyping area first planned is not
on draft 1.

## 4. Board

Two layers, all through-hole, 127 x 101.6 mm (draft 1; over the 100 x 100 mm that the
cheapest fab tier covers). DIP sockets for U1, U2, U4; two 1 x 20
sockets for the Pico; machined pin-socket strips for the 12 resistors that change (Ru1,
Ru2, Rd1, Rd2, Ra, Rbb, four 270 kohm, Rb1, Rb2). Every jumper and header named on the
silkscreen with its default.

Default jumpers for sitting S1: JP1, JP2, JP5, JP6, JP7 on; JP3, JP4 off.

## 5. Not yet done

- Schematic: `pcb/bench-port/bench-port.kicad_sch` and `bench-port.pdf` (KiCad 10.0.8,
  installed on lyra 2026-12-10). Nets are joined by label, not by drawn wires. KiCad's
  rule check reports no electrical errors; the exported net list was read against
  section 3 net by net.
- Board, draft 1: `bench-port.kicad_pcb`, pictures `bench-port-board.pdf` and
  `bench-port-silk.pdf`, manufacturing files `bench-port-gerbers-draft1.zip`. **Not
  reviewed by a person and not ordered.** Placed and routed by script (`board.py`: a
  grid router, 0.3 mm tracks, `N48` 0.5 mm on the top layer only, ground pours on both
  layers kept out of the feed corner and out of the Pico's antenna area). KiCad's
  design-rule check: every net connected, no clearance errors; what remains is one
  thermal-relief notice on a ground pad that is also joined by a track, and silkscreen
  notices. Copper nearest to an `N48` track: 1.39 mm (LED2's own anode), 1.54 and
  1.84 mm (the jack's neighboring pins), 2.1 mm or more everything else [computed from
  the board file].
- Both files are generated. In `pcb/bench-port/`: `python3 gen.py bench-port.kicad_sch`,
  then `kicad-cli sch export netlist --format kicadsexpr bench-port.kicad_sch -o net.net`,
  then `python3 board.py net.net bench-port.kicad_pcb`. Edit the scripts, not the files;
  a change made in KiCad's editors is lost at the next run.
- Before an order: a person looks at the board in KiCad; the jack, screw-terminal and
  Pico footprints are compared with the parts' own drawings; the wire-entry side of J3
  and J4 is confirmed to face the board edge.
- The jack footprint assumed is Amphenol 54602-908LF (unshielded, through-hole); the
  part and its stock are not checked.
- `BENCH-V2.md` 4.3 and `BENCH-V2-PARTS.md` still name the LM317HVT as U3; it is out of
  stock (2026-12-10). Replacement TL783CKCSE3, fallback DN2540N5-G. Not on this board.

## 6. Parts the board adds to BENCH-V2-PARTS.md

For board A and board B together. Part numbers are from memory, **not checked against a
distributor page**; the lines are in `BENCH-V2-MOUSER-LIST.txt`, so check each in the cart.

| Part | Qty | Candidate | For |
|---|---|---|---|
| 8-position modular jack, unshielded, through-hole | 3 | Amphenol 54602-908LF (the footprint drawn) | J1 on A and B, one spare |
| DIP-20 socket | 2 | TE 1-2199298-6 | U1, one spare |
| DIP-8 socket | 3 | TE 1-2199298-2 | U2, U4, one spare |
| 1 x 20 socket strip, 2.54 mm | 2 | Sullins PPTC201LFBN-RC | the Pico |
| 1 x 40 pin header, breakaway | 3 | Sullins PRPC040SAAN-RC | all J headers, seven jumpers |
| jumper caps, 2.54 mm | 10 | Sullins SPC02SYAN | JP1 to JP7 |
| machined-pin socket strip, breakaway, 64 positions | 1 | Mill-Max 310-43-164-41-001000 | the 12 socketed resistors |
| screw terminal, 5.08 mm, 2 positions | 2 | Phoenix 1729128 | J3 on A and B |
| screw terminal, 5.08 mm, 4 positions | 2 | Phoenix 1729144 | J4 on A and B |
| 6 mm push button | 2 | TE 1825910-6 | SW2 |
| M3 standoffs with screws | 8 | any | feet |

Changed quantities: 1N4007 from 5 to 10, the red LED from 4 to 6 (the second pair, twice).

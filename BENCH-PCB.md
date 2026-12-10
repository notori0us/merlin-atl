# BENCH-PCB.md: the bench station port as a board

**Status: DRAFT 2026-12-10, written on lyra. Not reviewed, nothing ordered. Schematic
drawn (section 5), board not laid out.** It turns the circuit of `BENCH-V2.md` section 4 into one through-hole board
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
| C1 | J1 is a real 8-position jack on the board, so pin 3 (-48 V) is one short trace from J3 to J1 | no jack breakout and no loose W1/W2 wires | keep the screw-terminal breakout off the board and bring only W1, W2 and ground to it |
| C2 | Footprints for D2 and for LED2 + 22 kohm on the board, directly across jack pins 6 and 3 | on TB1 a loose pin 3 wire would leave the set's capacitor with no bleed and no lamp; at the jack they cannot be disconnected from the set | leave the footprints empty and keep both on TB1 |
| C3 | A dummy set load (150 + 150 ohm) on a jumper, and Rt on a jumper | rungs 1c, 2, 14 and 16a use a dummy load or want Rt lifted | clip-on resistors |
| C4 | A reset button on the Pico's RUN pin | the Pico has none | the `RESET` command only |
| C5 | U4's pins: DE on GP7, D on GP8 | new; `BENCH-V2.md` names no pins for U4 | any two adjacent free pins |
| C6 | DE pull-down 4.7 kohm, not 10 kohm | the datasheet allows up to 100 uA of input current [D]; through 10 kohm that is 1.0 V, above the 0.8 V input-low limit | 10 kohm as written, relying on the chip's own pull-down |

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
| the rest | | spare header J7 | |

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
| D2 1N4007 (C2) | anode `N48`, cathode GND |
| LED2 + 22 kohm (C2) | anode side GND, cathode side `N48` |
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
| J7 spare | the unused GPIOs, 3V3, GND |

Also: C4 10 uF on 5V; four M3 mounting holes; a small 0.1 inch prototyping area with 5V,
3V3 and GND rows.

## 4. Board

Two layers, all through-hole, about 100 x 80 mm. DIP sockets for U1, U2, U4; two 1 x 20
sockets for the Pico; machined pin-socket strips for the 12 resistors that change (Ru1,
Ru2, Rd1, Rd2, Ra, Rbb, four 270 kohm, Rb1, Rb2). Every jumper and header named on the
silkscreen with its default.

Default jumpers for sitting S1: JP1, JP2, JP5, JP6, JP7 on; JP3, JP4 off.

## 5. Not yet done

- Drawn 2026-12-10 as `pcb/bench-port/bench-port.kicad_sch` (KiCad 10.0.8, installed on
  lyra that day), with a PDF beside it. The file is generated: `python3 gen.py
  bench-port.kicad_sch` in that folder rebuilds it from the net list in `gen.py`, so
  edit `gen.py`, not the drawing. Nets are joined by label, not by drawn wires. KiCad's
  rule check reports no electrical errors, and the exported net list was read against
  section 3 net by net. Footprints are assigned (all in KiCad's stock libraries); the
  board layout has not started.
- The jack footprint assumed is Amphenol 54602-908LF (unshielded, through-hole); the
  part and its stock are not checked.
- `BENCH-V2.md` 4.3 and `BENCH-V2-PARTS.md` still name the LM317HVT as U3; it is out of
  stock (2026-12-10). Replacement TL783CKCSE3, fallback DN2540N5-G. Not on this board.
- A parts list for the board (sockets, headers, jumpers, terminals) follows the drawing.

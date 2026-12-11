# BENCH-PCB.md: the bench station port as a board

**Status: DRAFT 7 of 2026-12-10. Drafts 1, 2, 4, 5 and 6 were each reviewed by a fresh
agent and by Gemini 4 Neon (`notes/2026-12-10a`, `b`, `e`, `g`, `h`); draft 3 got a pass
for simple routing (`c`), draft 4 applied it with six Pico pins moved (C12, `d`), draft 5
turned J3 to the board edge (C13, `f`). On draft 6 Neon said "ready to order" and the
agent found no must-fix; draft 7 is draft 6 with their small remaining items
(`notes/2026-12-10h_bench-pcb-draft6_reviews_draft7.md`). Draft 7 was reviewed the same
two ways (`notes/2026-12-10i_bench-pcb-draft7_reviews.md`): Neon "order draft 7 as it
is", the agent no must-fix and no should-fix; the board is unchanged since. The owner
opened it in KiCad on 2026-12-11. Whether the owner's checks in section 5 were done is
not recorded.** **Ordered 2026-12-11 (owner's word): the parts at Mouser and the bare boards at a board house; what each order held was not seen here (`notes/2026-12-11a_bench-pcb-ordered.md`).** It turns the circuit of `BENCH-V2.md` section 4 into one through-hole board
that replaces the breadboard. Values and rules are those of `BENCH-V2.md`; where this
file differs, it says so under "Changes"; the owner has agreed to all of them. The
sittings, rungs and safety rules of `BENCH-V2.md` are unchanged.

How it works and how to build it, for a first reading: `BENCH-PCB-GUIDE.md`. Parts with
Mouser numbers (2026-12-11): `pcb/bench-port/PARTS-MOUSER.md`.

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
| C3 **agreed by the owner 2026-12-10** | A dummy set load (150 + 150 ohm) on a jumper, and Rt on a jumper | rungs 1c, 2, 14 and 16a use a dummy load or want Rt lifted | clip-on resistors |
| C4 **agreed by the owner 2026-12-10** | A reset button on the Pico's RUN pin | the Pico has none | the `RESET` command only |
| C5 **agreed by the owner 2026-12-10** | U4's pins: DE on GP19, D on GP18 (C12; GP7 and GP8 before draft 4) | new; `BENCH-V2.md` names no pins for U4 | any two adjacent free pins |
| C6 **agreed by the owner 2026-12-10** | DE pull-down 4.7 kohm, not 10 kohm | the datasheet allows up to 100 uA of input current [D]; through 10 kohm that is 1.0 V, above the 0.8 V input-low limit | 10 kohm as written, relying on the chip's own pull-down |
| C7 **owner 2026-12-10 ("fix all of those", after the reviews)** | JP1 and JP2 are three-pin selectors (driver 1, pair, driver 2), one for W1 and one for W2; JP3 and JP4 are gone | with one cap per selector both drivers cannot be on the pair at once | four two-pin jumpers and the rule "never both" |
| C8 **as C7** | J10 reads 5V, GND, 3V3, GND | a slipped probe between neighbours no longer joins 5 V to the Pico's 3.3 V rail | 5V, 3V3, GND, GND |
| C10 **owner 2026-12-10 ("do draft 3, fix all of those", after the second reviews)** | J3's two screws are swapped: -48 V on the jack side, "+" on the outside; D2 and R17 are turned to run up and down the board beside it; two 2.7 mm holes for a cable tie beside J3 | the `N48` track no longer passes in front of the "+" wire entry; the feed wires can be tied down | draft 2's order and no tie |
| C13 **owner 2026-12-10 ("fix it all", after the draft 4 reviews)** | J3 is turned so its wires leave by the right-hand board edge ("+" the upper screw, -48 V the lower); the tie holes are 3.5 mm, one above and one below the wires, between J3 and the edge | in draft 4 the wires left by the bottom edge and had to bend back round a mounting screw to reach the tie | J3 facing the bottom edge with the holes below it |
| C11 **same as C10** | JP6 is a three-pin header: cap on 1-2 = dummy on, cap on 2-3 = parked | the cap that must come off with a set has a place to stay | two pins |
| C12 **owner 2026-12-10 ("do the pin swap version as draft 4")** | Six signals move to the Pico's right-hand column: EN1# GP22, EN0# GP21, RX1 GP17, RX0 GP16, DE GP19, D GP18. GP2 to GP5, GP7 and GP8 become spares on J12 | the chips sit on that side: 665 mm less track, 48 fewer vias, the ground plane in one piece (against draft 3) | the old pins and the placement changes only (3265 mm, 91 vias) |
| C9 **owner 2026-12-10 ("fix all of those", after the first reviews)** | LED2b sits on the ground side of its 22 kohm (GND, LED2b, R17, `N48`) | neither LED pin is near -48 V; `N48` reaches only R17's far end | resistor on the ground side |

C1 to C13 are all agreed by the owner (C3 to C6 asked one by one on 2026-12-10, after
the reviews of draft 7, which agreed with them).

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
| GP6 | 9 | LED1 through 1 kohm to GND | status |
| GP16 | 21 | `RX0` | U2b output, 4.7 kohm to 3V3 |
| GP17 | 22 | `RX1` | U2a output, 4.7 kohm to 3V3 |
| GP18 | 24 | `D` | |
| GP19 | 25 | `DE` | 4.7 kohm to GND (C6) |
| GP21 | 27 | `EN0#` | 4.7 kohm to 3V3 |
| GP22 | 29 | `EN1#` | 4.7 kohm to 3V3 |
| RUN | 30 | SW2 to GND | reset button |

Since draft 4 (C12). Each pair is still on neighbouring GPIOs, as the firmware plan
(`BENCH-V2.md` 6) wants for the two comparator outputs, but the order inside each pair
is the other way round than before: RX0 is now the lower GPIO, likewise EN0# and D.
The firmware's pin numbers follow this table. [I] nothing else is planned for GP16 to
GP22; the firmware does not exist yet.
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

Selectors (C7): JP1 pins 1, 2, 3 = `U1W1`, `W1`, `U4W1`; JP2 pins 1, 2, 3 = `U1W2`, `W2`,
`U4W2`. A cap on 1-2 puts driver 1 on that wire, on 2-3 driver 2, off neither. Ru1, Ru2,
Rd1, Rd2 sit in pin sockets (the level steps of rung 14).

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

`U4W1` and `U4W2` go to pin 3 of JP1 and JP2 (3.1). Ra and Rbb in pin sockets (82 to
150 ohm, trimmed on the dummy load).

Both caps sit on the same side. Nothing stops one cap on each side (W1 from one driver,
W2 from the other); the silkscreen names the rows.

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
| `RX1` | 1 | 4.7 kohm to 3V3; GP17 |
| `BP` (U2b +) | 5 | 68 kohm from `W2`; 150 kohm to GND; **270 kohm** to GND; 1 M + 1 M to `RX0` |
| `BN` (U2b -) | 6 | 68 kohm from `W1`; 150 kohm to GND; **270 kohm** to 3V3; 1 M + 1 M to GND |
| `RX0` | 7 | 4.7 kohm to 3V3; GP16 |

The four 270 kohm positions are in pin sockets (330 kohm is the lower-threshold option).

### 3.5 Jack, feed entry, audio

| Part | Nets |
|---|---|
| J1, 8-position modular jack, unshielded, through-hole | 1 `W1`, 2 `W2`, 3 `N48`, 6 GND, 4 `A4`, 5 `A5`, 7 `A7`, 8 `A8` |
| J3, two-position screw terminal, 5.08 mm, wires out by the right-hand edge (C10, C13) | pin 1 "-48V" `N48` (the lower screw), pin 2 "+" GND (the upper) |
| H5, H6 | two 3.5 mm unplated holes between J3 and the edge, above and below the feed wires, for a cable tie |
| D2b 1N4007 (C2; `D2` on the drawing) | anode `N48`, cathode GND |
| LED2b + 22 kohm (C2, C9; `LED2`, `R17` on the drawing) | GND, LED2 anode; LED2 cathode `LED2_K`; R17 from `LED2_K` to `N48` |
| J4, four-position screw terminal | `A4`, `A5`, `A7`, `A8` |

`N48` touches J3, J1 pin 3, D2 and the LED2 resistor, nothing else, and has no test pin.
Layout rule: 2 mm or more between `N48` copper and anything else wherever the jack's own
pin spacing allows; no ground pour near it; top layer only; its screw is marked on the
silkscreen. How draft 7 meets it: section 5. The
jack's contact numbering is checked by meter against the tap's breakout on the bare
board before anything is powered (a mirrored footprint would put -48 V on pin 6).

### 3.6 Headers for the AD3 and the meter (0.1 inch pins)

| Header | Pins |
|---|---|
| J5 "wire" | `W1`, GND, `W2`, GND |
| J8 "logic" | `EN1#`, `EN0#`, `RX1`, `RX0`, `DE`, `D`, U4 `R`, GND |
| J9 "receiver" | `AP`, `AN`, `BP`, `BN`, GND |
| J10 "supplies" | 5V, GND, 3V3, GND (C8) |
| J11 "audio" | `A4`, `A5`, `A7`, `A8`, GND |
| J6 UART | GP0, GP1, GND |
| J12, J7 | every Pico pin, one to one: J12 beside pins 1 to 20, J7 beside pins 40 to 21 (VSYS and ADC_VREF not brought out). These replace the planned spare-GPIO header |

Also: C4 10 uF on 5V; four M3 mounting holes. The prototyping area first planned is not
on draft 1.

## 4. Board

Two layers, all through-hole, 127 x 101.6 mm (over the 100 x 100 mm that the cheapest
fab tier covers; kept on Neon's advice, since fitting 100 x 100 mm means giving up J12
and J7 or the room round the socketed parts). DIP sockets for U1, U2, U4; two 1 x 20
sockets for the Pico; machined pin-socket strips for the 12 resistors that change (Ru1,
Ru2, Rd1, Rd2, Ra, Rbb, four 270 kohm, Rb1, Rb2). Every jumper and header named on the
silkscreen with its default.

Default jumpers for sitting S1: JP1 and JP2 on 1-2 (driver 1); JP5, JP6, JP7 on. The
silkscreen prints these defaults, every header pin's net name, each resistor's name and
value beside (not under) the part, "OFF WITH A SET" at JP6, "-48V LIVE" at LED2 and an
outline round the -48 V corner on both sides.

## 5. State of the files, and what is not yet done

- Schematic: `pcb/bench-port/bench-port.kicad_sch` and `bench-port.pdf` (KiCad 10.0.8, on
  lyra and, since 2026-12-10, on sagitta). Nets are joined by label, not by drawn wires.
  KiCad's rule check reports no electrical errors (its only messages are about library
  tables not set up for the command-line run).
- Board, draft 7: `bench-port.kicad_pcb`; pictures `bench-port-top.png` (KiCad's
  rendering of the bare board), `bench-port-board.pdf`, `bench-port-bottom.pdf`,
  `bench-port-silk.pdf`; manufacturing files `bench-port-gerbers-draft7.zip` (two copper
  layers, two masks, two silkscreens, outline, plated and unplated drill files apart).
  **Reviewed as the status line says; ordered 2026-12-11.** Placed and routed by
  `board.py`. Figures are [computed by `board.py` and by the simplicity pass's two
  scripts over the board file].
  - **Feed corner drawn by hand, top layer only.** `N48` 0.8 mm, 37 mm: J3's lower screw
    down and left past R17 to x = 106.68 mm, down to D2's anode, left under the jack
    body at y = 90.80 mm (off the router's grid), up to jack pin 3. It passes no wire entry. The return 1.5 mm from J3 "+" left
    through D2's cathode to above jack pin 6 (0.8 mm for the last 3.8 mm), with a spur
    drawn through all four 1.0/0.5 mm vias into the plane just outside the corner.
    R17's body lies across the return track.
  - **The corner is closed to the router**: right of x = 102.6 mm only the hand-drawn
    feed tracks exist; in the jack's part only the jack's own nets run. No ground pour
    in the corner.
  - **Clearances to `N48`**: 1.04 and 1.34 mm to the jack's four neighbouring pads,
    1.59 to 1.94 mm to the tracks leaving pins 1, 2, 4 and 5, 2.02 mm to the pads of
    pins 5 and 7, 2.48 mm between J3's two pads, more to everything else. 1.18 mm to
    the jack's right peg hole (unplated; draft 5: 0.54 mm).
  - **Ground**: poured on the bottom only, in one piece. 238 mm of 2976 mm of track is
    on the bottom, the longest straight piece 14 mm; 67 vias. EN1# has 15 mm on the
    bottom (draft 4: 27 mm, 19 mm of it in one piece beside Pico pin 23).
  - **Receiver**: AP, AN, BP, BN are 27, 43, 34 and 41 mm, top layer only. No RX track
    runs beside AN, BN or a UART pin within 2.6 mm. RX0 and RX1 are 184 and 166 mm.
    J9 lies flat 15.2 mm below U2's pin row, between the unsocketed 1 Mohm resistors.
  - **Placement** otherwise as draft 4: J10 at the top between driver 1's resistors and
    the receiver; JP1 above JP2, each 7.6 mm from the nearest socketed pad, as is J5.
  - **Mounting holes**: no track within 4.7 mm of a hole centre (draft 4: 3.4 mm at H2).
  - **Silkscreen**: references on every connector and jumper, K and A at the LEDs and
    K at D2, NC at J7, "+" above and "-48V" below J3 (clear of the wires) and on the back, "3" under pin 3 with "-48V" below it and "6" above pin 6 with "+" above it
    on the back, "tie 2.5mm" at the lower tie hole (a 3.6 mm tie does not pass 3.5 mm), the LED2 note ("not for rung 4c") just above the
    zone line; C4 moved 3.8 mm away from the Pico; text and footprint outlines at least 0.15 mm; KiCad reports no text over
    text, pads or holes. Labels can still have a tented via under them.
  - Supplies 0.8 mm (5V 253 mm, 3V3 262 mm), pair 0.4 mm, 100 nF footprints 2.5 mm
    pitch, resistor rows 5.08 mm apart, mounting holes 5 mm in.
  - KiCad's design-rule check: no errors, nothing unconnected; warnings only for the
    jack's own outline at the board edge and for library tables. Its schematic-parity
    check warns about every net name (the board's lack the schematic's leading "/")
    and about the six holes' bill-of-materials flag:
    do not use "update PCB from schematic" on these files.
- Both files are generated. In `pcb/bench-port/`: `python3 gen.py bench-port.kicad_sch`,
  then `kicad-cli sch export netlist --format kicadsexpr bench-port.kicad_sch -o net.net`,
  then `python3 board.py net.net bench-port.kicad_pcb`. Edit the scripts, not the files;
  a change made in KiCad's editors is lost at the next run.
- Not done in draft 5: a second ground pin on J11, ground posts for clips, 10 kohm in
  series to J9, a capacitor footprint across SW2, unpopulated protection footprints on
  the pair (rule 6 of `BENCH-V2.md` 4.4 stands; Neon agreed all five can stay out). The
  supply tracks still run near the board edges, and there is no 100 nF on 3V3 at U2.
- The screw-terminal footprint is still Phoenix MKDS; the parts in section 6 are MKDSN
  (same holes and pitch, body 8.1 mm with the pin row centred), and KiCad's library has
  no MKDSN footprint. The silkscreen says on which side the wires enter (the board
  edge), since the part itself fits both ways round.
- Before an order: a person looks at the board in KiCad (3D view, its own rule check);
  the jack, screw-terminal and Pico footprints are laid against the real parts on a 1:1
  print; the jack's contact numbering is checked by meter on the bare board (3.5).
- The jack footprint is Amphenol 54602-908LF; it matches the manufacturer's drawing
  (first review). Whether the part is still made and in stock is not checked.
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
| 1 x 40 pin header, breakaway | 3 | Sullins PRPC040SAAN-RC | all J headers, five jumpers |
| jumper caps, 2.54 mm | 10 | Sullins SPC02SYAN | JP1, JP2, JP5 to JP7 (five in use) |
| machined-pin socket strip, breakaway, 64 positions | 1 | Mill-Max 310-43-164-41-001000 | the 12 socketed resistors |
| screw terminal, 5.08 mm, 2 positions | 2 | Phoenix 1729128 | J3 on A and B |
| screw terminal, 5.08 mm, 4 positions | 2 | Phoenix 1729144 | J4 on A and B |
| 6 mm push button | 2 | TE 1825910-6 | SW2 |
| M3 standoffs with screws | 8 | any | feet |

Changed quantities: 1N4007 from 5 to 10, the red LED from 4 to 6 (the second pair, twice).

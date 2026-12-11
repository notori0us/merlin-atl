# BENCH-PCB-GUIDE.md: how the bench board works, and how to build it

**Status: 2026-12-11, for draft 7. Written for a first board. Parts and boards were
ordered on 2026-12-11 (owner's word); nothing is built.** This is the reading guide; it owns no facts. Nets and values: `BENCH-PCB.md` 3.
Circuit reasons, feed, rules, sittings: `BENCH-V2.md`. Parts with Mouser numbers:
`pcb/bench-port/PARTS-MOUSER.md`. What this file says about soldering, KiCad and the
board house is general practice, from memory, not checked against a source.

## 1. What the board is

It stands in for one station port of the control unit, so a Pico can talk to a set while
everything is measured. A set needs three things from its jack: power on pins 3 and 6,
a two-wire data link on pins 1 and 2, audio on pins 4, 5, 7, 8. The board does the data
link, carries the power to the jack and passes the audio straight to a terminal.

## 2. Looking at it in KiCad

- Open `pcb/bench-port/bench-port.kicad_pcb` (KiCad 10). Do not save from KiCad: the
  board is written by `gen.py` and `board.py`, and a saved change is lost at the next run.
- Red is top copper, blue is bottom. The big blue shape is the ground plane; ground pins
  join it through four short spokes, so there are almost no ground tracks.
- Click a pad or track and press the backtick key to light up its whole net. Try `W1`,
  `N48`, `AP`, `GND`.
- Set zones to outline-only (left toolbar) to see the tracks under the plane.
- The small rings are vias, where a track changes side to cross another.
- View, 3D Viewer shows it as an object.

## 3. The tour, in signal order

| Where | What | What it does |
|---|---|---|
| left edge | Pico 2 W in two socket strips; J12 and J7 beside them | makes the pulse timing, decodes the replies, talks to the laptop over USB. J12/J7 repeat every Pico pin one to one |
| lower left | SW2, LED1, J6 | reset button, status lamp, UART for a debug probe |
| top, right of the Pico | U1 with four socketed resistors | driver 1 (section 4) |
| below U1 | U4 with two socketed resistors | driver 2, the candidate for the product (`BENCH-V2.md` 4.6) |
| right of the drivers | JP1, JP2 | choose the driver, one jumper per wire: cap on 1-2 = U1, on 2-3 = U4, off = neither |
| middle | JP5, JP6, JP7, two 120 kohm, J5 | on the pair: termination, dummy set, edge capacitor, bias; J5 is where the scope clips on |
| right third | U2 with a column of resistors each side; J9 below | the receiver (section 5); J9 probes its four input nodes, with a x10 probe only |
| bottom edge | J1; J4 and J11 to its left | the set's jack; the audio pins go to a screw terminal and a probe header and nowhere else |
| bottom right, inside the outline | J3, D2, LED2, R17, two tie holes | the -48 V corner (section 6) |
| by each chip | C2, C5, C3; C4 near the Pico; J10 | supply decoupling; J10 for the meter |

## 4. The data link and the drivers

Both ends talk over the same two wires in turn. At rest the wires sit at the same
voltage and there is no difference between them. A bit is a pulse with one wire pushed
up and the other down: one way round for a 1, the other for a 0 (`PROTOCOL.md` for the
levels and the frame; `BENCH-V2.md` 4.1 for the figures this board aims at).

A Pico pin cannot do this alone. The driver gives three things:

- strength: a 5 V part that can push current into the cable and its 300 ohm;
- a set level: the resistors after it decide how hard it pushes. They are in pin sockets
  because finding the level a set needs is one of the bench's questions;
- letting go: when the board is not sending, the driver must be off so the set can
  answer on the same wires. Pull resistors hold both drivers off while the Pico is in
  reset.

U1 is a logic buffer used as two switches: its inputs are tied high or low for good, and
the Pico only works the two enables. One half enabled is a 1, the other a 0. U4 is an
RS-485 line driver with a data pin and an enable pin. JP1 and JP2 put one or the other
on the pair, so both can be tried on the same set.

On the pair itself: JP5 is the 300 ohm that ends the cable; the two 120 kohm hold the
idle level; JP7 is the capacitor that slows the edges; JP6 is a stand-in for a set, for
checking levels with no set plugged in. **JP6 is parked (2-3) whenever a set is on the
jack.**

## 5. The receiver

U2 is two comparators. Each asks whether one wire is above the other by more than a
threshold; one answers for 1 pulses (`RX1`), the other for 0 pulses (`RX0`). The
resistors round it scale the wire voltages to what the chip accepts, set the threshold
(the socketed 270 kohm positions) and add a little hysteresis so noise at the threshold
does not chatter. Its four input nodes are about 40 kohm and pick up noise easily, which
is why their tracks are short, stay on top and have room round them.

## 6. The -48 V corner

"-48 V" is an ordinary isolated 48 V supply with its plus side tied to ground.

- It reaches the board on J3 from the feed chain, which is not on the board: barrel
  socket, fuse, switch, diode, limiter, on a terminal strip (`BENCH-V2.md` 4.3). The
  board has no fuse and no switch of its own. A barrel socket on the board in place of
  J3 would put an adapter on the set with neither (decided against, owner 2026-12-11).
- `N48` is one hand-drawn track, top side only: J3, D2, under the jack, pin 3. It
  touches nothing else and has no test pin. The ground plane is cut out of the corner
  and the router was kept out; the outline on both sides marks it.
- D2 is across the jack the wrong way round on purpose: with the feed wires swapped at
  J3 the set sees about -0.7 V.
- LED2 is lit whenever the jack is live or the set still holds charge.

## 7. Getting it made

1. Parts first, at least the jack, the terminals, the sockets and the socket strip
   (`PARTS-MOUSER.md`; U1 and the jack are end-of-life parts).
2. Print `pcb/bench-port/bench-port-silk.pdf` at 100 % (not "fit to page") and lay the
   real parts on it. This and the checks in `BENCH-PCB.md` 5 are the owner's and are not
   done.
3. Boards: `pcb/bench-port/bench-port-gerbers-draft7.zip` to a board house, bare, no
   assembly. 127 x 101.6 mm, 2 layers, FR-4 1.6 mm, 1 oz copper, lead-free HASL, tented
   vias, smallest hole 0.4 mm, smallest gap 0.27 mm. It is over the 100 x 100 mm cheap
   tier; that was chosen (`BENCH-PCB.md` 4). The zip has two drill files: plated, and
   eight unplated holes (four mounting, two jack pegs, two tie holes). If the board
   house asks about small silkscreen text or the jack outline past the edge: proceed as
   is, clip the silkscreen at the edge.

## 8. Building it

Two boards are built: board A complete, board B with J1, J3, D2, LED2, R17, J4 and J5
only (`BENCH-PCB.md` 2.1).

**Before any solder, on the bare board:** by meter, jack pin 3 goes to J3's lower screw
("-48V") and pin 6 to the upper ("+"), and the jack's pin numbering agrees with the
tap's breakout (`BENCH-PCB.md` 3.5). The back of the board marks pins 3 and 6.

Solder lowest parts first, so the board lies flat on each:

1. Resistors that are soldered in, and D2 (band at the "K").
2. The 24 single pin sockets for the 12 changeable resistors, cut from the strip.
3. Chip sockets, notch to the top like the outline. Chips stay out.
4. Small capacitors, SW2, the LEDs (flat side and short leg at "K"), C4 (long leg at "+").
5. Pin headers and the two Pico socket strips. Plug the Pico into the strips while
   soldering them so they stand straight.
6. Screw terminals, wire side to the board edge. The jack last.

Then, with nothing plugged in and no chips:

- Meter: no short between 5V and GND or 3V3 and GND at J10, between `N48` and GND at J3,
  between W1 and W2 at J5 with JP5, JP6, JP7 off.
- Pico in, USB only: 5 V and 3.3 V at J10.
- USB off, chips in (notch up), resistors in their sockets, jumper caps on the defaults
  printed on the board: JP1 and JP2 on 1-2, JP5, JP6, JP7 on.

From here on it is the bench: the sittings and rungs of `BENCH-V2.md` 5, its rules 4.4
(USB before the feed switch; no contact made or broken while LED2 is lit; the -48 V
screw taped), and nothing drives a set before the owner's go for that rung.

# 2026-12-10f: bench port board, draft 5

Session on sagitta, no bench work, nothing ordered. The owner's word after the draft 4
reviews (`2026-12-10e`): "fix it all". Only `gen.py` and `board.py` were edited. Figures
are [computed] by `board.py`, KiCad 10.0.8's rule check and the simplicity pass's two
scripts; no second party has checked draft 5.

| 10e item | Done in draft 5 |
|---|---|
| 1 tie holes | J3 turned to face the right-hand edge (C13), "+" upper at (116.84, 78.74), -48 V lower at (116.84, 83.82); H5/H6 3.5 mm at x = 123.95 mm, y = 73.9 and 88.7 mm, above and below the wires. The hole footprints' courtyards (drawn for a screw head) are removed, or KiCad reports them over J3's |
| 2 jack stock, 1:1 print | the owner's; not done |
| 3 J9 under U2 | J9 2.5 units lower: 10.2 mm from U2's pin row |
| 4 `N48` 0.54 mm from the peg hole | **not fixed**: with the track one step up (y = 90.17 mm) the router finds no way out of the jack for A5. Unchanged at y = 91.44 mm |
| 5 silkscreen | D2 label left of the diode with a K of its own, R17's below it, C3's above it, C5's higher, "PAIR" and the jack's "1" moved, J3 marks on both sides, jack marks on the back, footprint outlines 0.15 mm. Labels over tented vias are not prevented |
| 6 via link | the spur is one track through all four vias |
| 7 drill files, zip | plated and unplated apart; 7 layers |
| 8 hardware at H2 | no copper within 3.9 mm of a mounting hole centre (was 3.3); nearest track 4.7 mm |
| 9 EN1# on the bottom | routed after RX: 15 mm on the bottom (was 27), longest straight bottom piece on the board 14 mm; one pour piece. Routing it earlier took it off the bottom (4 mm) but cut the plane in two at Pico pin 23 |
| 10 schematic parity | not changed; warning added to `BENCH-PCB.md` 5 |
| 11 documents | `BENCH-V2.md` 6 points to the pin table; C3 to C6 still have no recorded yes |
| 12 C4 near the Pico | not changed |

Result: 0 unrouted; 2963 mm of track, 238 mm on the bottom, 67 vias; one pour piece;
`N48` top only, 37 mm; rule check without errors. New in the corner: the return track
is 2.05 mm from J3's -48 V pad corner; R17's body lies across the return track.

Open: a review of draft 5 (the feed corner is redrawn); the 1:1 print; jack stock.

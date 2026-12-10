# 2026-12-10d: bench port board, draft 4

Session on sagitta, no bench work, nothing ordered. The owner's word after the pass for
simple routing (`2026-12-10c`, last section): "do the pin swap version as draft 4".

Applied to `gen.py` and `board.py` (the pass's own diff, read before applying; the pin
map written into `gen.py` instead of its environment switch):

- Six Pico pins moved (C12 in `BENCH-PCB.md`): EN1# GP2 to GP22, EN0# GP3 to GP21,
  RX1 GP4 to GP17, RX0 GP5 to GP16, DE GP7 to GP19, D GP8 to GP18. The left pins are
  spares on J12. Inside each pair the order is reversed.
- J10 to the top, JP1 above JP2, J9 flat under U2, R1/R2 turned; pair and supplies
  routed before RX; AP/AN/BP/BN top layer only and not penalised beside each other.

Result [computed, `board.py` and two separate scripts over the board file, the same
figures the pass got in its scratch copy]: 0 unrouted; 2959 mm of track, 222 mm on the
bottom, 64 vias; one pour piece; `N48` top only, clearances as draft 3; AP/AN/BP/BN
25/32/33/29 mm, none on the bottom; no RX track beside AN, BN or a UART pin within
2.6 mm; JP1, JP2 and J5 7.6 mm from socketed pads; KiCad's rule check without errors.

Open: the two reviews of draft 4; the fit of J9 (3.8 mm below U2's socket row), of J10
and of the stacked selectors on a 1:1 print; whether GP16 to GP22 are free is an
inference (no firmware exists). Still roundabout: RX1's loop round its resistor group,
3V3 round the USB end, U4_R to J8 (89 mm).

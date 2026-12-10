# 2026-12-10c: bench port board, draft 3

Session on sagitta, no bench work, nothing ordered. The owner's word after the second
reviews (`2026-12-10b`): "yes do draft 3, fix all of those". Only `gen.py` and `board.py`
were edited; the KiCad files are their output. Figures are [computed] by `board.py`,
KiCad 10.0.8's rule check, or a short script over the board file; no second party has
checked draft 3.

| 10b item | Done in draft 3 |
|---|---|
| 1 W2 inside the -48 V corner | the router is shut out of the corner: nothing but the hand-drawn feed tracks right of x = 102.6 mm, only the jack's own nets in the jack's part. W2 has 2.2 mm of track inside, at the jack pin |
| 2 `N48` in front of J3's "+" entry; no strain relief | J3's pins swapped (C10), D2 and R17 upright; `N48` is 29 mm, under the jack body, away from both wire entries; two 2.7 mm tie holes right of J3 (2.7 mm, not the 3.5 to 4 mm Neon named: the larger footprint did not fit beside J3) |
| 3 feed ground to the plane by accident | a 1.5 mm spur from D2's cathode to four 1.0/0.5 mm vias outside the corner |
| 4 silkscreen | references on all connectors and jumpers, K/A at the LEDs, NC at J7, stroke 0.15 mm, texts moved; KiCad reports no text overlap |
| 5 top pour | gone; ground on the bottom only, no lattice vias, no solid-pad override; no pad is short of spokes |
| 6 RX beside AN/BN, UART beside RX1 | a cost for running near the receiver nets: 0 mm side by side within 2.6 mm for RX1/AN and RX0/BN, 0 mm within 1.3 mm for the UART pins (6 mm at 2.5 mm). RX0 and RX1 grew to about 240 mm |
| 7 tight spots | U2 and its resistors one step right; JP1/JP2 and J5 are 7.6 mm from socketed pads |
| 8 100 nF body | C2, C5 1.27 mm further from the sockets; C3 turned upright |
| 9 JP6 parking pin | three-pin header (C11) |
| 10 Pico pin 23 | unchanged (still through J7 pin 18's pad) |

Result: 0 unrouted, `N48` on the top layer only, rule check without errors, 112 vias,
513 of 3624 mm of track on the bottom. Not done: see `BENCH-PCB.md` section 5. Open: a
pass over the routing for simplicity (owner's request, same day), and a review of
draft 3.

## Later the same day: a pass for simple routing (fresh agent, scratch copies only)

Its figures are from its own scripts over the board files; its reproduction of draft 3
gave the same 3624 mm / 513 mm bottom / 112 vias. Nothing of it is applied yet.

- Two claims above were wrong: JP1 pin 1 is 4.58 mm from R6's socketed pad and pin 3
  6.35 mm from R8's (not 7.6 mm), and BP has 21.6 mm on the bottom layer.
  `BENCH-PCB.md` section 5 is corrected.
- About four fifths of the copper is fixed by placement. RX0 and RX1 are about 230 mm
  even with the nearness penalty off: their Pico pins are in the far left column.
- Placement only, documented pins (J10 to the top between R1/R2 and the receiver, R1/R2
  turned, JP1 and JP2 in one column, J9 lying flat under U2, pair and supplies routed
  before RX, receiver nodes top only): 3265 mm, 345 mm on the bottom, 91 vias; both
  misses repaired; rule check as draft 3. One figure worse: RX1 runs 39 mm at 2.54 mm
  from UART_TX.
- The same plus moving six Pico pins to the right-hand column (EN1# GP22, EN0# GP21,
  RX1 GP17, RX0 GP16, DE GP19, D GP18; pairs stay adjacent but their order reverses):
  2959 mm, 222 mm on the bottom, 64 vias, one pour piece, no RX run beside a UART pin.
  Needs the owner's yes (net table, firmware pins).
- The penalty costs 182 mm and 9 vias on draft 3; the agent would keep it but stop the
  four receiver nodes penalising each other. Hand-drawn supply trunks: not worth it.
- Not checked by it: fit of the moved parts on a 1:1 print, probe room at the flat J9.

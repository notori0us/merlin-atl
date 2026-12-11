# 2026-12-11a: bench port board: explained, parts list, merged, ordered

Session on sagitta, no bench work.

- The owner opened draft 7 in KiCad on a Mac and was walked through it; that walk-through
  is now `BENCH-PCB-GUIDE.md`.
- Owner, asked one by one: yes to C3, C4, C5, C6 (recorded in `2026-12-10i`).
- Owner: no barrel socket on the board; the feed chain stays on the terminal strip as
  `BENCH-V2.md` 4.3 has it.
- Parts looked up with Mouser's search API: `pcb/bench-port/PARTS-MOUSER.md`,
  `mouser-cart.csv`. Found: U1 (SN74ACT244N) and the jack (54602-908LF) are end-of-life
  parts with stock; LM317HVT/NOPB had none; the FK-series capacitors are "not for new
  designs" (FG series listed instead, FG18 for the 2.5 mm positions); fuse 0218.160HXP
  had none (MXP listed).
- The review branch was merged into `main` at the owner's word ("merge").
- **Owner: "mouser order done, PCB order done."** What was in each order, the board
  house, the quantity and whether the 1:1 print and the other checks of `BENCH-PCB.md` 5
  came first were not stated and not seen here. The owner had been filling in PCBWay's
  quote form for the bare boards (no assembly) shortly before.
- Owner's preference, for later part choices: TI parts and US makers where the choice
  is open. No part was swapped for it now.

Not in the Mouser list, so not ordered there as far as this session knows: U3
(LM317HVT/NOPB), the terminal strip, Rf 22 ohm 5 W and the 1 W resistors, U3's
insulating kit, T1, M3 hardware, 2.5 mm cable ties, the trim and level-step resistors of
`BENCH-V2-PARTS.md` 4.

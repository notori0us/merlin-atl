# PARTS-MOUSER.md: what to buy for the board, checked at Mouser

**Status: 2026-12-11, for draft 7. The owner placed a Mouser order on
2026-12-11; whether it matches this list line for line was not seen here.** Part numbers, stock, life-cycle state
and unit price at quantity 1 are from Mouser's search API on 2026-12-11 [D, that day].
Fit of each part in its footprint is not checked beyond what `BENCH-PCB.md` 5 says; the
1:1 print is the check. Quantities cover board A and board B (`BENCH-PCB.md` 2.1) with
spares. Owned and not listed: two Pico 2 W and loose headers for them (`BENCH-V2-PARTS.md`). Not looked up: M3 screws and standoffs.

## 1. On the boards

| For | Maker's part | Mouser no. | Qty | Each | Note |
|---|---|---|---|---|---|
| U1 driver 1 | SN74ACT244N | `595-SN74ACT244N` | 3 | $2.32 | **End of life**, 44 in stock; `595-SN74ACT244NE4` (748 in stock) is the same part [from memory of TI's suffixes] |
| U2 receiver | LM393P | `595-LM393P` | 3 | $0.68 |  |
| U4 driver 2 | SN65HVD1785P | `595-SN65HVD1785P` | 2 | $9.29 |  |
| U1 socket, DIP-20 machined | 110-43-320-41-001000 | `575-11043320` | 1 | $3.95 |  |
| U2, U4 sockets, DIP-8 machined | 110-43-308-41-001000 | `575-11043308` | 2 | $1.88 |  |
| Pico sockets, 1 x 20 | SSW-120-01-T-S | `200-SSW12001TS` | 2 | $2.13 |  |
| pin sockets for the 12 changeable resistors (24 pins, cut from one 64-pin strip) | 310-43-164-41-001000 | `575-31043164` | 1 | $11.15 | owner's check: tail in a 0.8 mm hole |
| pin header 1 x 40, cut to length (86 pins on boards A and B) | M20-9994046 | `855-M20-9994046` | 4 | $1.62 | one strip spare |
| jumper caps (5 used) | SNT-100-BK-G | `200-SNT100BKG` | 10 | $0.20 |  |
| J1 station jack (boards A and B, two spare) | 54602-908LF | `649-54602-908LF` | 4 | $0.78 | **End of life**, 7634 in stock; the footprint takes no other part |
| J3 feed terminal, 2 positions | 1729128 (MKDSN 1,5/2-5,08) | `651-1729128` | 3 | $0.95 |  |
| J4 audio terminal, 4 positions | 1729144 (MKDSN 1,5/4-5,08) | `651-1729144` | 3 | $1.94 |  |
| D2 on both boards, D1 and the U3 guard on TB1 | 1N4007-E3/54 | `625-1N4007-E3/54` | 6 | $0.56 |  |
| LED1, LED2 on both boards, LED2 on TB1 | WP7113ID | `604-WP7113ID` | 5 | $0.21 |  |
| SW2 reset button | 1825910-6 | `650-1825910-6` | 2 | $0.12 |  |
| C1 2.2 nF C0G, 5 mm pitch | FG28C0G1H222JNT06 | `810-FG28C0G1H222JNT6` | 3 | $0.30 | replaces the FK28 part (not for new designs) |
| C2, C3, C5 100 nF, 2.5 mm pitch | FG18X7R1H104KNT06 | `810-FG18X7R1H104KNT6` | 10 | $0.11 | FG18 is the 2.5 mm one; FG28 is 5 mm and does not fit |
| C4 10 uF 16 V, 5 mm can | ECA-1CM100 | `667-ECA-1CM100` | 3 | $0.30 | 2 mm lead pitch [from memory of the series] |

## 2. Resistors, Yageo MFR-25FRF52 (1 %, 0.25 W)

| Value | Qty to buy | Mouser no. | Used |
|---|---|---|---|
| 150 ohm | 25 | `603-MFR-25FRF52150R` | 8 on board A |
| 180 ohm | 10 | `603-MFR-25FRF52-180R` | 2 |
| 1 kohm | 10 | `603-MFR-25FRF521K` | 1 |
| 4.7 kohm | 10 | `603-MFR-25FRF52-4K7` | 5 |
| 22 kohm | 10 | `603-MFR-25FRF52-22K` | 1 per board, 1 on TB1 |
| 68 kohm | 10 | `603-MFR-25FRF52-68K` | 4 |
| 120 kohm | 10 | `603-MFR-25FRF52-120K` | 2 |
| 150 kohm | 10 | `603-MFR-25FRF52150K` | 4 |
| 270 kohm | 10 | `603-MFR-25FRF52-270K` | 4 |
| 330 kohm | 10 | `603-MFR-25FRF52-330K` | 4, the lower-threshold option |
| 1 Mohm | 10 | `603-MFR-25FRF521M` | 8 |

All in stock. About $0.04 each in tens. The trim values for U4's legs (82, 100, 110, 120,
130 ohm) and the level steps of rung 14 are in `BENCH-V2-PARTS.md` 4; 82 to 130 ohm are in
stock under the same series (`603-MFR-25FRF52-82R` and so on, `603-MFR-25FRF52100R` for 100).

Sections 1 and 2 come to about $84 before shipping and tax [computed from the prices above].

## 3. The feed, on the terminal strip (not on the board)

| For | Maker's part | Mouser no. | Qty | Each | Note |
|---|---|---|---|---|---|
| 48 V adapter | GST18U48-P1J | `709-GST18U48-P1J` | 1 | $13.62 | 317 in stock |
| J2 barrel socket to screw terminals | Adafruit 368 | `485-368` | 1 | $2.00 |  |
| F1 160 mA time-lag fuse, 5 x 20 mm | 0218.160MXP | `576-0218.160MXP` | 5 | $1.83 | the HXP of `BENCH-V2-PARTS.md` is out of stock; MXP is the same fuse in another packing [from memory] |
| in-line holder for F1 | 01500274LXN | `576-01500274LXN` | 1 | $3.68 | not checked against the fuse beyond "5 x 20" |
| SW1 two-pole toggle | 7201SYZQE | `611-7201-001` | 1 | $14.99 | any two-pole switch does |
| U3 heatsink | 574502B00000G | `532-574502B00` | 1 | $2.14 |  |
| U3 limiter | LM317HVT/NOPB | `926-LM317HVT/NOPB` | 2 | $2.85 | **none in stock at Mouser.** Needed only for path B (the 48 V adapter); buy elsewhere or wait. No substitute chosen |

About $51. Not looked up: the terminal strip, the 22 ohm 5 W and the 1 W resistors,
the insulating kit for U3, T1 (`BENCH-V2-PARTS.md` 2 and 3).

## 4. Not from Mouser

- 2.5 mm cable ties (the tie holes are 3.5 mm).
- The bare boards: `bench-port-gerbers-draft7.zip` to a board house.

## 5. Open

- U1 and the jack are end-of-life parts. Stock is there today; buy the spares now.
  `CD74ACT244E` (`595-CD74ACT244E`, active, 551 in stock) may stand in for U1: [I] same
  function and package; its datasheet has not been read against `BENCH-PCB.md` 3.1.
- U3 has no Mouser stock.

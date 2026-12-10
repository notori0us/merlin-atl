# BENCH-V2-PARTS.md: shopping list for the driven-set bench

**Status: 2026-12-09, for `BENCH-V2.md`. Not ordered. It replaces section 0 of
`BENCH-PORT-PARTS.md`.** Prices are search snippets or estimates (E); no distributor
product page could be opened, so check each line in the cart. Datasheets read on
2026-12-09: LM317HV, SN65HVD1785, THVD2410 (TI); on 2026-12-08: SN74ACT244, GST18U,
SP-70, P6KE6.8CA.

Already owned, not on the list: two Pico 2 W (ordered) and loose headers, a breadboard,
jumper wire, the Korad 30 V 5 A supply, the AD3, the Fluke 117, the tap with its two
jack breakouts. If the bag of 150 ohm resistors and anything from the 2026-12-09 search
links was bought, strike those lines.

## 1. Semiconductors (Mouser or Digi-Key)

| Ref | Part number | Qty | About each | For |
|---|---|---|---|---|
| U1 | TI SN74ACT244N (DIP-20; TI lists the package as "Last") | 3 | $1.80 | line driver, two spares |
| U2 | TI LM393P (DIP-8) | 3 | $0.50 | receiver comparators, two spares |
| U3 | TI LM317HVT/NOPB (TO-220). Must be the HV part | 2 | $2.50 | 125 mA feed limiter, one spare |
| U4 | TI SN65HVD1785P (DIP-8) | 2 | $6.40 | driver candidate for the PCB (sitting S7); can be bought later |
| D1, D2, U3 guard | 1N4007 | 5 | $0.10 | feed diodes |
| LED1, LED2 | 5 mm red LED (Kingbright WP7113ID) | 4 | $0.20 | status, feed live |

## 2. Feed parts

| Ref | Part | Qty | About each | For |
|---|---|---|---|---|
| - | 48 V DC adapter, class II (two-prong, no earth pin), 0.3 A or more, 2.1 x 5.5 mm plug, center plus. Mean Well GST18U48-P1J (wall plug) was chosen from its datasheet, but no US distributor listing was seen on 2026-12-09. Second choices: GST25U48-P1J (wall plug, 0.52 A) or GST18B48-P1J (two-pin C8 inlet; needs a two-prong C7 mains cord, not included) [both from the outside check's memory, not from a datasheet]. **Not** GST18A48 (three-pin inlet, earthed) | 1 | $15 to $20 E | set power. Isolation is checked by meter on arrival either way |
| J2 | Adafruit 368, 2.1 mm DC socket to screw terminals (Mouser 485-368) | 1 | $2 | adapter plug to wires |
| F1 | Littelfuse 0218.160HXP, 160 mA time-lag, 5 x 20 mm (Mouser showed 8 in stock) | 5 | $1.60 | backstop fuse |
| - | inline holder for 5 x 20 mm fuses, enclosed (a panel holder such as Eaton BK/HTB-22M-R needs its lugs sleeved) | 1 | $7 | holds F1 |
| SW1 | two-pole toggle switch (DPDT, for example C&K 7201SYZQE), both poles wired in series; or any switch rated 60 V DC | 1 | $5 E | 48 V on and off. A single 28 V DC pole is under-rated for 48 V |
| TB1 | screw terminal strip, 12 positions | 1 | $4 | everything of the feed, off the breadboard |
| Rf | 22 ohm 5 W wirewound | 2 | $1 E | path A; one spare |
| Rs | 10 ohm 1 W; 8.2 ohm 1 W | 2; 1 | $0.50 E | limiter set resistor; the higher-limit alternative |
| - | 12 ohm 1 W | 2 | $0.50 E | path B series resistor |
| - | 1 kohm 2 W | 1 | $0.50 E | test load at 24 and 30 V only, never at 48 V |
| - | 1 ohm 1 W, 1 % | 1 | $0.50 E | inrush reading in the terminal 6 wire |
| - | TO-220 heatsink about 21 K/W, Boyd 574502B00000G | 1 | $0.50 | U3 |
| - | TO-220 insulating kit (pad and shoulder washer) and an M3 screw and nut | 1 | $2 E | U3's tab is live at about -47 V |

## 3. Port and signal parts

| Ref | Part | Qty | About each | For |
|---|---|---|---|---|
| J1 + probe | 8-position modular jack breakout with screw terminals (for example the SchmalzTech RJ45 mini screw-terminal breakout, or the kind the tap is made of) | 2 | $10 | the port's jack; a spare so the tap stays whole |
| T1 | Triad SP-70, 600 : 600 ohm | 1 | $17 to $19 | audio tests |
| C1 | 2.2 nF C0G 50 V, radial | 2 | $0.30 E | edge slowing |
| - | 100 nF 50 V ceramic, radial | 10 | $0.30 | decoupling |
| - | 10 uF 16 V electrolytic | 2 | $0.25 E | 5 V rail |
| - | 10 uF non-polar (bipolar) electrolytic, 50 V | 2 | $0.50 E | only if a pair shows DC across it |
| - | micro-USB data cable | 2 | $4 E | Pico and the debug-probe Pico, if not owned |
| - | breadboard, 830 points | 1 | $9 | optional second board for T1 and U4 |

## 4. Resistors, 1 % metal film, 0.25 W

One E24 kit that reaches 1 Mohm covers all of these; check its value list against this
table before buying, since the kits found on 2026-12-08 were E12 and lacked most values.
Otherwise buy singly in tens (Yageo MFR-25FRF52 series): the quantities below are what
the circuit uses, with no spares.

| Value | Qty needed | For |
|---|---|---|
| 150 ohm | 12 | Rd, Rt, dummy loads (the owner's bag) |
| 180 ohm | 2 | Ru |
| 22 ohm | 1 | R1, audio |
| 1 k, 22 k | 1 each | LEDs |
| 4.7 k | 5 | enables, comparator pull-ups, signature test |
| 10 k | 2 | rung 3 pre-bias |
| 68 k, 150 k, 270 k | 4 each | receiver |
| 330 k | 4 | receiver, lower threshold option |
| 1 M | 8 | hysteresis and its match (two in series each) |
| 120 k | 2 | bias |
| 240 + 200, 300 + 270, 390 + 360, 560 + 510, 130 + 110 ohm | 2 each | level steps of rung 14 |
| 82, 100, 120 ohm (with the 110, 130, 150 above) | 2 each | U4's leg resistors, to trim |
| 10 k | 1 more | U4's DE pull-down |
| 200 ohm | 1 | audio load (750 ohm is five 150s) |

## 5. Long-cable test (rung 16b; can wait)

| Part | Qty | About | For |
|---|---|---|---|
| Cat5e patch cable, 100 ft, straight-through | 1 | $15 E | 30 m of cable in the path |
| RJ45 inline coupler, straight-through, unshielded | 1 | $5 E | joins it to the set's cord. Continuity of all eight pins is checked before use |

## 6. Totals (rough)

| Group | About |
|---|---|
| Needed for sittings S1 to S6 | $135 |
| Driver candidate U4, spare breakout, second breadboard, long cable | $55 |
| All | $190, plus shipping and any tariff |

## 7. Dropped from the earlier list

P6KE6.8CA clamp diodes (the AD3 scope-drive step is gone); the RCA socket (the AD3 is the
audio source); SN74AHCT125N; DIP sockets; pin headers, hookup wire, the first breadboard
(owned).

## 8. Not verified

- Every price and stock figure. The 160 mA fuse showed 8 pieces at Mouser.
- A US source for the GST18U48-P1J; the GST18B48-P1J's class.
- LM317HV dropout at 100 mA (a curve only in the datasheet).
- SN65HVD1785 unloaded output voltage and common level (not in the datasheet tables).
- That an E24 kit with every value above exists at a sensible price.
- That the debug-probe firmware runs on a Pico 2 W.
- The outside check doubted, from memory, that the SP-70's pins fit a breadboard. The
  datasheet read on 2026-12-08 gives 0.2 inch along each pair and 0.3 inch between the
  pairs, which fits; look when it arrives.

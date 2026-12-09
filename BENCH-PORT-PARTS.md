# BENCH-PORT-PARTS.md: parts list for two breadboard ports

**Status: agent-selected on 2026-12-08. Prices and stock as seen that day. Not ordered.
Against `BENCH-PORT-DRAFT.md` as it stood that day (unreviewed).**

What "seen" means here. The sandbox could not open any Mouser page (every fetch timed
out), Digi-Key's `.com` pages returned 403, and Amazon returned 503. So:

- Mouser price and stock come from search-engine snapshots of Mouser pages. They are
  marked **S**. They can be stale: some snapshots disagree with each other.
- Lines marked **E** have a price I did not see. The number is a planning estimate, not
  a quote.
- Datasheets I opened and read as text: TI SN74AHCT125, TI SN74ACT244, Mean Well GST18U,
  Triad SP-70, onsemi P6KE6.8CA. Every other figure is from a distributor listing and says so.
- Nothing here is from memory except part-number patterns that are marked as such.

Recheck every line in the Mouser cart before paying.

## 0. Order after the review (2026-12-09): this table replaces the totals below

Put together by Claude from the review, the revised `BENCH-PORT-DRAFT.md` (section 10)
and what Chris said he has (headers, a breadboard, jumper wire). One port. Prices are
the ones in sections 2 to 6 below, so a third are still estimates (E) and none was seen
on a product page. Not ordered.

| Item | Part | Qty | About | For |
|---|---|---|---|---|
| 48 V wall adapter, class II | Mean Well GST18U48-P1J | 1 | $20 E | set power; check on arrival that neither output wire has continuity to the mains pins |
| DC jack to screw terminals, 2.1 mm | Adafruit 368 | 1 | $3 E | adapter plug to wires |
| Fuse 160 mA time-lag, 5 x 20 mm | Littelfuse 0218.160HXP | 5 | $8 | F1 |
| Fuse holder, 5 x 20 mm | Eaton BK/HTB-22M-R, or any inline 5 x 20 holder | 1 | $7 | holds F1 |
| Toggle switch | C&K 7101SYZQE | 1 | $4 E | SW1, the 48 V on/off |
| Diode 1N4007 | any maker | 5 | $1 | D1 |
| LED 5 mm red | Kingbright WP7113ID | 6 | $1 | LED1, LED2 |
| Feed resistor 22 ohm **5 W** wirewound | 5 W axial, any maker (not the 2 W part of section 2.1) | 3 | $2 E | Rf, and R1 of the voice test |
| Test load 1 kohm 2 W | Yageo KNP2W, 1 kohm | 2 | $1 E | 24 V rung only |
| Terminal strip, 6 position | Amphenol Anytek YK441 | 1 | $2 | the feed strip, off the breadboard |
| Line driver, DIP-20 | TI SN74ACT244N | 4 | $6 | U1 and spares (TI status "Last") |
| Comparator, DIP-8 | TI LM393P | 5 | $2 | U2 and spares |
| 100 nF, 2.2 nF, 10 uF capacitors | as section 2.2 | 10 / 4 / 4 | $5 | C1 to C4 |
| Resistors 1 % 1/4 W, singly | 180 ohm, 1 k, 4.7 k, 22 k, 47 k, 180 k (10 each); the rung 14 and 2b values of section 2.2 less 47 and 100 ohm | about 95 | $10 E | Ru, pull-ups, receiver network, later rungs |
| TVS 6.8 V bidirectional | P6KE6.8CA | 6 | $3 E | step 1 only: clamps on the AD3 outputs |
| Transformer 600 : 600 ohm | Triad SP-70 | 1 | $17 | T1, voice tests (one pair at a time; a second only as a spare) |
| 8-position jack breakout, screw terminals | not looked up; the kind the tap is made of | 1 | $8 E | J1; the tap keeps its two |
| RCA socket with screw terminals, or clip leads | not looked up | 1 | $3 E | laptop headphone cable to T1 |

About $100 to $105 of parts, plus shipping and any tariff the vendor adds. Dropped from
sections 2 and 3: pin headers, breadboards, hookup wire (owned); DIP sockets (a breadboard
is a socket); SN74AHCT125N and its sockets; the second transformer, switch, holder and
strip (second port). Also needed, probably owned: a micro-USB data cable for the Pico.

## 1. Two findings that change the draft

1. **There is no 74ACT125 in a DIP package from the maker.** TI's product page for
   SN74ACT125 lists only WQFN (BQA) and TSSOP (PW), status active. The only DIP-14
   ACT125 on offer is a Fairchild 74ACT125PC, obsolete, sold through Digi-Key's
   marketplace by Rochester Electronics: 3,012 in stock, 28.14 EUR each at quantity 9,
   about 83.62 EUR flat shipping, one order per 30 days. Not worth it. Two real DIP
   choices, both on the list (section 2.2):
   - **SN74ACT244N** (DIP-20, true ACT). Keeps the draft's driver strength.
     Needs a small wiring change: it has two groups of four buffers with one enable
     pin per group (pins 1 and 19), which is exactly the two enables the draft uses,
     two buffers from each group. TI lists the N package as "Last" in the lifecycle
     column, not "Active", so buy the spares now.
   - **SN74AHCT125N** (DIP-14, same pinout as the draft, active). Inputs are TTL
     compatible (VIH 2 V), so a 3.3 V Pico pin drives it. But it is a weaker driver
     (see table). Fine as a fallback; the send levels in draft 3.3 would drop (table below).

   | Datasheet figure, 4.5 V supply | SN74ACT244 (read) | SN74AHCT125 (read) | Draft assumed |
   |---|---|---|---|
   | VIH min | 2 V | 2 V | 2 V |
   | VOH min at rated current | 3.76 V at -24 mA (SN74, over temperature) | 3.8 V at -8 mA | |
   | VOL max at rated current | 0.44 V at 24 mA | 0.44 V at 8 mA | |
   | Output resistance, worst case (computed from the two rows above) | high side 31 ohm, low side 18 ohm | high side 87 ohm, low side 55 ohm | 15 / 10 ohm |
   | Draft 3.3 case recomputed with the worst case (Ru 180, Rd 150, load 150 ohm, 5.00 V) | 9.5 mA; 3.01 / 1.59 V; differential 1.42 V | 8.0 mA; 2.85 / 1.65 V; differential 1.21 V | 9.9 mA; 3.07 / 1.58 V; 1.49 V |
   | Rated continuous output current | 24 mA | 8 mA (the draft's 9.9 mA is above it, at 2.4 % duty) | |

   So with the AHCT part the send level falls to about 1.2 V differential unless Ru
   and Rd are made smaller. The weakest control frames a set answered were 0.65 to 0.79
   V (`DRIVE-AD3-DRAFT.md` table), so it may still work, but it is a changed
   design, not a drop-in. The ACT244 option keeps the draft's numbers. Datasheet URLs:
   https://www.ti.com/lit/ds/symlink/sn74act244.pdf and
   https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf (both read as text, 2026-12-08).

2. **No isolated 5 V to 48 V module was found** at 5 W or more (section 4). The 48 V
   supply is therefore the wall adapter.

## 2. One vendor: Mouser (one order)

All parts below are Mouser, so there is one order and one shipping charge. Mouser's
US ground shipping is not something I could verify; plan on roughly $8 to $15 if the
cart is under their free-shipping threshold (about $100 as I remember it, not
verified). Several Mouser snapshots carried a notice that a tariff of 9 % to 50 % may be
added to US shipments. Amazon is not needed for anything on this list.

Links go to the Mouser product page found by search. Where I give a part number only,
I did not find the page; search the number in the Mouser box.

### 2.1 Power feed

| Item | Part number | Qty | Unit | Total | Basis | What it is for |
|---|---|---|---|---|---|---|
| 48 V wall adapter, 18 W, class II, US 2-prong | Mean Well GST18U48-P1J ([datasheet](https://www.mouser.com/datasheet/2/260/GST18U-spec-760764.pdf), read) | 1 | 20.00 | 20.00 | **E**; sibling GS18U48-P1J was $18.40 in an old Mouser catalog | The floating 48 V supply. See section 4 |
| DC jack to screw terminals, 2.1 mm | Adafruit 368 ([datasheet](https://www.mouser.com/datasheet/2/737/Adafruit_368_Web-3326663.pdf)) | 1 | 3.00 | 3.00 | **E** | Takes the adapter's 2.1 x 5.5 mm plug (center is plus) to wires. Confirm the center-positive marking with a meter |
| Fuse, 160 mA time-lag, 5 x 20 mm | Littelfuse 0218.160HXP ([page](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses/cartridge-fuses/5x20mm-fuses-cartridge-fuses/218/0218-160)) | 5 | 1.58 | 7.90 | **S**, via an aggregator listing of Mouser 576-0218.160HXP; showed only 8 in stock. Digi-Key showed 0 in stock (backorder, 100 due 2027-02-08) | F1. Rated 250 V AC, 35 A breaking capacity (Digi-Key page). **No DC voltage rating is listed anywhere I looked** (question 3) |
| Fuse holder, panel mount, 5 x 20 mm | Eaton BK/HTB-22M-R | 2 | 6.82 | 13.64 | **S**, 1,236 in stock; listing says 16 A, 250 V | Holds F1 on the feed strip side. Expensive for what it is; I did not open a datasheet, so check the terminal type |
| Toggle switch | C&K 7101SYZQE (SPDT; use as on/off) | 2 | 4.00 | 8.00 | **E** | SW1. **Rated 28 V DC, not the 60 V the draft asks for** (question 2) |
| Diode, 1N4007 | Diotec 1N4007 ([page](https://www.mouser.com/ProductDetail/Diotec-Semiconductor/1N4007?qs=OlC7AqGiEDmK9mU1uTiCkg%3D%3D)) | 5 | 0.11 | 0.55 | **S**, about 227,000 in stock | D1, blocks a backwards supply |
| LED, 5 mm red | Kingbright WP7113ID ([page](https://www.mouser.com/ProductDetail/Kingbright/WP7113ID?qs=hyavMCx%252BcmDJhCThgY7pfQ%3D%3D)) | 6 | 0.21 | 1.26 | **S**; two snapshots: 18,409 in stock at about $0.10, or 0 stock with 48,286 on order at $0.21. Used the higher price | LED1 and LED2, plus spares |
| Feed resistor Rf, 22 ohm 2 W 5 % wirewound | Yageo KNP2WSJR-73-22R | 3 | 0.28 | 0.84 | **S**, 1,964 in stock | Rf. Wirewound chosen over the 2 W metal film part (TE RR02J22RTB, $0.23, 26,143 in stock) because the draft expects 105 W for milliseconds in a dead short |
| Test load, 1 kohm 2 W | Yageo KNP2WSJR-73-1K (number by the same pattern, page not seen) | 2 | 0.28 | 0.56 | **E** | Rung 4 test load at 24 V. Not for use at 48 V |
| Terminal strip, 6 position, 300 V | Amphenol Anytek YK441 06 00000G | 2 | 2.12 | 4.24 | **S**, 1,501 in stock; 9.5 mm pitch, 30 A, 300 V | The separate feed strip (F1, SW1, D1, Rf, LED2 live here, not on the breadboard). One per port |
| Hook-up wire, 22 AWG solid, six colors, 25 ft each | Adafruit 1311 ([datasheet](https://www.mouser.com/datasheet/2/737/adafruit_1311_Web-3314633.pdf)) | 1 | 15.00 | 15.00 | **E** | The feed wires (two colors the breadboard does not use) and all breadboard jumpers, cut and stripped by hand |

### 2.2 Chips, sockets, passives

| Item | Part number | Qty | Unit | Total | Basis | What it is for |
|---|---|---|---|---|---|---|
| Line driver, quad 3-state, DIP-20 | TI SN74ACT244N (Mouser 595-SN74ACT244N) | 4 | 1.45 | 5.80 | **S**, 810 in stock. TI package table: PDIP (N) 20, tube of 20, lifecycle "Last" | U1, two ports plus two spares |
| Line driver, quad 3-state, DIP-14 (fallback) | TI SN74AHCT125N (Mouser page: [link](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74AHCT125N?qs=1wQRf3HkBjyxwrHMwAiMfw%3D%3D)) | 2 | 0.95 | 1.90 | **S**, 1,154 in stock, 6,000 expected 12/4/2026; TI package table: PDIP (N) 14, active | The draft's pinout, weaker drive (section 1). Buy only if the reviewer wants the exact draft wiring |
| Comparator, dual, DIP-8 | TI LM393P ([page](https://www.mouser.com/ProductDetail/595-LM393P)) | 5 | 0.36 | 1.80 | **S**, price from an aggregator showing Mouser US with 4,927 in stock | U2, two ports plus three spares. Datasheet not opened |
| DIP-20 socket | Amphenol DILB20P-223TLF (number by the pattern of the DILB8P/14P pages, not seen) | 3 | 0.80 | 2.40 | **E** | Socket for U1 so a burned chip is a swap |
| DIP-14 socket | Amphenol DILB14P-223TLF ([page](https://eu.mouser.com/ProductDetail/Amphenol-FCI/DILB14P-223TLF?qs=YW4OkVwgsvJfIo5SgMymDA%3D%3D)) | 2 | 0.58 | 1.16 | **S**, 10,494 in stock | Only if the AHCT125 fallback is used |
| DIP-8 socket | Amphenol DILB8P-223TLF ([page](https://www.mouser.com/ProductDetail/Amphenol-FCI/DILB8P-223TLF?qs=sGAEpiMZZMskC5GgilGuvgEEAw23yHby)) | 3 | 0.36 | 1.08 | **S**, 24,747 in stock in one snapshot, 0 with backorder in another | Socket for U2 |
| 100 nF, 50 V, X7R, radial | KEMET C320C104K5R5TA | 10 | 0.32 | 3.20 | **S**, 6,618 in stock | Decoupling at U1 and U2 (C2, C3), both ports plus spares |
| 2.2 nF, 50 V, C0G, radial | TDK FK28C0G1H222J (TDK datasheet lists it; no Mouser page seen) | 4 | 0.30 | 1.20 | **E** | C1, the optional edge-slowing capacitor. 5 mm lead spacing (inferred from the 22 pF sibling's page) |
| 10 uF, 16 V, radial electrolytic | Nichicon UVR1C100MDD (listed in a Mouser catalog PDF, no price seen) | 4 | 0.25 | 1.00 | **E** | C4 on the 5 V rail |
| Resistors, 1 % metal film, 1/4 W | Yageo MFR-25FRF52-xxx (family seen; the 22K page shows 9,018 in stock; the per-value numbers below follow its pattern, not opened) | see below | 0.10 | 10.40 | **E** | Everything in the table below |
| TVS clamp, bidirectional, 6.8 V | P6KE6.8CA (section 5) | 6 | 0.50 | 3.00 | **E** | Two per AD3 signal-generator pair, plus spares |
| Transformer, 600 : 600 ohm, 1:1 | Triad SP-70 ([Triad datasheet](http://catalog.triadmagnetics.com/Asset/SP-70.pdf), read) | 2 | 17.00 | 34.00 | **S**, Mouser US snapshots gave $14 to $17 each, 2,000 to 4,500 in stock; used the top of the range. Digi-Key CAD $28.71 | T1, step 2b (section 6) |
| Breadboard, 830 tie points | BusBoard BB830 ([page](https://www.mouser.com/ProductDetail/BusBoard-Prototype-Systems/BB830?qs=VEfmQw3KOauhPeTwYxNCaA%3D%3D)) | 2 | 8.95 | 17.90 | **S**, 4,485 in stock | One per port (Pico, U1, U2, resistors, T1) |
| Pin header, 40 position, 2.54 mm, single row | TE 9-146276-0 | 2 | 8.14 | 16.28 | **S**, 1,479 in stock, gold | **Only if the Picos have no headers.** Break each strip into two 20-pin pieces; needs soldering. Listed so the total is the worst case |

Resistor lines. The owner's bag of 150 ohm 1 % 0.5 W covers Rd1, Rd2, Rt1, Rt2 and the
five-resistor dummy set, so 150 ohm is not here. **No resistor kit is listed**: every kit
I found by search (Amazon, 30 values, 10 ohm to 1 Mohm) is E6/E12-style and lacks most
of the draft's values. I could not open any kit page to see its value list, and
the one full E24 kit Digi-Key lists is surface mount. So the values come
singly, 1 % 1/4 W, in one pack per line.

| Value | Used for | Qty | Value | Used for | Qty |
|---|---|---|---|---|---|
| 180 ohm | Ru1, Ru2 | 10 | 47 ohm | 2b | 4 |
| 110 ohm | rung 14 | 4 | 100 ohm | 2b | 4 |
| 130 ohm | rung 14 | 4 | 750 ohm | 2b dummy | 4 |
| 200 ohm | rung 14, 2b | 6 | 1 kohm | LED1 | 5 |
| 240 ohm | rung 14 | 4 | 4.7 kohm | R5, R6, R15, R16 | 10 |
| 270 ohm | rung 14 | 4 | 47 kohm | R7, R9, R11, R13 | 10 |
| 300 ohm | rung 14 | 4 | 180 kohm | R8, R10, R12, R14 | 10 |
| 360 ohm | rung 14 | 4 | 22 kohm | R18 | 5 |
| 390 ohm | rung 14 | 4 | | | |
| 510 ohm | rung 14 | 4 | | | |
| 560 ohm | rung 14 | 4 | | | |

That is 19 lines and 104 pieces, estimated at $0.10 each. The 22 kohm is the 1/4 W
part, not the draft's 0.5 W: R18 sees at most 48 V across 22 kohm = 0.105 W even if the
LED shorts (question 4). No resistor in the draft needs more than 0.25 W except Rf and
the 1 kohm test load, which have their own lines above. Rung 14 values can be bought
later, since that rung comes last.

### 2.3 Mouser total

| Group | Total |
|---|---|
| Lines marked S (seen), including the optional headers | $111.55 |
| Lines marked E (estimated) | $64.56 |
| **Parts total** | **$176.11** |
| Of which optional (headers $16.28, DIP-14 sockets $1.16, AHCT125 $1.90) | $19.34 |
| Shipping, rough | $8 to $15, plus any tariff Mouser adds |
| **Planning total** | **about $185 to $195** |

Without the optional lines the parts come to $156.77.

## 3. Amazon, Digi-Key

Nothing is needed from either. If Mouser is out of a line, the substitutes I saw were:
Digi-Key Schurter 0034.3109 (518 in stock, CAD $1.90) or Eaton BK/S506-160-R (4 in
stock, CAD $2.54) for the 160 mA fuse; Hammond 101F (about $26.55) for the transformer.
I did not open datasheets for these.

## 4. The 48 V supply

### Option (a): wall adapter. Recommended.

**Mean Well GST18U48-P1J**, Mouser (price not seen, about $20 planning figure). Figures
from the manufacturer's GST18U datasheet, which I read:

| Item | Datasheet value |
|---|---|
| Output | 48 V, rated 0.375 A (0 to 0.375 A), 18 W max, tolerance +/-2 %, load regulation +/-2 % |
| Ripple and noise | 150 mV p-p max, measured at 20 MHz bandwidth with a 0.1 uF and 47 uF capacitor on the probe |
| Input | 85 to 264 V AC, 2-pin US plug |
| Class | "class II power unit (no FG)": no earth pin, double insulated |
| Input to output withstand | 4,242 V DC; isolation resistance 100 Mohm at 500 V DC |
| Leakage current | 0.25 mA max at 240 V AC |
| DC plug | 5.5 mm outside, 2.1 mm inside, center is positive ("C +") |
| Protections | short circuit, overload (hiccup, auto-recover), over voltage |

How I know the output floats: the datasheet says class II with no frame ground and a
two-pin plug, and gives a 4,242 V DC input-to-output withstand. A class II supply has
no earth connection to hang an output on. That is a statement from the datasheet, not a
measurement; the buyer must check.

What the buyer checks on arrival, with the meter, adapter **not** plugged in:

1. Ohms from each DC lead (center and sleeve) to each mains prong: open (over-range).
2. Plug in, nothing connected: DC volts, expect about 48 V to 50 V ([I]), and confirm the
   center pin is plus.
3. AC volts from each DC lead to a known earth (the outlet's ground slot or a water
   pipe): a reading of some volts to tens of volts on a 10 Mohm meter is the leakage
   through the filter capacitor and is normal. A reading near zero together with a
   DC path to earth in step 4 would mean a grounded output.
4. Ohms from each DC lead to earth with the adapter unplugged: open.

On ripple: 150 mV p-p at 20 MHz is the worst-case switching spike, not audio-band hum.
It is 0.3 % of 48 V. The draft's voice tests look at 30 mV rms speech levels on the
audio pair, not on the supply, and the set's own regulator sits between them. Whether it
shows up on an audio capture is a bench question; no audio-band ripple figure is given.

### Option (b): isolated 5 V to 48 V DC-DC module. Not found.

I searched Mouser and general results for a catalog module with 4.5 to 5.5 V input,
48 V output, galvanic isolation and 5 W or more. Every hit was the other way round
(48 V in, 5 V out) or a 5 V to 5 V part. The one lead is Analog Technologies' high-voltage
module line, whose 5 V-input members are limited to 1 W (search summary only). One watt
is 21 mA at 48 V; a set idles at 15 to 22 mA and peaks at 70 mA in self-test, so it is
too small. I have no datasheet for any candidate, so I give no rating, isolation or
ripple figure for (b).

A plain 5 V to 48 V boost module does not do this job at all: its output is plus 48 V
above the USB ground, while the set needs pin 3 at minus 48 V against pin 6 as logic
ground. Only an isolated converter can be wired either way. The workable build from
catalog parts is an isolated 5 V to 5 V module of 10 W or more feeding a boost module,
two parts that I did not find and select.

### Recommendation

**Option (a), the Mean Well GST18U48-P1J.** It is the only one of the two I could find
and read a datasheet for; it is rated three times the 150 mA asked for; it states class II
and a 4,242 V isolation figure; and the draft already plans on an adapter. The USB-fed
module can wait for the PCB, where the draft's PoE idea (`notes/2026-12-08a` 23:36, "PoE def something to
consider later") may replace it.

## 5. Parts for the AD3 clamp: P6KE6.8CA, read from the datasheet

Datasheet opened: onsemi P6KE6.8CA series (Rev. 5, December 2019),
https://onsemi.com/download/data-sheet/pdf/p6ke6.8ca-d.pdf, read as text. The Littelfuse
datasheet was not opened.

| Figure | P6KE6.8CA |
|---|---|
| Stand-off voltage VRWM | 5.8 V |
| Breakdown VBR at IT = 10 mA | 6.45 V min, 6.80 V nominal, 7.14 V max |
| Maximum reverse leakage IR at VRWM (5.8 V) | **1,000 uA** (1 mA) |
| Clamp VC at peak pulse current | 10.5 V at 57 A |
| Leakage at 4 V | **Not in the datasheet.** Only the 5.8 V figure is given |
| Packaging | axial, bidirectional, 600 W peak pulse |

Reading it against the need (generator swing up to 3.8 V, pin limit +/-10 V):

- Leakage. 3.8 V is 66 % of the stand-off voltage and 59 % of the minimum breakdown, so
  the leakage at 4 V is below the 1 mA figure given at 5.8 V, but the datasheet gives no
  number. Even the full 1 mA at 5.8 V through the 150 ohm resistor costs 0.15 V, and
  nothing like that applies at 3.8 V. I judge it acceptable; it is not proven.
- Clamp height. The 10.5 V figure is at 57 A, which the 150 ohm resistors never allow.
  The worst fault is a 48 V lead through 150 ohm: 0.3 A. From the datasheet, the clamp
  slope between 7.14 V at 10 mA and 10.5 V at 57 A is about 0.06 ohm, so at 0.3 A the
  clamp is near 7.2 V [computed from the two datasheet points, not a datasheet value].
  That is under 10 V. The part also stands 0.3 A at 7 V (2 W) as a continuous fault only
  for the short time the fuse or the user takes to react; the datasheet's steady-state
  rating was not read.
- Better part? Two back-to-back 5.1 V zeners (500 mW) have known low leakage, but they
  burn up at 0.3 A (about 1.8 W), which the TVS survives. I found nothing through-hole
  that is clearly better. **Keep P6KE6.8CA.**

Mouser part: search "P6KE6.8CA" (Littelfuse, Diodes Inc and onsemi all make it; I did
not see a Mouser page or price, so the line is an estimate).

## 6. Transformer T1: Triad SP-70

Triad datasheet read as text (`http://catalog.triadmagnetics.com/Asset/SP-70.pdf`, one
page, published 2025-02-25).

| Figure | SP-70 |
|---|---|
| Impedance | 600 ohm primary, 600 ohm secondary, turns ratio 1.0 : 1.0 |
| Frequency response | +/-3.0 dB (as printed, "+ 3.0 DB") from 300 Hz to 100 kHz. Digi-Key's page says +/-2 dB |
| DC resistance | 72.0 ohm primary, 92.0 ohm secondary (sum 164 ohm) |
| Maximum level | 50 mW |
| Maximum DC unbalance in the primary | 3.0 mA |
| Primary to secondary hipot | 1,500 V rms for 1 s; working voltage 150 V DC |
| Pins | 4 gold-plated pins, 0.020 inch (0.51 mm) round. Pins 1 and 2 are the primary, 3 and 4 the secondary. Spacing 0.200 inch along each pair and 0.300 inch between the pairs. Body 0.410 x 0.310 x 0.465 inch max |

It has PC pins that fit a breadboard: 0.3 inch between the two pairs is the width of the
center trench, and 0.2 inch is two holes. No soldering. Notes:

- The response is 3 dB down at 300 Hz, and the draft's A0 tone list starts at 350 Hz,
  so T1's own roll-off sits in the first readings (the draft already says A0 takes it out).
- 0.3 V peak on 600 ohm is 75 uW, far under 50 mW.
- R1. The draft says 190 ohm minus both winding resistances. Both together are 164 ohm,
  so R1 is **26 ohm**, not in the draft's resistor list (47, 100, 200, 750). The 22 ohm
  2 W wirewound resistors on the list do for it (22 + 164 = 186 ohm, within 2 % of the
  190 ohm target); or add one 27 ohm 1 % to the resistor table (question 5).
- The SP-70 is a "Red Spec" MIL-T-27E part, so it costs $14 to $17 where cheap
  600 ohm transformers cost less. The only cheaper candidate I saw (Triad TY-145P-B,
  200 Hz to 15 kHz, center-tapped) is no longer available at Digi-Key, so I did not pick it.

## 7. Depends on the review

Lines that change if the reviewer changes the circuit.

| Line | Changes if |
|---|---|
| U1: SN74ACT244N or SN74AHCT125N, sockets | The reviewer accepts the DIP-20 wiring (ACT244), or decides the AHCT125 level drop is fine, or resizes Ru and Rd |
| 180 ohm (Ru), 150 ohm (Rd) | Ru and Rd change. The 180 ohm pack and the rung-14 resistor values (110 to 560 ohm) all follow draft 3.3 |
| 47 k and 180 k (R7 to R14) | The receive threshold or the comparator input network changes |
| LM393P, 3V3 pull-ups, 4.7 k | Comparator or pull-up scheme changes |
| 2.2 nF C0G (C1) | The reviewer drops the optional edge capacitor or changes its value |
| 10 uF and 100 nF | The rail layout changes |
| F1 (0218.160HXP), holder, SW1 | Fuse rating (draft: 160 mA time-lag) or the DC voltage rating requirement changes. The fuse count moves with it |
| Rf (22 ohm 2 W), D1 | Feed slope changes |
| R18 22 kohm | LED current changes |
| 1 kohm 2 W test load | The 24 V first-power rung changes |
| P6KE6.8CA | The AD3 clamp design changes (a bidirectional 6 to 7 V clamp, 6 pieces for 2 outputs plus spares) |
| T1, R1 value (26 ohm) | The 2b design changes. R1 follows the winding resistance of whatever transformer is used |
| Terminal strips (6 position) | The draft's feed layout changes |
| Pin headers | Whether the Picos arrive with headers |

## 8. Not verified

- **Mouser product pages: none opened.** Every Mouser price and stock figure is a search
  snapshot, and some snapshots disagree (LED, DIP-8 socket). Stock for the 160 mA fuse
  came from a third-party aggregator and showed only 8 pieces.
- Lines marked E have no price seen at all: the adapter, the 2.1 mm adapter, the DIP-20
  socket, the 2.2 nF and 10 uF capacitors, all resistors, the 1 kohm 2 W, the switch, the
  hook-up wire and the TVS.
- Part-number patterns not seen on a page: Amphenol DILB20P-223TLF, Yageo KNP2WSJR-73-1K,
  and the per-value Yageo MFR-25FRF52-xxx numbers. Check each in the Mouser box.
- **Not opened:** LM393P datasheet; Littelfuse 218-series datasheet (HTTP 403), so the
  fuse's DC rating and I2t are unknown; Eaton BK/HTB-22M-R datasheet; Amphenol YK441
  datasheet; C&K 7101 datasheet (the 28 V DC figure is from a search summary); Mean Well
  GST18U price and Mouser listing; Triad SP-70 Mouser price (range from snapshots).
- The Mean Well datasheet was read from a copy hosted by a third party
  (onlinecomponents.com), not from Mean Well's own site; the Mouser-hosted copy is
  linked above but I could not open it.
- **I cannot prove the adapter's output floats.** The datasheet says class II, no FG,
  and 4,242 V isolation. Only the arrival check with a meter shows it.
- Which Pico 2 W variant was ordered (with or without header pins) is not recorded.
- Whether anything on the AD3 side limits leakage to the 1 mA the TVS can show at 5.8 V
  is not checked.

## 9. Questions on the draft

1. **Section 10 asks for a 74ACT125 in DIP-14.** It does not exist from TI. Choose
   SN74ACT244N (draft levels kept, small wiring change, last-production status) or
   SN74AHCT125N (same wiring, levels drop to about 1.2 V differential with the worst-case
   output resistance). I listed both. The draft's driver resistance of 15 and 10 ohm is
   "not opened"; the datasheets give 31 and 18 ohm (ACT244) and 87 and 55 ohm (AHCT125) as
   the worst case at the rated current.
2. **Switch: "60 V DC, 1 A".** The toggle switches I found list 28 V or 30 V DC, 3 A
   and up; none listed 60 V DC. At 160 mA or less (fuse-limited) the contacts are well
   under their power rating, so I picked the C&K 7101 and flagged it. If a 60 V DC
   rating matters, it needs a different part; I did not find one.
3. **Fuse DC rating.** The draft asks for "60 V DC or more". The Littelfuse 0218.160HXP is
   marked 250 V AC, 35 A breaking capacity, and no DC rating appears on any page I could
   open (the Littelfuse datasheet itself returned 403). A fault in this circuit is
   limited to 2.2 A by Rf. Who confirms the DC rating?
4. **R18, "22 kohm 0.5 W".** 48 V across 22 kohm is 0.105 W worst case, so 0.25 W is
   enough. Is 0.5 W deliberate?
5. **R1 for the conversation pair** is 26 ohm with the SP-70 (draft: 190 minus both DC
   resistances), which is not in the draft's 2b resistor list.
6. **Two ports.** Section 10 counts one port. I bought for two ports plus spares; the
   second port also needs a second 8-position jack breakout. The owner has two as the
   tap, one of which the draft uses. I did not look up an extra one (Amazon pages were
   unreachable).
7. **Pico power and cable.** The Pico 2 W takes a micro-USB cable and the draft's "5 V =
   Pico VBUS" comes from it. I did not list a cable. Does the owner already have one?
8. **Option (b) was not found** (section 4). If a 5 V-powered 48 V feed matters, someone
   has to decide between the two-part build and waiting for the PCB.
9. **Draft 3.2** says U1's output resistance "about 10 to 25 ohm [I, not opened]". The
   draft's own datasheet note (section 9, item 4) asks for these to be checked; this file
   has done it for the two buffer parts, not for the LM393.

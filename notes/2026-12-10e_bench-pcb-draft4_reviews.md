# 2026-12-10e: bench port board, draft 4: the two reviews

Session on sagitta, no bench work, nothing ordered. Draft 4 (commit 52cf00b) reviewed the
same two ways as drafts 1 and 2: a fresh agent with its own scripts (KiCad 10.0.8), and
Gemini 4 Neon (High) through `agy` on a scratch copy without names. No project file was
changed by the reviews; the board is unchanged.

Verdict: the agent found no must-fix, the copper matches `BENCH-PCB.md` section 3 with
no shorts, and every figure it checked in section 5 and in `2026-12-10d` is true. Neon:
"very close", would order after the tie holes are made usable and the jack's stock and
1:1 fit are confirmed.

## 1. Merged findings

A = agent, N = Neon.

| # | Finding | Source | Proposed change |
|---|---|---|---|
| 1 | The tie holes H5/H6 (120.65, 83.82 and 90.17) do not serve J3: its wires leave by the bottom edge, the holes are to the right behind H4, so the wires would hairpin through about 2 mm between J3 and an M3 head. 2.7 mm is small for common ties (N, from memory) | N (must fix), A (should fix) | turn J3 so the wires leave by the right edge, two 3.5 to 4 mm holes astride the entries, feed tracks redrawn; or J3 moved up with the holes below it |
| 2 | Jack 54602-908LF stock and the 1:1 print before ordering; the footprint takes no other jack. C1 (TDK FK28) may be obsolete | N (must) | owner's check; already listed in `BENCH-PCB.md` 5 |
| 3 | J9 lies 1.21 mm (plastic to plastic) under U2's socket: no room for a probe hook or to lift U2; the space below is free | N; A confirms the figure | J9 5 to 7 mm lower |
| 4 | `N48` runs 0.54 mm from the jack's right peg hole (unplated, 3.2 mm at 99.06, 93.98). KiCad's hole rule passes; "2.66 mm or more to everything else" is true for copper only | A; N has the same figure and calls it safe | track to y = 90.17: 1.81 mm to the peg, 1.39 mm to the pads of pins 5 and 7 |
| 5 | Silkscreen: "D2 1N4007" runs into D2's own "K"; "C3 100n" touches R37's outline; "-48V" under J3 ends 0.25 mm from the edge; "wires at edge" lies under H4's screw head; four labels have a via through them (19 texts cross tented vias by A's count); no -48V / + marks on the underside at J3 and J1; footprint outlines are 0.12 mm | A, N | move the texts; marks on the back |
| 6 | Two of the four feed-return vias join the spur only by 0.23 mm of track overlap | N | one more hand-drawn segment |
| 7 | The drill file mixes plated and unplated holes; the zip carries 17 layers a fab does not need | A | separate PTH and NPTH files, trimmed zip |
| 8 | At H2 a 7 mm washer reaches the 3V3 track (3.41 mm from the centre); the pour stops 3.27 mm from H1 to H3 and a 5.5 mm hex standoff has corners at 3.18 mm (sizes from memory) | A; N says nylon | nylon hardware, or the track one step away |
| 9 | EN1# runs 19 mm on the bottom beside Pico pin 23 and leaves that ground pin a 0.79 mm strip; six signals cross the slot | N (optional); A lists the void | route EN1# on top |
| 10 | KiCad's schematic-parity check gives 205 warnings, 195 because board net names lack the leading "/"; the agent's own parity is clean | A | cosmetic; matters only if someone runs "update PCB from schematic" |
| 11 | `BENCH-V2.md` section 6 still has the old pins; C3 to C6 have no recorded yes | N | documents |
| 12 | C4's can is 0.59 mm from the Pico outline; C4.2 has 2 spokes | A | look at the print |

Pin move C12 (Neon, from its memory of the RP2350): the pins are free, not strapping,
the external 4.7 kohm resistors hold the enables off at reset, the PIO plan works with
the pairs as they are; given up: the default SPI0 pins. The agent confirmed the pin
numbers against the KiCad symbol.

Not checked by anyone: the jack footprint against the real part and its underside over
the `N48` track; real part sizes; the 3D view; fab minimums.

## 2. Neon's reply as received

### Sources Inspected
- **Read directly (text):** [BENCH-PCB.md](BENCH-PCB.md), [CIRCUIT.md](CIRCUIT.md), [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), [gen.py](gen.py), [sx.py](sx.py), and footprint geometry blocks (`U4`, `J9`, `J3`, `J4`, `J1`, `D2`, `C3`, `H3`, `H6`, `SW2`, resistors) in [bench-port.kicad_pcb](bench-port.kicad_pcb).
- **Inspected visually (pictures):** [top-render.png](top-render.png), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png), [silkscreen-top.png](silkscreen-top.png), [schematic.png](schematic.png).

---

### 1. Verification of Draft 2 Findings (Items 1–11 in [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md))

1. **W2 inside `-48 V` corner — Fixed.** Checked `zmask` in [board.py](board.py#L148-L169), `W2` segments in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L767-L785), and [copper-top.png](copper-top.png): `W2` enters `KEEP` only for 2.1 mm at `J1.2`; nothing but hand-drawn feed tracks exists right of `x = 102.6`.
2. **`N48` in front of `J3`'s `+` entry; no strain relief — Partly fixed.** Checked `N48` segments in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L662-L664) and [copper-top.png](copper-top.png): swapping `J3` pins really keeps `N48` off the wire-entry side (`y <= 93.98`). However, `H5`/`H6` (`2.7 mm` at `x = 120.65, y = 83.82/90.17`) are on the wrong edge/axis relative to `J3`'s bottom entry, blocked by `H4`, and undersized for standard ties (Finding #1 below).
3. **Feed corner ground joining bottom plane by accident — Fixed.** Checked `MAN`/`GVIAS` in [board.py](board.py#L31-L36) and [copper-bottom.png](copper-bottom.png): four 1.0/0.5 mm vias at `(102.87/104.14, 76.20/77.47)` sit solidly inside the bottom `GND` pour (minor hygiene nit in Finding #5: the two `F.Cu` via columns join only via 0.23 mm track-width overlap).
4. **Silkscreen overlaps, hidden references, polarity, `NC`, stroke width — Partly fixed.** Checked [silkscreen-top.png](silkscreen-top.png), [top-render.png](top-render.png), and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L891-L1072): all draft 2 collisions, missing connector/jumper/LED2 refs, `J7` `NC` marks, LED `K`/`A`, and 0.15 mm text stroke are fixed, **but** drafts 3–4 introduced `"D2 1N4007"` colliding with `D2`'s built-in `"K"` (`"D2 1N4007K"`) and `J3`'s outline, `"C3 100n"` hitting `R37`, `"wires at edge"` under `H4`'s screw head, and four texts still punched by via drills (Finding #4).
5. **Remove top pour, lattice vias, solid-pad override — Fixed.** Checked [board.py](board.py#L268-L271), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L885), and [copper-bottom.png](copper-bottom.png): single bottom `GND` zone (`filled_polygons=1`), no top pour, no lattice vias, `C4.2`/`A1.38`/`J9.5` all have clean thermal spokes.
6. **`RX1`/`AN`, `RX0`/`BN`, `UART`/`RX1` crosstalk — Fixed.** Checked [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L532-L547) and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L681-L754): copper-to-copper separation is `>= 3.81 mm` for `RX`/`AN`/`BN` and `> 25 mm` from `UART` (minor caveat in Section 2 on `RX0`/`RX1` running under resistor bodies).
7. **Tight spots (`JP2` to `R21`/`R22`, `J5` to `R14`/`R15`) — Fixed.** Checked pad positions in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md): `JP1`, `JP2`, `J5`, and `J10` are all `7.62 mm` from the nearest socketed resistor pads (however, draft 4 created a new tight spot at `J9`/`U2`, Finding #3).
8. **100 nF (`C2`, `C3`, `C5`) body clearance — Fixed.** Checked pad coordinates in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md) and footprints in [bench-port.kicad_pcb](bench-port.kicad_pcb#L6121-L6171): even at 3.18 mm KEMET C320 thickness, `C2`/`C5` clear `U1`/`U4` sockets by `2.16 mm`, and `C3` clears `U2` socket by `1.18 mm` and socketed `R37` pad by `2.59 mm`.
9. **`JP6` parking pin — Fixed.** Checked [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L37-L40) and [silkscreen-top.png](silkscreen-top.png): 3-pin header (`DM_J`, `W2`, unconnected pin 3) clearly labeled `OFF WITH A SET (park here)`.
10. **Pico pin 23 ground via `J7.18` (2nd bottom pour piece) — Fixed.** Checked [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L885) and [copper-bottom.png](copper-bottom.png): bottom pour is one piece and `A1.23` joins it directly (though via a thin `0.79 mm` vertical neck beside `EN1#`, Finding #7).
11. **KiCad DRC default 0.2 mm clearance (no custom rule) — Unchanged by design.** Verified in [bench-port.kicad_pcb](bench-port.kicad_pcb#L36-L89); draft 2 proposed no change, and `board.py` enforces clearances in script.

---

### 2. Design Assessment of Drafts 3 and 4 Changes

- **Feed corner geometry & single-fault analysis** (read from [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [bench-port.kicad_pcb](bench-port.kicad_pcb#L4134-L4486), [bench-port.kicad_pcb](bench-port.kicad_pcb#L8235-L8500), and [copper-top.png](copper-top.png)):
  - *Geometry:* `N48` (`0.8 mm` on `F.Cu`) running horizontally at `y = 91.44` under `J1`'s plastic body clears `J1`'s 3.2 mm plastic peg holes (`y = 93.98`, top edge `92.38`) by `0.54 mm` — mechanically safe (typical fab drill-to-copper min is `0.25–0.3 mm` (from memory)) and physically shielded by the unshielded jack housing. `R17` (`y = 76.20..86.36`) sits upright directly over the `1.5 mm` `GND` track (`y = 81.28`), which is electrically benign at 48 V behind solder mask, resistor lacquer, and `R17`'s `22 kΩ`, though tidy to avoid if `J3` rotates. `D2` (`x = 104.14`) sits in a `5.68 mm` slot between tall `J1` (`x = 101.00`) and `J3` (`x = 106.68`) — solder `D2`/`R17` before `J1`/`J3`.
  - *`H5`/`H6` strain relief:* **Unusable where placed** (Finding #1).
  - *Single faults:*
    - **J3 wires swapped:** `D2` clamps reversed feed to `~0.7–1.0 V` at the jack; Path B (`U3`), Korad limit, or `F1` takes the fault; `0.8 mm` Cu (`> 2 A` capacity (from memory)) and `1N4007` survive; both lamps go dark; logic/AD3/set survive (supply floats). **Safe.**
    - **`-48 V` wire loose at `J3`:** Electrically, board `LED2` goes dark while TB1's lamp stays lit (disagreement flags it). Mechanically, without usable strain relief at `J3`, a pulled live `-48 V` wire can whip onto `W1`/`W2` (`J5`, `JP5–JP7`), `A4–A8` (`J4`), or logic pins (`J8`/`J10`/Pico): onto `W1`/`W2` with `JP1`/`JP2` on `1–2`, `125–160 mA` through `150–180 Ω` exceeds `SN74ACT244` clamp current (`±20–50 mA` (from memory)) and threatens AD3 inputs (`±25–50 V` limit (from memory)); onto logic rails it destroys Pico/ICs/AD3/laptop USB. **This is why usable strain relief at `J3` is a must-fix.**
    - **Return open at `J3.2`:** Feed floats open; board `LED2` goes dark vs TB1 lamp lit; safe provided 4.3 floating-supply isolation checks were passed.
    - **Return open at `J1.6`:** Both lamps stay **lit** (false normal), while the set loses pin 6 return and tries to return power current through `W1`/`W2` or `A4–A8` into board `GND`, risking the 40-year-old set's line interface and `U1`. Inherent to shared-ground 8P8C; check `J1.6` continuity on bring-up (and `J1.6`'s short `0.8 mm` stub is robust).
    - **Solder bridge at `J3` (`2.48 mm` gap):** Shorts `N48` to `GND`; supply limits/fuses; benign.
    - **Solder bridge at `J1.3` (`1.04 mm` to `W1`/`A5`, `1.34 mm` to `W2`/`A4`):** Puts `-48 V` onto the data pair or audio pair — destroys the set, `U1` (if selected), and potentially AD3/T1. Draft 4's `N48` exit straight south from `J1.3` on `F.Cu` (with no `B.Cu` track) is the best geometry possible for this footprint; mandatory bare-board & post-solder continuity check before power.
- **Bottom-only ground plane** (inferred from [copper-bottom.png](copper-bottom.png) and verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md)):
  - Major improvement over draft 2: single unbroken pour under `U1`, `U4`, `U2`, `C2`, `C3`, `C5`, and all receiver nodes.
  - Only weak spot: `EN1#` on `B.Cu` (`x = 33.02, y = 44.45..63.50`, `19.05 mm` — longest bottom run) pinches `A1.23` (`30.48, 55.88`, next to Pico's Wi-Fi antenna keepout) to a `0.79 mm` wide vertical strip (`32.47 - 31.68 mm`) and creates a `19 mm` return slot crossed perpendicularly on `F.Cu` by all six other signals (`EN0#`, `GP20`, `DE`, `D`, `RX1`, `RX0`). Not a failure at 40 kb/s (`~10–15 nH` detour (from memory)), just the one routing blemish left on `B.Cu` (Finding #7).
  - `RX1`'s `13.97 mm` `B.Cu` segment (`y = 54.61, x = 77.47..91.44`) is crossed at 90° by `W1`, `W2`, `3V3`, `5V` — harmless at 40 kb/s with slowed edges.
- **Pin move C12 (`EN0#` GP21, `EN1#` GP22, `RX0` GP16, `RX1` GP17, `D` GP18, `DE` GP19):**
  - **Electrically & boot-time sound on Pico 2 W (RP2350):** CYW43439 uses internal GP23/24/25/29 (from memory); GP16–19, GP21–22 are completely free, non-strapping 3.3 V GPIOs (from memory). At reset, RP2350 defaults to high-Z with `~50–80 kΩ` internal pull-downs (from memory): against `4.7 kΩ` external pull-ups on `EN0#`/`EN1#`/`RX0`/`RX1`, voltage sits at `~3.0 V >> 2.0 V` `V_IH` so `U1` stays safely off; internal pull-down reinforces `R9` (`4.7 kΩ`) on `DE` so `U4` stays off. `4.7 kΩ` also easily overcomes RP2350-E9's `~120 µA` latching leakage (from memory), and C12 introduces no new E9 exposure vs GP2–GP8.
  - **What is lost:** Default `SPI0` block (GP16–GP19) (from memory), which does not matter here (`SPI1` on GP8–GP13, `UART1`, `I2C0`/`I2C1`, and all ADCs GP26–GP28 remain free on `J12`/`J7` (from memory)).
  - **PIO plan:** All three pairs stay adjacent on consecutive GPIOs (`16/17`, `18/19`, `21/22`), so PIO `IN`/`OUT`/`SET`/`SIDESET` pin groups work identically — in fact, `RX0=bit 0, RX1=bit 1` and `EN0#=bit 0, EN1#=bit 1` are arguably cleaner. Just ensure firmware follows [BENCH-PCB.md](BENCH-PCB.md) rather than the older [CIRCUIT.md](CIRCUIT.md) / `BENCH-V2.md`.
- **New positions (`J10`, `JP1`/`JP2`, `J9`):**
  - **`J10` (`76.20, 10.16..17.78`):** Good placement — accessible near top edge, `7.62 mm` from `R1`/`R2` and socketed `R27`, safe `5V-G-3V3-G` pin order.
  - **`JP1` above `JP2` (`x = 76.20, y = 33.02..38.10` and `43.18..48.26`):** Good horizontal gain (`7.62 mm` to socketed `R6`/`R8`/`R22`), `5.08 mm` vertical gap prevents a 2.54 mm cap from bridging `JP1.3` to `JP2.1`. Slightly less obvious at a glance than side-by-side if one cap is mis-set, but labels are clear; acceptable trade.
  - **`J9` flat under `U2` (`97.79..107.95, 38.10`):** **Poor placement** — `1.21 mm` body-to-body (`0.46 mm` courtyard-to-courtyard) from `U2`'s DIP-8 socket (`y = 35.62`) directly above `15 mm` of empty space (Finding #3).
- **Crosstalk & `GUARD`/`GPEN`:**
  - `GUARD`/`GPEN` did useful work: `AP`/`AN`/`BP`/`BN` are `25–33 mm`, top-only, over solid ground, and `RX0`/`RX1` stay `>= 3.81 mm` from `AN`/`BN` copper and `> 25 mm` from `UART`.
  - Blind spots: `GUARD` doesn't model 3D resistor bodies or penalize `RX` beside pre-routed `3V3`, so `RX1` (`x = 87.63`) and `RX0` (`x = 115.57`) loop `43–44 mm` directly under the receiver resistor bodies (`R25–R28`, `R35–R38`, etc.) at `1.27 mm` from `3V3` for `~35 mm`. Even so, capacitive coupling to `40 kΩ` nodes (`~0.2–0.4 pF` (from memory) -> few mV glitch vs `~40 mV` input / `110 mV` wire hysteresis) and `RX0`/`RX1` trace capacitance (`~15–20 pF × 4.7 kΩ ≈ 90 ns` vs `25 µs` bit time (from memory)) are benign at 40 kb/s. No crosstalk showstoppers.
- **Silkscreen:** Several collisions/via-punches remain and `B.SilkS` lacks pin-level polarity at `J3` (Finding #4).

---

### 3. Bench Usability (Sockets, Pico, Caps, Probes)
- **Good:** `J12`/`J7` sit `2.20 mm` clear of the Pico PCB edges (`21 mm` wide (from memory)); `C4` is `~6 mm` clear of the USB plug; `SW2`, `J6`, `J8`, `J11`, `J5`, `J10`, `JP5–JP7` all sit in open space with `7.62 mm+` to socketed resistors (even with `~7.4 mm` tall Mill-Max `310` machined sockets (from memory)). `R1–R41` labels sit cleanly between rows and stay readable with parts fitted. `J4` pin numbers `4 5 7 8` sit clear of `MKDSN` (and `MKDS`).
- **Pain points:**
  1. **`J9` jammed `1.21 mm` under `U2`'s DIP-8 socket:** Cannot land a 10× scope probe hook/ground spring from the north or pry `U2` from the south end without hitting `J9` pins; Dupont shrouds hide the vertical `AP AN BP BN G` labels from shallow angles (Finding #3).
  2. **`H5`/`H6` vs `J3` and `H4`:** Forces feed wires to hairpin around the corner M3 standoff (Finding #1).
  3. **`H2` (`121.92, 5.08`) to `R39.1` (`121.92, 10.16`):** `5.08 mm` center-to-center (`~1.3 mm` from a `6 mm` M3 screw head to pad edge (from memory)) — fits, just use nylon washers or `<= 5.5 mm` hex standoffs.

---

### 4. Board B (`J1`, `J3`, `D2`, `LED2 + R17`, `J4`, `J5` only)
- **Copper is safe and complete:** `N48` reaches only `J3.1`, `R17.2`, `D2.2`, `J1.3`; `J5`'s two `GND` pins connect solidly to `J1.6`/`J3.2` through the 4 `GVIAS` and single bottom plane; `W1`/`W2` reach `J5.1`/`J5.3` with only `~10–11 pF` (from memory) of unpopulated trace capacitance; `A4–A8` reach `J4`.
- **Silkscreen is now usable for assembly:** `J1`, `J3`, `J4`, `J5`, `D2`, `R17`, `LED2`, `K`/`A`, `[ ] B (jack only)`, and `"22k + LED2 on pins 3-6: not rung 4c"` are all printed.
- **What carries over onto Board B:** Finding #1 (`H5`/`H6` unusable strain relief) hits Board B **hardest**, because Board B is used first and re-handled across rungs 4–6b. Finding #4 (`D2 1N4007K` collision, `"wires at edge"` under `H4`, missing `B.SilkS` `J3` polarity) also affects Board B. Keep all four M3 standoffs on Board B so exposed bottom pads (`N48`, `W1`, `W2`) never touch the bench.

---

### 5. Items "Not Done in Draft 4" ([BENCH-PCB.md](BENCH-PCB.md#L261-L265))
Do **not** insist on any of them before ordering:
- **Second `GND` on `J11`, clip ground posts, `10 kΩ` series to `J9`, cap across `SW2`, pair protection footprints:** All optional (and pair clamps stay out per rule 6).
- **Supply/signal tracks near board edges:** `3V3` (`y = 2.54`, edge gap `2.14 mm`), `W2` (`x = 124.46`, gap `2.34 mm`), and `UART_RX` (`x = 2.54`, gap `2.39 mm`) are `> 2.1 mm` from `Edge.Cuts`, far above fab minimums (`0.3–0.5 mm` (from memory)). No action needed.
- **No `100 nF` on `3V3` at `U2`:** Optional. At `U2`, `3V3` only feeds two `4.7 kΩ` pull-ups (`0.7 mA` switching in `~100–300 ns` (from memory) -> `~1 mV` inductive drop across `~150 nH` (from memory)) and two `270 kΩ` divider legs. Good habit on a production board, unnecessary to block this bench fixture.

---

### 6. Verdict & Prioritised Action List

**Would I order draft 4 as-is?** **No — very close, but fix items #1 and #2 first (and roll in quick script fixes #3–#5 in the same pass).** The electrical design, single bottom plane, feed-corner isolation, and C12 pin move are ready; only the feed strain-relief geometry, jack stock verification, and a handful of easy placement/silkscreen defects stand in the way.

#### 1. **MUST FIX BEFORE ORDER** — Feed strain-relief holes (`H5`, `H6`) unusable where placed and undersized
- **Where:** `H5` `(120.65, 83.82)`, `H6` `(120.65, 90.17)` (`2.7 mm` drill), `J3` `(109.22, 93.98)` (bottom entry), `H4` `(121.92, 96.52)` (`3.2 mm` M3), and silkscreen `"J3 FEED"` / `"wires at edge"` `(117.6, 92.4..93.6)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L26-L27), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L69-L71), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L317-L318), [silkscreen-top.png](silkscreen-top.png)).
- **Why:** `J3`'s wires exit vertically off the bottom edge, while `H5`/`H6` are stacked vertically to the right of `J3` behind `H4`'s M3 standoff (`~5.5–6 mm` OD (from memory)) — forcing a 180° hairpin around a mounting screw to use the tie. `2.7 mm` holes also won't accept common `3.2–3.6 mm` cable ties (and barely pass a `2.5 × 1.1 mm` mini tie, diagonal `~2.73 mm` (from memory)). Without usable strain relief on Board A and Board B, a tugged `-48 V` wire becomes a live loose lead right beside logic/pair headers. `"wires at edge"` is also covered by `H4`'s M3 hardware.
- **Concrete change:** Rotate `J3` 90° CCW so wire entries face the **right edge** (`x = 127`), e.g. `J3` pins vertical at `x = 114.30` (or `116.84`), `y = 81.28` (`+`/`GND`) and `y = 86.36` (`-48V`/`N48`) — keeping `J3`'s MKDSN body clear of `H4` (`y <= 90.4` vs `H4` standoff `y >= 93.5`) — and place `H5`/`H6` enlarged to **3.5–4.0 mm** drill vertically at `x ≈ 123.2`, straddling the two wire entries (`y ≈ 78.7` and `y ≈ 89.0`, clear of `H4`). Redraw the short `MAN` segments in [board.py](board.py#L28-L35) to match (this also moves the `GND` track out from under `R17` and frees space beside `D2`), and place `"J3 FEED"` / `"wires at edge"` above `J3` clear of `H4`. *(Alternative if keeping bottom entry: shift `J3` up to `y ≈ 88.9` and put two horizontally spaced `3.5–4.0 mm` tie holes directly below `J3` at `y ≈ 97.8`.)*

#### 2. **MUST FIX BEFORE ORDER** — Confirm `J1` (`Amphenol 54602-908LF`) stock and run 1:1 footprint check
- **Where:** `J1` footprint `RJ45_Amphenol_54602-x08_Horizontal` ([BENCH-PCB.md](BENCH-PCB.md#L270-L284)).
- **Why:** `J1`'s mounting pegs and staggered pins are footprint-specific; if `54602-908LF` is out of stock/obsolete, the fabricated PCBs won't take a substitute jack. Also confirms `MKDSN` (`1729128`/`1729144`) fit inside the drawn `MKDS` footprints before money is spent.
- **Concrete change:** Verify `54602-908LF` in stock in the distributor cart (and check `C1` stock, swapping to any generic `2.2 nF` C0G `5.0 mm` pitch cap if TDK `FK28C0G1H222J` is obsolete), then check `J1`, `J3`/`J4`, and Pico against a 1:1 printout before uploading gerbers.

#### 3. **SHOULD FIX** — Move `J9` down away from `U2`'s DIP-8 socket
- **Where:** `J9` at `(97.79..107.95, 38.10)` rot 90 vs `U2` socket bottom at `y = 35.62` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L42-L47), [bench-port.kicad_pcb](bench-port.kicad_pcb#L1885-L1899), [silkscreen-top.png](silkscreen-top.png)).
- **Why:** Only `1.21 mm` body-to-body (`0.46 mm` courtyard-to-courtyard) separates `J9` from `U2`'s socket, blocking 10× scope probe clips/springs (explicitly requested by the board's own `"x10 probe"` silkscreen) and `U2` extraction — while `y = 40..56` directly below `J9` is wide open.
- **Concrete change:** In [board.py](board.py#L17), change `J9Y` default from `'4.5'` to `'6.5'` or `'7.0'` (moving `J9` to `y = 43.18` or `44.45`, giving `6.3–7.6 mm` below `U2`), and shift `"J9 RX"` and `"40k nodes: / x10 probe"` down accordingly (`y ≈ 48..54`).

#### 4. **SHOULD FIX** — Silkscreen collisions, via-punched labels, and missing `B.SilkS` polarity at `J3`
- **Where:**
  - `"D2 1N4007"` `(106.24, 85.26)` colliding with `D2`'s built-in `"K"` `(106.24, 81.28)` (`"D2 1N4007K"`) and `J3`'s outline (`106.56, 88.66`) ([silkscreen-top.png](silkscreen-top.png)).
  - `"C3 100n"` `(108.88, 22.01)` running into `R37`'s outline (`113.57, 21.69`) under socketed `R37` ([silkscreen-top.png](silkscreen-top.png)).
  - Four labels punched by via drills ([top-render.png](top-render.png)): `"C5 100n"` `(54.59, 40.88)` by `EN0#` vias `(52.07/54.61, 40.64)`, `"PAIR"` `(45.72, 62.48)` by `D` via `(45.72, 62.23)`, `"1"` above `J1` `(88.90, 82.04)` by `A7`/`A5` vias `(88.90, 81.28/82.55)`, and `"R14 120k Rb1 skt"` `(97.79, 62.67)` by `5V` vias `(99.06/101.60, 62.23)`.
  - `B.SilkS` at `J3` (`109.22/114.30, 93.98`) and `J1` (`91.44/95.25, 87.63/85.09`) lacks per-pin `"-48V"` / `"+"` marks ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1071-L1072)).
- **Concrete change:** Move `"D2 1N4007"` left of `D2` (`x = 102.0`, or adjust when `J3` rotates); move `"C3 100n"` above `C3` at `(106.68, 17.8)` centered (wide open between `R27` and `R37`); nudge `"C5 100n"` up `~1.2 mm` (or right), `"PAIR"` left `~2 mm`, `"1"` at `J1` left `~1.3 mm`, `"R14 120k Rb1 skt"` down/left by `~0.8 mm`; add `"-48V"` and `"+ (GND)"` (or `"+"`) beside `J3`'s pads on both `F.SilkS` (at least `1 mm` inside `Edge.Cuts`) and `B.SilkS`, and `"3=-48V"` / `"6=+"` on `B.SilkS` at `J1`.

#### 5. **SHOULD FIX** — Explicitly bridge the two `GVIAS` columns on `F.Cu`
- **Where:** `MAN` in [board.py](board.py#L31-L32): `(104.14, 81.28->76.20)` and `(102.87, 77.47->76.20)`.
- **Why:** The left pair of ground vias `(102.87, 76.20/77.47)` connects to the spur on `F.Cu` only by `0.23 mm` of sideways track-width overlap (`1.5 - 1.27 mm`), not a centerline connection.
- **Concrete change:** Add `('GND', 1.5, [(104.14, 76.20), (102.87, 76.20)])` (or route one continuous L/U polyline through all four vias) in `MAN`.

#### 6. **SHOULD FIX (documentation, does not block PCB order)** — Record owner sign-off on C3–C6 and sync `BENCH-V2.md` / firmware notes to C12
- **Where:** [BENCH-PCB.md](BENCH-PCB.md#L46-L47) and [CIRCUIT.md](CIRCUIT.md).
- **Why:** Reversed pair order (`RX0`/`EN0#`/`D` now lower GPIO) is completely clean for PIO, but firmware authors looking at `BENCH-V2.md` section 6 could invert bit polarity or swap `D`/`DE`.
- **Concrete change:** Update `BENCH-V2.md` section 6 pin table to C12 before writing firmware.

#### 7. **OPTIONAL** — Shorten `EN1#`'s `19 mm` `B.Cu` run beside `A1.23`
- **Where:** `EN1#` `B.Cu` `(33.02, 44.45 -> 63.50)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L609-L610), [copper-bottom.png](copper-bottom.png)).
- **Why:** Cuts the bottom plane under 6 signals and narrows `A1.23`'s ground path to a `0.79 mm` vertical strip. Functional at 40 kb/s as-is, purely a cleanliness improvement.
- **Concrete change:** Route `EN1#` to `J8.1` on `F.Cu` to the right of `J7` (or bump `BCOST` / route `EN1#` before `EN0#`/`DE`/`D`).

#### 8. **OPTIONAL** — Everything in "Not done in draft 4", schematic text cleanup, `RX0`/`RX1` detour
- **Where:** `3V3` `100 nF` at `U2`, `J11` 2nd GND, ground posts, `10 kΩ` at `J9`, `SW2` cap, edge-track spacing, `RX0`/`RX1` routing under receiver resistors, and minor text overlap at `JP1`/`JP2`/`JP6` in [schematic.png](schematic.png).
- **Why:** None affect electrical function, safety, or bench usability at 40 kb/s. Leave as-is unless you feel like tidying `gen.py`.

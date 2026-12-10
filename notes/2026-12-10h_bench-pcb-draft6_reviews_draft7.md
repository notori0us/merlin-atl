# 2026-12-10h: bench port board: the reviews of draft 6 (and the late one of draft 5), draft 7

Session on sagitta, no bench work, nothing ordered. First of the two further review
rounds the owner asked for ("review 2 more times once done").

**Draft 6 (commit bf89441).** Neon: "Yes, draft 6 is ready to order as it is", subject
to the owner's checks and the other review; no must-fix, no should-fix, four optional
items; its reply is below. The agent (own scripts, KiCad 10.0.8): no must-fix; netlist
from the copper 66 nets, each one piece, no shorts, every pad as `BENCH-PCB.md` 3;
gerbers and drill files equal the board; the scripts reproduce it; every figure in
section 5 true except 5V (252.7 mm, not 251).

**Draft 5, the agent's report (came after draft 6 was made).** No must-fix; all figures
true or on the safe side. Its points that outlived draft 6: a better line for `N48`
under the jack, and the tie-hole size.

| Finding | Source | Done in draft 7 |
|---|---|---|
| back-side "3=-48V": mirrored, the "3" lands under pin 5; "6=+" likewise weak | agent (should fix), Neon (optional) | "3" alone under pin 3 with "-48V" a line below; "6" alone above pin 6 with "+" above it. Checked on a picture mirrored as seen from below |
| `N48` step round the peg hole left 1.39 mm to pin 7's pad; a straight run at y = 90.80 mm keeps 2.02 mm to the pads of pins 5 and 7 and 1.18 mm to the peg hole | draft 5 agent (tried in its scratch copy) | taken: `N48` 36.8 mm, 2.02 mm to those pads, 1.18 mm to the peg hole |
| a 3.6 mm tie does not pass the 3.5 mm holes; the web to the edge is 1.30 mm, so they cannot grow | both agents | holes unchanged; "tie 2.5mm" printed |
| "40k nodes: x10 probe" stayed behind when J9 moved | Neon | moved to just above J9 |
| "LED2 lit:" 0.09 mm from "-48V LIVE" | agent | lines 0.25 mm further apart |
| figures: 5V 251 mm; "upright" for D2/R17; the pour stops 3.87 mm, not 3.9 mm, from a mounting hole centre | agent | corrected in `BENCH-PCB.md` (the last one only here) |
| labels over tented vias (six, none a hazard label); top "1" at the jack 1.27 mm left of pin 1; C4.2 two spokes; 0.79 mm plane strips at Pico pin 23; J9's ground pin 2.4 mm from R33's pad | agents, Neon | not changed |
| at USB plug-in, before 3V3 is up, R1/R2 hold both enables of U1 low for some milliseconds: both wires driven to the same level, no difference between them | Neon | no change; `BENCH-V2.md` rule 2 (feed off until USB is up) covers it |

Draft 7 [computed, as before]: 0 unrouted, 2976 mm of track, 238 mm on the bottom,
67 vias, one pour piece, rule check without errors.

Still the owner's before an order: jack stock and its underside over the `N48` track;
C1 stock; the socket's tail in a 0.8 mm hole; C4's can (5 mm; 6.3 mm also clears); the
1:1 print; yes or no to C3 to C6; 2.5 mm ties.

## Neon's reply on draft 6 as received

### Sources checked

- **Read directly:** [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md), [BENCH-PCB.md](BENCH-PCB.md), [CIRCUIT.md](CIRCUIT.md), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), [gen.py](gen.py), [sx.py](sx.py).
- **Inspected from pictures:** [top-render.png](top-render.png), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png), [silkscreen-top.png](silkscreen-top.png), [silkscreen-bottom.png](silkscreen-bottom.png), [schematic.png](schematic.png).

---

### 1. Verification of [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md)

- **Back-side jack labels (`3=-48V`, `6=+`, loose `-48V` removed):** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1083-L1087), [board.py](board.py#L306), and [silkscreen-bottom.png](silkscreen-bottom.png) (only five `B.SilkS` strings remain; `3=-48V` sits below pin 3 and `6=+` sits above pin 6 outside the zone line).
- **J9 labels on its outline:** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1057-L1061) and [silkscreen-top.png](silkscreen-top.png) (`AP AN BP BN G` sit cleanly below J9's outline, centred under each pin).
- **`+` / `-48V` at J3 under wires; texts near tie holes:** **Fixed.** Verified in [board.py](board.py#L302-L309), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L963-L968), and [silkscreen-top.png](silkscreen-top.png) (`+` above J3, `-48V` and `J3 FEED / wires ->` below J3, LED2 rung-4c note above the `y = 66.5` zone line).
- **`N48` 0.54 mm from right peg hole:** **Fixed.** Verified from coordinates in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L337-L344) and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L669-L677) and visually in [copper-top.png](copper-top.png) (1.59 mm to peg hole, 1.39 mm to pin 7 pad).
- **C4 0.59 mm from Pico:** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L376-L378) and [silkscreen-top.png](silkscreen-top.png) (pads at `36.83, 7.62` and `38.83, 7.62`, >3.2 mm clear of Pico).
- **J9 beside socketed R22/R32:** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L92-L97) and [silkscreen-top.png](silkscreen-top.png) (now at `y = 49.53` between soldered R23/R24 and R33/R34).
- **Return track 2.05 mm from J3 `-48V` pad corner:** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L639-L641) and [copper-top.png](copper-top.png) (step moved to `x = 111.76`, clearance now 3.23 mm to J3.1 corner / 3.03 mm to J3.1 top edge).
- **`J1 JACK` label on a via:** **Fixed.** Verified in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L867-L876), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L958), and [top-render.png](top-render.png) (clears the `y = 78.74` vias by ~0.72 mm and sits ~0.14 mm above the `y = 81.28` `A7` via pad; all glyphs intact).
- **Owner's checks (jack stock/underside, C1, socket tails in 0.8 mm drills, C4 diameter, 1:1 print, C3–C6 sign-off):** **Open (owner's),** as stated in [BENCH-PCB.md](BENCH-PCB.md#L46-L47) and [BENCH-PCB.md](BENCH-PCB.md#L275-L280).

---

### 2. Assessment of draft 6 changes (any regressions?)

None of the draft 6 changes made anything worse electrically or mechanically:

- **`N48` step around J1's right peg hole** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L669-L677), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png)):
  - **Peg hole (`99.06, 93.98`, drill 3.2 mm):** 1.59 mm edge-to-edge at corner `(96.52, 91.44)` and 1.81 mm to the horizontal segment at `y = 90.17` (left peg hole is 2.58 mm away).
  - **J1 pin 7 (`A7`, `96.52, 87.63`, Ø1.5 mm):** 1.39 mm to `(96.52, 90.17)`.
  - **J1 pin 5 (`A5`, `93.98, 87.63`, Ø1.5 mm):** 2.44 mm to the step corner `(96.52, 90.17)` (already 1.04 mm to J1 pin 3 pad and 1.39 mm to the vertical N48 stub by the jack's own pitch).
  - **Jack escape tracks:**
    - `A5` leaves pin 5 rightward on `F.Cu` (`(93.98, 87.63) -> (95.25, 87.63) -> (95.25, 86.36) -> (96.52, 86.36) -> via (96.52, 83.82)`): 2.29 mm from the `N48` step and 0.37 mm from J1 pads 6, 7, 8.
    - `A7` leaves pin 7 upward on `B.Cu` (`(96.52, 87.63) -> (96.52, 86.36) -> (99.06, 86.36) -> (99.06, 81.28)`): moves directly away from `N48` on the opposite layer (0.37 mm to J1 pad 8).
    - `A8` leaves pin 8 rightward on `F.Cu` (`(97.79, 85.09) -> (100.33, 85.09) -> via (100.33, 83.82)`), hops under the `F.Cu` `GND` return on `B.Cu` to `via (100.33, 78.74)`: 4.53 mm from the `N48` step, 1.39 mm from both vias to the `GND` return track, 0.97 mm from `A7` on `B.Cu`.
    - All three escape cleanly without pinching.
- **Return track step moved to `x = 111.76 mm`** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L632-L641), [copper-top.png](copper-top.png)):
  - Clearance to `J3.1` (`N48`) improved to 3.03 mm (horizontal track to pad top edge) and 3.23 mm (corner `(111.76, 81.28)` to pad corner), comfortably exceeding J3's own 2.48 mm pad-to-pad gap.
  - **To `R17` pad 1 (`109.22, 76.20`, net `LED2_K`, Ø1.6 mm):** corner `(111.76, 78.74)` (1.5 mm wide) is **2.04 mm** edge-to-edge. `LED2_K` sits at ~−1.8 to −2.0 V when LED2 is lit (from memory) and is behind 22 kΩ (≤2.2 mA) even if LED2 fails open. Does not matter; meets the 2 mm rule anyway.
  - **To `LED2` pads:** pad 2 (`111.76, 71.12`) is **net `GND`** (same net, 5.97 mm away); pad 1 (`109.22, 71.12`, net `LED2_K`) is **6.17 mm** away. Does not matter.
- **`J9` two units lower (`y = 49.53 mm`)** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L92-L97), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L533-L549), [silkscreen-top.png](silkscreen-top.png)):
  - Sits cleanly between soldered `R23`/`R24` and `R33`/`R34` (1.74 mm from header housing edge to nearest resistor pad on both sides; 6.35 mm below socketed `R22`, 3.81 mm below socketed `R32`).
  - All four comparator input nets remain top-only (`AP` 27 mm, `AN` 43 mm, `BP` 34 mm, `BN` 41 mm); closest `RX0`/`RX1` approach is `BP` (`y = 52.07`) to `RX0` (`y = 55.88`), 3.51 mm edge-to-edge (and `RX0` is U2b's own output).
  - Only cosmetic side-effect: `"40k nodes: / x10 probe"` stayed at `y = 38.61 / 40.13`, now ~8 mm above `J9` (listed as optional below).
- **`C4` moved 1.5 units right (`36.83, 7.62` and `38.83, 7.62`)** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L376-L378), [silkscreen-top.png](silkscreen-top.png)):
  - For a 5.0 mm body (centred at `37.83, 7.62`), clearance is **3.24 mm** horizontally to Pico's 21 mm PCB edge (`x = 32.09`, from memory; and C4 is also north of Pico's top edge at ~`y = 11.33`), **1.31 mm** above `J7`'s header housing (`y = 11.43`), **4.12 mm** left of `U1`'s DIP socket, and **16.8 mm** from `C2`. Even a 6.3 mm cap clears `J7` by 0.66 mm (only overhanging the `"J7"` text); an 8 mm cap would touch `J7` pin 1.
- **Silkscreen moves** ([silkscreen-top.png](silkscreen-top.png), [silkscreen-bottom.png](silkscreen-bottom.png), [top-render.png](top-render.png)):
  - `J3` marks (`+`, `-48V`, `J3 FEED / wires ->`, `tie`) are clear of wires, MKDS/MKDSN body, and tie holes `H5`/`H6` (note: Phoenix MKDSN 1,5/2-5,08 is 8.1 mm deep centred on `x = 116.84`, so its body sits inside the drawn MKDS box with ~1.3 mm to `H5`/`H6` edges and ~2.3 mm to `R17`).
  - `22k+LED2 on pins 3-6: / not for rung 4c` sits cleanly between `R41` and the `y = 66.5` zone line; `LED2 lit: / -48V LIVE` sits cleanly below `-48V ZONE`.
  - `J9` labels are clear of its outline and `J9 RX`.
  - Back-side `J3` (`+`, `-48V`) and `J1` (`3=-48V`, `6=+`) are clear of pads, holes, and the zone line (minor alignment quirk on `3=-48V` noted as optional below).

---

### 3. Whole-board fresh-eyes checks (all passed)

- **Hazard labels vs pads (both sides):** Verified `J3` (`1 = -48V`, `2 = +` top and bottom), `J1` (`3 = -48V`, `6 = +` top and bottom; `1` and `8` match pin 1 square pad on top), `D2` (cathode bar + `K` on pad 1 `GND`, anode on pad 2 `N48` — reverse-biased in normal feed, clamps reversed feed), `LED2` (`K` / flat on pad 1 `LED2_K`, `A` on pad 2 `GND` — forward-biased when `-48V` is present), `LED1` (`K` on `GND`, `A` on `LED1_A`), `C4` (`+` on `5V`, shaded `-` on `GND`), `J10` (`5V, G, 3V3, G`), `J7` (`5V, NC, G, 3VEN, 3V3, NC` — no adjacent `5V`/`3V3` pair).
- **Jumpers and defaults:** Verified `JP1` (`U1W1 / W1 / U4W1`), `JP2` (`U1W2 / W2 / U4W2`), `JP5` (`TERM`, `S1: on`), `JP6` (`DUMMY`, 1–2 `on: no set`, 2–3 `OFF WITH A SET (park here)`), `JP7` (`C1 2n2`, `S1: on`) all match [gen.py](gen.py#L116-L130) and [BENCH-PCB.md](BENCH-PCB.md#L212-L215). Parking `JP6` on 2–3 hangs only an unconnected header pin on `W2` (<1 pF stub, harmless).
- **Unpopulated Board B (`J1, J3, D2, LED2, R17, J4, J5` only):** Traced all nets in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md) and [copper-bottom.png](copper-bottom.png). `N48`, `LED2_K`, `A4/A5/A7/A8` (to `J4`), `W1/W2` (to `J5`), and `GND` (through the four `GVIAS` into the single-piece bottom plane and out to `J5` pins 2 & 4) are all continuous with zero unintended DC loads on `W1`/`W2`. `R17` dissipates ~0.10 W at 48 V (safe for 1/4 W DIN0207). The `[ ] A  [ ] B (jack only)` and `not for rung 4c` silkscreen markings both work as intended on Board B.
- **First power-up before firmware runs:** With RP2350 pins high-Z at reset (from memory), `R9` (4.7 kΩ to `GND`) holds `U4` `DE` ≤0.47 V (disabled) and `R1`/`R2` (4.7 kΩ to `3V3`) hold `U1` `1OE#`/`2OE#` high (disabled) once `3V3` is up. Note one harmless nuance: during the few milliseconds after USB plug-in where `5V` (VBUS) is up before the Pico's `3V3` regulator crosses 2.0 V (or if `3V3_EN` on `J7` is pulled low), `R1`/`R2` pull both `EN1#` and `EN0#` toward 0 V, momentarily enabling both banks of `U1` simultaneously. That drives both `U1W1` and `U1W2` symmetrically to ~2.27 V (0 V differential, ~15 mA per leg through `Ru`/`Rd`, ~40 mW per resistor) — benign, and Rule 2 (`SW1` off until USB is up) ensures no set is powered during USB plug-in anyway. Do **not** move `R1`/`R2` to `5V` (Pico GPIOs are not 5 V tolerant, from memory). Pressing `SW2` (`RUN` to `GND`) leaves `3V3` up, so both drivers stay off during reset.

---

### 4. Prioritised findings and order recommendation

**Order verdict: Yes — draft 6 is ready to order as it is**, subject to the owner's existing pre-order checks (jack stock/underside, 1:1 footprint print against real parts, C4 diameter ≤6.3 mm, socket-tail fit in 0.8 mm drills, C3–C6 sign-off, and bare-board jack pin-numbering check by meter) and the separate reviewer's netlist/DRC/clearance check coming back clean.

There are **no must-fix** and **no should-fix** items. The items below are **optional** and worth doing only if [board.py](board.py) is rerun for another reason (e.g., if a different jack or larger socket-pin drill is chosen):

1. **Severity: optional**
   - **What and where:** Back-side `"3=-48V"` text at `J1` (`91.44, 90.2`, `B.SilkS`; [board.py](board.py#L306), [silkscreen-bottom.png](silkscreen-bottom.png)).
   - **Why:** Because the 6-character string is centred on pin 3 (`x = 91.44`), in the underside view the leading `"3"` lands beneath pin 5 (`x = 93.98`) and `"-48V"` extends beneath pin 1 (`x = 88.90`). Pin 1's square pad makes counting unambiguous, so this is cosmetic rather than hazardous, but a small tick/marker or `"^"` under pin 3 would remove any glance-level ambiguity.
   - **Concrete change:** Leave as is, or add a short `B.SilkS` tick mark at `x = 91.44, y = 88.9..89.5` pointing from `"3=-48V"` up to pad 3 (and optionally shift `"3=-48V"` to `y = 90.4`).

2. **Severity: optional**
   - **What and where:** `"40k nodes: / x10 probe"` above `J9` (`102.87, 38.61` and `102.87, 40.13`, `F.SilkS`; [board.py](board.py#L298), [silkscreen-top.png](silkscreen-top.png)).
   - **Why:** When `J9` moved two units lower (`y = 49.53`), this note stayed ~8 mm above `J9` (closer to `U2` than to `J9`). Still legible and clear in context.
   - **Concrete change:** Move two units lower (`Y0 + 6.5` and `Y0 + 7.1`, i.e., `y = 43.18` and `44.70`) so it sits directly above `J9`.

3. **Severity: optional**
   - **What and where:** Two tented vias intersecting silkscreen characters: `5V` via at `(101.6, 62.23)` on `"skt"` of `"R14 120k Rb1 skt"` (`97.79, 62.67`), and `LED1` via at `(3.81, 33.02)` on `"E"` of `"LED1"` at `J12` pin 9 (`6.12, 33.42`); visible in [top-render.png](top-render.png).
   - **Why:** Purely cosmetic; both labels remain fully readable over 0.4 mm tented vias.
   - **Concrete change:** None required (if touching `board.py`, nudging `R14`'s label left by ~1.5 mm or using `"R14 120k skt"` clears the `5V` via).

4. **Severity: optional (owner BOM/drill note — already on owner's check list)**
   - **What and where:** The 12 socketed resistor footprints (`R3–R8, R14, R15, R22, R27, R32, R37`, drill `0.8 mm` in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md)).
   - **Why:** Mill-Max `310-43-164-41-001000` SIP machined-pin tails are ~0.46–0.51 mm (from memory) and fit a 0.8 mm drill, though cutting a 64-pin strip into 24 single pins is slightly fiddly (losing ~1 pin per cut still fits within 64 positions). If you instead substitute loose press-fit PCB receptacles (many require 1.0–1.4 mm drills, from memory), 0.8 mm will be too small.
   - **Concrete change:** Confirm the exact socket part's recommended hole size before ordering; only rerun `board.py` with a larger drill on those 12 resistors if your chosen socket needs >0.8 mm.

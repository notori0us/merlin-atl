# 2026-12-10b: bench port board, draft 2: the same two reviews again

Session on sagitta, no bench work, nothing ordered. Draft 2 (commit 1476d55) was reviewed
the same two ways as draft 1 (`2026-12-10a`): a fresh agent for what can be checked by
number (its own scripts, KiCad 10.0.8 on sagitta, manufacturer drawings), and Gemini 4
Neon (High) through `agy` (`--model gemini-4-neon-high --mode plan`, file access to a
scratch copy only, no names or host names in it) for design judgement. No project file
was changed by the reviews. After them, six wrong figures in `BENCH-PCB.md` section 5
were corrected (section 3 below); the board itself is unchanged.

Verdict: the copper is right (every pad as `BENCH-PCB.md` section 3 says, no shorts, the
gerbers are the committed board and the scripts reproduce it), and the feed corner's
copper is as claimed. Neon would not order it yet; the agent found nothing it calls a
must-fix. Open findings below.

## 1. Merged findings

A = agent, N = Neon. "Checked" = looked up in the board file in this session.

| # | Finding | Source | Proposed change |
|---|---|---|---|
| 1 | W2 runs inside the marked -48 V corner: the no-pour area stops the pours, not the router. W2 goes along y = 67.31 to 68.58 mm from x = 102.6 to 121.92 mm above LED2, 1.44 mm from LED2's cathode pad, with no plane under it for about 21 mm. 5 mm or more from `N48` copper | N; checked. A lists W2 (27 mm) among the tracks over the corner | block the router in the corner right of x = 102.6 mm; the jack's own nets still have to leave the jack part of it |
| 2 | The `N48` track passes on the wire-entry side of J3, 1.8 mm in front of where the "+" wire goes in, under solder mask only; and it runs 3.3 mm from the bottom edge under the jack. No strain relief at J3 | N; A notes the same path (C4) | swap J3's two pins (-48 V on the jack side) with D2 turned to suit, or turn J3 to the right-hand edge; two cable-tie holes |
| 3 | The feed corner's ground (J1.6, J3.1, D2.1, LED2.2) joins the bottom plane only where the 1.5 mm return track meets one top pour island (150 mm2) with three 0.8/0.4 mm vias; A8 and W2 nearly cut that island. Fine for milliamps, but it depends on where the router happens to put A8. The feed return itself does not depend on it | N (must fix), A (should fix) | vias placed on purpose on the return track just outside the corner, or a bottom-layer link |
| 4 | Silkscreen: "TERM 300R" runs into J5's "W1"; the JP7 reference prints over JP6's "S1: on, no set"; "JACK 3 = -48V 6 = +" crosses the zone line; the J4 footprint's pin-1 arrow meets "[ ] A"; all connector references and JP1, JP2, LED2 are hidden, so board B cannot be populated by reference; no polarity mark outside LED1 and LED2; J7 pins 2 and 6 blank; stitching vias go through some texts; 0.12 mm text stroke where fabs commonly ask 0.15 mm (from memory) | N, A | move or shorten the texts, print references, "NC", polarity marks; stroke 0.15 mm |
| 5 | The top ground pour (49 pieces) buys little and costs: three pads lost their thermal spokes on both layers (A1.38, C4.2, J9.5), 17 islands hang on one pad, edge strips are unstitched | N; A confirms the counts | pour ground on the bottom only, drop the lattice vias and the solid-pad override, keep vias only where wanted (item 3) |
| 6 | RX1 runs 16.5 mm beside AN and RX0 15.2 mm beside BN at 2.54 mm (comparator output beside its own inverting input, against the hysteresis); UART_TX runs 39 mm beside RX1 at 1.27 mm | N (figures from the digest; the coupling estimates are from its memory) | route RX1 and RX0 outside the resistor groups; RX1 between the Pico rows |
| 7 | JP2 is 3.81 mm from the socketed R21/R22 pads; J5 is 5.08 mm from the socketed R14/R15 | N | move JP1/JP2 and R14/R15 a few millimetres |
| 8 | The KEMET C320 body can be 3.18 mm thick against the 2.5 mm drawn: C3's body comes 0.49 mm from the pads of R36 and R37 (R37 is socketed); C2, C3, C5 are 0.84 mm from their sockets | A (KEMET table, third-party copy) | move the three capacitors 1.27 mm away |
| 9 | JP6 has no parking pin | N | three-pin header |
| 10 | Pico ground pin 23 reaches the plane only through J7 pin 18's pad (the second bottom pour piece) | A | harmless; goes away with item 5 or one via |
| 11 | KiCad's rule check ran against the default 0.2 mm clearance (the board file carries no rule of its own); the smallest real gap is 0.27 mm | A | none |

Found right by the agent's own rebuild: 65 nets, each in one piece, none touching; all
269 plated pads as the spec says, including the selectors, J10, LED2/R17 and the 13
resistors turned by 180 degrees; `N48` on the top layer only, 1.0 mm, nothing crossing it
on the bottom, no pour in the corner, nearest pour 3.88 mm; the feed return 1.5 mm then
0.8 mm with no spoke in it; every header pin label names its pad's real net; the "+" and
"-48V" marks, the jack and J4 marks, the selector labels; fab limits (smallest gap
0.27 mm, smallest drill 0.4 mm, ring 0.2 mm); gerbers identical to the board file (451
plated and 6 unplated holes); `gen.py` and `board.py` rerun in a scratch copy give the
same board.

Neon on what draft 2 left out: insist on the strain-relief holes at J3; add the JP6
parking pin; leave the series resistors at J9, ground posts, the second ground on J11,
the capacitor at SW2 and the protection footprints (it agrees with rule 6).

Not checked by anyone: part heights, the 3D view, a 1:1 print against real parts; stock
and lifecycle (a search result lists TDK FK28C0G1H222J, C1, as obsolete; not confirmed).

## 2. What is not settled between the two

- Item 3: must-fix for Neon, should-fix for the agent. Both describe the same copper.
- Item 2: Neon calls it must-fix; the agent only notes it. The track is under solder mask.
- Neon read the selector spacing of 3.81 mm as stopping a cap across W1 and W2; one cap
  on each side (U1 and U4) is still possible and by its estimate not destructive.

## 3. Figures corrected in BENCH-PCB.md section 5 (agent's table)

| Was | Is |
|---|---|
| "3.0 mm or more to everything else" from `N48` | 2.86 mm (W1 track), 2.87 mm (A4 via), 2.91 mm (A4 and A5 tracks) |
| top pour 51 pieces | 49 (51 was printed before the last fill) |
| longest bottom run 13 mm | longest straight piece 12.7 mm; longest joined run 25.4 mm (DE) |
| J5 19 mm from jack pin 3 | 16.5 mm from its nearest pin |
| no copper within 3.3 mm of the mounting holes | 3.27 mm from the centre |
| 67 nets | 65 |
| 5V up the right-hand edge | 5V down the left edge, 3V3 down the right |

## 4. Neon's reply as received

**Provenance:**
- **Read directly from text files:** [BENCH-PCB.md](BENCH-PCB.md), [CIRCUIT.md](CIRCUIT.md), [DRAFT1-FINDINGS.md](DRAFT1-FINDINGS.md), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), [gen.py](gen.py), and [bench-port.kicad_pcb](bench-port.kicad_pcb#L1-L420) (setup, `R22`, `J3` footprint).
- **Verified/inferred from pictures:** [top-render.png](top-render.png), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png), [silkscreen-top.png](silkscreen-top.png), and [schematic.png](schematic.png) (silkscreen collisions, via hits on text, pour island geometry, spoke counts on `B.Cu`, `W2` crossing the `-48V ZONE` line above `LED2`).

---

## 1. Draft 1 Findings Verification

| # | Draft 1 finding | Draft 2 status | Evidence checked |
|---|---|---|---|
| 1 | Pour near `N48` & incomplete checker | **Fixed** | `KEEP` polygon in [board.py](board.py#L34), checker [L312-L344](board.py#L312-L344), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png) (nearest pour >3.8 mm from `N48`). |
| 2 | `N48` on bottom & audio crossings | **Fixed** (new hazard) | [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L701-L703) (`N48` is 1.0 mm `F.Cu` only; nothing crosses it on either layer). New path introduces Finding M2 below. |
| 3 | Thin 0.3 mm feed return | **Partly fixed** | `J3.1–D2.1–J1.6` is now 1.5 mm / 0.8 mm `F.Cu` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L666-L669)), but the tie from feed return to `B.Cu` plane is an accidental 1.47 mm neck + 3 small vias (Finding M3). |
| 4 | `LED2` on `N48` side of `R17` | **Fixed** | [gen.py](gen.py#L137) and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L72-L74) confirm `GND -> LED2 (A->K) -> LED2_K -> R17 -> N48`. |
| 5 | Silkscreen | **Partly fixed** | Vastly improved, but multiple text collisions, via hits, missing `J*`/`JP1`/`JP2` refs, and missing LED polarity remain (Findings M4, S4). |
| 6 | `J10` has `5V` next to `3V3` | **Fixed** | [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L160-L164) and [silkscreen-top.png](silkscreen-top.png): `5V, GND, 3V3, GND`. |
| 7 | 100 nF 5 mm footprint | **Fixed** | [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L26-L28), [L249-L251](LAYOUT-DIGEST.md#L249-L251), [L326-L328](LAYOUT-DIGEST.md#L326-L328): `C2, C3, C5` are `P2.50mm`; `C1` stays `P5.00mm`. |
| 8 | Decoupling & power trunks | **Fixed** | `C2, C3, C5` are 3.81 mm from VCC pins; `C4` is 7.62 mm from `A1.40`; `5V`/`3V3` are 0.8 mm ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L427-L485)). |
| 9 | Ground plane & stitching | **Partly fixed** | `B.Cu` is now a clean ground plane (2 pieces) with 92 vias ([copper-bottom.png](copper-bottom.png)), but `F.Cu` pour (49 pieces) caused 3 pads to lose thermal relief on `B.Cu` (Finding S1) and left un-stitched edge strips. |
| 10 | Receiver nodes `AP/AN/BP/BN` | **Partly fixed** | Lengths cut to 30–55 mm, top layer only, no crossings ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L539-L561)), but `RX1`/`RX0` still run 15–16.5 mm parallel to inverting inputs `AN`/`BN` (Finding S2). |
| 11 | 5.08 mm rows & `DE` detour | **Fixed** (note on `D`) | All resistor rows are 5.08 mm; `DE` runs between Pico rows ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L588-L607)). (`D` now takes a ~150 mm bottom-left detour instead; benign at 40 kb/s.) |
| 12 | `MKDS` vs `MKDSN` footprint | **Fixed** (via silkscreen) | Entry side printed at `J3` and `J4` ([silkscreen-top.png](silkscreen-top.png)); `MKDS` pin-1 arrow at `J4` collides with `[ ] A` (Finding M4). |
| 13 | Mounting holes | **Fixed** | 5.08 mm from edges, 3.3 mm copper keepout radius ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1061-L1065), [copper-bottom.png](copper-bottom.png)). |
| 14 | `J5` too close to `JP7`/`J1.3` | **Fixed** (cramped at `R14/15`) | 11.4 mm from `JP5`, 16.5 mm from `J5.4` to `J1.3` (note: [BENCH-PCB.md](BENCH-PCB.md#L241) overstates this as 19 mm). Now cramped against `R14`/`R15` (Finding S5). |
| C7 | Three-pin selectors `JP1`/`JP2` | **Fixed** (cramped) | [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L244-L247), [L274-L277](LAYOUT-DIGEST.md#L274-L277): `U1W1/W1/U4W1`, `U1W2/W2/U4W2`; `JP3/JP4` gone. Mechanically tight to `R22` (Finding S5). |

---

## 2. Prioritised Findings on Draft 2

### MUST FIX BEFORE ORDER

#### M1. Data pair net `W2` routes directly inside the `-48V ZONE` and right across `LED2`
- **Where:** `W2` on `F.Cu` at `(99.06, 67.31) -> (109.22, 67.31) -> (109.22, 68.58) -> (121.92, 68.58) -> (121.92, 35.56)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L827-L830), [L847](LAYOUT-DIGEST.md#L847); clearly visible crossing the white zone border above `LED2` in [top-render.png](top-render.png)). `KEEP` top edge is `y = 66.5` for `x >= 102.6`.
- **Why:**
  1. `KEEP` in [board.py](board.py#L250) only blocks zone fills (`SetDoNotAllowTracks(False)`), so the router routed `W2` up to **2.08 mm inside** the `-48V ZONE`.
  2. `W2` passes **1.44 mm** edge-to-edge from `LED2.1` (`LED2_K` at `104.14, 69.85`, pad 1.8 mm) and **right under the top edge of `LED2`'s 5.0 mm body** (`y = 67.35`). If `LED2` is ever open, unpopulated, or fitted backwards, `LED2_K` sits at `-48 V` (behind 22 kΩ). It also violates the basic safety boundary that **no logic/data copper enters the `-48V ZONE`** (on both Board A and Board B!).
  3. Because `KEEP` removes the `B.Cu` plane, `W2` runs ~21 mm with no ground reference beneath it.
- **Concrete change:** In [board.py](board.py), mark grid cells inside `KEEP` (at least the right-hand rectangle `x >= 102.6, y >= 66.5`) as `BLK` on both layers before `route()`, so only `MAN` tracks enter the `-48V ZONE`. Route `W2` north of `KEEP` (at `y <= 64.77`, e.g., alongside `W1` at `y = 63.5` / `64.77`).

#### M2. `N48` runs on the top layer directly across `J3`'s `+` (GND) wire-entry mouth, and `J3` has no strain relief
- **Where:** `N48` (`F.Cu`, 1.0 mm) `(114.30, 91.44) -> (114.30, 97.79) -> (91.44, 97.79) -> (91.44, 87.63)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L701-L703)); `J3.1` (`GND`) at `(109.22, 91.44)`, `J3.2` (`N48`) at `(114.30, 91.44)`, wire entry facing south (`y = 95.49` for MKDSN, `96.16` for MKDS).
- **Why:**
  1. `J3` pins (`+` left, `-48V` right) are swapped relative to `J1` pins (`3/-48V` left, `6/+` right), forcing `N48` to leave `J3.2` southward under the housing and run horizontally at `y = 97.79` (`y = 97.29..98.29`) **1.8 mm directly in front of `J3.1`'s `+` wire-entry opening**. Every insertion of a bare stripped `+` wire passes directly over live `-48 V` top-layer copper separated only by soldermask.
  2. `N48` also runs 3.3 mm from the bottom board edge under `J1` where fingers grip the board to unplug the modular cord.
  3. Without strain-relief holes at `J3`, tugging the feed wires (or bumping them while plugging/unplugging `J1` right next to `J3`) stresses the `-48 V` screw joint — a loose `-48 V` wire exiting the bottom edge sits ~35 mm from `J4` (audio) and `H4`.
- **Concrete change:**
  - **Best:** Rotate `J3` 90° onto the **right edge** (e.g., `x ≈ 121`, wire entry facing right edge `x = 127`, lower pin = `-48V`, upper pin = `+`), or **swap `J3` pin order** (`J3.1` left = `-48V`, `J3.2` right = `+`, flipping `D2` so anode is left/bottom and cathode is right/top). Either way, `N48` goes directly left from the `-48V` pin toward `J1.3` and **never crosses in front of the `+` wire entry**.
  - Add **two 3.5–4.0 mm unplated cable-tie strain-relief holes** beside `J3` (in copper-free space inside `KEEP`, clear of `N48` by ≥3 mm) so the twisted feed pair is zip-tied to the PCB before entering `J3`.

#### M3. Feed-corner `GND` (`J3.1`, `D2.1`, `J1.6`, `LED2.2`) ties to the `B.Cu` ground plane only through an accidental 1.47 mm `F.Cu` pour neck choked by `A8` and three 0.4 mm stitching vias
- **Where:** Top pour patch `x ≈ 91..102.6, y ≈ 69.2..83.0` in [copper-top.png](copper-top.png); `A8` `F.Cu` `(91.44, 78.74) -> (100.33, 78.74)` with vias at both ends ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L537), [L1039-L1040](LAYOUT-DIGEST.md#L1039-L1040)); stitching vias `(96.52, 76.20)`, `(101.60, 76.20)`, `(96.52, 71.12)` ([L944-L962](LAYOUT-DIGEST.md#L944-L962)).
- **Why:**
  - Inside `KEEP`, `J1.6`, `D2.1`, `J3.1`, and `LED2.2` have zero `B.Cu` copper. Their 1.5 mm `F.Cu` track enters the `F.Cu` pour at `(102.6, 81.28)`.
  - Immediately north, `A8` (`y = 78.74`) plus `W2` (`x = 90.17`) cut that pour patch almost completely in half, leaving only a **~1.47 mm neck** between `A8`'s via `(100.33, 78.74)` and `KEEP` (`x = 102.6`). Zero vias exist south of `A8`.
  - Thus 100% of logic/AD3/Board-B-`J5`/signal-return ground current between `J1.6`/`J3.1` and the `B.Cu` plane funnels through that accidental 1.47 mm neck and three 0.4 mm drill stitching vias. Worse, a 1 mm shift of `A8` on any future script rerun would silently sever feed ground from logic ground.
- **Concrete change:** Add an explicit `GND` bus/via cluster (4–6 vias, 0.5–0.6 mm drill / 1.0–1.2 mm pad) directly on the `1.5 mm` `GND` feed-return track immediately outside `KEEP` (e.g., at `y = 80..81.28, x = 95..101`, nudging `A7`/`A5` `B.Cu` hops 1–2 grid steps away or keeping `A8` north of `y = 76` so `B.Cu` plane reaches `(95..101, 80)` directly).

#### M4. Silkscreen collisions and missing reference designators (including all Board B connectors)
- **Where:** Verified directly in [silkscreen-top.png](silkscreen-top.png), [top-render.png](top-render.png), and [board.py](board.py#L268-L310):
  1. `TERM 300R` (`75.18, 65.79`) collides with `J5`'s `W1` (`83.59, 65.17`) -> reads `TERM 300RW1`.
  2. Footprint ref `JP7` (not hidden in `board.py` L310) prints directly over `JP6`'s `S1: on, no set` (`75.18, 79.50`).
  3. `JACK  3 = -48V  6 = +` (`86.87, 80.01`) crosses the `-48V ZONE` line (`x = 102.6`) and crowds `D2`'s `K`.
  4. `J4`'s `MKDS` pin-1 triangle (`58.42, 99.31`) collides with `[ ] A` (`59.69, 99.82`).
  5. `U4 HVD1785` (`51.82, 45.97`) and `U2 LM393` (`102.62, 23.88`) touch `C5` and `C3` outlines; `FEED: wire entry this side` (`101.5, 98.9`) touches `J1`'s right outline; `22k+LED2 on 3-6, not rung 4c` (`y = 65.66`) sits directly on the `-48V ZONE` line (`y = 66.5`).
  6. **All connector refs (`J1, J3, J4, J5, J6, J7, J8, J9, J10, J11, J12`) and `JP1, JP2, LED2` are hidden**, so Board B's BOM ("only J1, J3, D2, LED2, R17, J4, J5") cannot be matched by reference designator on the PCB.
  7. **`LED1` and `LED2` have no polarity mark outside the 5 mm circle** (the flat on the silkscreen circle is hidden once the LED is seated flush).
  8. **`J7` pins 2 and 6 (unconnected VSYS/ADC_VREF) are blank** instead of `NC`; `J12`/`J7` lack pin numbers (`1..20`, `40..21`).
- **Concrete change:**
  - Move `J5` right/down or shorten `TERM 300R` / put `J5` labels on the right side (after shifting `R14/R15` or `J5`) so `TERM 300R` clears `W1`.
  - Hide footprint refs `JP5/JP6/JP7` and emit clean aligned labels `JP5 TERM 300R`, `JP6 DUMMY 300R`, `JP7 C1 2n2` with zero overlap.
  - Shift `JACK 3=-48V 6=+` left to `x ≈ 84.5` (or two short lines) inside `x < 102`; shift `[ ] A   [ ] B (jack only)` right or shift `J4` up 1 mm; print `J5 WIRE`, `J9 RX`, `J8 LOGIC`, `J10 SUPPLY`, `J11 AUDIO`, `J6 UART`, `J3 FEED`, `J4 AUDIO`, `J1`, `JP1`, `JP2`, `J12 (1-20)`, `J7 (40-21)`, `NC` on `J7.2`/`J7.6`, `6/+` & `3/-48V` at `J3`, and `+`/`K` outside `LED1`/`LED2` bodies.

---

### SHOULD FIX

#### S1. Drop the 49-piece `F.Cu` ground pour (and remove the `ZONE_CONNECTION_FULL` hack on `A1.38`, `C4.2`, `J9.5`)
- **Where:** [board.py](board.py#L246-L258), [L353-L364](board.py#L353-L364); `A1.38` `(30.48, 17.78)`, `C4.2` `(35.02, 7.62)`, `J9.5` `(100.33, 52.07)` in [copper-bottom.png](copper-bottom.png); `F.Cu` edge strips at `x < 2` and `x > 125` in [copper-top.png](copper-top.png).
- **Why:**
  - `B.Cu` is already a clean, nearly unbroken ground plane (2 pieces). Chopping `F.Cu` into 49 ground fragments adds almost no electrical benefit at 40 kb/s while causing three real downsides:
    1. KiCad flags `starved_thermal` on `F.Cu` for `A1.38`, `C4.2`, `J9.5`, and `board.py` responds with `p.SetLocalZoneConnection(ZONE_CONNECTION_FULL)`, which **removes thermal relief on `B.Cu` too** — making a 20-pin socket pin (`A1.38`), an electrolytic cap (`C4.2`), and a header pin (`J9.5`) hard to hand-solder without melting plastic or making cold joints.
    2. It creates long un-stitched edge copper strips outside `5V` (`x = 0..2`, 65 mm) and outside `3V3` (`x = 125..127`, 45 mm).
    3. Many of the 92 grid stitching vias punch directly through top silkscreen text (`R8`, `R7`, `R9`, `R25`, `R20`, `S1: caps at U1`, `C1 2n2`, `SW2`, `S1: on`, seen in [top-render.png](top-render.png)).
  - Note also a minor doc mismatch: [BENCH-PCB.md](BENCH-PCB.md#L229) says "51 pieces" (printed before the starved-thermal re-fill), while [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1060) has 49 pieces; [board.py](board.py#L207) comments "10.16 mm lattice" while code uses 5.08 mm (`step=4`).
- **Concrete change:** Pour `GND` on **`B.Cu` only**, remove the `starved_thermal -> ZONE_CONNECTION_FULL` override (every GND pad gets clean 4-spoke thermal relief on `B.Cu`), remove the 92 blind grid vias, and place explicit `GND` vias only where needed (the 4–6 vias tying the feed return at M3, plus optional return vias near `U1`/`U2`/`U4` if any `F.Cu` GND track is used).

#### S2. Negative-feedback crosstalk from `RX1`/`RX0` into inverting inputs `AN`/`BN`, plus `UART_TX` alongside `RX1`
- **Where:**
  - `RX1` (`x = 88.90, y = 11.43..53.34`) parallel to `AN` (`x = 91.44, y = 12.70..29.21`): **16.5 mm at 2.54 mm pitch** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L541), [L749](LAYOUT-DIGEST.md#L749)).
  - `RX0` (`x = 111.76, y = 13.97..55.88`) parallel to `BN` (`x = 109.22, y = 15.24..30.48`): **15.2 mm at 2.54 mm pitch** ([L554](LAYOUT-DIGEST.md#L554), [L728](LAYOUT-DIGEST.md#L728)).
  - `UART_TX` (`x = 3.81, y = 24.13..67.31`) parallel to `RX1` (`x = 5.08, y = 25.40..64.77`): **39.4 mm at 1.27 mm pitch** ([L745](LAYOUT-DIGEST.md#L745), [L800](LAYOUT-DIGEST.md#L800)).
  - (Also `EN0#` || `RX0` for 24 mm at 1.27 mm under Pico, and `AN`/`BP`/`BN` at 1.27 mm pitch for 9–13 mm above `J9` — both benign: `EN0#` only toggles during TX, and `BP`/`BN` is just ~0.4 pF differential loading.)
- **Why:**
  - `AN` and `BN` are the **inverting (`-`) inputs** of `U2a` and `U2b` (~39 kΩ node impedance), and comparator pin-level hysteresis is only ~63 mV (0.11 V on wire × 0.576 divider). Fast LM393 open-collector falling edges (~100–300 ns (from memory)) coupling ~0.25 pF (from memory) from `RX1` -> `AN` and `RX0` -> `BN` (especially if the `F.Cu` pour is dropped per S1!) create a ~60–80 mV negative-feedback kick that opposes hysteresis and can cause falling-edge chatter/oscillation.
  - `UART_TX` (debug console, 3.3 V, ~4 ns edge (from memory)) toggles **asynchronously during RX**; 39 mm at 1.27 mm pitch (~1.7 pF (from memory)) injects ~0.35–0.45 V glitches onto high-Z `RX1` (4.7 kΩ pull-up) and shows up as noise on AD3 captures.
- **Concrete change:**
  - Route `RX1` out of `U2.1` `(96.52, 26.67)` upward/left **outside** `R20..R29` (`x <= 78.74`) or directly down the bottom side (`R24`/`R40` moved near `U2.1`!) so `RX1` never parallels `AN`; mirror for `RX0` outside `R30..R39` (`x >= 121.92`) so `RX0` never parallels `BN`.
  - Route `RX1` straight right from `A1.6` `(12.70, 25.40)` between the Pico rows (instead of looping left of `J12` next to `UART_TX`).

#### S3. Add a 3rd "park" pin to `JP6` (`DUMMY 300R — OFF WITH A SET`)
- **Where:** `JP6` at `(73.66, 74.93..77.47)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L322-L324)).
- **Why:** `JP6` MUST be removed whenever a real 40-year-old telephone set is connected (leaving it on cuts pair impedance in half to 150 Ω). With a 2-pin header, the removed cap either gets lost or hangs loosely on one pin where a bump re-engages it.
- **Concrete change:** Make `JP6` a `1x03` header (`DM_J`, `W2`, `NC`), labeled `ON (no set)` / `OFF (park)` on silkscreen. Zero extra BOM line (uses the same 1×40 breakaway strip).

#### S4. Verify `U2`'s `3V3` threshold reference decoupling & clean up board-edge power runs
- **Where:** `3V3` along right edge `x = 124.46, y = 20.32..60.96` (40.6 mm, 2.14 mm from board edge); `5V` along left edge `x = 2.54, y = 10.16..74.93` (64.8 mm, 2.14 mm from board edge) and down `x = 114.30` through `U2b` resistors ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L437), [L468-L469](LAYOUT-DIGEST.md#L468-L469)). Note [BENCH-PCB.md](BENCH-PCB.md#L255) says `5V` runs up the right edge — in draft 2 it is actually `3V3` on the right edge and `5V` on the left edge.
- **Why:** Total `5V` and `3V3` lengths (>300 mm each at 0.8 mm) are electrically fine at <50 mA DC (~0.09 Ω per 150 mm branch), and 2.14 mm edge clearance passes fab rules, **but** `3V3` is the precision comparator threshold reference (`R27`, `R37`) sharing a ~150 mm run with switching pull-ups (`R1/R2`, `R40/R41`) with no local 100 nF cap near `U2`, and both supply rails are exposed along the board's outer edges.
- **Concrete change:** Pull `5V` (`x = 2.54`) and `3V3` (`x = 124.46`) inward by ≥1–2 grid steps if routing allows; optionally add one 100 nF cap on `3V3` near `R27`/`R37` (not mandatory, nice hygiene).

#### S5. Bench ergonomics: cramped `JP1`/`JP2` vs `R22` socket and cramped `J5` vs `R14`/`R15` sockets
- **Where:**
  - `JP2` at `x = 77.47` vs `R21`/`R22` (socketed!) pads at `x = 81.28`: **3.81 mm center-to-center = 1.27 mm gap** between jumper cap and Mill-Max socket strip ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L274-L277), [L6-L8](LAYOUT-DIGEST.md#L6-L8)).
  - `J5` ("WIRE") at `x = 85.09` vs `R14`/`R15` (socketed!) pads at `x = 90.17`: **5.08 mm center-to-center = 2.54 mm gap** ([L146-L150](LAYOUT-DIGEST.md#L146-L150), [L102-L104](LAYOUT-DIGEST.md#L102-L104), [L401-L403](LAYOUT-DIGEST.md#L401-L403)).
  - Note on `JP1`/`JP2` 3.81 mm spacing: it **does** prevent putting a 2.54 mm jumper cap sideways across `W1`–`W2` (good!), and putting one cap on `U1` and one on `U4` is **non-destructive** (worst case ~8 mA if both drivers enabled), just confusing on the bench.
- **Why:** Changing driver selection on `JP1`/`JP2` requires tweezers because fingertips cannot fit in the 1.27 mm gap next to `R22`'s elevated socket; clipping x10 scope probe hooks onto `J5` crowds right into elevated `R14`/`R15` and `JP5`.
- **Concrete change:** Shift `JP1`/`JP2` left/down into the open space around `x = 72..76, y = 48..56` (below `R6` and left of `R23`/`R24`, or shift `U2`+resistors 1 unit right if board width allows) so `JP1`/`JP2` have ≥5 mm clear around them; move `R14`/`R15` 2–3 mm right (or above `J5`) so `J5` has clean probe access on both sides.

---

### OPTIONAL

#### O1. `W1`/`W2` long trees (~210 mm each) and un-paired routing
- **Where:** `W1` and `W2` across `x = 58..122, y = 28..88` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L807-L848)).
- **Why:** Electrically benign at 40 kb/s (~0.26 Ω, ~1.4 ns delay, ~15 pF per wire vs 2.2 nF `C1`, source-damped by 150–180 Ω `Ru/Rd/Ra/Rbb`), so **do not block the order** on length alone once `W2` is pulled out of `KEEP` (M1).
- **Concrete change:** None required beyond M1.

#### O2. `C2`/`C3`/`C5` mechanical clearance to DIP sockets & `C4` clearance to `J7.1`
- **Where:** `C2` `(53.34, 6.35)` to `U1.20` `(53.34, 10.16)`, `C5` `(53.34, 44.45)` to `U4.8` `(53.34, 48.26)`, `C3` `(104.14, 22.86)` to `U2.8` `(104.14, 26.67)` (all 3.81 mm center-to-center); `C4` `(34.02, 7.62)` to `J7.1` `(35.56, 12.70)`.
- **Why:** With a 2.54 mm DIP-socket end overhang (~1.27 mm past pin 1) and a KEMET C320 ceramic body (~3.18 mm max thickness (from memory) -> 1.59 mm half-thickness), clearance is ~0.95 mm — fits, but tight. `C4` clears `J7.1` plastic housing by ~1.23 mm.
- **Concrete change:** Verify on the planned 1:1 paper printout with actual sockets and caps; nudge `C2`/`C3`/`C5` up by 1.27 mm (to 5.08 mm from VCC) if the caps lean against the sockets.

#### O3. Dedicated ground clip posts, 10 kΩ series resistors at `J9`, and `D` detour cleanup
- **Where:** `J9` (`100.33, 41.91..52.07`), `D` (`150 mm` bottom-left loop around `SW2`/`LED1`), bench clip points near `J5`/`J11`.
- **Why:** Purely convenience/polish; `40k nodes: x10 probe` warning at `J9` is already printed, every header has a `GND` pin, and `D` at 40 kb/s doesn't care about 150 mm.
- **Concrete change:** Optional; add 2 spare 1×1 or 1×2 `GND` pins near `J5` and `J11` only if convenient during the M1–M4 edit.

#### O4. Minor schematic text overlaps & `J1` plug latch clearance
- **Where:** [schematic.png](schematic.png) (`U1`/`U4` value over pin 20/8 `5V`, `JP1`/`JP2` over `R5`/`R6`, `C3`/`C5` over `5V`, `J7`/`J9` crowded); `J1` (`Amphenol 54602-908LF`).
- **Why:** Does not affect the PCB; for `J1`, use ≥12–15 mm M3 standoffs so fingers can easily reach the modular plug latch if it sits underneath.

---

## 3. Feed-Corner Single-Fault Analysis & Return-Current Summary

### Single faults in draft 2's feed corner
| Single fault | What happens in draft 2 | Safe? |
|---|---|---|
| **1. `J3` wires swapped** (`+` on `N48`, `-48V` on `GND`) | `D2` (1N4007) forward-biases directly across `J3` via 1.5 mm / 1.0 mm top copper, clamping `J1.3` to **+0.7–1.0 V** (protecting the set). TB1 `U3`/Korad/`F1` limits current (`D2` handles 1 A cont / 30 A surge (from memory)); `LED2` sees ~0.8 V reverse (safe, dark); board logic safe (supply floats). | **Yes** (fixed from draft 1). |
| **2. `-48 V` wire loose at `J3`** | If simply open: board `LED2` goes dark (bleeding set cap via 22 kΩ) while TB1 `LED2` stays lit -> lamp mismatch catches it. **Hazard:** no strain relief at `J3`, and a fallen live wire exits the bottom edge ~35 mm from `J4` (audio) and across `J3.1`. | **No without M2** (add strain relief). |
| **3. Return (`+`) open at `J3.1`** | With floating supply (per [CIRCUIT.md](CIRCUIT.md#L86-L95) isolation checks): no DC return path, board `LED2` dark, TB1 `LED2` lit -> mismatch flags fault, set unpowered. | **Yes** (assuming floating supply). |
| **4. Return open at `J1.6`** (cold joint, bent jack pin, or broken 0.8 mm stub) | **Subtle hazard:** `LED2` stays **lit** (sits on `J3` side, looks normal), while set sees `-48 V` on pin 3 and open pin 6. Set return current tries to exit via `W1`/`W2` (or audio pins) into board `GND`: `U2` (68 kΩ) and `U4` (±70 V) survive, **but `U1` (`74ACT244`, 150–180 Ω series) can have its ESD diodes over-driven (~20–50 mA abs max (from memory)), risking `U1` failure and dragging `W1`/`W2` negative toward `-48 V` on `J5`/AD3.** Inherent to modular-jack pin 6; keep the 0.8 mm stub stout and verify `J1.6` continuity/solder joint before power. | **Inherent jack risk** (0.8 mm stub is stout; inspect joint). |
| **5. Solder bridge at `J1`** | Nearest neighbors to `J1.3` (`N48`) are `J1.1` (`W1`, 1.04 mm), `J1.5` (`A5`, 1.04 mm), `J1.2` (`W2`, 1.34 mm), `J1.4` (`A4`, 1.34 mm). Bridge to `W1`/`W2` puts `-48 V` straight onto `U1` (risking `5V`/Pico/laptop via latch-up) and `J5`/AD3; bridge to `A4`/`A5` puts `-48 V` on `J4`/`J11`/AD3. **Good news in draft 2:** `N48` has zero `B.Cu` tracks (only the bare pad on the solder side), minimizing bridging risk during hand-soldering; mandatory bare- and soldered-board meter check remains the gate. | **Mitigated on `B.Cu`**, gate with meter check. |
| **6. Stray `+` wire strand at `J3.1` (new in draft 2)** | Bare `+` wire enters directly over the `F.Cu` `N48` track at `y = 97.79` (1.8 mm in front of `J3.1`), separated only by soldermask. | **No — fix via M2.** |

### Ground return paths & pad copper check
- **Set DC feed + `D2` clamp current:** Flows strictly `J3.1 -> 1.5 mm F.Cu -> D2.1 -> 0.8 mm F.Cu -> J1.6`. Does **not** traverse the logic `B.Cu` plane or stitching vias — good isolation!
- **Logic/AD3/driver/Board-B-`J5` ground reference to `J1.6`/`J3.1`:** Funnels through the accidental 1.47 mm `F.Cu` neck past `A8`'s via `(100.33, 78.74)` and three 0.4 mm stitching vias — **fix via M3**.
- **Driver (`U1`, `U4`) switching & decoupling returns:** Flow cleanly through `C2`/`C5` thermal spokes into the solid `B.Cu` ground plane to `U1.10`/`U4.5`; `W1`/`W2` returns run directly under the `F.Cu` tracks on `B.Cu` (except `W2`'s 21 mm excursion inside `KEEP`, fixed by M1).
- **Thin/weak ground pads:** `A1.23` `(30.48, 55.88)` is boxed in by the Pico antenna keepout and `GP17`/`GP18` on `B.Cu`, connecting only rightward toward `J7.18` (acceptable since `A1` has 6 other well-connected GND pads). All other `B.Cu` GND pads have 3–4 spokes except `A1.38`, `C4.2`, `J9.5` which are over-connected (solid, fixed by S1).

---

## 4. Board B Assessment (`J1`, `J3`, `D2`, `LED2` + `R17`, `J4`, `J5` only)

- **Electrical connectivity:** `J5.2`/`J5.4` (`GND`) connect to `J1.6`/`J3.1` via the bare board's `B.Cu` plane + the 3 stitching vias (works with no extra parts, strengthened by M3). `W1`/`W2` have ~15 pF of unpopulated-trace capacitance across the bare board (negligible for rungs 4–6b).
- **Unsafe / misleading in draft 2:**
  1. **`W2` enters the `-48V ZONE` right under `LED2`** (M1) — `LED2` *is* populated on Board B!
  2. **`N48` passes across `J3.1`'s wire entry & `J3` lacks strain relief** (M2) — worse on lightweight, mostly-empty Board B, which tugs easily on the bench.
  3. **None of `J1`, `J3`, `J4`, `J5` (or `LED2` beside the part) shows its reference designator** on the silkscreen (M4), making BOM-driven assembly of Board B error-prone, and `J4`'s arrow hits `[ ] A` next to `[ ] B (jack only)`.
  4. **Good:** `22k+LED2 on 3-6, not rung 4c` is prominently printed right above `LED2`, directly preventing the rung-4c measurement error.

---

## 5. Verdict on "Not Done in Draft 2" ([BENCH-PCB.md](BENCH-PCB.md#L251-L255))

| Item | Verdict | Reason |
|---|---|---|
| **Strain-relief holes at `J3`** | **Insist before order** | Direct `-48 V` wire-pullout safety on both Board A and lightweight Board B; trivial 2-hole addition (M2). |
| **Parking pin for `JP6`** | **Should include before order** | Prevents accidentally leaving dummy 300 Ω on with a real set or losing the cap; 1 extra pin from existing strip (S3). |
| **10 kΩ in series to `J9`** | **Fine to leave** | `40k nodes: x10 probe` is clearly printed and 68 kΩ already prevents hardware damage; only needed if you want to hang 1x AD3 flywires on `J9` while receiving. |
| **Ground posts for clips** | **Fine to leave** | Every header already has ≥1 `GND` pin (`J5`/`J10` have 2). Nice convenience if space is free, not order-blocking. |
| **Second ground pin on `J11`** | **Fine to leave** | `J11.5` already provides `GND`; audio checks use `T1` on `J4` or AD3 minus leads tied together to pin 6. |
| **Capacitor footprint across `SW2`** | **Fine to leave** | Manual reset button on RP2350 `RUN` (internal ~50 kΩ pull-up (from memory)) does not care about switch bounce. |
| **Unpopulated protection footprints on pair** | **Fine to leave out (agree)** | Respects [CIRCUIT.md](CIRCUIT.md#L105-L106) rule 6; unpopulated clamp pads only clutter the pair and invite accidental stuffing. |
| **`5V` track to bias resistors** (and right-edge `3V3`) | **Fine to leave** | 120 kΩ bias resistors draw ~22 µA; 0.8 mm track over solid `B.Cu` plane is completely benign (fix the `BENCH-PCB.md` description noting `3V3` is on the right edge, `5V` on the left). |

---

## 6. Would I Order Draft 2 As-Is?

**No.** Draft 2 is close — the `B.Cu` ground plane, decoupling, `LED2` ordering, `J10` pinout, and 3-pin driver selectors solved the bulk of draft 1's problems — **but** M1 (`W2` inside the `-48V ZONE`), M2 (`N48` across `J3`'s `+` wire entry + no `J3` strain relief), M3 (fragile feed-to-plane ground tie), and M4 (overlapping silkscreen + missing Board B refs) are fast script fixes that should not be shipped to fab.

### Shortest list of changes to say **Yes**
1. **Block non-feed tracks inside `KEEP`** in [board.py](board.py) so `W2` routes north of `y = 66.5` (never entering `-48V ZONE` or touching `LED2`). *(M1)*
2. **Eliminate `N48` crossing `J3.1`'s wire entry + add `J3` strain relief:** swap `J3` pins (`-48V` left, `+` right, flipping `D2`) or rotate `J3` 90° onto the right edge, and add two 3.5–4 mm cable-tie holes at `J3`. *(M2)*
3. **Drop the 49-piece `F.Cu` pour & `ZONE_CONNECTION_FULL` override, and add 4–6 explicit `GND` vias** directly on the wide `GND` feed-return track just outside `KEEP` into the `B.Cu` plane. *(M3 + S1)*
4. **Fix silkscreen collisions and restore missing labels:** resolve `TERM 300RW1`, `JP7` over `S1: on, no set`, `JACK 3=-48V 6=+` crossing the zone line, `J4` arrow over `[ ] A`, `U2`/`U4` touching `C3`/`C5`; restore `J1..J12`, `JP1`, `JP2` refs, add `+`/`K` outside `LED1`/`LED2`, and mark `NC` on `J7.2`/`J7.6`. *(M4)*
5. *(Recommended in the same edit — ~10 minutes total):* route `RX1`/`RX0` away from `AN`/`BN` and `RX1` away from `UART_TX` *(S2)*, add a 3rd park pin to `JP6` *(S3)*, and give `JP1`/`JP2` and `J5` ≥5 mm clearance from socketed `R22`/`R14`/`R15` *(S5)*.

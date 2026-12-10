# 2026-12-10a: bench port board, draft 1: two outside reviews and a rule-list check

Session on sagitta, no bench work, nothing ordered. The reviews changed no project file; the fixes that followed are in section 1b. Draft 1 of
the board (`pcb/bench-port/`, commit f4d5e89) was reviewed three ways:

1. **Mechanical review by a fresh agent** (Claude, no part in the layout): the board file
   parsed with its own scripts (no KiCad on sagitta), compared with manufacturer drawings
   fetched for the purpose, net list rebuilt from the copper, gerbers compared with the
   board file.
2. **Design review by Gemini 4 Neon (High)** through the `agy` CLI (`--model
   gemini-4-neon-high --mode plan`; the CLI log names the model for every call). Unlike
   2026-12-09 it had file access, but only to a scratch copy holding the board and
   schematic files, the three scripts, pictures, `BENCH-PCB.md` (host name removed),
   `BENCH-V2.md` section 4 and a generated text digest of the layout. Its first run gave
   no output (it tried to run a script; headless mode refuses commands); the second run,
   told to read files only, is the reply below. Its datasheet figures are from its memory
   where it says so.
3. **The 21 rules** of "21 Hardware Design Rules You Should NEVER Break" (Predictable
   Designs, 2026-12-02; Hacker News item 50753954), checked by hand.

Verdict: **draft 1 is not ordered as it is.** Nothing found puts -48 V on a wrong pin, and
the copper matches `BENCH-PCB.md` section 3 pin for pin, but the feed corner breaks the
document's own rules and several cheap fixes are worth one more run of the scripts.

## 1. Merged findings

Source: A = agent, N = Neon, R = rule list. "Both" findings were found independently.

### Fix before an order

| # | Finding | Source | Change |
|---|---|---|---|
| 1 | Ground pour 0.40 mm from J1 pin 3 (`N48`) on both layers, 1.64 mm from LED2 pad 1. The keep-out's top edge (y = 87.03) is above the jack's front pin row only. The script's clearance check measures `N48` tracks, not pads or pours, so the figures in `BENCH-PCB.md` section 5 (1.39 / 1.54 / 1.84 / 2.1 mm) are true only for tracks | A, N | keep-out over the whole jack pin field and past LED2; checker measures pads and pours |
| 2 | `N48` is not top layer only: 39.4 mm of it is on the bottom, from J1 pin 3 under the jack to J3, crossed by A5 and A7 on top. `route()` only forbids vias for `N48` | A, N | restrict `N48` to the top layer; route the audio nets away from it |
| 3 | The feed return J3.1 to D2.1 to J1.6 is a 0.3 mm track (no pour inside the keep-out), with thin ground spurs from D2.1 to J5 and from R17 to R39. If it opens, the clamp is gone (swapped wires) or the set's current returns through the pair | N; track checked in the file | J3.1 to D2 to J1.6 and J3.2 to D2 to J1.3 as wide tracks (1.2 to 2 mm), D2 directly across them |
| 4 | LED2 sits on the `N48` side of R17, so both LED pins (0.74 mm apart) are near -48 V | N; A confirms the order | GND, LED2, R17, `N48`: the LED then sits near 0 V and R17's body gives the distance |
| 5 | Silkscreen: no jumper defaults, no W1/W2 on JP1 to JP4, no pin names on J6, J8, J9, J11, J12, J7, ambiguous strings at J5 and J10, resistor names under the bodies and without their function names, H1/H2 text off the board, no warning at JP6 or LED2 | A, N | as `BENCH-PCB.md` section 4 promises, plus "off with set" at JP6, "-48V live" at LED2, chip names at the three sockets |
| 6 | J10 has 5V next to 3V3; a slipped probe puts 5 V on the Pico's 3V3 rail | N | order 5V, GND, 3V3, GND |
| 7 | The 100 nF footprint (C2, C3, C5) has 5.0 mm pitch; the capacitor on the order list (KEMET C320C104K5R5TA) has 2.54 mm | A | 2.54 mm footprint, or a 5 mm part |

### Should fix in the same run

| # | Finding | Source | Change |
|---|---|---|---|
| 8 | Decoupling: C2 is 31.75 mm of 0.3 mm track from U1 pin 20 and 17.7 mm from pin 10; C5 goes 22 mm round U4; C4 (10 uF) is at the end of about 175 mm of 5V track; U2's supply hangs off U1's | N | capacitors beside their supply pins, C4 beside Pico pin 40, 5V and 3V3 as 0.8 to 1 mm trunks |
| 9 | Ground: 16 pour pieces on the bottom and 4 on top, 38 vias on the board, about 6 of them ground and none placed as stitching. A found every piece joined to GND (no floating copper), so this is about return paths, not islands. Rules 7 and 17 of the list say the same | N, R; A for the count | bottom layer mostly ground with short jumpers, stitching vias at chip grounds, capacitors and header grounds |
| 10 | Receiver nodes AP, AN, BP, BN are 55 to 95 mm long, cross and run beside RX0/RX1, and go unbuffered to J9 | N | U2 in the middle of its resistors, J9 beside it; 10 kohm in series to J9 is optional |
| 11 | Socketed resistor rows are 3.81 mm apart; DE takes a 115 mm detour along the left edge | N | 5.08 mm rows for the 12 socketed parts; let tracks run between the Pico's rows |
| 12 | Screw-terminal footprint is the MKDS family; parts 1729128 / 1729144 are MKDSN (body 8.1 mm, pin row centred). Holes and pitch fit; the outline is wrong and the footprint no longer fixes the entry side | A | MKDSN footprint, or mark the entry side on the silkscreen |
| 13 | Mounting holes: pour 0.25 mm from the hole edge, 2.2 mm of board to the edge; metal standoffs sit on masked ground copper | A, N | copper keep-out round each hole, holes a little further in, nylon standoffs |
| 14 | J5 sits 5 mm from JP7 and about 14 mm from J1 pin 3 | N | move J5 clear |

### The owner's call

- C3 to C6: Neon agrees with all four; C3 with a clearer JP6 label.
- Two three-pin selectors in place of JP1 to JP4, so both drivers cannot be on the pair at once (N).
- A single star point for the feed return at J1.6 (N) against rule 14 of the list (do not
  star-ground). Suggested here: the wide feed-return track of finding 3, logic ground kept
  as one plane.
- Board size: Neon would keep about 125 x 100 mm, or drop J12/J7 for a spare-pin header and
  fit 100 x 100 mm comfortably.
- Unpopulated protection footprints on the pair (rule 13; a comment in the thread, as
  summarised by the fetch tool). Rule 6 of `BENCH-V2.md` 4.4 forbids clamps on this bench.
- Strain-relief holes at J3, a second ground on J11, ground posts for clips, a capacitor
  footprint across SW2, 0.4 mm signal tracks (N).
- A watchdog in the firmware plan (rule 20).

### Checked and found right (A)

- Net list from the copper: 271 pads, 620 segments, 38 vias, 20 pour pieces; all 66 nets
  each in one piece, no two nets touching, every pad as `BENCH-PCB.md` section 3 says.
- J1 against FCI drawing C-BMJ-0102 rev H (a third-party copy): holes, pitch, rows, pegs
  and body match, and the footprint is not mirrored. The drawing numbers no contacts; the
  footprint follows the usual convention (from the agent's knowledge), so the meter check
  on the bare board stays the final gate.
- Pico 2 W: row spacing, pin 1, all 40 functions, J12/J7 one to one, USB to the top edge,
  no copper in the antenna keep-out (the antenna end is mid-board, not at an edge).
- U1, U2, U4 pin functions against TI's datasheets; SW2 neither shorted nor open; D2, LED
  and C4 polarity; hole sizes for the pins.
- Fab limits: tracks 0.3 and 0.5 mm, smallest gap 0.27 mm, smallest drill 0.4 mm, all
  inside common low-cost limits. Gerbers identical to the board file (309 plated and 6
  unplated holes, closed 127.0 x 101.6 mm outline).

### Not checked by anyone

KiCad's own rule check and the 3D view (no KiCad on sagitta); part heights; stock and
lifecycle of the section 6 parts (distributor pages refused the fetch; snippets disagree
on whether 54602-908LF is active); schematic against board (board was checked against the
document only).

## 1b. What was done with the findings (same day, on sagitta)

Chris: "fix all of those in the scripts". KiCad 10.0.8 was installed on sagitta for it
(`apt`, with the footprint and symbol libraries). `gen.py` and `board.py` were changed and
rerun; the result is draft 2 (`BENCH-PCB.md` section 5 has the figures).

| Finding | Done in draft 2 |
|---|---|
| 1 pour near `N48` | no pour in the whole feed corner; nearest pour over 3 mm; the script's check now measures `N48` pads, tracks and pours |
| 2 `N48` on the bottom | drawn by hand on the top layer only, 1.0 mm; nothing crosses it on either layer |
| 3 thin feed return | 1.5 mm from J3 past D2 to above jack pin 6, 0.8 mm into the pin |
| 4 LED2 at -48 V | order is now GND, LED2, R17, `N48` (C9) |
| 5 silkscreen | pin names at every header, defaults at the jumpers, part names beside the parts, chip names, warnings, zone outline on both sides |
| 6 J10 | 5V, GND, 3V3, GND (C8) |
| 7 100 nF footprint | 2.5 mm pitch |
| 8 decoupling | capacitors 3.8 mm from the supply pins, C4 at Pico pin 40, supplies 0.8 mm |
| 9 ground | bottom layer is the plane (2 pieces, longest foreign run 13 mm), 92 stitching vias |
| 10 receiver nodes | U2 between its resistors, J9 below it; 30 to 55 mm of copper per node, top layer only. No series resistors to J9 |
| 11 rows, DE detour | all resistor rows 5.08 mm apart; DE is 109 mm of track for four pads (Pico, U4, R9, J8) that need about 100 mm by the shortest right-angle path, so the detour is gone |
| 12 screw terminals | footprint unchanged (KiCad has no MKDSN); the entry side is printed |
| 13 mounting holes | 5 mm in, no copper within 3.3 mm |
| 14 J5 | 11 mm from the nearest jumper, 19 mm from jack pin 3 |
| driver selectors | JP1 and JP2 are three-pin selectors, JP3 and JP4 are gone (C7) |

Not done: the list in `BENCH-PCB.md` section 5 ("Not done in draft 2"). The owner's yes
to C3 to C6 and the question of protection footprints stay open.

Checks on draft 2: KiCad's design-rule check (no errors, nothing unconnected); the first
reviewer's connectivity and clearance scripts run again on the new file, after a change
to make them accept parts turned by 180 degrees (67 nets, each in one piece, none
touching; smallest gaps: track to pad 0.27 mm, pad to via 0.34 mm, track to track
0.47 mm). Draft 2 has not been reviewed by a second model or by a person.

## 2. Neon's reply as received

### Inspection Basis (What Was Checked Directly vs. Inferred)
- **Read directly from generated board/schematic data:** All footprint/pad coordinates, sizes, drills, track segments, vias, zone outlines/polygon counts, and board-level silkscreen text in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md); design spec and rules in [BENCH-PCB.md](BENCH-PCB.md) and [CIRCUIT.md](CIRCUIT.md); schematic netlist generation in [gen.py](gen.py); placement, routing rules, zone clearance (`0.4 mm`), min thickness (`0.25 mm`), keepout polygon, and the clearance-checker code in [board.py](board.py); header/setup block of [bench-port.kicad_pcb](bench-port.kicad_pcb#L1-L100).
- **Inspected visually from rendered pictures:** Copper pour fragmentation, GND pour encroachment into `J1` pin 3 and above `LED2`, silkscreen collisions, and `J1`/`J3`/`J4` outlines in [bench-port-board-1.png](bench-port-board-1.png), [bench-port-silk-1.png](bench-port-silk-1.png), and [bench-port-1.png](bench-port-1.png).
- **Inferred (not verified by parsing the 32k-line zone polygon dump):** Exact polygon vertex coordinates of the 16 `B.Cu` / 4 `F.Cu` pour fragments (presence and encroachment confirmed from [bench-port-board-1.png](bench-port-board-1.png), keepout coordinates, and `SetLocalClearance(0.4)` in [board.py](board.py#L173)); whether `J3`/`J4` wire-entry side matches the physical part (deferred to the footprint reviewer).

**Order verdict:** **Do not order draft 1.** Items 1–7 below are hard blockers.

---

## Prioritised Findings

### MUST FIX BEFORE ORDER

#### 1. `GND` pour encroaches to `0.40 mm` of `J1.3` (`N48`) and `1.64 mm` of `LED2.1` (`N48`)
- **Severity:** Must fix before order
- **What & where:** HV zone keepout ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1098)) ends at `y = 87.03` above `J1` and `y = 67.31` above `LED2`. `J1` pad 3 (`N48`, `(91.44, 87.63)`, `1.5×1.5 mm`) extends up to `y = 86.88` — **outside** the keepout. `LED2` pad 1 (`N48`, `(111.76, 69.85)`, `1.8×1.8 mm`) extends up to `y = 68.95` (`1.64 mm` from the pour).
- **Why:** Because the `GND` zone clearance is `0.4 mm` ([board.py](board.py#L173)), both `F.Cu` and `B.Cu` `GND` pours fill right down between `J1` pins 2 and 4 to **`0.40 mm`** from `-48 V` (visible in [bench-port-board-1.png](bench-port-board-1.png)). The clearance script in [board.py](board.py#L196-L215) missed this completely because it only checks `N48` *tracks* (not pads) and ignores *zones*. Likewise, actual pad-to-pad gaps on `J1.3` are `1.04 mm` to `J1.1` (`W1`) and `J1.5` (`A5`), `1.34 mm` to `J1.2` (`W2`) and `J1.4` (`A4`), and `0.74 mm` across `LED2` — not the `1.39/1.54/1.84 mm` reported. While dry FR4 does not arc at 48 V (IPC-2221B external coated is ~0.13 mm, uncoated ~0.6 mm at 31–50 V (from memory)), `0.40 mm` between an exposed hand-soldered `-48 V` pin and a grounded pour is a prime solder-bridge and slipped-probe target.
- **Concrete change:** Pull the `F.Cu` and `B.Cu` `GND` pour keepout clear of the entire `J1` pin field (e.g., up to `y = 81.5` across `x = 86..127`) and at least `3.0 mm` past the top of the HV components (e.g., `y = 64.0` across `x = 100..127`). Also update [board.py](board.py#L196-L215)'s checker to measure `N48` *pads* and *zones* as well as tracks.

#### 2. `N48` is routed on `B.Cu` (contradicting spec), crosses under audio nets `A5`/`A7`, and leaves `LED2` hot at `-48 V`
- **Severity:** Must fix before order
- **What & where:**
  - `N48` runs on **`B.Cu`** from `J1.3` `(91.44, 87.63)` down to `(91.44, 97.79)` and right to `J3.2` `(114.30, 91.44)` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L856-L861)), directly contradicting [BENCH-PCB.md](BENCH-PCB.md#L198) ("`N48` 0.5 mm on the top layer only"). [board.py](board.py#L100) seeds `tree` on both layers and only suppresses vias on `N48`, not `B.Cu` routing.
  - `A5` (`F.Cu`, `y = 91.44`) and `A7` (`F.Cu`, `y = 96.52`) cross directly over `N48` ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L531-L539)).
  - `R17` (22 kΩ) is wired on the `GND` side of `LED2` (`GND — R17 — LED2_A — LED2 — N48`, [gen.py](gen.py#L136)), placing both `LED2` pins (`0.74 mm` apart) at `-48 V` / `-46 V`.
- **Why:** A 35 mm `-48 V` trace on the solder side invites bench-surface shorts to stray wire clippings; crossing audio traces over `N48` is unnecessary risk; and with `R17` on the `GND` side, slipping a grounded probe onto `LED2` anode forward-biases and destroys `LED2` while exposing the probe to `-47 V` behind zero current limit.
- **Concrete change:**
  1. Swap `LED2` and `R17` in series: **`GND` → `LED2` (anode to cathode) → `LED2_K` → `R17` (22 kΩ) → `N48`**. Now `LED2` sits at `0 V` / `-1.8 V`, `N48` never reaches `LED2`'s close 2.54 mm pins, `R17`'s 10.16 mm body provides ~8 mm creepage, and any slip on `LED2` is limited to 2.2 mA.
  2. Route `A4/A5/A7/A8` upward/left from `J1` to `J4` (never below `J1`), and route `N48` **on `F.Cu` only** (restrict `tree` to layer 0 for `N48` in `board.py`), `1.2–1.5 mm` wide, straight down from `J1.3` and right to `J3.2` → `D2.2` → `R17`, crossing zero other nets on either layer.

#### 3. The 48 V feed return and `D2` clamp path is a single `0.3 mm` trace that also leaks into `J5`/`U2` ground
- **Severity:** Must fix before order
- **What & where:** `J3.1` (`GND`, `(109.22, 91.44)`) connects to `J1.6` (`(95.25, 85.09)`) and `D2.1` (`(104.14, 78.74)`) exclusively via a `0.3 mm` `F.Cu` trace ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L749-L751), [L823-L824](LAYOUT-DIGEST.md#L823-L824)), with a `0.3 mm` `B.Cu` spur from `D2.1` directly to `J5.4` (AD3 wire header GND, [L740-L743](LAYOUT-DIGEST.md#L740-L743)) and another from `R17.1` up into `R39` (`U2` receiver GND, [L752-L758](LAYOUT-DIGEST.md#L752-L758)).
- **Why:** Normal set current (~20–100 mA) is fine on 0.3 mm, **but** under a swapped-`J3` fault clamped by `D2` (1N4007, 1 A continuous / 30 A surge (from memory)) on path A (`48 V / 22 Ω = 2.2 A` peak until `F1` 160 mA T clears — a slow-blow fuse can pass >1 A briefly before opening (from memory)) or an accidental limiter bypass, a `0.3 mm` 1 oz trace (~0.7 A for 10 °C rise, fuses in the few-amp range (from memory)) risks lifting/opening before `F1` or `D2`. If `J3.1 → D2.1` opens, the set gets full reversed +48 V; if `J3.1 → J1.6` opens while `-48 V` stays live, the set's supply current tries to return through `W1`/`W2` (destroying `U1` and potentially the set). Also, `D2` currently sits on a stub off the feed path, and parallel `GND` paths send feed ripple past `J5` (AD3) and `U2`.
- **Concrete change:** Place `D2` directly across the `J3`-to-`J1` feed pair. Route **`J3.1` → `D2.1` → `J1.6`** as a **`1.5–2.0 mm`** dedicated trace (and `J3.2` → `D2.2` → `J1.3` as `1.2–1.5 mm` on `F.Cu`), and tie the main logic/scope `GND` plane to this feed return at a **single star-junction point right at `J1.6`** (removing the `D2.1 → J5` and `R17.1 → R39` backdoors).

#### 4. `U1` (`SN74ACT244N`) decoupling loop is ~60 mm and `C4` (10 µF bulk) is at the far tail of a 175 mm `0.3 mm` `5V` chain
- **Severity:** Must fix before order
- **What & where:**
  - `U1` pin 20 (`5V`, `(53.34, 10.16)`) to `C2` (`(58.42, 34.29)` / `(63.42, 34.29)`) takes `31.75 mm` of `0.3 mm` `5V` trace down past pins 11–13 ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L490-L492), [L514-L518](LAYOUT-DIGEST.md#L514-L518)), and `C2` GND is `17.7 mm` from `U1` pin 10 (`(45.72, 33.02)`).
  - `U2` pin 8 (`5V`, `(104.14, 7.62)`) hangs directly off `U1` pin 20 via a `50 mm`, `0.3 mm` trace ([L491](LAYOUT-DIGEST.md#L491)).
  - `C5` (`(45.72, 54.61)`) routes `~22 mm` around the left side of `U4` instead of sitting next to `U4` pins 8 and 5 (`(53.34, 43.18)` and `(53.34, 50.80)`).
  - `C4` (`10 µF`, `(25.40, 68.58)`) is fed from `A1` pin 40 (`(30.48, 12.70)`) only *after* `5V` snakes through `U1`, `U4`, down to `y = 88.90`, and `J10` — ~`175 mm` of `0.3 mm` trace ([L476-L518](LAYOUT-DIGEST.md#L476-L518)).
- **Why:** `SN74ACT244N` has ~1.5–2 ns edges and 24 mA rated outputs (from memory), with two outputs paralleled per rail. A ~60 nH decoupling loop (plus DIP socket inductance) yields ~1–1.5 V transient bounce on `5V`/GND, injecting noise straight down the shared `0.3 mm` `5V` line into `U2` (LM393 is prone to transition chatter when its supply bounces) and causing ground bounce on `EN1#`/`EN0#`. `C4` at the end of a 175 mm chain does nothing for `U1`/`U4`/Pico VBUS.
- **Concrete change:**
  - Place `C2` directly adjacent to `U1` pin 20 (`y ~ 7–10 mm`) with a short wide (`≥0.8 mm`) `5V` stub and immediate stitched GND via returning under `U1` to pin 10.
  - Place `C5` directly beside `U4` pins 8 and 5 (`x ~ 55–56 mm`, rotated 90° or right above pin 8).
  - Place `C3` immediately above `U2` (`y ~ 5 mm`, bridging toward pin 8 and pin 4).
  - Move `C4` right beside `A1` pin 40 (`(30.48, 12.70)`) / between `A1` and `U1`, and route `5V` (`A1.40 → C4 → U1 → U4 → U2`) and `3V3` as `0.8–1.0 mm` trunks (not `0.3 mm`).

#### 5. Ground plane is shredded into 16 `B.Cu` / 4 `F.Cu` fragments with zero stitching vias
- **Severity:** Must fix before order
- **What & where:** `B.Cu` GND pour has **`filled_polygons = 16`** and `F.Cu` has **`4`** ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1097-L1099)); there are only 6 incidental `GND` vias on the entire board ([L1056-L1061](LAYOUT-DIGEST.md#L1056-L1061)). Long horizontal `B.Cu` tracks (`RX1` `77.5 mm` at `y = 63.50`, `RX0` `67.3 mm` at `y = 64.77/66.04`, `3V3` `64.8 mm` at `y = 87.63/88.90`, `5V` `40 mm` at `y = 55.88`, plus the 20-track combs under `J12`/`J7`) and long vertical `F.Cu` tracks (`UART_TX` `68.6 mm`, `EN0#` `63.5 mm`, `RX0` `55.9 mm`, `DE` `42 mm` at `x = 2.54`) cut both pours into disconnected strips and islands.
- **Why:** Routing `GND` last as a 0.3 mm Manhattan trace and then pouring over strict horizontal-`B.Cu` / vertical-`F.Cu` signal layers guarantees slot crossings under fast `ACT244` (`EN1#`, `EN0#`, `Y2H/L`), `RX0/RX1`, and `W1/W2` traces, enlarging return loops and leaving floating copper islands that act as capacitive couplers.
- **Concrete change:** Dedicate **`B.Cu` primarily as a continuous GND plane** (keep `B.Cu` jumpers short, `<10–15 mm`, and route the bulk of signals on `F.Cu` — completely feasible on an uncrowded THT board). Do **not** route `GND` as a 0.3 mm signal net before pouring; instead let pads connect directly to the solid `B.Cu` plane (with wide direct feeds where needed) and add a grid of **GND stitching vias** (~12–15 mm spacing, plus adjacent to every IC GND pin, decoupling cap, header GND pin, and both sides of any `B.Cu` crossing), with KiCad island removal enabled (`remove_islands`).

#### 6. `5V` and `3V3` are adjacent on `J10`, and `U2`/`U4` share identical unlabeled DIP-8 sockets
- **Severity:** Must fix before order
- **What & where:** `J10` (`(13.97, 81.28..88.90)`) has pin 1 = `5V`, pin 2 = `3V3` (`2.54 mm` apart) with an ambiguous horizontal label `"5V 3V3 G G"` below a vertical header ([bench-port-silk-1.png](bench-port-silk-1.png)). `U2` (LM393P, GND = pin 4) and `U4` (SN65HVD1785P, GND = pin 5) are both DIP-8 sockets labeled only `"U2"` and `"U4"`.
- **Why:** One slipped meter probe between `J10.1` and `J10.2` dumps `5 V` directly onto the RP2350 `3V3` rail (destroying the Pico 2 W). Swapping the two 8-pin DIPs puts `GND` on `U4`'s `D` pin or `U2`'s `BP` pin and powers them through signal pins.
- **Concrete change:** Reorder `J10` to **`5V, GND, 3V3, GND`** (a slip shorts `5V` to `GND`, tripping USB protection rather than killing the Pico), and label each pin individually beside its pad. Print **`U2 LM393P`**, **`U4 HVD1785P`**, and **`U1 74ACT244`** cleanly beside (outside) the sockets.

#### 7. Silkscreen hides all 34 resistor/diode labels under components, omits all header pinouts & safety warnings, and collides with pads
- **Severity:** Must fix before order
- **What & where:** Seen directly in [bench-port-silk-1.png](bench-port-silk-1.png) and [board.py](board.py#L181-L193):
  - All `R1..R41` and `D2` text is centered *under* the part bodies, and [board.py](board.py#L188) strips functional names (`Ru1`, `Rd1`, `Ra`, `Rbb`, `Rb1`, `Rb2`, `(socket)`).
  - `"C1"` at `(76.2, 76.2)` collides directly with `J5` pins 1–2; `"A1"` collides with `J7.20`; `"C5 100n"` overlaps `U4`; `"+ (pin 6)"` / `"-48V"` touch `J3`'s outline and approach `H4`.
  - Zero per-pin labels on `J6` (`UART`), `J7`, `J8` (`LOGIC`), `J9` (`RX`), `J11` (`AUD`), `J12`, and `J1` (`1..8`); horizontal labels under vertical headers `J5` and `J10`; `"AUDIO 4 5 7 8"` sits 20 mm left of `J4`.
  - `JP6` says only `"dummy"` (missing **`OFF WITH SET`**); `LED2` has no **`-48V LIVE`** warning; no S1 default markings on `JP1..JP7` (violating [BENCH-PCB.md](BENCH-PCB.md#L185)).
- **Why:** On a bench fixture that is probed live and reconfigured across 16+ test rungs with `-48 V` present, missing pin labels and hidden socketed-resistor IDs guarantee mis-wired AD3 probes, forgotten `JP6`, and wrong resistor swaps.
- **Concrete change:** Move every resistor/diode label outside the body (or beside the end pads), mark all 12 socketed positions with functional name + `[S]` (e.g. `R3 Ru1 180 [S]`), label every pin of `J5, J6, J8, J9, J10, J11` right beside each pad (plus pin numbers `1/5/10/15/20` and key rails on `J12`/`J7`, and `1..8` / `3=-48V` / `6=G` on `J1` top & bottom), add a bold **`-48V ZONE`** silkscreen outline on both `F.SilkS` and `B.SilkS`, label `LED2` **`-48V LIVE`**, label `JP6` **`DUMMY 300R (OFF WITH SET)`**, mark S1 defaults (`ON`/`OFF`) on all jumpers, and align `4 / 5 / 7 / 8` directly above `J4`'s four terminals.

---

### SHOULD FIX

#### 8. Replace `JP1/JP2` + `JP3/JP4` with two 1×3 driver-selector jumpers (`JP_W1`, `JP_W2`)
- **Severity:** Should fix
- **What & where:** `JP1..JP4` (`x = 73.66, y = 12.7..49.53`).
- **Why:** Four independent 1×2 jumpers rely on human discipline ("never both") to keep `U1` and `U4` from fighting on `W1`/`W2`. Two 1×3 headers (`U1W1 — W1 — U4W1` and `U1W2 — W2 — U4W2`) make connecting both drivers simultaneously **physically impossible** with one jumper cap per header (pull off = neither driver), save 2 pins, and collapse the `W1`/`W2` convergence from 37 mm to 5 mm.
- **Concrete change:** Replace `JP1+JP3` with 1×3 `JP_W1` and `JP2+JP4` with 1×3 `JP_W2`, labeled `U1 | W1 | U4` and `U1 | W2 | U4`. Also make `JP6` a 1×3 header (`DM_J | W2 | NC`) so the dummy-load jumper parks cleanly in the `OFF` position instead of getting lost.

#### 9. High-impedance receiver nodes (`AP`/`AN`/`BP`/`BN`) are 55–95 mm long, run beside `RX0`/`RX1`, and go unbuffered to `J9`
- **Severity:** Should fix
- **What & where:** `U2` (`(96.52, 7.62)`) is at the top while its 22 resistors span `y = 21.59..66.04` and `J9` sits off at `x = 119.38`. Resulting high-Z (~40 kΩ) node lengths: `BP` ~95 mm, `BN` ~75 mm, `AP` ~60 mm, `AN` ~55 mm ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L553-L636)). `RX1` (`F.Cu`, `x = 95.25`) directly overlaps `AP` (`B.Cu`, `x = 95.25`) for 7.6 mm; `RX0` (`F.Cu`, `x = 105.41`, 56 mm long) runs `2.54 mm` parallel to `BP` for 24 mm and crosses `BP`/`BN`/`AN`.
- **Why:** LM393 inputs with 40 kΩ source impedance and 2 MΩ hysteresis are sensitive to capacitive crosstalk from their own outputs (`RX0`/`RX1`) and to probe loading. Worse, clipping an AD3 1× flywire (`1 MΩ || ~24 pF` (from memory)) directly to `J9` loads a 40 kΩ node by ~4% (~100 mV trip-point shift), adds a ~1 µs RC lag, and hangs an unshielded wire straight onto the comparator pin (classic LM393 chatter).
- **Concrete change:** Place `U2` in the *center* of its resistor block (`U2a` resistors immediately left/above pins 1–3; `U2b` resistors immediately right/below pins 5–7), cutting `AP`/`AN`/`BP`/`BN` to `<15–20 mm`. Keep `RX0`/`RX1` routing cleanly away from `AP..BN` and place `R40`/`R41` (4.7 kΩ pull-ups) right next to `U2` pins 1 and 7. Place `J9` immediately beside `U2`, add `10 kΩ` series isolating resistors between `AP/AN/BP/BN` and `J9` (0.1% error on a 10 MΩ DMM, completely isolates probe capacitance from LM393 stability), and mark `J9` silkscreen `"10x/DMM (40k Z)"`.

#### 10. `W1`/`W2` are scattered (~200 mm asymmetric trees) and `J5` is cramped right beside `JP7` and `14 mm` from `N48`
- **Severity:** Should fix
- **What & where:** `W1` and `W2` span ~200 mm and ~185 mm across unrelated paths, enclosing >600 mm² loops ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L969-L1025)). `J5` (`(78.74, 73.66..81.28)`) sits `5.08 mm` from `JP7` (`x = 73.66`), `5.08 mm` from `R14`/`R15` (`x = 83.82`, carrying `5V` on pad 1), and `~14 mm` from `J1.3` (`N48`).
- **Why:** With `JP7` off (`C1` lifted) and `U1` driving 2 ns edges, the huge branched `W1`/`W2` loop rings and couples asymmetrically to `RX0`/`RX1`/`5V`. Physically, pulling `JP7` knocks AD3 flywires off `J5`, and a probe slipping off `J5` can hit `J1.3` (`-48 V`) or `R14.1` (`5V`).
- **Concrete change:** Route `W1` and `W2` together as a compact parallel pair (`0.4–0.5 mm` wide, `0.5–1.0 mm` apart) along one short spine: `JP_W1/JP_W2` → `Rt/Dummy/C1/Rb` → `J5` → `J1.1/J1.2`, with short symmetrical taps to `R20/R25/R30/R35`. Relocate `J5` to a clear, open spot well away from `J1`/`N48` and ≥12 mm from any jumper.

#### 11. Socketed-resistor row pitch (`3.81 mm`) is too tight for machined sockets; `DE` detours `115 mm` along the board edge
- **Severity:** Should fix
- **What & where:** All 12 socketed resistors (`R3..R8`, `R14..R15`, `R22/27/32/37`) sit on `3.81 mm` vertical pitch ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md)). `DE` leaves `A1.10` `(12.70, 35.56)`, goes left to `x = 2.54`, down `42 mm` to `y = 77.47`, right to `41.91`, and back up to `U4.3` `(45.72, 48.26)` (~115 mm, [L650-L661](LAYOUT-DIGEST.md#L650-L661)).
- **Why:** DIN0207 resistor bodies (`2.5 mm` dia) and Mill-Max 310 socket strips (`2.54 mm` wide, ~7 mm tall (from memory)) leave only `1.3 mm` between rows — awkward to swap even with tweezers across rungs. `DE`'s 115 mm edge detour needlessly cuts the left edge of the board and picks up noise.
- **Concrete change:** Widen pitch around the 12 socketed resistors to **`5.08 mm`** (at least between adjacent socketed parts `R3..R6`, `R7..R8`, `R14..R15`). Allow tracks to route cleanly between the Pico's two pin rows (`x = 15..28` on `F.Cu`, avoiding only the antenna keepout at the bottom of `A1`) so `DE`, `D`, `EN1#`, `EN0#`, `RX1`, `RX0` take direct short paths.

#### 12. Add strain-relief holes at `J3`, `GND` keepouts on `H1..H4`, a second `GND` on `J11`, and dedicated `GND` clip posts
- **Severity:** Should fix
- **What & where:** No strain relief at `J3`; `H1..H4` (`3.2 mm` NPTH) are only `3.81 mm` from the board edges with `GND` pour `0.4 mm` from the drill on `H1..H3` ([bench-port-board-1.png](bench-port-board-1.png)); `J11` has only one `GND` pin for two audio pairs; no dedicated `GND` clip posts on the board.
- **Why:** A tug on the feed cable can yank the live `-48 V` wire out of `J3` across the board. Metal M3 standoffs on `H1..H3` can bite through soldermask into the `GND` pour and defeat the mandatory floating-ground rule ([CIRCUIT.md](CIRCUIT.md#L86)) if placed on a conductive surface; `3.81 mm` edge distance leaves only `2.2 mm` of FR4 web and makes M3 washers overhang. Probing both audio pairs on `J11` with two AD3 channels requires two ground pins.
- **Concrete change:**
  - Add two `3.2 mm` NPTH zip-tie strain-relief holes ~6 mm inboard/beside `J3` to anchor the 2-wire feed cable.
  - Move `H1..H4` inward to **`4.5–5.0 mm`** from edges, add a `6.5 mm` diameter copper keepout around each hole on both layers, and specify **nylon** M3 standoffs in the BOM.
  - Change `J11` to 1×6: **`A4, A5, GND, A7, A8, GND`**.
  - Add 2–3 dedicated `GND` test loops / 1×2 `GND` posts (near `J5`, `J8`/`J10`, and `J9`) for DMM black clip and AD3 ground leads.

---

### OPTIONAL / MODEST REFINEMENTS

#### 13. Add a `10–100 nF` footprint across `SW2` (`RUN` to `GND`) and move `SW2` to the board edge
- **Severity:** Optional
- **What & where:** `SW2` at `(12.70, 68.58)` connects to `A1.30` (`RUN`) via a 35 mm trace ([LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L880-L890)) pocketed between the socketed Pico, `C4`, and `J6`/`J10`.
- **Why:** RP2350 `RUN` has only a ~50 kΩ internal pull-up (from memory), so a long exposed trace + button press can see ESD/noise bounce, and reaching between plugged-in UART/supply cables and the elevated Pico is awkward.
- **Concrete change:** Move `SW2` near the bottom-left edge (clear of cables) and add an unpopulated/10 nF ceramic cap footprint directly across `SW2` (10 nF suppresses glitches without bothering open-drain debug resets).

#### 14. Remove off-grid dual-layer micro-stubs and widen signal tracks to `0.4 mm`
- **Severity:** Optional
- **What & where:** [board.py](board.py#L162-L164) emits `0.3 mm` stubs on *both* layers for off-grid pads (`C1..C5`, `SW2`).
- **Why:** Only emit the stub on the layer(s) actually connected; widening all signal tracks from `0.3 mm` to `0.4 mm` improves mechanical durability during THT rework at zero routing cost.

#### 15. Optional `10 kΩ` pull-down footprint on `D` (`GP8`) and `U1` power-up note
- **Severity:** Optional
- **What & where:** `U4` pin 4 (`D`, GP8) has no external pull-down; `U1` `EN1#`/`EN0#` pull up to `3V3` while `U1` runs on `5V`.
- **Why:** While `DE` is held low by `R9` during Pico reset (keeping `U4` bus outputs Hi-Z), a floating CMOS input on `D` relies on `SN65HVD1785`'s internal bias (worth verifying in the datasheet, or add a benign 10 kΩ pull-down). For `U1`, when USB `5V` rises 1–5 ms before Pico `3V3`, both `EN1#` and `EN0#` briefly sit low simultaneously, driving `180 Ω` against `150 Ω` (~15 mA internal contention, holding `W1`/`W2` near `2.27 V` — harmless, and Rule 2 powers USB before `SW1` anyway). No circuit change needed, just good to know.

---

## Decisions on Unagreed Changes C3–C6 ([BENCH-PCB.md](BENCH-PCB.md#L30-L33))

| # | Verdict | Reasoning & Conditions |
|---|---|---|
| **C3** (Dummy load on `JP6`, `Rt` on `JP5`) | **Agree (with changes)** | Much safer and lower-inductance than clip-on resistors near live `-48 V`; power is tiny (~13 mW normal, ~83 mW worst-case). **Condition:** Add unmistakable silkscreen `"DUMMY 300R (OFF WITH SET)"` and make `JP6` a 1×3 parking header (`DM_J \| W2 \| NC`) so it cannot be left on accidentally with a real set. |
| **C4** (Reset button `SW2` on `RUN`) | **Agree** | Essential for bench use: `RUN` resets only the RP2350 while keeping `3V3` alive (from memory), so `R1/R2` keep `U1` disabled and `R9` keeps `U4` disabled — far safer than cycling USB while `SW1` is on (which violates Rule 2). Move `SW2` to the board edge and optionally add a 10 nF cap footprint (item 13). |
| **C5** (`U4`: `DE` on GP7, `D` on GP8) | **Agree** | Clean adjacent RP2350 pins with no boot/Wi-Fi conflict (Pico 2 W Wi-Fi uses internal/GP23–25/29 pins (from memory)), convenient for PIO `sideset`/pin groups, and GP8 is also UART1 TX if ever needed. Fix the router's 115 mm `DE` detour (item 11). |
| **C6** (`DE` pull-down `4.7 kΩ` instead of `10 kΩ`) | **Strongly agree** | At `100 µA` max input current (`[D]`), `4.7 kΩ` guarantees `≤0.47 V` (solid `0.33 V` margin below `0.8 V` `V_IL`), loads GP7 by only `0.70 mA` at `3.3 V`, keeps `U4` cleanly off throughout the entire `5V`/`3V3` power-up ramp, and consolidates BOM with `R1/R2/R40/R41`. |

---

## 48 V Corner: Single-Fault Summary & `D2b`/`LED2b` Verification

- **Do `D2b` (`D2`) and `LED2b` (`LED2` + `R17`) match Section 2.1?**
  - **Polarity & function: YES.** `D2` (`k = GND`, `a = N48`) is reverse-biased normally and clamps swapped `J3` to ~`+0.7 V`. `LED2` (`a = LED2_A` via `22 kΩ` to `GND`, `k = N48`) lights at `~2.1 mA` (`R17` dissipates `~106 mW`, safe for 1/4 W) whenever the jack is live or the set's cap holds charge, and bleeds it down.
  - **Placement/routing: NO (fix items 1, 2, 3).** `D2` is on a `0.3 mm` ground stub instead of directly across wide `J3–J1` traces; `LED2` sits hot at `-48 V` on both pins instead of swapping `R17` to the `N48` side; `LED2` lacks a `-48V LIVE` silkscreen label.
- **Single-fault outcomes (draft 1 vs. after fixes):**
  1. **`J3` wires swapped:** `D2b` forward-biases and clamps `J1` to ~`+0.7–1.0 V` reversed (set protected; both lamps dark). *Draft 1 risk:* `0.3 mm` `J3.1 → D2.1` trace can fuse open before `F1` on path A, removing the clamp and exposing the set to full reversed +48 V. Fixed by `1.5–2.0 mm` traces (item 3).
  2. **`-48 V` wire loose at `J3.2`:** Board `LED2b` bleeds the set's cap and goes dark while TB1 `LED2` stays lit (lamp disagreement detects the fault, as Section 2.1 claims). *Draft 1 risk:* loose live wire can whip onto `J5` (`14 mm` away) or `J1`/`J4`. Mitigated by Rule 3 tape + `J3` zip-tie strain-relief holes (item 12) + moving `J5` away (item 10).
  3. **Pin 6 return open:**
     - *At `J3.1` (`+` wire loose):* Floating supply loses return; set powers down, `LED2b` bleeds and goes dark, TB1 `LED2` stays lit. Safe as long as supply floats.
     - *At `J1.6` (or `J3.1 → J1.6` trace open while `J3` stays connected with a set plugged in):* **Severe hazard.** The set's internal reference floats down toward `-48 V` and tries to return operating current through `W1`/`W2` into `U1` (`SN74ACT244N` clamp diodes rated only ±20–50 mA (from memory) → destroys `U1`, risks latch-up into `5V`/Pico/laptop USB) and through the set's own line interface (can kill the set). `U4` (±70 V) and `U2` (68 kΩ) survive; AD3 scope (±50 V max (from memory)) is right at its ceiling. Reinforces thick `J3.1 → J1.6` trace (item 3) and strict Rule 1 (never mate/unmate live).
  4. **Solder bridge at `J1` (`pin 3` to `pin 2`/`W2` or `pin 4`/`A4`):**
     - *Pin 3 → Pin 2 (`W2`, `1.34 mm` pad-to-pad; or Pin 1 `W1`, `1.04 mm`):* `-48 V` hits `W2` directly → destroys `U1` (`150∥180 = 82 Ω` into clamp diodes), overheats `R10/R11` (`~3.8 W` each if `W1` clamped near 0 V), risks Pico/USB via `U1` latch-up, puts AD3 at its ±50 V limit, and very likely destroys the telephone set's data transceiver. (`U4` and `U2` survive.)
     - *Pin 3 → Pin 4 (`A4`, `1.34 mm`; or Pin 5 `A5`, `1.04 mm`):* `-48 V` hits `J4`/`J11`, saturating/overheating `T1` (3 mA DC rating), destroying laptop headphone output if used without `T1`, and likely destroying the set's audio stage.
     - **Mandatory pre-power check (Boards A & B):** Ohmmeter check from `J3.2` (`N48`) to `J1` pins 1, 2, 4, 5, 7, 8, `5V`, and `3V3` must read open (`>10 MΩ`) before any supply is ever attached.

---

## Board B (Jack Breakout Only: `J1`, `J3`, `D2b`, `LED2b + R17`, `J4`, `J5`)

- **Electrical safety:** `N48` touches only populated parts (`J1.3`, `J3.2`, `D2`, `R17` after item 2), so no unpopulated pads sit at `-48 V`. `J5` `GND` stays connected to `J1.6` and `J3.1`. Unpopulated `W1`/`W2` tracks add only ~15–25 pF stray capacitance to `GND` (negligible at 40 kb/s and DC), with zero DC load on the set's data pins.
- **Hazards & traps to address:**
  - Draft 1's `0.40 mm` `J1.3`-to-GND-pour clearance, `B.Cu` `N48` crossing `A5`/`A7`, and `0.3 mm` feed return affect Board B identically (all fixed by items 1–3).
  - `W1`, `W2`, and `A4..A8` extend across the empty upper half of the board onto 20+ exposed pads adjacent to `GND` — easy to accidentally short with a tool on the bench; covering the unused upper area of Board B (e.g., Kapton/cardboard) or keeping the board tidy is sensible.
  - **Misleading silkscreen / Rung 4c trap:** Nothing on the board warns that `R17` (22 kΩ) + `LED2` sit permanently across pins 3–6 (breaking rung 4c's low-voltage leakage check and adding `~2.1 mA` at 48 V), nor distinguishes Board B from a half-built Board A. Add silkscreen **`"22k+LED2 across 3-6 (2.1mA@48V; not for rung 4c)"`** near `J3`, plus a **`[ ] A (full)  [ ] B (breakout)`** checkbox. (Populating `J11` on Board B too is optional and handy if AD3 probes audio pairs in rungs 5/6.)

---

## Shrink to `100 × 100 mm` vs. Keep `127 × 101.6 mm`

- **Recommendation: Do NOT force a shrink to `100 × 100 mm` if you keep `J12` and `J7`.**
- **Why:**
  - `Y` (`101.6 → 100 mm`) is trivial, but cutting `27 mm` off `X` while keeping the 32 mm-wide `J12 + A1 + J7` block leaves only ~62 mm for `U1`, `U4`, `U2`, 38 horizontal 10.16 mm resistors, jumpers, and `J9`, and forces `J4`, `J1`, `J3`, HV keepout, and `H3`/`H4` to collide along the bottom edge.
  - To fit `100 × 100 mm` cleanly, you would have to give up **at least one** of:
    1. **The redundant full 40-pin `J12`/`J7` breakouts** (replacing them with a compact 1×8 spare-GPIO header saves ~15 mm of width — if you are willing to give up `J12`/`J7`, then `100 × 100 mm` *does* fit comfortably with generous HV clearance and `5.08 mm` socketed-resistor pitch!); OR
    2. **Comfortable bench spacing** (forcing tighter resistor pitch, vertical/7.62 mm resistors, or moving `J4` off the bottom edge).
  - On a one-off 2-layer fixture, the fab price jump above `100 × 100 mm` is only ~$3–$8 (from memory, same shipping) — not worth cramping tweezers, probes, and a `-48 V` isolation zone when protecting an AD3, laptop, and irreplaceable phones. Keep ~`125 × 100 mm` (or drop `J12`/`J7` and enjoy a roomy `100 × 100 mm` board).

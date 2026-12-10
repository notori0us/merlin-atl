# 2026-12-10g: bench port board: Neon on draft 5, and draft 6

Session on sagitta, no bench work, nothing ordered. Draft 5 (commit 0241a9b) went to a
fresh agent and to Gemini 4 Neon (High) as before. Neon's reply is below; the agent's
report had not come when draft 6 was made and is added at the end if it brings anything.
The owner's word on Neon's list: "do it and review 2 more times once done".

Neon on draft 5: no copper finding that blocks an order; silkscreen faults added in
draft 5, and the peg-hole spacing fixable after all.

| Neon's item | Done in draft 6 |
|---|---|
| back-side "3" at the jack sat between pins 2 and 4; "6=+" on the zone line | "3=-48V" below pin 3 at (91.44, 90.2), "6=+" at (95.25, 81.6); the loose "-48V" text on the back removed |
| J9 labels on its outline | labels 0.7 mm lower and centred on the pins |
| "+" / "-48V" at J3 under the wires; texts close to the tie holes | "+" above J3, "-48V" below it; "J3 FEED / wires ->" shortened; the LED2 note moved out of the corner to just above the zone line |
| `N48` 0.54 mm from the peg hole | the track steps up to y = 90.17 mm between x = 96.52 and 102.87 mm: 1.59 mm to the peg hole, 1.39 mm to pin 7's pad. (Neon's reading of why the straight line failed, a margin of 2.15 mm missed by 0.01 mm, was not tested; its other route was used) |
| C4 0.59 mm from the Pico | C4 1.5 units to the right, pads at (36.83, 7.62) and (38.83, 7.62) |
| J9 beside socketed R22/R32 | J9 two units lower (pin 1 at 97.79, 49.53) |
| return track 2.05 mm from J3's -48 V pad corner (it offered 3 mm) | the step in the return moved to x = 111.76 mm |
| "J1 JACK" label on a via | label 0.5 mm lower |
| owner's checks (jack stock and underside, C1, socket tails in 0.8 mm holes, C4 diameter, 1:1 print, C3 to C6) | not done; the owner's |

Draft 6 [computed, `board.py`, KiCad's rule check, the simplicity pass's scripts]:
0 unrouted, 2978 mm of track, 240 mm on the bottom, 67 vias, one pour piece, `N48` top
only 39 mm, rule check without errors.

## Neon's reply on draft 5 as received

### Sources inspected
- **Read directly:** [BENCH-PCB.md](BENCH-PCB.md), [CIRCUIT.md](CIRCUIT.md), [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), [gen.py](gen.py), and exact footprint/text records in [bench-port.kicad_pcb](bench-port.kicad_pcb) (J1, J3, J4, J9, D2, R17, U2, C4, H4, H5, H6, and `F.SilkS`/`B.SilkS` entries).
- **Inspected visually from pictures:** [top-render.png](top-render.png), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png), [silkscreen-top.png](silkscreen-top.png), [silkscreen-bottom.png](silkscreen-bottom.png) (note: plotted top-down through the board, not flipped, whereas `B.SilkS` in the `.kicad_pcb` correctly carries `(justify mirror)` so it will read right-way-round on the physical underside), and [schematic.png](schematic.png).

---

### 1. Verification of Draft 4 findings (items 1–12 in [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md))

1. **Tie holes H5/H6 & J3 orientation:** **Partly fixed.** J3 now faces the right edge and H5/H6 (Ø3.5 mm) straddle the wires, clearing H4, but the holes sit only 1.30 mm from the right edge and 2.5–3.1 mm from J3's wire face, and J3's top `+`/`-48V` labels now sit under the wires/tie (checked in [bench-port.kicad_pcb](bench-port.kicad_pcb), [silkscreen-top.png](silkscreen-top.png)).
2. **Jack stock, 1:1 print, C1 obsolescence:** **Not fixed** (owner's pre-order checks; C1 FK28 obsolescence is not noted in [BENCH-PCB.md](BENCH-PCB.md) §5–6).
3. **J9 under U2:** **Mostly fixed.** J9 moved to `y = 44.45`, giving 10.16 mm pin-to-pin / 7.56 mm plastic-to-plastic below U2, but its new `AP..G` labels collide with J9's outline and sit 0.4 mm off-center, and J9 now sits 1.27 mm plastic-to-plastic from socketed R22/R32 (checked in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [bench-port.kicad_pcb](bench-port.kicad_pcb), [silkscreen-top.png](silkscreen-top.png)).
4. **`N48` 0.54 mm from J1 right peg hole:** **Not fixed** — and the author's stated reason that A5 has no way out at `y = 90.17` is a 0.01 mm script artifact (checked in [board.py](board.py#L139-L145), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L266-L276)).
5. **Silkscreen:** **Partly fixed.** All draft 4 overlaps (`D2`/`K`, `C3`/`R37`, `C5`, `PAIR`, jack `1`, `wires at edge` under H4, 0.15 mm outlines, back-side J3 labels) are fixed, but draft 5 introduced new defects at J1 bottom (`"3"`, `"6=+"`), J9 (`AP..G`), J3 (`-48V`/`+`), and H5/H6 (`not rung`, `wires at edge`) (checked in [bench-port.kicad_pcb](bench-port.kicad_pcb), [silkscreen-top.png](silkscreen-top.png), [silkscreen-bottom.png](silkscreen-bottom.png)).
6. **Feed-return via link:** **Fixed.** A closed 1.5 mm `F.Cu` loop hits the centers of all four `GVIAS` cleanly inside the bottom pour (checked in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L633-L636), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png)).
7. **Separate PTH/NPTH drill files & trimmed zip:** **Not verifiable here** (the zip is not in this directory; claimed fixed in [BENCH-PCB.md](BENCH-PCB.md#L226-L227)).
8. **Mounting-hole hardware clearance at H2:** **Fixed.** `HOLE_R = 3.9 mm` keeps pour >= 3.9 mm away from H1–H4, nearest track is `3V3` at 4.68 mm from H2, nearest pad is R39.1 at 4.28 mm (checked in [board.py](board.py#L38), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L889-L892), [copper-bottom.png](copper-bottom.png)).
9. **`EN1#` on bottom:** **Partly fixed (now acceptable).** Bottom `EN1#` dropped from 27 mm (19 mm straight) to 15.24 mm (longest piece 7.62 mm); longest straight bottom track anywhere is `RX1` at 13.97 mm, pour is one piece (checked in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L614-L617), [copper-bottom.png](copper-bottom.png)).
10. **Schematic-parity leading `"/"` warnings:** **Intentionally not fixed**; warning documented in [BENCH-PCB.md](BENCH-PCB.md#L262-L264).
11. **`BENCH-V2.md` §6 / C3–C6 approval:** **Partly fixed** (`BENCH-V2.md` not in this directory; C3–C6 owner sign-off still unrecorded per [BENCH-PCB.md](BENCH-PCB.md#L48)).
12. **C4 near Pico (0.59 mm) / 2 spokes on C4.2:** **Not fixed** (checked in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L93-L95), [top-render.png](top-render.png)).

---

### 2. Prioritised Findings and Concrete Changes

#### **Must fix / confirm before order** (all pre-order owner checks; **zero copper must-fix blockers** in draft 5)

1. **Physical/stock/BOM verification before fab release (owner action)**
   - **Where:** `J1` (`Amphenol 54602-908LF`), `J3`/`J4` (`Phoenix 1729128` / `1729144`), `A1` (`Pico 2 W`), `C1` (`2n2 C0G`), `C4` (`10u 16V`), machined sockets (`Mill-Max 310-43-164-41-001000`), and the generated Gerber zip (`bench-port-gerbers-draft5.zip`, not present here).
   - **Why:** `J1`'s footprint fits no other jack and sits directly over the `N48` trace (confirm unshielded plastic underside clears `y = 91.44`); `C1` (`TDK FK28`) may be obsolete; the 12 socketed resistor footprints use `0.8 mm` drills — `Mill-Max 310-43` round tails (~0.46–0.51 mm, from memory) normally fit 0.8 mm finished holes, but confirm the exact tail diameter on the Mouser datasheet; confirm `C4` is Ø5 mm (not Ø6.3 mm, which would hit the Pico PCB); confirm PTH/NPTH drills are separate in the zip; record yes/no on C3–C6.
   - **Change:** Check stock/datasheets in the cart, inspect the 7-layer Gerber + drill files in a viewer, and lay real parts on a 1:1 print before ordering.

---

#### **Should fix** (quick script edits in [board.py](board.py) — ~5 minutes, worth doing before fab)

2. **Bottom silkscreen `"3"` at J1 is in the wrong row and jammed between pads 2 and 4; `"6=+"` touches the zone border**
   - **Where:** `J1` bottom silkscreen (`B.SilkS`) in [board.py](board.py#L306): `"3"` at `(91.44, 84.6)` and `"6=+"` at `(95.25, 82.3)`; visible in [silkscreen-bottom.png](silkscreen-bottom.png).
   - **Why:** J1's odd pins sit at `y = 87.63` (pin 3 `N48` is at `(91.44, 87.63)`), while the even pins sit at `y = 85.09`. Placing `"3"` at `(91.44, 84.6)` puts a 1.0 mm tall glyph inside the 1.04 mm copper gap between **pin 2** `(90.17, 85.09)` and **pin 4** `(92.71, 85.09)` — soldermask openings will clip the digit, and anyone flipping the board to meter-check `-48V` on pin 3 can misread `"3"` as pointing to pin 2 or 4. Meanwhile `"6=+"` (bottom edge `82.825`) sits 0.05 mm from the `B.SilkS` `-48V ZONE` line at `y = 83.0` (top edge `82.875`).
   - **Change:** In [board.py](board.py#L306), move `"3"` into the wide-open space below pin 3 as `'3=-48V'` (or `'3'`) at `(91.44, 90.2)`, and move `'6=+'` up to `(95.25, 81.6)` (0.6 mm clear of the zone border, still directly above pin 6).

3. **J9 pin labels overlap J9's silkscreen outline and sit 0.4 mm off-center**
   - **Where:** `J9` (`AP`, `AN`, `BP`, `BN`, `G`) at `(98.19..108.35, 45.85)` in [board.py](board.py#L328); visible in [silkscreen-top.png](silkscreen-top.png) and [top-render.png](top-render.png).
   - **Why:** J9's rotated silkscreen box ends at `y = 44.45 + 1.38 = 45.83 mm` (0.15 mm stroke reaches `45.905 mm`). The labels start at `y = 45.85 mm` (`rot=90, just='r'`), so the top letter of every label overlaps the outline by ~0.13 mm. Also, KiCad defaults to vertical-center justification, so `x + 0.4` shifts all five labels 0.4 mm to the right of their pin centers.
   - **Change:** In [board.py](board.py#L323) and [board.py](board.py#L328), change `silk(lab, x+0.4, y+1.4, ...)` to `silk(lab, x, y+2.1, 0.8, just='r', rot=90)` and nudge `J9 RX` down from `y+4.6` to `y+5.3`.

4. **Feed-corner top silkscreen: `+` and `-48V` sit under the wires/tie (`-48V` crowds J3's pin-1 triangle), and `not rung` / `wires at edge` crowd H5 and H6**
   - **Where:** `J3` labels `+` `(122.4, 79.0)`, `-48V` `(122.4, 84.1)`, `wires at edge` `(113.2, 89.8)`, and `LED2` block `not rung` `(115.7, 74.3)` in [board.py](board.py#L302-L308); visible in [silkscreen-top.png](silkscreen-top.png).
   - **Why:**
     - Both `+` and `-48V` lie directly in the `x = 122.4..126.2` corridor covered by the exiting feed wires and cable tie, so top-side polarity becomes unreadable once wired; and `-48V` starts only `0.23 mm` from J3's filled pin-1 triangle (`x = 122.17`), visually merging with the minus sign.
     - `not rung` and `wires at edge` terminate around `x ≈ 121.9–122.0`, leaving only ~0.2–0.3 mm to the 3.5 mm drill walls of `H5`/`H6` (`x = 122.20`) — within typical ±0.2 mm silkscreen registration (from memory), risking clipped characters.
   - **Change:** Move `+` to `(119.5, 74.8)` (above J3 pin 2, clear of wires) and `-48V` to `(117.5, 87.6)` (below J3 pin 1, clear of wires and triangle), moving `J3 FEED` / `wires ->` down to `y = 89.2 / 90.4` at `x = 112.5` (away from H6), and tighten the `LED2` text block left to `x = 114.8` with `no rung 4c` on two shorter lines (`y = 69.5..73.8`) so it clears both `H5` and `+`.

5. **`N48` 0.54 mm from J1's right peg hole — fixable in one line without blocking A5**
   - **Where:** `N48` segment `(106.68, 91.44) -> (91.44, 91.44)` past `J1`'s right 3.2 mm NPTH peg `(99.06, 93.98)` in [board.py](board.py#L32) and guard band in [board.py](board.py#L142).
   - **Why:** Electrically and for fab, 0.54 mm to an unplated plastic peg hole is **not** a safety blocker (passes standard ~0.25–0.30 mm NPTH-to-copper rules, from memory; peg is plastic; no pour in the corner). **However**, the author's reason for not fixing it ("at `y = 90.17` A5 has no way out") is a script artifact: at `y = 90.17`, the clearance from the `0.8 mm` `N48` track edge to A5's escape cell `(95.25, 87.63)` is `90.17 - 87.63 - 0.40 = 2.14 mm`, which trips `if n=='N48' and d<2.15:` by **0.01 mm**! (A5's upward cell `(93.98, 86.36)` is already blocked by `N48` pad 3's 2.0 mm halo at 1.86 mm, so `(95.25, 87.63)` is A5's only unblocked step.) You don't even have to touch A5's area to clear the peg hole.
   - **Change:** Either jog `N48` up to `y = 90.17` only past `x = 96.52` around the peg hole — `[(116.84,83.82),(116.84,86.36),(106.68,86.36),(106.68,91.44),(104.14,91.44),(102.87,90.17),(96.52,90.17),(96.52,91.44),(91.44,91.44),(91.44,87.63)]` — or route straight at `y = 90.17` with `d < 2.10` on line 142 (gives 1.81 mm to the peg hole and 1.39 mm to pins 5/7, still larger than the jack's own 1.04 mm / 1.34 mm pad clearances).

---

#### **Optional** (matters of judgement/margin; board works fine without them)

6. **Nudge `C4` right by 2.54 mm away from the Pico outline**
   - **Where:** `C4` at `(33.02, 7.62)` (`PL['C4']=(13,3,0)`) in [board.py](board.py#L12).
   - **Why:** A Ø5 mm can sits 0.59 mm from the Pico PCB corner; a Ø6.3 mm 10 µF cap or slight tilt will touch the Pico, and the space to the right (`x = 36..42, y = 4..9`) is empty.
   - **Change:** Move `PL['C4']` to `(14, 3, 0)` (or `(15, 2, 0)`), giving >= 3 mm clearance to the Pico.

7. **Avoid tented via grazing the `J1 JACK 3=-48V 6=+` silkscreen**
   - **Where:** `J1 JACK 3=-48V 6=+` at `(85.344, 79.756)` vs `A8` via `(91.44, 78.74)` (visible in [top-render.png](top-render.png); also `LED1` at J12 over `(3.81, 33.02)` and `R14` `skt` over `(101.6, 62.23)`).
   - **Why:** Minor legibility blemish on a safety label if a fab drops ink over tented vias.
   - **Change:** Move `J1 JACK 3=-48V 6=+` down 0.5 mm (`y = 80.2`) or right/left slightly.

8. **Move `J9` down ~5 mm if you want extra side room from socketed `R22`/`R32`**
   - **Where:** `J9` at `y = 44.45` between `R22` (`93.98, 43.18`) and `R32` (`111.76, 45.72`).
   - **Why:** Currently 1.27 mm plastic-to-plastic to both machined resistor sockets; `R32` pad 1 (`BP`, high-Z comparator input) stands 3.81 mm horizontally from `J9` pin 5 (`GND`), so a wide scope-probe ground clip on `J9.5` could brush `R32`'s socketed lead. Moving `J9` to `y = 49.53–50.80` puts it beside non-socketed, low-profile `1M` resistors instead. (Acceptable as-is if using slim DuPont/x10 probe tips.)

---

### 3. Detailed Review of the Redrawn Feed Corner

- **J3 orientation & H5/H6 strain relief:** Turning J3 to face the right edge (`+` upper at `y = 78.74`, `-48V` lower at `y = 83.82`) is a major improvement over draft 4. Removing `H5`/`H6`'s screw-head courtyards in [board.py](board.py#L348) is appropriate since no screw head sits there, and `H6` (`123.95, 88.70`) clears `H4` (`121.92, 96.52`) by `8.08 mm` center-to-center (`4.73 mm` FR4 web, `2.83 mm` clear of a Ø7 mm M3 washer, from memory). **Practical caveats to keep in mind when wiring:**
  1. **Tight stand-off from J3:** `H5`/`H6` centers (`x = 123.95`) sit only `2.51 mm` (MKDS) / `3.06 mm` (MKDSN) in front of J3's wire face (`0.76 / 1.31 mm` hole-edge to body), and `14.78 mm` apart vertically (`11.28 mm` clear span). A single straight cable tie over two loose 22 AWG hookup wires 5.08 mm apart won't grip them axially and will kink them downward right at the terminal throat. **Use a jacketed 2-core cable (or a short piece of heat-shrink bundling the pair right at `x = 124`), seat/tighten the wires in J3 first, and fit bootlace ferrules.**
  2. **Thin outer FR4 web:** `H5`/`H6` outer edges are `1.30 mm` from `x = 127.0 mm`. Strong enough for bench handling and well above fab breakout limits (~0.5–1.0 mm, from memory), but a hard rightward yank loads that 1.30 mm web directly.
- **`N48` path & return track (2.05 mm approach):**
  - `N48` (`0.8 mm`, `F.Cu` only) exits J3.1 downward along the bottom edge of J3's housing, past R17.2 and D2.2, under the unshielded jack to J1.3 — never crossing a wire entry or logic net.
  - The `1.5 mm` `GND` return corner at `(113.03, 81.28)` is `2.05 mm` from J3.1's pad corner `(115.54, 82.52)`. That meets the board's own `>= 2.0 mm` rule and easily exceeds IPC-2221B / IEC 62368-1 clearances for 48 V DC (~0.6 mm uncoated / ~0.13 mm coated, from memory). (Optional: shifting that vertical jog 1.27 mm left to `x = 111.76` would push clearance to ~3.0 mm for free.)
- **`R17` body across the return track:** **Benign.** The `1.5 mm` `GND` track (`y = 80.53..82.03`) is soldermask-covered and centered cleanly between `R17`'s pads (`3.53 mm` to both `LED2_K` and `N48`, `2.40 mm` to the bottom body end-cap). Dissipation is `(48 - 2)^2 / 22k = 0.096 W`, midpoint voltage is ~25 V DC across both resistor lacquer (typically >= 200 V working, from memory) and soldermask, and even a hypothetical coating+mask breach at the midpoint would only short half of `R17` to `GND` (4.4 mA, turns `LED2` off, zero damage).
- **Single-fault behaviour:**
  - *J3 wires swapped:* `D2` clamps J1 pins 3–6 to ~0.7–1.0 V reverse; current limited by TB1 (`U3` / Korad / `F1`); `N48` (`0.8 mm`) and return (`1.5 mm`) tracks survive easily; board `LED2` stays dark while TB1 `LED2` stays lit (immediate mismatch); no 48 V reaches logic or the set.
  - *Loose strand at J3:* Strand upward (5.08 mm) shorts `-48V` to `GND` (benign, current-limited); strand leftward is blocked by J3's housing; strand downward meets unplated `H6`/`H4` (isolated; use nylon standoffs at H1–H4 so H4 can't couple via a bench surface); strand rightward sticks off the board edge where a finger/tool could brush it -> **use ferrules**.
  - *`-48V` wire pulled out of J3:* Caught by cable tie if bundled properly; if completely free, exits off the right edge away from logic, and board/TB1 lamps disagree (live tip still a bench hazard until `SW1` is off).
  - *Return (`+`) wire open at J3:* Floating supply goes open-circuit, lamps disagree, safe — **unless** the loose `+` wire swings onto a logic pin while `-48V` is still in J3.1 and a set is plugged in, which would complete a 48 V path through the set into the logic pin's ESD diodes! That makes tying down **both** feed wires at `H5`/`H6` important.
  - *Return open at `J1` pin 6 (cold joint / broken 0.8 mm stub):* **Subtle hazard.** Both lamps still glow normally (since `J3.2 -> D2/LED2` is intact), while a plugged-in set has `-48V` on pin 3 with no pin-6 return and can pull `W1`/`W2` toward `-48V` through its internal circuitry. `U2` (68 kΩ) and `U4` (±70 V) survive, **but `U1` (`74ACT244`, -0.5 V abs max) through 150 Ω would be destroyed** if `JP1`/`JP2` select `U1`. Mitigated by continuity-checking `J3.2` to `J1.6` (and the bare jack pin 6) before powering a set.
  - *Solder bridge at J3:* Shorts `-48V` to `GND` (benign).
  - *Solder bridge at J1:* Bridging pin 3 (`N48`) to pin 1 (`W1`, 1.04 mm) or pin 2 (`W2`, 1.34 mm) puts raw `-48V` on the pair (destroys `U1` if selected, puts `-48V` on `J5`); bridging to pin 4 (`A4`, 1.34 mm) or pin 5 (`A5`, 1.04 mm) puts raw `-48V` on `J4`/`J11`. Inspect J1's bottom joints carefully and meter pin 3 against pins 1, 2, 4, 5 before first power (another reason to fix the misleading bottom `"3"` label!).
- **What a hand or tool can touch at that edge:**
  - *Live:* J3's `-48V` screw (recessed in plastic, tape over per Rule 3); any over-stripped copper at J3.1; **bare top-side leads of `R17.2` `(109.22, 86.36)` and `D2.2` `(104.14, 91.44)`**; and **all four `-48V` solder joints on the underside** (`J3.1`, `R17.2`, `D2.2`, `J1.3`) if fingers or tools slide under the standoffs.
  - *Safe:* `LED2` leads (at `GND` and `-2 V` behind 22 kΩ), `H4`/`H5`/`H6` (unplated, isolated), and `J1`'s plastic housing.

---

### 4. Other Draft 5 Changes, Bench Usability, and Board B

- **Mounting-hole keep-outs (`HOLE_R = 3.9 mm`) & `EN1#` routing order / ground plane:** Pure improvements. `H1`–`H4` clear even metal M3 washers/hex standoffs cleanly without fracturing the bottom ground plane. Shortening `EN1#` on `B.Cu` leaves a single continuous ground pour; there is a cluster of `B.Cu` jumpers/tracks near `x = 30..44, y = 45..64` that pinches the plane around `A1` pin 23, but the Pico has six other well-connected ground pins and `U1`/`U2`/`U4` all sit over unbroken ground — completely fine for 40 kb/s and 74ACT edge rates.
- **Bench usability (Board A):** Good overall. `A1` + `J12`/`J7` leave ~2.2 mm between Pico PCB edge and header plastic (DuPont plugs fit cleanly); `SW2` (`RESET`) is wide open; `U1`, `U2`, and `U4` all have clear pry access from the bottom end; `JP1`/`JP2` and `JP5`–`JP7` have comfortable finger room and clear default markings (`JP6` `"OFF WITH A SET (park here)"` is unmistakable); the 12 socketed resistors sit on generous 5.08 mm rows; `J5`/`J10` ground interleaving is convenient for AD3 probing. Only tight spots are `J9` beside socketed `R22`/`R32` (1.27 mm plastic-to-plastic) and `C4` beside the Pico corner (0.59 mm).
- **Board B (`J1`, `J3`, `D2`, `LED2`, `R17`, `J4`, `J5` only):** **Safe and not misleading.** Verified that `J5` pins 2 & 4 (`GND`) still connect back to `J3.2`/`J1.6` via `GVIAS` and the single-piece `B.Cu` pour, `W1`/`W2` reach `J5`, `A4`/`A5`/`A7`/`A8` reach `J4`, the `[ ] A   [ ] B (jack only)` checkbox is printed, and `LED2`'s `"22k+LED2 on 3-6: not rung 4c"` warning stays visible on Board B. The unpopulated `W1`/`W2` copper traces add only ~15–20 pF (from memory), negligible for rungs 4–6b. Note that Board B has the same exposed `-48V` pads underneath and bare `D2`/`R17` leads on top, and relies on `J5` for a `GND` reference when metering `J4` audio pins.

---

### 5. Order Verdict

**No — don't order draft 5 literally as-is, even though the copper has zero must-fix electrical/mechanical blockers.** Since the board is generated by [board.py](board.py), a 5-minute edit fixes every real draft 5 blemish.

**Shortest list of changes to say yes:**
1. **Fix bottom silkscreen at `J1`** (`"3"` moved below pin 3 to `(91.44, 90.2)`; `"6=+"` nudged up to `(95.25, 81.6)`).
2. **Fix top silkscreen regressions:** `J9` labels `AP..G` moved to `(x, y+2.1)` (and `J9 RX` to `y+5.3`); `J3` `+`/`-48V` moved out from under the wires and off J3's pin-1 triangle; `LED2` `not rung` and `J3` `wires at edge` pulled back from `H5`/`H6` holes.
3. **Jog `N48` to `y = 90.17` past `x = 96.52`** (or drop `board.py` line 142's `2.15` to `2.10` with `y = 90.17`) so the peg clearance improves from `0.54 mm` to `1.81 mm` while regenerating anyway.
4. **Owner's pre-order checks:** confirm `54602-908LF` stock/underside, `C1` stock, `Mill-Max 310-43` tail fit in `0.8 mm` drills, `C4` Ø5 mm diameter (or nudge `C4` right 2.54 mm), separate PTH/NPTH drills in the Gerber zip, 1:1 print fit, and owner sign-off on C3–C6.

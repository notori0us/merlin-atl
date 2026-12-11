# 2026-12-10i: bench port board: the two reviews of draft 7

Session on sagitta, no bench work, nothing ordered. Second of the two further review
rounds the owner asked for. Draft 7 (commit 78e839e) reviewed as before; the board files
are unchanged by this entry.

**Neon:** "Yes, order draft 7 as it is", subject to the owner's checks. No must-fix, no
should-fix. Its reply is below.

**Agent** (own typed netlist table, own scripts over the board and the gerbers; two
helper scripts adapted from the draft 6 review): no must-fix, no should-fix. 65 nets,
each one piece, no shorts, all 270 plated pads as `BENCH-PCB.md` 3 and as the schematic;
polarities and marks right on both sides; U1, U2, U4 and the Pico all the same way
round; the gerber zip equals the board (337 plated holes, 8 unplated, masks open on
every pad and on no via, nothing but the jack's own outline outside the board edge); the
scripts reproduce the board; every figure in section 5 true.

What the two left, none of it changed on the board:

| Item | Source |
|---|---|
| The draft 6 to 7 step also re-routed A7 and A8 at the jack (A7 now leaves pin 7 on top to a via at (99.06, 83.82), A8 leaves pin 8 on the bottom); `2026-12-10h` did not say so. Nothing is nearer `N48` than before: the new A7 track is 2.62 mm from the run at y = 90.80 mm | agent |
| `2026-12-10h` said the two LED2 lines moved 0.25 mm apart; it is 0.20 mm. "tie 2.5mm" is at the lower hole only (`BENCH-PCB.md` corrected) | agent |
| back-side "6" 0.2 mm from the zone line and outside it; "LED2 lit:" 0.15 mm under "-48V ZONE"; top "1" at the jack 1.27 mm left of pin 1; six labels over tented vias, none a hazard label | Neon (optional), agent |
| solder-mask openings equal the pads (most fabs add their own); 0.8 mm text where some fabs suggest 1.0 mm (from memory); the job file says 127.1 x 101.7 mm (outline plus line width) | agent |
| Pico pin 33 (AGND) goes only to J7 pin 8, not to the board's ground net; `BENCH-PCB.md` 3 does not name U2's supply (5V, as `BENCH-V2.md`) | agent |
| with USB unplugged and a powered set on the jack, U1's output diodes would clamp the pair through Ru/Rd; `BENCH-V2.md` rule 2 covers it | Neon (from memory of the part) |

Not checked by any round, and the owner's before an order: the jack footprint against
the real part (contact numbering by meter on the bare board, its underside over the
`N48` run), jack and C1 stock, the socket tails in 0.8 mm holes, C4's can, the 1:1
print, a look in KiCad's 3D view, the fab's own minimums, yes or no to C3 to C6.

Later the same day the owner was asked C3 to C6 one by one and said yes to each: the
dummy load and Rt on jumpers (C3), the reset button (C4), U4 on GP19/GP18 (C5), the
4.7 kohm pull-down on DE (C6). With that every change C1 to C13 is agreed.

## Neon's reply on draft 7 as received

### Verdict

**Yes — order draft 7 as it is**, subject only to the owner's existing pre-order checks (jack stock and underside plastic clearance over `N48`, `C1` stock, machined-pin socket tail fit in 0.8 mm holes, `C4` can diameter, 1:1 print fit check, sign-off on C3–C6, 2.5 mm cable ties, and bare-board meter verification of `J1` pin numbering).

There are **no must-fix** and **no should-fix** items. Only minor **optional** silkscreen/cosmetic items remain.

---

### 1. Verification of [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md)

- **Back-side jack marks (`3` / `-48V`, `6` / `+`)** — **Fixed.** Verified in [board.py](board.py#L306), [bench-port.kicad_pcb](bench-port.kicad_pcb#L20052-L20123), and [silkscreen-bottom.png](silkscreen-bottom.png).
- **`N48` straight run at `y = 90.80 mm` under `J1`** — **Fixed.** Verified in [board.py](board.py#L32), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L668-L674), [copper-top.png](copper-top.png), and [copper-bottom.png](copper-bottom.png).
- **Tie holes 3.5 mm and `tie 2.5mm` silkscreen** — **Fixed** as documented. Verified `H5`/`H6` (3.5 mm drill, 1.30 mm edge web) and labels at `(123.95, 91.4)` / `(123.95, 92.5)` in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L53-L54), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L321-L322), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L1024-L1025), and [silkscreen-top.png](silkscreen-top.png).
- **`40k nodes: x10 probe` moved above `J9`** — **Fixed.** Centered over `J9` at `(102.87, 44.45)` and `(102.87, 45.974)`, 1.70 mm above `J9`'s outline; verified in [board.py](board.py#L298) and [silkscreen-top.png](silkscreen-top.png).
- **`LED2 lit:` / `-48V LIVE` vertical spacing** — **Fixed** (now ~0.30 mm gap between those two lines at `y = 69.4` and `70.65`, though `LED2 lit:` stays snug below `-48V ZONE`; see Optional #2 below). Verified in [board.py](board.py#L308) and [silkscreen-top.png](silkscreen-top.png).
- **Figures in [BENCH-PCB.md](BENCH-PCB.md)** — **Fixed.** `5V` = 253 mm, `D2`/`R17` wording corrected (`turned to run up and down`), `3V3` = 262 mm (computed 261.6 mm), `N48` = 37 mm (36.83 mm), 67 vias, `EN1#` bottom = 15 mm (15.24 mm), `AP/AN/BP/BN` lengths and clearances all match [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md).
- **Deferred minor items** (6 non-hazard labels over tented vias, top `"1"` 1.27 mm left of `J1.1`, `C4.2` two spokes, 0.79 mm plane strips at `A1.23`, `J9.5` 2.37 mm from `R33.1`) — **Unchanged**, as stated; confirmed none of the tented-via overlaps affect a hazard label in [top-render.png](top-render.png) and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L817-L885).
- **USB plug-in `5V`-before-`3V3` transient on `U1`** — **Unchanged**, as stated; re-evaluated in Section 3 below and still acceptable under Rule 2.

---

### 2. Audit of Draft 7 Changes

#### A. `N48` straight run at `y = 90.80 mm` (strictly better; no regression)
- **Clearances verified directly from [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L324-L334) and [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md#L668-L674)** (`N48` width 0.8 mm, `F.Cu` only, total length 36.83 mm):
  - `J1.1`, `J1.5` pads to `J1.3` pad: `2.54 - 1.50 = 1.04 mm` (unavoidable jack pitch). `J1.2`, `J1.4` to `J1.3`: `1.34 mm`.
  - `J1.5` `(93.98, 87.63)` and `J1.7` `(96.52, 87.63)` pads (`r = 0.75`) to `y = 90.80` track (`hw = 0.40`): `90.80 - 87.63 - 0.75 - 0.40 = 2.02 mm` (up from 1.39 mm in draft 6).
  - Right peg hole `(99.06, 93.98)` (NPTH, `r = 1.60`) to `y = 90.80` track: `93.98 - 90.80 - 1.60 - 0.40 = 1.18 mm`.
  - Left peg hole `(87.63, 93.98)` (`r = 1.60`) to corner `(91.44, 90.80)`: `hypot(3.81, 3.18) - 1.60 - 0.40 = 2.96 mm`.
  - Tracks/vias leaving `J1`: `W1` (`1.59 mm`), `A5` (`1.64 mm`), `W2` (`1.89 mm`), and `A4` (`1.94 mm` on `B.Cu`) are closest right at their own pads beside `J1.3`. Along the `y = 90.80` run, `A5` and `A7` on `F.Cu` stay at `y = 87.63` (`2.62 mm` clear), `A8` leaves on `B.Cu` at `y = 85.09` going north, and `A4`'s via `(87.63, 88.90)` and `F.Cu` track `(87.63, 90.17)` stay left of `J1.1` (`2.87 mm` to `J1.3`, `3.01–3.26 mm` to `N48` vertical stub). Nothing crosses `N48` on either layer.
- **Did the grid router respect the off-grid track?** **Yes.** In [board.py](board.py#L134-L145), the router computes exact continuous Euclidean point-to-segment distance `pseg(i*P, j*P, *a, *c) - w/2` from every 1.27 mm grid cell to the off-grid segment. That blocked grid rows `y = 88.90` (`d = 1.50 < 2.15`), `90.17` (`0.23`), `91.44` (`0.24`), and `92.71` (`1.51`) on **both** `F.Cu` and `B.Cu` and set `viaok = False`, while leaving the pad row `y = 87.63` (`d = 2.77 >= 2.15`) open for `A5`/`A7` to exit safely.

#### B. Back-side jack marks (coordinate + mirroring check)
Viewed from the underside (`x_under = 127 - x`, `y_under = y`), with `(justify mirror)` and horizontal center alignment confirmed in [bench-port.kicad_pcb](bench-port.kicad_pcb#L20052-L20123):
- **`J1.3` (`N48`)** is at `(91.44, 87.63)` -> `x_under = 35.56`. `"3"` at `(91.44, 89.5)` and `"-48V"` at `(91.44, 92.6)` both center on `x_under = 35.56` — directly beneath pin 3, ~0.54 mm below its pad edge, clear of the peg hole at `x_under = 39.37` (right edge of `"-48V"` at `x_under ≈ 37.1` vs hole wall `37.77`, ~0.6–0.7 mm clear).
- **`J1.6` (`GND`)** is at `(95.25, 85.09)` -> `x_under = 31.75`. `"6"` at `(95.25, 82.1)` and `"+"` at `(95.25, 80.7)` both center on `x_under = 31.75` — directly above pin 6. One minor quirk: the back-side `-48V ZONE` horizontal border runs at `y = 83.0`, so `"6"` (bottom ~`82.68 mm`) sits 0.20 mm **outside** the border while pin 6 is inside it (see Optional #1).
- **`J3` back-side marks** also check out: `"+"` at `(116.84, 75.2)` sits directly above `J3.2` (`GND`, `y = 78.74`), and `"-48V"` at `(116.84, 87.5)` sits directly below `J3.1` (`N48`, `y = 83.82`).

#### C. `tie 2.5mm` and `40k nodes: x10 probe`
- `tie` / `2.5mm` at `(123.95, 91.4)` / `(123.95, 92.5)` clears `H6` (`0.48 mm` below drill), clears an M3 standoff/head at `H4` (`> 3.5 mm` from `H4` center vs ~3.0 mm standoff radius (from memory)), and clears the right edge (`~1.35 mm`).
- `40k nodes:` / `x10 probe` at `(102.87, 44.45)` / `(102.87, 45.974)` sits cleanly centered above `J9` (`R_th` at `AP/AN/BP/BN` = `68k || 150k || 270k || 2M = 39.1 kohm`, so the note is accurate).

---

### 3. Fresh-Eyes Whole-Board Audit Summary

- **Hazard labels & polarity (both sides):** Checked every pad net against its silkscreen label in [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), and [silkscreen-top.png](silkscreen-top.png) / [silkscreen-bottom.png](silkscreen-bottom.png): `J3` (`+` upper / `-48V` lower, `wires ->` matches MKDS rot 90 entry side), `J1`, `D2` (`K` + cathode band on `GND` pad 1, anode on `N48` pad 2), `LED2` (`K` on `LED2_K` -> `R17 22k` -> `N48`, `A` on `GND`; reverse-clamped to ~0.7–1 V by `D2` vs ~5 V red-LED reverse rating (from memory); `R17` dissipates 0.097 W), `LED1`, `C4` (`+` on `5V`), `U1`/`U2`/`U4` (all notch-up, pin 1 top-left), `J4` (`entry at the edge` matches rot 0), `J5`–`J12`. No mismatches.
- **Jumpers & defaults:** `JP1`/`JP2` (`1=U1, 2=pair, 3=U4`, `S1: caps at U1`), `JP5` (`S1: on`), `JP6` (`1-2 on: no set`, `2-3 OFF WITH A SET / (park here)` with pin 3 NC), `JP7` (`S1: on`) all match [BENCH-PCB.md](BENCH-PCB.md) and [gen.py](gen.py).
- **Unpopulated Board B (`J1, J3, D2, LED2, R17, J4, J5` only):**
  - `N48` and `LED2_K` are fully populated and isolated.
  - `GND` return from `J3.2` reaches `J1.6` directly on `F.Cu` and reaches `J5.2`/`J5.4` via the 4 `GVIAS` `(102.87/104.14, 76.20/77.47)` into the unbroken `B.Cu` plane (all 4 vias sit outside `KEEP` and show solid plane connection in [copper-bottom.png](copper-bottom.png)).
  - `W1`/`W2` reach only `J1`, `J5`, and open unpopulated pads (~8–10 pF stray trace capacitance at ~0.6 pF/cm over 1.6 mm FR-4 (from memory) — negligible).
  - `A4/A5/A7/A8` reach `J4` (and unpopulated `J11`); `J5` provides `GND` for DC checks on Board B.
- **First power-up before firmware runs:**
  - During the ~1–5 ms (from memory of Pico buck-boost startup) after USB `5V` rises before `3V3` crosses `U1`'s input threshold, `R1`/`R2` hold `EN1#` and `EN0#` low so all 8 `U1` buffers enable simultaneously: `U1W1 = U1W2 = 5 × 150/330 = 2.27 V` (0 V differential, 15.2 mA/leg = 7.6 mA/buffer vs ±24 mA rated (from memory), 0.04 W/resistor). A brief threshold mismatch between `1OE#` and `2OE#` can emit at most one normal-amplitude (~1.5 V) pulse while `SW1` is off (Rule 2).
  - Once `3V3` is up and RP2350 is in reset (inputs with ~50 kohm internal pull-downs (from memory)): `EN1#`/`EN0#` sit at `3.3 × 50/54.7 ≈ 3.0 V` (`> 2.0 V` `V_IH`, `U1` off); `DE` sits at `0 V` (`< 0.8 V` `V_IL`, `U4` off); `W1`/`W2` idle at ~2.36 V differential 0 V; `U2` open-collector outputs `RX1`/`RX0` pull low cleanly; `LED1` off.
  - Note: `U1` (`SN74ACT244N`) has output clamp diodes to `VCC` (from memory), so leaving a powered set plugged into Board A with USB unplugged and `JP1/JP2` on `U1` would clamp `W1`/`W2` through `Ru`/`Rd` (~82 ohm to ~0.6 V) — already covered by Rule 2 and why `U4` is evaluated in S7.
- **Mechanical & fault path:** Reverse-feed fault loop (`J3.1 -> D2 -> J3.2`) stays strictly in the feed corner off the logic ground plane; 0.8 mm 1 oz copper handles >2 A continuous (from memory of IPC-2221) vs 160 mA fuse `F1`. `SW2` pad spacing (`6.5 × 4.5 mm`) matches TE `1825910-6` (from memory). `C3`/`U2` (1.23 mm body gap), `C4`/`J7` (clears 6.3 mm can), and `J12`/`A1`/`J7` (2.2 mm gap to Pico PCB edge) all clear.

---

### 4. Prioritised Findings List

*(No **must fix before order** or **should fix** items.)*

1. **Optional — Back-side `"6"` and `"+"` sit outside the `-48V ZONE` border and tight to the line**
   - **Where:** `B.SilkS` at `J1.6`: `"6"` `(95.25, 82.1)`, `"+"` `(95.25, 80.7)`, zone border line `y = 83.0` ([board.py](board.py#L306), [board.py](board.py#L311-L312), [silkscreen-bottom.png](silkscreen-bottom.png)).
   - **Why:** `"6"` clears the `y = 83.0` border line by only ~0.20 mm and sits outside the box while pin 6 is inside it; `"+"` is ~0.35 mm above `"6"`. Still legible and cleanly x-aligned on pin 6 (`x_under = 31.75`), so not worth delaying an order.
   - **Change (if regenerated):** Nudge `"6"` to `y = 81.9` and `"+"` to `y = 80.3` (giving ~0.40 mm from the zone line and ~0.55 mm between glyphs).

2. **Optional — `"LED2 lit:"` is tight under `"-48V ZONE"`**
   - **Where:** `F.SilkS` at `(115.2, 69.4)` (`"LED2 lit:"`) and `(125.5, 68.2)` (`"-48V ZONE"`) ([board.py](board.py#L308), [board.py](board.py#L313), [silkscreen-top.png](silkscreen-top.png)).
   - **Why:** Vertical gap between `"-48V ZONE"` (bottom ~`68.78 mm`) and `"LED2 lit:"` (top ~`68.93 mm`) is only ~0.15 mm, while >1 mm of open space sits below `"-48V LIVE"` (`y = 70.65`). Separated and legible on the plot, so purely cosmetic.
   - **Change (if regenerated):** Shift `"LED2 lit:"` and `"-48V LIVE"` down by 0.5 mm to `y = 69.9` and `y = 71.15`.

3. **Optional — Carry-over cosmetic items**
   - **Where:** Top `"1"` at `(87.63, 82.04)` is 1.27 mm left of `J1.1` `(88.90, 87.63)` ([board.py](board.py#L307)); schematic labels overlap at `JP1`/`JP2`/`JP6`/`C4` ([schematic.png](schematic.png)).
   - **Why:** Cosmetic only; `J1.1` has a square pad and `>` marker, and the schematic netlist is unaffected.
   - **Change (if regenerated):** Change `U(34.5, 32.3, '1', ...)` to `U(35.0, 32.3, '1', ...)` in [board.py](board.py#L307), and increase row pitch slightly in [gen.py](gen.py) if tidy schematic PDFs matter.

---

### Sources Read vs. Inferred

- **Read directly (text/code):** [BENCH-PCB.md](BENCH-PCB.md), [CIRCUIT.md](CIRCUIT.md), [PRIOR-FINDINGS.md](PRIOR-FINDINGS.md), [LAYOUT-DIGEST.md](LAYOUT-DIGEST.md), [board.py](board.py), [gen.py](gen.py), [sx.py](sx.py), and targeted sections of [bench-port.kicad_pcb](bench-port.kicad_pcb) (setup/tenting, `J1`, `J3`, `J9`, `U2`, `D2`, `LED2`, `SW2`, `C2`, `C3`, `C5`, `H6`, zone lines, `B.SilkS`/`F.SilkS` text entries, and `N48`/`A4`/`A5`/`W1`/`W2`/`5V`/`3V3` segments).
- **Inspected from pictures:** Visual legibility, glyph widths/gaps, tented-via placement under silkscreen, thermal spoke counts (`C4.2`, `J5`, `A1.23`, `J7.18`), `GVIAS` plane entry, Pico antenna keepout, and schematic text overlaps in [top-render.png](top-render.png), [silkscreen-top.png](silkscreen-top.png), [silkscreen-bottom.png](silkscreen-bottom.png), [copper-top.png](copper-top.png), [copper-bottom.png](copper-bottom.png), and [schematic.png](schematic.png).

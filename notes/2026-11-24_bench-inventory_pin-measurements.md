# Lab log 2026-11-24: bench inventory and pin measurements (2026-11-24 to 2026-12-04)

- Covers: 2026-11-24 to 2026-12-04. The title lines of NOTES.md and the first part of its
  section "Bench (per Chris, 2026-11-24)": what was bought, the tap as built, the
  multimeter measurements of 2026-12-04 and the pinout derived from them. The same section
  continues in `2026-12-04a` (AD3 limits and hookup) and `2026-12-04b` (first captures).
- Split from NOTES.md lines 1-60 on 2026-12-07, text unchanged. Old line N of NOTES.md is
  line N + 28 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- "Which pair does what is still inference" (pairs 4-5 and 7-8): measured later. Pins 4-5
  carry the conversation (handset and speakerphone); pins 7-8 carry voice announcements,
  group pages and the hands-free reply. See `2026-12-06a`, entries 01:31 to 02:17.
- Control pair idle "a little under 2 V" (multimeter, no set): the scope shows about 1.7 V
  with no set and about 2.35 V with a set attached. See `2026-12-04b`, bullets "FIRST
  CAPTURE" and "THIRD CAPTURE".
- Sets listed as "model unknown": all four set models were on the tap by 2026-12-05 22:36
  (`2026-12-05a`, `2026-12-05b`). The set used on jack 11 in the later captures is the
  classic 10-button set, not the BIS-10 (`2026-12-04b`, bullet "INTERCOM CALL FROM THE
  SECOND SET"; `2026-12-06d` 19:35).
- "What FP2 supports ... is not yet checked against a manual": the manuals arrived on
  2026-12-05 (`2026-12-04b`, bullet "MANUALS ADDED"; `2026-12-06b` 15:43).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L1-60, unchanged -->
# Merlin ATL protocol — working notes

Start with `HANDOFF-2026-11-25.md` (research state). This file holds what changed after it.

## Bench (per Chris, 2026-11-24)
- From eBay order emails (titles only; no model/comcode numbers — read the labels):
  - Control unit: "Merlin 410 Control Unit with paging and music on hold with Front
    COVER" (delivered 2026-11-24). Cartridges/power cord not stated.
  - BIS-10 (handset, stand, "new cord").
  - BIS-34D display phone.
  - "Merlin Classic 10-Button Phone" with desk stand (model unknown, likely 7300H-series).
  - "Merlin 34 Button Non-display" (model unknown: 7305H-series or BIS-34).
  - Also bought, not Merlin-specific: Grandstream GXW4216 16-port FXS gateway,
    Brother FAX-575.
- Per Chris 2026-11-29: the 410 and all the voice terminals have arrived, and the 410 has
  **Feature Package 2** (cartridge). What FP2 supports (display sets, BIS features) is not
  yet checked against a manual.
- Digilent Analog Discovery 3 (Mouser order 41114735, mfr part 410-415, delivered
  2026-11-18; no accessories on that order, so flying leads only).
- RJ45 breakout (per Chris 2026-11-29): a PAIR of jack-to-screw-terminal breakouts. Wire
  them back to back, terminal to terminal 1:1, to make an inline tap between the 410 and
  a set; the screw terminals are the probe points.
- Tap as built (per Chris 2026-12-04): breakout A -> breadboard -> breakout B, 1:1, one
  breadboard row per conductor in pin order with an empty row between each ("1 3 5 7
  etc"; read as pin N on row 2N-1, pin 8 on row 15 -- my reading, not confirmed). Cords
  used on each side and whether they are straight or reversed: not yet reported.
- MEASURED 2026-12-04 (Chris, multimeter, ohms). Setup for all: tap plugged into the
  410's station jack 10, no set connected, 410 unpowered, so these look into the
  control unit. Wire colours at the tap are T568B (pin 1 orange-white, pin 2 orange).
  - Within pairs: 1-2 about 400-405 ohm (red on pin 1) on the first pass, but 734 ohm
    on a later pass, then 520 and wandering around 450 (per Chris: "variable like a
    lot"). So 1-2 is an unstable reading of a few hundred ohms, unlike the other three
    pairs, which read steady. Cause not established (inference: semiconductors or
    capacitance in the control-pair driver, or a poor contact on those rows). 3-6 about 1.7 kohm, 1.8 kohm with probes reversed.
    4-5 about 62 ohm. 7-8 about 55 ohm.
  - Result: the four pairs are 1-2, 3-6, 4-5, 7-8, matching the forum pinout's
    grouping. Which pair does what is still inference (4-5 and 7-8 look like
    transformer windings).
  - Cross-pair from pin 1, careful second pass (supersedes a muddled first pass that
    gave 1-6 OL and 1-7/1-8 about 6.8 Mohm): 1-3 6.7 Mohm, 1-6 6.7 Mohm (hands off),
    1-4 OL, 1-5 OL, 1-7 OL, 1-8 OL. So pair 1-2 has a real ~6.7 Mohm path to pair 3-6
    and is isolated from 4-5 and 7-8.
  - Not yet measured: 3-4, 3-7, 4-7.
- MEASURED 2026-12-04 (Chris, multimeter, DC volts, 410 powered, jack 10, no set):
  red on pin 3, black on pin 6 reads -48 V. So 3-6 is the power pair, 48 V, pin 6
  positive and pin 3 negative. This settles the -24 V (System 25 manual) vs -48 V
  (Wikipedia) question for this 410: 48 V. Which of the two is the unit's signal
  ground is not yet known (telecom convention would make pin 6 ground and pin 3
  -48 V; inference).
  Black on pin 6, same setup: pin 1 = 1.7 V, pin 2 = 1.8 V (sign as reported, taken
  as positive), pins 4 and 5 = 0 or -0.001 V, pins 7 and 8 = 0 V. So the control pair
  1-2 idles a little under 2 V above pin 6, which makes pin 6 the signal ground
  (patent US 4,454,383 says idle about +2.4 V; the meter averages whatever polling
  the unit does with no set attached). Whether 4-5 and 7-8 are floating or tied to
  pin 6 is not settled by a 0 V reading alone. Black on pin 3, red on pin 4: 0 V too,
  so pair 4-5 floats relative to the power pair (transformer-isolated; inference from
  0 V against both rails). Pin 7 against pin 3 not reported.
  PINOUT AS MEASURED at 410 station jack 10: 1-2 control pair (idle ~+1.7 V above pin
  6), 3 = -48 V, 6 = ground, 4-5 voice (floating), 7-8 second floating pair.
  CAUTION: 48 V exceeds the AD3 scope operating range; keep AD3 signal leads off pin 3.

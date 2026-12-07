# Lab log 2026-12-04a: AD3 limits and hookup, patent and System 25 reading notes, tools stub (2026-12-04 and undated)

- Covers: 2026-12-04 and undated. Three bullets that close the section "Bench (per Chris,
  2026-11-24)" (AD3 input limits, AD3 hookup, WaveForms install, all dated 2026-12-04),
  then three undated sections written before the first scripted capture: "US 4,454,383
  read in full", "System 25 Reference Manual, ATL Line (ZTN79)" and "Tools". In NOTES.md
  these lines stood after the first-night captures; by time they come before them, hence
  the letter a.
- Split from NOTES.md lines 361-414 on 2026-12-07, text unchanged. Old line N of NOTES.md
  is line N - 327 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- "Tools": "`--selftest` passes on synthetic data; not yet run on a real capture" is
  stale. The decoder confirmed the CRC on real data on 2026-12-04 23:49 and
  `tools/capture_atl.py` runs it on every capture (`2026-12-04b`, bullets "Tools
  2026-12-04" and "FIRST SCRIPTED CAPTURE").
- System 25 power feed "-24 V DC ... Classic Merlin may differ, meter it": metered on this
  410 as 48 V with pin 6 positive (`2026-11-24`, bullet "MEASURED 2026-12-04 ... DC
  volts").
- Patent figures against the bench: poll period "~25.3 ms", measured 25.00 ms; idle 2.4 V
  and driven 3.1 / 1.7 V, measured about 2.35 V idle with a set (1.7 V with none) and
  about 3.2 / 1.45 V driven (`2026-12-04b`, bullets "SECOND CAPTURE", "THIRD CAPTURE",
  "FIRST SCRIPTED CAPTURE").
- "Still nothing on ... CRC polynomial" (patent): the check field was solved from the
  bench on 2026-12-04 (`2026-12-04b`, bullet "CHECK FIELD SOLVED").
- The AD3 hookup given here (1+ on pin 1, 2+ on pin 2) is the data-pair hookup. The
  audio-pair hookups are in `2026-12-06a` 01:31 and `2026-12-06e` 21:25.

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L361-414, unchanged -->
- AD3 limits, VERIFIED 2026-12-04 from Digilent's help shipped with WaveForms 3.25.1
  (`/usr/share/digilent/waveforms/doc/start10.html`, pinout `doc/images/start10.pinout.png`):
  scope inputs are differential; each input to ground +/-25 V operating (range above
  500 mV/div; at 500 mV/div or below: differential +/-5 V, common mode -20..+5 V);
  absolute maximum +/-50 V; 1 Mohm || 24 pF to ground per input. Flywires: 1+ orange,
  1- orange/white, 2+ blue, 2- blue/white, four black grounds, V+ red, V- white,
  W1 yellow, W2 yellow/white.
- AD3 hookup (2026-12-04): ground -> pin 6, 1+ -> pin 1, 2+ -> pin 2, 1- and 2- -> pin 6,
  nothing on pin 3. Laptop (lyra) on battery for the first connection; whether pin 6
  is bonded to mains earth inside the 410 is not yet checked.
- WaveForms 3.25.1 + Adept runtime 2.30.1 installed on lyra 2026-12-04 (AUR; the
  Digilent download needs a browser, Cloudflare blocks curl). Adept libs live in
  `/usr/lib/digilent/adept`, not on the linker path: run with
  `LD_LIBRARY_PATH=/usr/lib/digilent/adept` unless an ld.so.conf.d entry has been added.
  Scriptable: `/usr/lib/libdwf.so` (ctypes), samples in
  `/usr/share/digilent/waveforms/samples/py/`, CLI `dwfcmd`, SDK manual
  `/usr/share/digilent/waveforms/manual/dwfsdk.pdf`. AD3 serial 210415C1510D.

## US 4,454,383 read in full (text + all 5 figures) — corrections to handoff sec 2.1
Raw text and drawings are in `patents/` (`*.txt`, `fig/`).

- Handoff sec 2.1 is accurate. Additions/corrections below.
- Fig. 4 timing: RCV 0.6 ms, TA 75 us, TRNS 0.6 ms, WAIT 10 ms, HUNT 14 ms (so ~25.3 ms
  per poll). The set's receiver is off for the 10 ms WAIT.
- Fig. 2 transmitter: per conductor, a current source from +5 V and a current sink to
  ground, each clamped through TWO series diodes to a +2.4 V rail. That is where the
  levels come from: 2.4 + 2 diode drops = ~3.1 V, 2.4 - 2 drops = ~1.7 V. Steering
  diodes isolate the pair when TEN=0.
- Fig. 3 receiver: two comparators cross-connected to T and R through resistor
  dividers; one divider set returns to +2.4 V, the other to +2.3 V. The 0.1 V
  difference is the deliberate offset that widens the quiescent band.
- Both conductors idle near +2.4 V above the unit's logic ground (differential < 0.1 V).
- The "+1.1 V" logic-1 figure and "R about -1.7 V" in the text are typos; Fig. 4 says
  +/-1.2 V thresholds and R is +1.7 V.
- The set's data register and CRCC circuit are both fed from NRP (the "negative pulse"
  comparator), so internally stored bits may be the inverse of the line's "logic 1".
  Convention only; note it when comparing with the 1990 patents' example frame.
- Text and Fig. 5 disagree on WAIT (C52-C53 vs C52-C54). Immaterial.
- Still nothing on payload meaning, CRC polynomial, or part numbers.

## System 25 Reference Manual, "ATL Line (ZTN79)" (p. 3-22, Fig. 3-11)
`manuals/system25-ref.pdf` (textfiles.com copy downloads fine with curl).
- Each port terminates three pairs: analog voice pair (T/R, transformer-coupled),
  digital control pair (TXT/TXR, "data transceiver"), power pair (PXT/PXR).
- Power feed on System 25 is **-24 V DC**, current-monitored, not -48 V. Classic
  Merlin may differ — meter it.
- An on-board 8-bit micro ("protocol handler") translates System 25 CCMS messages to
  "the control information message format used by the 7300H series voice terminals".
- No message formats, no jack pinout.

## Tools
- `tools/decode_atl.py` — WaveForms CSV -> one line per poll (control + status frame as
  hex). `--selftest` passes on synthetic data; not yet run on a real capture.


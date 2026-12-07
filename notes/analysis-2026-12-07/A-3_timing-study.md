# A-3 / A-4 timing study: alert words, the 0x0000 word and the timers behind them

Offline analysis of 2026-12-07 over all 124 decoded data-pair captures (`captures/*.txt`).
No bench work, nothing recorded. Tags as in `CLAUDE.md`: [M] two or more captures and
nothing against it, [M1] one capture, [I] inference, [?] open. This file is a report;
no project document was changed. One tool was added: `tools/alert_grid.py` (it needs a
row in `tools/README.md`).

## 0. Result in ten lines

1. The control unit has a **free-running tick of 41 polls (1.025 s)**. Every ringing
   alert of a capture, whatever its kind, and most lone 0x0000 words sit on this one
   grid [M]. A ring is "every fifth tick, counted from the first alert of the run" [M].
2. There is **no free-running 5.125 s grid**: the five-tick count restarts with each run
   of alerts (8 of 68 run starts fell on a multiple of five ticks after the previous
   run; chance is 14) [M]. "One 5.125 s system grid" is refuted; "each call starts its
   own timer" is refuted too. The truth is between: a common 1.025 s grid, own count.
3. The first alert of a call **waits for the next tick** [M]. That is the whole -0.025 to
   +1.0 s spread between lamp word and first ring.
4. The grid **slips late**, by 1 to 3 polls at a time, never back: mean tick 41.07 polls,
   mean ring period 5.134 s. That is the 5.150 to 5.200 s gaps. Twice as frequent while
   something happens at the tapped set; no link to phase bit or scan position [M], cause [I].
5. Gaps of 5.050 to 5.100 s are almost only the first gap of a run (22 of 23): the first
   alert goes out 1 to 3 polls late because lamp words go first [M].
6. **Lone 0x0000 words are common** (217, plus 21 + 20 event-driven ones), not a
   peculiarity of alert 0A. The control unit sends one at the first tick after the set
   goes off hook, and one ring period after every once-only subdued ring (8B, 93, 0A) [M].
7. Alert words preceded by 0x0000 one poll earlier: 368 of 368 [M], recount agrees.
8. **Hold of a conference**: the second step (`85=8`, `83=8`) is not sent out of order at
   all. It is delivered by the ordinary lamp scan when the scan next reaches those lamps;
   the wait is the scan position at the Hold press [M]. Nothing to do with the phase bit.
9. **Hold reminder and Transfer Return are not on the tick grid** [M] and are not a
   multiple of 5.125 s, 1.025 s or 2.2 s. Open; one hypothesis (a second, slower clock)
   is stated in section 4 [I].
10. Speaker press in program mode: the grid is unchanged in 17 of 17 presses [M].

## 1. Method

### 1.1 What was counted

- Input: the decoded `.txt` only, read with `tools/timeline.py`'s parser (stray-burst
  lines dropped, frames that are not 24 clean bits not used).
- **Poll index n**, counted from time, not from lines: `n += round(dt / 25 ms)`, with
  the time of a dropped stray line added to the next line. A lost or split line cannot
  shift it. All intervals below are differences of n; 1 poll = 25.00 ms.
- Phases are within one capture only. Nothing is compared across captures.
- **Alert word** as in `PROTOCOL.md` 4.4: a clean control word whose address high nibble
  is 0 and whose low byte is not 00, bits 15 to 13 clear, phase bit ignored.
- **Tick phase m41** = (n of the 0x0000 word) mod 41. For an alert the 0x0000 one poll
  before it is used, so an alert and a lone zero on the same tick give the same number.
- **Classes**. R: ringing or reminding alert that no key at this set caused. K: alert
  caused by a key at that instant (05, 01, D6, BE, and the type-03 word sent while the
  Speaker key is down). K is the control group: it must not sit on a grid. L: lone zero
  (not followed by an alert, not in the scan's slot between `8F=x` and `18=x`). E: lone
  zero followed within two polls by a lamp word setting a lamp 81-8A to 4 (it opens the
  lamp block of an arriving or returning transfer or an intercom ring). S: first lone
  zero after a signal beep. Q: doubtful zero touching the scan slot on one side.
- **Residual** of an observation: polls since the previous R or L observation of the
  same capture, minus the nearest multiple of 41. On a common grid it is near 0;
  unrelated events spread evenly over -20 to +20 (15 % inside -2 to +3).

### 1.2 Commands

    cd ~/workspace/merlin-atl
    export PYTHONDONTWRITEBYTECODE=1
    python3 tools/alert_grid.py --summary captures/*.txt     # counts, residual histograms
    python3 tools/alert_grid.py --alerts  captures/*.txt     # every alert word, phases (appendix A)
    python3 tools/alert_grid.py --starts  captures/*.txt     # first alert of each run (appendix B)
    python3 tools/alert_grid.py --gaps    captures/*.txt     # repeat gaps and their histogram
    python3 tools/alert_grid.py --zeros   captures/*.txt     # every non-scan zero with a cause note
    python3 tools/alert_grid.py --events  captures/2026-12-06_172359*.txt 20 140
    python3 tools/alert_grid.py --words   captures/2026-12-06_182924*.txt 1045 1100

`--events` is `timeline.py` plus the non-scan zeros, with n, m41, phase-bit position
and scan position on every line; the per-event tables of sections 3 to 5 were read from
it. Four short scripts that only re-count the output of the tool's functions are in
appendix C (they were run from a scratch folder and are reproduced whole).

### 1.3 Raw-sample checks

Three captures were decoded again from the raw samples, at the stored threshold and at
a stricter one:

    python3 tools/decode_atl.py captures/<id>_*.csv.zst --ch diff --uniq [--thr 1.1]

| Capture | `--thr 0.8` against the stored `.txt` | Lines checked at `--thr 1.1` (valid check bytes) |
|---|---|---|
| `2026-12-06_195129` | identical (0 lines differ) | 48111.495 `1000`, 48136.495 `100a` (zero, alert 0A); 53236.272 `0000` after a filler (the lone zero 204 polls later) |
| `2026-12-06_182924` | identical | 27331.935 `0870`, 27381.933 `0858`, 27431.930 `0838`: the `85=8`, `83=8` of the held conference in scan order after `87=0` |
| `2026-12-06_174738` | identical | 69600.607 `0000`, 69625.607 `1096`: the reminder 96 with its zero, 13 to 14 polls off the tick grid |

The tick grid itself rests on about 500 words in 100 captures, so a decoding error in a
few lines could not make it.

### 1.4 Limits

- One tap. Whether the tick is one clock for the whole control unit or one per station
  cannot be seen [?]. Chris heard a returned transfer ring at two sets "out of step"
  (`BEHAVIOUR-SEQUENCES.md` C.6), which a common tick does not forbid: the two sets
  count their five ticks from different starts.
- The grid of a capture is only known where something was sent on it. Across a silent
  minute the slip (section 2.4) is not known to better than a few polls.
- Power-off captures (`2026-12-06_204241`, `204825`) restart the grid; residuals across
  the power cycle mean nothing.

## 2. Question 1: the ring grid

### 2.1 One 41-poll grid for all ringing alerts and lone zeros [M]

Residual against the previous grid observation, all captures (`--summary`):

| Class | n | inside -2 to +3 | Reading |
|---|---|---|---|
| R, ringing alerts | 245 | 222 (91 %) | on the grid |
| L, lone zeros | 181 | 151 (83 %) | on the grid |
| K, key-caused alerts (control) | 39 | 3 (8 %) | not on it, as expected |
| E, zero before a lamp block (control) | 21 | 2 (10 %) | not on it |
| S, zero ending a signal beep (control) | 12 | 3 (25 %) | not on it |
| Q, doubtful zeros | 56 | 14 (25 %) | mostly not ticks |
| chance | | 15 % | |

R residuals: -2:13, -1:18, 0:127, +1:30, +2:25, +3:9, +4:6, +5:5, others 12 (most of
them the hold reminders of section 4 and the power-cycle captures).

Captures in which alerts of different kinds and separate calls share the phase (m41 of
each observation in order; L = lone zero):

| Capture | Sequence |
|---|---|
| `2026-12-05_232746` | 8F @11, @11, @11, L @11, L @11 |
| `2026-12-06_224021` | 0E @40 x3, then program reminder 83 @40 x2 (the reminder took over the running count), 8F @3 x2, 97 @4 x3, L @4 |
| `2026-12-06_172359` | 8F @35, L @34, L @36, 97 @37, L @39, L @38, 8F @1 (41 + 1), L @0, 97 @1, L @1, 8F @6, L @5: three calls in 140 s on one grid that slipped 12 polls |
| `2026-12-06_230454` | 8F @40, L @1, 0A @39, L @39, 83 @1, 8F @3, 97 @3 x2, 93 @3, L @3, 97 @3 x2 |
| `2026-12-06_194818` | 8F @38, @37, @37, 97 @38, @37, 97 @39, @37, @38, L @0, 97 @1, @1, L @1 |
| `2026-12-06_022302` | no alert at all; eleven lone zeros, each after a lift of the handset: @7, 7, 7, 9, 11, 11, 11, 12, 11, 12, 12 |
| `2026-12-06_161045` | 8F @32, 93 @37, L @35, 97 @35 x2, 93 @40, L @40, 97 @40 |

Independent test: the first alert of a run against the last grid observation *before*
that run (appendix B, columns k and res). Inside -3 to +5: outside ring 16 of 16,
transfer ring 24 of 25, 0E 2 of 2, 8B 3 of 3, 93 5 of 5, 0A 3 of 3, program reminder 23
of 26 (two of the three misses are the power-cycle captures). Exceptions: 97 in
`2026-12-06_190557` at 32.568 s (-13), 83 in `2026-12-06_231453` at 34.391 s (+6).

Control cases, same captures: the hold reminders 96 / 92 (2 of 7 inside, section 4)
and the key-caused alerts (3 of 39).

### 2.2 The five-tick count is per run, not free-running [M]

For every run start that has an earlier ringing alert within 2000 polls in the same
capture (appendix C, `cycle5.py`): ticks since that alert, modulo 5.

| ticks mod 5 | 0 | 1 | 2 | 3 | 4 | n |
|---|---|---|---|---|---|---|
| run starts | 8 | 23 | 13 | 11 | 13 | 68 |

A free-running 5.125 s grid would put all 68 in column 0. Example: `2026-12-06_002638`,
8F at n = 355, transfer ring 97 at n = 642: 287 polls = 7 ticks.

What does carry over [M1 each]: a reminder or ring that begins while the count of
another alert is still running continues that count. `2026-12-06_224021`: 0E, 0E, 0E,
83, 83 all 205 polls apart. `2026-12-06_234457`: 2F then 37 after 204 polls.
`2026-12-06_191715`: 93 then 97 after 205.

### 2.3 Repeat gaps

`--gaps`, 158 gaps inside runs:

| | 202 | 203 | 204 | 205 | 206 | 207 | 208 | n | mean |
|---|---|---|---|---|---|---|---|---|---|
| first gap of a run | 2 | 11 | 9 | 38 | 5 | 3 | 0 | 68 | 204.6 |
| later gaps, something else happened at this set | 0 | 0 | 1 | 40 | 9 | 6 | 1 | 57 | 205.40 |
| later gaps, nothing else at this set | 0 | 0 | 0 | 25 | 5 | 2 | 1 | 33 | 205.36 |

- **Short gaps (5.050 to 5.100 s)** are the first gap of a run in 22 of 23 cases. The
  first alert is sent 1 to 3 polls after its tick because other words (the lamp words
  of the call, the lamp block of program mode) go out first; the second alert is on
  the tick [M].
- **Long gaps (5.150 to 5.200 s)** are slips of the grid: every later observation keeps
  the new phase (for example 97 @26 x5, @29, @30 in `2026-12-06_002638`; 83 @10 x5,
  @11, @12, @12 in `2026-12-05_010130`). The grid never returns [M].
- Against the phase-bit position of the first alert (quarters of the 20-poll half
  period): long gaps 7 / 8 / 11 / 6, 205-poll gaps 27 / 27 / 28 / 20. Against the scan
  position (quarters of the 88-poll pass): long 6 / 11 / 7 / 8, 205-poll 26 / 34 / 21 /
  20. No correlation with either [M].

### 2.4 Slip rate

Appendix C, `drift.py`: 395 consecutive grid observations, 3003 ticks, summed residual
+222 polls.

| | pairs | ticks | polls per tick |
|---|---|---|---|
| all | 395 | 3003 | +0.074 (mean tick 41.07 polls = 1.0268 s; ring period 5.134 s) |
| a status-word change at this set in between | 273 | 2198 | +0.086 |
| none | 122 | 805 | +0.042 |

Slips are twice as frequent while keys or the hook switch are worked at the tapped set
[M]. Reading [I]: the tick is counted by the control unit's program and comes late when
the program is busy; activity at other stations (not visible on one tap) would do the
same, which would account for slips in quiet stretches. One oddity [?]: in both
ring-choice captures the slipped gaps are those of the codes C3, E3, 03, 23 (section 7).

## 3. Question 2: lamp word to first alert

Appendix B lists every run start: capture, time, code, tick phase, the lamp word that
announced the call (first change of a lamp 81-8A to 4 or 6 in the 45 polls before the
alert), the delay, and the independent residual.

| Alert | n | Delay, lamp word to alert word | Spread over 0.25 s bins (from -0.125 s) |
|---|---|---|---|
| outside ring 8F / 2F | 54 | -0.025 to +1.000 s | 4, 13, 14, 18, 5 |
| transfer ring 97 / 37 | 20 | -0.025 to +0.975 s | 3, 4, 7, 4, 2 |
| intercom ring 0E | 3 | +0.675 to +0.975 s | |
| 8B, 93, 0A (subdued, once) | 11 | +0.125 to +0.925 s | |
| program reminder (against the first line lamp word of the mode) | 55 | -0.125 to +0.900 s | 18, 14, 11, 11, 1 |

The delay is the wait for the next tick: it fills one tick period (0 to 41 polls) and
no more, and the alert lands on the grid fixed by earlier, unrelated observations
(section 2.1) [M]. A negative delay is a tick that fell while the lamp words were
going out; the alert then precedes its lamp word by one poll (`2026-12-05_232746`,
`2026-12-06_172359` at 50.162 s, `2026-12-06_194818` at 23.532 s, `2026-12-06_195524`,
`2026-12-06_211530` at 23.961 s, `2026-12-06_224021` at 43.159 s).

The longest, +1.000 s, is `2026-12-06_181937` at 4.295 s (`83=6` at n = 131, alert at
n = 171). `BEHAVIOUR-SEQUENCES.md` B.5 gives +0.97 s as the maximum.

## 4. Questions 3 and 4: Transfer Return and the hold reminder

### 4.1 Transfer Return, sender's view

"Return" = the 0x0000 that opens the return (class E), followed at once by `83=4`,
marker lamp 0, `83=6`. Poll indexes; press and release of the last digit; all on line
11 (10-button) except `2026-12-06_003027` (BIS-34D on line 11).

| Capture | Count | Transfer key | Last digit, press / release | Hang-up | Return | Release to return | Polls after the sender's last tick | 97 after the return |
|---|---|---|---|---|---|---|---|---|
| `2026-12-06_173829` | 1 (`*21`) | 232 | 260 / 266 | 294 (after the return) | 291 (7.273 s) | 25 = 0.625 s | 17 | +0.625 s |
| `2026-12-06_173551` | 3 (`*23`) | 588 | 627 / 634 | 688 | 1141 (28.540 s) | 507 = 12.675 s | 35 | +0.175 s |
| `2026-12-06_171555` | 3 (not set) | 835 (second) | 869 / 877 | 944 | 1444 (36.104 s) | 567 = 14.175 s | 23 | +0.475 s |
| `2026-12-06_172359`, first | 3 (not set) | 1302 | 1371 / 1376 | 1431 | 2004 (50.112 s) | 628 = 15.700 s | 0 to 2 | +0.050 s |
| `2026-12-06_172359`, second (target on Do Not Disturb) | 3 (not set) | 4699 | 4726 / 4730 | 4899 | 5352 (133.808 s) | 622 = 15.550 s | 21 | +0.525 s |
| `2026-12-06_003027` | 3 (factory) | 466 | 536 / 542 | 601 | 1276 (31.905 s) | 734 = 18.350 s | 36 | +0.150 s |
| `2026-12-06_173954` | 5 (`*25`) | 299 | 380 / 385 | 462 (Speaker off) | 1262 (31.548 s) | 877 = 21.925 s | 21 | +0.525 s |

The documents quote release to the `83=4` word, one poll later (0.65, 12.70, 14.20,
15.57, 18.4, 21.95 s); the two agree.

- **The return is not on the sender's tick grid** (column 8: 17, 35, 23, 0, 21, 36, 21
  polls after a tick; one of seven on it) [M]. Only the alert 97 that follows waits for
  the tick, which is the "0.1 to 0.6 s later" of C.6.
- **It is not a whole number of ticks or ring periods after the last digit**: in ticks
  0.6, 12.3, 13.8, 15.3, 15.1, 17.9, 21.3; in 5.125 s periods 0.12, 2.47, 2.77, 3.06,
  3.03, 3.58, 4.28. Refuted: "the return waits for the ring grid" as the explanation of
  the spread at count 3 [M].
- Not timed from the hang-up either: return minus hang-up at count 3 is 453, 500, 573,
  453, 675 polls. With count 1 the return came before the hang-up (as C.6 says).
- Within one capture the timer repeats: 15.70 and 15.55 s in `2026-12-06_172359`, one
  target ringing and one on Do Not Disturb [M1]. So it is a timer and not a count of
  rings actually sent to the target.
- Between captures at count 3 it ranges from 12.675 to 18.350 s. Not explained [?].

`2026-12-06_002638` (target's view): the two long gaps (208 and 206 polls) that the
log took as the trace of the return, "about 26 s" after the transfer arrived, are
ordinary grid slips. A slip of that size occurs in 32 of 158 repeat gaps. Nothing in
that capture marks the return, so the 26 s figure has no support [I].

### 4.2 Hold reminder, and the reminder when Transfer Return is off

| Capture | Start key (first poll) | Hang-up | First reminder | After the key | After the hang-up | m41 of the reminder / of the grid nearby |
|---|---|---|---|---|---|---|
| `2026-12-05_235934` | Hold, n = 1724 (43.105 s) | 1777 | 96, n = 4132 (103.302 s) | 2408 = 60.200 s | 2355 = 58.875 s | 31 / 30 to 32: on it |
| `2026-12-06_183326` | Hold, 303 (7.586 s) | 390 | 96, 2785 (69.633 s) | 2482 = 62.050 s | 2395 = 59.875 s | 37 / 29 (2500 polls earlier) |
| `2026-12-06_224935` | Hold, 1781 (44.529 s) | never | 92, 4134 (103.351 s) | 2353 = 58.825 s | - | 33 / 22 to 24 (2700 polls earlier) |
| `2026-12-06_225745` | Hold, 431 (10.797 s) | 469 | 96, 2935 (73.394 s) | 2504 = 62.600 s | 2466 = 61.650 s | 23 / 23: on it |
| `2026-12-06_174738` | Transfer (`*20`), 336 (8.403 s) | 392 | 96, 2785 (69.626 s) | 2449 = 61.225 s | 2393 = 59.825 s | 37 / 4 before (n = 291), 10 after (n = 2880): off it by 13 to 14 polls |

Repeats, `2026-12-06_183326`: 96 at n = 2785, 5299, 7811: gaps 2514 and 2512 polls
(62.850, 62.800 s).

- **Not on the tick grid** [M]: `2026-12-06_174738` has grid observations on both sides
  of the reminder and it is 13 to 14 polls off; the three reminders of
  `2026-12-06_183326` have phases 37, 9, 20. Two of the five first reminders are on the
  grid, which chance allows.
- **The repeat is not a multiple of any known period** [M]: 2513 polls = 61.3 ticks =
  12.26 ring periods = 28.6 lamp scans = 62.8 phase-bit periods.
- **No hang-up is needed**: the 92 of `2026-12-06_224935` came with the handset off the
  cradle throughout [M1]. So the timer does not start at the hang-up. Timed from the
  key, the three on-hook cases still spread over 2.4 s (60.20, 62.05, 62.60 s), so the
  key alone does not give a constant either.
- **Every first reminder is shorter than the repeat**, by 0.2 to 4.0 s (2504, 2482,
  2449, 2408, 2353 against 2513 polls) [M].

Hypothesis [I], untested: the reminder is counted on a second, free-running, slower
beat. A first interval "repeat minus a random 0 to 4 s" is what a count of beats of
about 4.2 s (15 to the 62.8 s) or 5.2 s (12 to the 62.8 s) gives when the first beat
comes at a random moment after the key. Two things point the same way, neither strong:

- 62.8 s / 15 = 4.19 s, and the caller's intercom ringing tone has a 4.21 s cadence with
  1.05 s on (`BEHAVIOUR.md` R10; `SOUNDS.md`); the failed Call Pickup timer is 4.2 s.
  That would be a "slow second" of 1.047 s (41.87 polls): 60 of them = 62.8 s, 4 = 4.19 s.
- The two returns of `2026-12-06_172359` are 3348 polls apart = 79.97 x 41.87 polls,
  a whole number of the same unit to 1.3 polls (chance of such a fit is about 6 %).
  On a 5 x 1.047 s beat the release-to-return figures of 4.1 would be 0.12, 2.42,
  2.71, 3.00, 2.97, 3.51, 4.19 beats: "return at beat number count" fits five of seven,
  one sits on the edge, and `2026-12-06_003027` does not fit.

What would test it: two holds started at different moments in one capture (their
reminders must then be a whole number of beats apart), or several transfers at one
count in one capture (`OPEN.md` B-25, B-26). Odd coincidence, probably nothing: in
`2026-12-06_174738` and `2026-12-06_183326` the alert 96 is at poll 2785 of the
capture in both (69.626 and 69.633 s).

## 5. Question 5: Hold of a conference [M]

The second step is carried by the lamp scan. Control words (fillers left out) from the
Hold key to the second step, `--words`:

    2026-12-06_182657, first press (Hold seen n = 1114)
    1120:0837 1121:0857 1122:0837 1123:0833 1124:0857 1125:0853 1126:0831 1127:08e0 1131:08f0 1133:0000
    1135:0185 1137:0190 1139:0a10 ... 1161:0ac0 1163:0910 ... 1185:09c0 1187:08a0 1189:0880 1191:0860
    1193:0840 1195:0820 1197:0890 1199:0870 1201:0858 1203:0838 1205:0810

    2026-12-06_182657, second press (Hold seen n = 1514)
    1520:0837 ... 1526:0831 1527:0a90 1528:0aa0 ... 1556:09c0 1558:08a0 1560:0880 1562:0860 1564:0840
    1566:0820 1568:0890 1570:0870 1572:0858 1574:0838 1576:0810

    2026-12-06_182924 (Hold seen n = 1049)
    1055:0837 ... 1061:0831 1062:0930 1063:0940 ... 1079:09c0 1081:08a0 1083:0880 1085:0860 1087:0840
    1089:0820 1091:0890 1093:0870 1095:0858 1097:0838 1099:0810

In all three the words `85=8` and `83=8` stand in the scan between `87=0` and `81=0`,
two polls apart, exactly where the scan order of `PROTOCOL.md` 4.1 puts lamps 85 and
83. The immediate words stop at `83=1`; the control unit then changes its lamp table
without sending anything, and the scan delivers it.

| Press | Scan position at the Hold key (polls since `19=0`) | Polls to the scan slot of lamp 85 | Measured, key to `85=8` | `83=1` to `85=8` |
|---|---|---|---|---|
| `2026-12-06_182657`, 27.866 s | 73 | 79 (next pass) | 87 = 2.175 s | 75 = 1.875 s |
| `2026-12-06_182657`, 37.865 s | 16 | 48 | 58 = 1.450 s | 46 = 1.150 s |
| `2026-12-06_182924`, 26.232 s | 28 | 36 | 46 = 1.150 s | 34 = 0.850 s |

Measured = predicted + 8 to 10 polls, the time the seven immediate words and the key
release hold the scan up. The wait can be anything from about 0.2 to 2.4 s. Phase-bit
position at the second step: 4, 15, 8 polls: unrelated. Tick phase: 12, 14, 29 against
a grid at 31 to 32 and 35 to 39: unrelated.

Not looked for: other lamp changes that are left to the scan in the same way.

## 6. Question 6: Speaker press in program mode [M]

Appendix C, `q6.py`. "Extra" = the word sent for the press; "regular" = on the grid.

| Capture | Presses | Press to extra | Extra to next regular | Regular to regular across the press |
|---|---|---|---|---|
| `2026-12-05_235336` | 8 | 75 ms (7), 100 ms (1) | 3.025 to 3.600 s | 205, 206, 207, 206, 206, 205, 205, 205 polls |
| `2026-12-06_230208` | 8 | 75 ms (6), 100 ms (2) | 3.125 to 3.700 s | 205, 205, 206, 207, 206, 205, 205, 205 |
| `2026-12-06_012437` | 1 | 75 ms | 2.825 s | 205 |

The grid is not restarted by the press: 17 of 17 regular reminders stay within 2 polls
of the old grid. The "3.2 s" is the rest of the running period; it was 2.8 to 3.7 s
here only because Chris pressed 1.4 to 2.3 s after a reminder each time.

Observation [?]: in both eight-press captures the gaps of 206 and 207 polls are those
that end in the codes C3 (once), E3, 03 and 23; the gaps ending in 43, 63, 83, A3 are
205. Six slips in 17 gaps is the ordinary rate (section 2.3), so this may be chance.

## 7. Question 7 (A-4): the 0x0000 word

### 7.1 Recount [M]

`--summary`: 3629 0x0000 words in the 124 captures.

| Kind | Count |
|---|---|
| in the scan's own slot (between `8F=x` and `18=x`) | 2930 |
| one poll before an alert word | 368 |
| lone, class L | 217 |
| before a lamp block, class E | 21 |
| ending a signal beep, class S | 20 |
| doubtful, next to the scan slot, class Q | 73 |

Alert words: 370 words have the form; 368 follow a 0x0000 one poll earlier. The other
two are the known decoder artefact "recording starts in the middle of a poll" (first
line `C 0042 2b S - no-reply` of `2026-12-06_153709` and `2026-12-06_154814`), not
alert words. So 368 of 368, no exception, as `PROTOCOL.md` 4.4 says. Codes: 83 x139,
8F x68, 97 x55, 05 x16, A3 x12, D6 x9, 0E x8, 96 x7, 23 x6, 37 x6, 2F x5, 93 x5, 01 x4,
03 x4, 43 x4, 63 x4, C3 x4, E3 x4, 0A x3, 8B x3, 92 x1, BE x1 (22 codes).

### 7.2 The lone zero after 0A is a ring tick with the alert left out [M]

| Once-only alert | Capture, time | Next word on its grid |
|---|---|---|
| 0A | `2026-12-06_195129`, 48.136 s | lone 0x0000 at 53.236 s (+204 polls) |
| 0A | `2026-12-06_230454`, 18.424 s | lone 0x0000 at 23.524 s (+204) |
| 0A | `2026-12-06_180912`, 11.296 s | 0x0000 at 16.395 s (+204), which here falls in the scan's own slot, so it proves nothing |
| 8B | `2026-12-06_005158`, 26.443 s | lone 0x0000 at 31.543 s (+204) |
| 8B | `2026-12-06_005634`, 24.271 s | two zeros at 29.371 and 29.396 s (the scan's and one more; +204 / +205) |
| 8B | `2026-12-06_224935`, 30.305 s | lone 0x0000 at 35.455 s (+206) |
| 93 | `2026-12-06_160151`, 18.128 s | lone 0x0000 at 23.228 s (+204); alert 97 one more period later |
| 93 | `2026-12-06_161045`, 17.352 s | lone 0x0000 at 22.402 s (+202) |
| 93 | `2026-12-06_161045`, 46.126 s | lone 0x0000 at 51.225 s (+204) |
| 93 | `2026-12-06_230454`, 76.972 s | lone 0x0000 at 82.071 s (+204) |
| 93 | `2026-12-06_191715`, 36.803 s | alert 97 at 41.927 s (+205): the announcer had hung up, so the full ring went out instead |

(+204 = from the alert word to the zero; the zero-to-zero distance is one more.) It is
the same for all three subdued ring forms: where the repeat would have gone, the
control unit sends the 0x0000 and leaves the alert out. `PROTOCOL.md` 4.4 and
`BEHAVIOUR.md` R6 list it for 0A only.

### 7.3 The other lone zeros

`--zeros` prints each with a cause note.

- **First tick after going off hook** [M]: of 173 on-hook to off-hook transitions, 153
  are followed by a non-scan zero within 46 polls, 5 to 45 polls later and evenly
  spread (28 / 18 / 24 / 20 / 21 / 17 / 14 / 11 per 5-poll bin), on the grid (appendix
  C, `offhook.py`). 145 of the 217 L zeros are of this kind. It is sent whether or not
  anything was ringing (`2026-12-06_172359` at 63.487 s: idle set lifted). The 20
  misses are lifts shorter than the wait (`2026-12-06_211530`), lifts in program mode,
  and cases where the tick fell in the scan slot. This is also the "first 0000 after
  8F" that `timeline.py --alerts` prints when a ringing call is answered: the ring is
  stopped at the next tick, up to 1 s after the lift, not at the lift.
- **One ring period after a once-only alert**: 7.2.
- **Before a lamp block** (class E, 21): an arriving transfer, a returning transfer and
  an intercom ring open with 0x0000, then the lamp words, then at the next tick 0x0000
  and the alert. Not on the grid (2 of 21), so it is sent with the event.
- **End of a signal beep** (class S, 20): on key release, not on the grid.
- **Start-up**: the 0x0000 at power-on and attach (`PROTOCOL.md` 3.3).
- **58 others**, most on the grid (for example `2026-12-06_153709`, `210659`, `211107`,
  `195129`, `182211`). Cause not worked out [?]; activity at other stations and
  Speaker-key seizures are candidates.

So 0x0000 is a general "stop alert" sent at tick time whenever the alert state of the
set is settled anew, and the zero before each alert is the same word.

## 8. What is refuted, and what disagrees with the documents

Refuted:

- A free-running 5.125 s system grid for alerts (2.2).
- Each call starting its own timer at arrival (2.1, section 3).
- Transfer Return waiting for the ring grid, as the explanation of its spread (4.1).
- The hold reminder as a multiple of 5.125 s, 1.025 s or the 2.2 s scan, and as timed
  from the hang-up (4.2).
- A link between the conference-hold wait and the phase bit (section 5).
- A link between the 5.150 to 5.200 s gaps and phase bit or scan position (2.3).

Against existing text:

| Document | Says | This study |
|---|---|---|
| `PROTOCOL.md` 4.4 table, 0A; `BEHAVIOUR.md` R6 table | a lone 0x0000 5.1 s after 0A | the same after 8B and 93; and lone zeros are common (7.2, 7.3) |
| `PROTOCOL.md` 4.1 / 4.4, word 00 | "before each alert; in each scan; at power-on" | also at the first tick after off hook, one period after a once-only ring, before the lamp block of a transfer or intercom ring, at the end of a signal beep |
| `PROTOCOL.md` 4.4 rule 1; `BEHAVIOUR.md` R6, R10 | repeat 5.125 s, 5.05 to 5.2 s seen | 5 ticks of 41 polls on a grid that slips late; mean 5.134 s; short gaps only at the start of a run |
| `BEHAVIOUR.md` R6; `BEHAVIOUR-SEQUENCES.md` B.5 | first ring "not tied to its lamp word", -0.025 to +0.97 s, cause [?] | it waits for the next 1.025 s tick; range -0.025 to +1.000 s |
| `BEHAVIOUR-SEQUENCES.md` C.5 | first 97 0.1 to 0.65 s after the lamp words | -0.025 to +0.975 s, same cause |
| `BEHAVIOUR.md` R11 | alert 83 within 0.65 s of entering program mode | up to 0.900 s after the first line-lamp word (55 entries) |
| `BEHAVIOUR-SEQUENCES.md` C.12; `BEHAVIOUR.md` R10; `OPEN.md` B-3 | wait of 0.85 to 2.0 s, "why it varies is not known" | delivered by the lamp scan; 0.2 to 2.4 s possible (section 5) |
| `BEHAVIOUR-SEQUENCES.md` C.6, target row and the 26 s caveat; `captures/INDEX.md` row `2026-12-06_002638` | gaps of 5.199 and 5.150 s are the trace of the return, 26 s after arrival | ordinary slips; no trace of the return in that capture (4.1) |
| `BEHAVIOUR-SEQUENCES.md` C.6, `*20` row | 96 comes 61.1 s after the Transfer press | 61.225 s from the first poll that shows the key (61.05 s from `83=8`); the other two figures agree |
| `BEHAVIOUR-SEQUENCES.md` C.3 | "what starts the timer is not settled" | still open, but not the hang-up (4.2) |

## 9. Left open

- Is the tick one clock for the control unit or one per station? Needs two taps [?].
- What makes the grid slip; whether the C3 / E3 / 03 / 23 pattern is real.
- The timer behind Transfer Return and the hold reminder (4.2 hypothesis).
- The cause of 58 lone zeros.
- Which other lamp changes are left to the scan.

## Appendix A. Every alert word: time, code, time mod 5.125 s, tick phase

From `python3 tools/alert_grid.py --alerts captures/*.txt`, condensed. Each entry: time in
the capture (s), code, phase = (poll index mod 205) x 0.025 s, and after the @ the tick
phase m41. (K) marks a key-caused alert, (X) a decoder artefact that is not an alert.
Phases compare within a row only.

| Capture | Alert words |
|---|---|
| `2026-12-05_002323` | 5.105 83 5.100 @39; 10.229 83 5.100 @39; 26.704 83 1.075 @1 |
| `2026-12-05_002832` | 4.189 83 4.175 @2; 23.188 BE(K) 2.675 @24 |
| `2026-12-05_003355` | 32.353 05(K) 1.600 @22 |
| `2026-12-05_010130` | 6.496 83 1.350 @12; 11.571 83 1.300 @10; 16.695 83 1.300 @10; 21.820 83 1.300 @10; 26.945 83 1.300 @10; 32.070 83 1.300 @10; 37.220 83 1.325 @11; 42.369 83 1.350 @12; 47.494 83 1.350 @12 |
| `2026-12-05_133529` | 61.912 83 4.550 @17 |
| `2026-12-05_134154` | 69.931 83 3.300 @8; 70.906 83 4.275 @6; 71.981 83 0.225 @8; 77.056 83 0.175 @6; 86.331 83 4.325 @8; 91.405 83 4.275 @6 |
| `2026-12-05_222201` | 104.973 83 1.525 @19; 110.147 83 1.575 @21 |
| `2026-12-05_232746` | 6.457 8F 1.325 @11; 11.582 8F 1.325 @11; 16.707 8F 1.325 @11 |
| `2026-12-05_233244` | 10.849 8F 0.600 @23; 15.948 8F 0.575 @22; 44.697 97 3.700 @24 |
| `2026-12-05_233922` | 5.173 83 0.025 @0; 10.247 83 5.100 @39; 25.672 0E 0.025 @0; 30.796 0E 0.025 @0; 35.921 0E 0.025 @0; 41.046 0E 0.025 @0 |
| `2026-12-05_234746` | 18.112 8F 2.725 @26; 23.237 8F 2.725 @26; 28.361 8F 2.725 @26; 33.486 8F 2.725 @26 |
| `2026-12-05_235336` | 10.667 83 0.400 @15; 15.792 83 0.400 @15; 17.767 A3(K) 2.375 @12; 20.916 A3 0.400 @15; 23.041 C3(K) 2.525 @18; 26.066 C3 0.425 @16; 27.941 E3(K) 2.300 @9; 31.241 E3 0.475 @18; 32.791 03(K) 2.025 @39; 36.391 03 0.500 @19; 38.166 23(K) 2.275 @8; 41.540 23 0.525 @20; 43.365 43(K) 2.350 @11; 46.665 43 0.525 @20; 48.390 63(K) 2.250 @7; 51.790 63 0.525 @20; 53.365 83(K) 2.100 @1; 56.915 83 0.525 @20 |
| `2026-12-05_235934` | 25.406 8F 4.900 @31; 30.505 8F 4.875 @30; 35.630 8F 4.875 @30; 103.302 96 0.800 @31 |
| `2026-12-06_000351` | 24.265 96 3.750 @26 |
| `2026-12-06_000744` | 4.197 83 4.175 @2; 9.272 83 4.125 @0; 14.472 83 4.200 @3; 19.597 83 4.200 @3; 24.746 83 4.225 @4; 29.846 83 4.200 @3; 41.146 8F 0.125 @4 |
| `2026-12-06_001108` | 3.891 83 3.875 @31; 8.965 83 3.825 @29; 14.090 83 3.825 @29 |
| `2026-12-06_001556` | 1.417 83 1.400 @14; 6.467 83 1.325 @11; 11.592 83 1.325 @11; 16.716 83 1.325 @11; 21.866 83 1.350 @12 |
| `2026-12-06_001956` | 6.309 05(K) 1.175 @5; 7.609 05(K) 2.475 @16 |
| `2026-12-06_002434` | 12.130 05(K) 1.875 @33; 14.555 05(K) 4.300 @7; 21.354 01(K) 0.850 @33; 24.379 01(K) 3.875 @31 |
| `2026-12-06_002638` | 8.892 8F 3.750 @26; 16.067 97 0.675 @26; 21.191 97 0.675 @26; 26.316 97 0.675 @26; 31.441 97 0.675 @26; 36.566 97 0.675 @26; 41.765 97 0.750 @29; 46.915 97 0.775 @30; 79.789 8F 2.900 @33; 85.913 97 3.900 @32 |
| `2026-12-06_003027` | 8.481 8F 3.350 @10; 32.055 97 1.300 @10; 37.205 97 1.325 @11 |
| `2026-12-06_005158` | 9.019 8F 3.875 @31; 26.443 8B 0.800 @31 |
| `2026-12-06_005634` | 8.797 8F 3.650 @22; 24.271 8B 3.750 @26 |
| `2026-12-06_010019` | 8.559 8F 3.425 @13 |
| `2026-12-06_011212` | 9.122 83 3.975 @35 |
| `2026-12-06_011535` | 6.107 83 0.975 @38; 26.431 D6(K) 0.800 @31; 27.356 D6(K) 1.725 @27; 31.205 D6(K) 0.450 @17 |
| `2026-12-06_012437` | 20.180 83 4.800 @27; 22.480 A3(K) 1.975 @37; 25.305 A3 4.800 @27; 30.430 A3 4.800 @27; 35.555 A3 4.800 @27; 40.679 A3 4.800 @27; 45.804 A3 4.800 @27; 50.979 A3 4.850 @29; 57.104 A3 0.725 @28; 69.503 D6(K) 2.875 @32; 70.053 D6(K) 3.425 @13; 71.853 D6(K) 0.100 @3; 72.253 D6(K) 0.500 @19; 78.153 D6(K) 1.275 @9; 78.878 D6(K) 2.000 @38 |
| `2026-12-06_022613` | 6.463 83 1.325 @11; 11.538 83 1.275 @9; 16.662 83 1.275 @9; 21.787 83 1.275 @9; 55.636 83 4.375 @10; 60.760 83 4.375 @10; 65.885 83 4.375 @10; 71.010 83 4.375 @10 |
| `2026-12-06_022902` | 4.702 8F 4.700 @23; 9.802 8F 4.675 @22 |
| `2026-12-06_023042` | 5.364 8F 0.225 @8; 10.464 8F 0.200 @7 |
| `2026-12-06_023736` | 18.214 05(K) 2.825 @30 |
| `2026-12-06_024237` | 7.550 83 2.425 @14 |
| `2026-12-06_140241` | 7.319 83 2.175 @4; 21.668 83 1.150 @4 |
| `2026-12-06_143850` | 3.956 8F 3.950 @34; 9.056 8F 3.925 @33; 14.206 8F 3.950 @34; 19.355 8F 3.975 @35 |
| `2026-12-06_152611` | 5.272 83 0.125 @4 |
| `2026-12-06_153237` | 41.143 8F 0.125 @4 |
| `2026-12-06_153709` | 0.000 42(X) 0.000 @0; 49.347 05(K) 3.225 @5; 50.347 05(K) 4.225 @4; 51.697 05(K) 0.450 @17; 52.697 05(K) 1.450 @16 |
| `2026-12-06_153912` | 4.005 8F 4.000 @36; 10.130 97 5.000 @35; 15.254 97 5.000 @35 |
| `2026-12-06_154814` | 0.000 42(X) 0.000 @0; 6.249 83 1.125 @3; 11.374 83 1.125 @3; 16.499 83 1.125 @3 |
| `2026-12-06_155053` | 2.942 83 2.925 @34; 8.067 83 2.925 @34; 13.192 83 2.925 @34; 18.317 83 2.925 @34 |
| `2026-12-06_160151` | 3.729 8F 3.725 @25; 18.128 93 2.750 @27; 28.378 97 2.750 @27 |
| `2026-12-06_161045` | 3.903 8F 3.900 @32; 17.352 93 1.975 @37; 28.576 97 2.950 @35; 33.701 97 2.950 @35; 46.126 93 0.000 @40; 55.350 97 4.100 @40 |
| `2026-12-06_162519` | 7.889 83 2.750 @27; 13.038 83 2.775 @28; 18.163 83 2.775 @28 |
| `2026-12-06_162823` | 14.489 83 4.225 @4; 19.639 83 4.250 @5; 30.963 8F 0.200 @7 |
| `2026-12-06_163143` | 3.515 83 3.500 @16; 8.640 83 3.500 @16; 14.790 83 4.525 @16; 19.914 83 4.525 @16; 30.164 83 4.525 @16; 35.289 83 4.525 @16 |
| `2026-12-06_170827` | 81.818 8F 4.925 @32 |
| `2026-12-06_171555` | 14.005 8F 3.750 @26; 36.579 97 0.700 @27; 41.703 97 0.700 @27; 46.828 97 0.700 @27 |
| `2026-12-06_172359` | 28.588 8F 2.950 @35; 50.162 97 4.025 @37; 108.710 8F 1.075 @1; 134.333 97 1.075 @1; 168.282 8F 4.275 @6 |
| `2026-12-06_173551` | 9.266 8F 4.125 @0; 28.715 97 3.075 @40; 33.864 97 3.100 @0 |
| `2026-12-06_173829` | 3.824 8F 3.825 @29; 7.898 97 2.775 @28; 13.023 97 2.775 @28; 18.148 97 2.775 @28 |
| `2026-12-06_173954` | 4.349 8F 4.350 @9; 32.073 97 1.325 @11; 37.198 97 1.325 @11 |
| `2026-12-06_174738` | 4.204 8F 4.200 @3; 69.626 96 3.000 @37 |
| `2026-12-06_180552` | 4.224 8F 4.225 @4 |
| `2026-12-06_180912` | 4.146 8F 4.125 @0; 11.296 0A 1.025 @40 |
| `2026-12-06_181526` | 3.798 8F 3.775 @27; 11.973 97 1.700 @26; 17.098 97 1.700 @26; 22.272 97 1.750 @28 |
| `2026-12-06_181731` | 3.847 8F 3.825 @29 |
| `2026-12-06_181937` | 4.295 8F 4.275 @6; 20.694 8F 0.175 @6 |
| `2026-12-06_182348` | 3.861 8F 3.850 @30 |
| `2026-12-06_182657` | 3.917 8F 3.900 @32 |
| `2026-12-06_182924` | 3.983 8F 3.975 @35 |
| `2026-12-06_183326` | 3.836 8F 3.825 @29; 69.633 96 3.000 @37; 132.480 96 4.350 @9; 195.277 96 0.525 @20 |
| `2026-12-06_185139` | 2.694 83 2.675 @24; 10.893 83 0.625 @24; 28.417 8F 2.775 @28; 41.717 83 0.700 @27; 46.842 83 0.700 @27 |
| `2026-12-06_185503` | 23.918 8F 3.400 @12 |
| `2026-12-06_190225` | 7.654 83 2.525 @18; 12.828 83 2.575 @20 |
| `2026-12-06_190557` | 32.568 97 1.800 @30 |
| `2026-12-06_191715` | 9.054 8F 3.925 @33; 16.279 97 0.900 @35; 21.403 97 0.900 @35; 36.803 93 0.925 @36; 41.927 97 0.925 @36; 47.052 97 0.925 @36 |
| `2026-12-06_192057` | 4.120 8F 4.100 @40; 13.319 97 3.050 @39; 18.494 97 3.100 @0; 23.669 97 3.150 @2; 28.794 97 3.150 @2; 49.468 0E 3.325 @9 |
| `2026-12-06_192356` | 3.333 83 3.325 @9; 8.408 83 3.275 @7; 13.532 83 3.275 @7; 35.131 83 4.375 @10; 40.256 83 4.375 @10; 45.381 83 4.375 @10; 50.506 83 4.375 @10 |
| `2026-12-06_192704` | 0.318 83 0.300 @11; 5.443 83 0.300 @11 |
| `2026-12-06_194818` | 2.008 8F 2.000 @38; 7.107 8F 1.975 @37; 12.232 8F 1.975 @37; 23.532 97 3.025 @38; 28.631 97 3.000 @37; 29.706 97 4.075 @39; 34.781 97 4.025 @37; 39.931 97 4.050 @38; 51.306 97 0.050 @1; 56.430 97 0.050 @1 |
| `2026-12-06_195129` | 48.136 0A 2.000 @38 |
| `2026-12-06_195524` | 3.212 8F 3.200 @4 |
| `2026-12-06_202901` | 0.531 83 0.525 @20; 5.656 83 0.525 @20; 35.529 83 4.775 @26; 40.654 83 4.775 @26; 45.779 83 4.775 @26 |
| `2026-12-06_203434` | 3.022 83 3.000 @37; 43.045 83 2.025 @39 |
| `2026-12-06_203952` | 0.695 83 0.675 @26; 5.769 83 0.625 @24; 8.844 83 3.700 @24; 32.493 83 1.725 @27 |
| `2026-12-06_204241` | 20.101 83 4.750 @25 |
| `2026-12-06_204825` | 2.390 83 2.375 @12; 7.464 83 2.325 @10; 12.639 83 2.375 @12; 17.764 83 2.375 @12; 22.889 83 2.375 @12; 29.038 83 3.400 @12; 72.285 83 0.525 @20; 77.434 83 0.550 @21; 92.884 83 0.625 @24 |
| `2026-12-06_205741` | 6.810 83 1.675 @25; 11.935 83 1.675 @25; 17.060 83 1.675 @25; 68.182 05(K) 1.550 @20; 73.682 05(K) 1.925 @35; 79.957 01(K) 3.075 @40; 92.406 05(K) 0.150 @5; 96.431 05(K) 4.175 @2 |
| `2026-12-06_210216` | 2.471 83 2.450 @15 |
| `2026-12-06_210404` | 1.944 83 1.925 @35; 6.994 83 1.850 @32; 12.118 83 1.850 @32; 17.243 83 1.850 @32; 22.393 83 1.875 @33; 27.518 83 1.875 @33; 32.642 83 1.875 @33; 37.767 83 1.875 @33; 42.892 83 1.875 @33; 48.017 83 1.875 @33; 53.142 83 1.875 @33 |
| `2026-12-06_210659` | 4.288 83 4.275 @6; 9.413 83 4.275 @6 |
| `2026-12-06_211530` | 2.362 8F 2.350 @11; 23.961 8F 3.450 @14; 38.410 8F 2.525 @18 |
| `2026-12-06_224021` | 10.261 0E 0.000 @40; 15.386 0E 0.000 @40; 20.511 0E 0.000 @40; 25.635 83 0.000 @40; 30.760 83 0.000 @40; 43.159 8F 2.150 @3; 48.284 8F 2.150 @3; 54.459 97 3.200 @4; 59.584 97 3.200 @4; 64.708 97 3.200 @4 |
| `2026-12-06_224935` | 5.956 05(K) 0.825 @32; 13.931 8F 3.675 @23; 30.305 8B 4.675 @22; 103.351 92 0.850 @33 |
| `2026-12-06_225745` | 6.772 8F 1.625 @23; 73.394 96 1.625 @23 |
| `2026-12-06_230208` | 2.095 83 2.075 @0; 4.095 A3(K) 4.075 @39; 7.220 A3 2.075 @0; 8.770 C3(K) 3.625 @21; 12.345 C3 2.075 @0; 13.870 E3(K) 3.600 @20; 17.495 E3 2.100 @1; 19.020 03(K) 3.625 @21; 22.669 03 2.150 @3; 24.194 23(K) 3.675 @23; 27.819 23 2.175 @4; 29.394 43(K) 3.750 @26; 32.944 43 2.175 @4; 34.369 63(K) 3.600 @20; 38.069 63 2.175 @4; 39.944 83(K) 4.050 @38; 43.193 83 2.175 @4 |
| `2026-12-06_230454` | 6.150 8F 1.025 @40; 18.424 0A 3.050 @39; 32.849 83 2.100 @1; 59.548 8F 3.175 @3; 65.697 97 4.200 @3; 70.822 97 4.200 @3; 76.972 93 0.100 @3; 86.196 97 4.200 @3; 91.321 97 4.200 @3 |
| `2026-12-06_230946` | 8.984 05(K) 3.850 @30; 14.059 01(K) 3.800 @28 |
| `2026-12-06_231453` | 34.391 83 3.625 @21 |
| `2026-12-06_233356` | 2.774 23 2.750 @27; 7.898 23 2.750 @27; 22.298 2F 1.775 @29; 27.398 2F 1.750 @28; 32.522 2F 1.750 @28 |
| `2026-12-06_234331` | 8.597 2F 3.450 @14; 16.771 37 1.375 @13; 21.896 37 1.375 @13; 27.021 37 1.375 @13 |
| `2026-12-06_234457` | 9.043 2F 3.900 @32; 14.143 37 3.875 @31; 19.267 37 3.875 @31; 24.442 37 3.925 @33 |
| `2026-12-07_000014` | 4.455 83 4.450 @13; 9.579 83 4.450 @13; 14.754 83 4.500 @15; 37.328 83 1.450 @16 |

## Appendix B. First alert of each run against its lamp word

`python3 tools/alert_grid.py --starts captures/*.txt`, whole output.

```
# first alert of each run. lamp = first change of a lamp 81-8A to 4 or 6 in the 45 polls before
# the alert (or 10 after). delay = alert word minus lamp word. k / res: against the previous grid
# observation of the capture (an earlier run or a lone zero), so independent of this run.
# capture id        t_s      n code m41  lamp_word   delay_s   k  res  run_len
2026-12-05_002323     5.105    204  83  39  83=4 @178    +0.650            2
2026-12-05_002323    26.704   1068  83   1  83=6 @1063   +0.125   16   +3  1
2026-12-05_002832     4.189    167  83   2  83=4 @140    +0.675            1
2026-12-05_010130     6.496    259  83  12  83=6 @257    +0.050            9
2026-12-05_133529    61.912   2437  83  17  83=4 @2425   +0.300   13   +0  1
2026-12-05_134154    69.931   2797  83   8  89=6 @2800   -0.075   18   +5  1
2026-12-05_134154    70.906   2836  83   6  89=6 @2800   +0.900    1   -2  1
2026-12-05_134154    71.981   2879  83   8  -                 -    1   +2  2
2026-12-05_134154    86.331   3453  83   8  83=6 @3457   -0.100    9   +2  2
2026-12-05_222201   104.973   3341  83  19  83=4 @3332   +0.225   20   +0  2
2026-12-05_232746     6.457    258  8F  11  83=6 @259    -0.025            3
2026-12-05_233244    10.849    434  8F  23  83=6 @416    +0.450            2
2026-12-05_233244    44.697   1788  97  24  83=4 @1769   +0.475   27   +2  1
2026-12-05_233922     5.173    206  83   0  83=6 @211    -0.125            2
2026-12-05_233922    25.672   1026  0E   0  81=4 @997    +0.725   15   +2  4
2026-12-05_234746    18.112    724  8F  26  83=6 @696    +0.700    4   -2  4
2026-12-05_235336    10.667    426  83  15  83=6 @414    +0.300            10
2026-12-05_235934    25.406   1016  8F  31  83=6 @1010   +0.150            3
2026-12-05_235934   103.302   4132  96  31  -                 -   62   -1  1
2026-12-06_000351    24.265    970  96  26  -                 -            1
2026-12-06_000744     4.197    167  83   2  83=6 @170    -0.075            6
2026-12-06_000744    41.146   1645  8F   4  83=6 @1617   +0.700   11   +1  1
2026-12-06_001108     3.891    155  83  31  83=6 @156    -0.025            3
2026-12-06_001556     1.417     56  83  14  83=6 @61     -0.125            5
2026-12-06_002638     8.892    355  8F  26  83=6 @338    +0.425            1
2026-12-06_002638    16.067    642  97  26  83=4 @636    +0.150    7   +0  7
2026-12-06_002638    79.789   3191  8F  33  83=6 @3159   +0.800   32   +3  1
2026-12-06_002638    85.913   3436  97  32  83=4 @3399   +0.925    6   -1  1
2026-12-06_003027     8.481    339  8F  10  83=6 @332    +0.175            1
2026-12-06_003027    32.055   1282  97  10  83=4 @1277   +0.125   21   +1  2
2026-12-06_005158     9.019    360  8F  31  83=6 @338    +0.550            1
2026-12-06_005158    26.443   1057  8B  31  85=4 @1046   +0.275   14   +1  1
2026-12-06_005634     8.797    351  8F  22  83=6 @335    +0.400            1
2026-12-06_005634    24.271    970  8B  26  85=4 @965    +0.125   11   +4  1
2026-12-06_010019     8.559    342  8F  13  83=6 @335    +0.175            1
2026-12-06_011212     9.122    364  83  35  83=6 @360    +0.100            1
2026-12-06_011535     6.107    244  83  38  83=4 @238    +0.150            1
2026-12-06_012437    20.180    807  83  27  83=4 @789    +0.450            7
2026-12-06_012437    57.104   2284  A3  28  -                 -    6   -1  1
2026-12-06_022613     6.463    258  83  11  83=6 @262    -0.100            4
2026-12-06_022613    55.636   2225  83  10  83=6 @2192   +0.825   13   -1  4
2026-12-06_022902     4.702    188  8F  23  83=6 @178    +0.250            2
2026-12-06_023042     5.364    214  8F   8  83=6 @175    +0.975            2
2026-12-06_024237     7.550    302  83  14  83=6 @296    +0.150            1
2026-12-06_140241     7.319    292  83   4  83=4 @281    +0.275            1
2026-12-06_140241    21.668    866  83   4  83=4 @843    +0.575   14   +0  1
2026-12-06_143850     3.956    158  8F  34  83=6 @137    +0.525            4
2026-12-06_152611     5.272    210  83   4  83=4 @215    -0.125            1
2026-12-06_153237    41.143   1645  8F   4  -                 -   21   +2  1
2026-12-06_153912     4.005    160  8F  36  83=6 @132    +0.700            1
2026-12-06_153912    10.130    405  97  35  83=4 @387    +0.450    6   -1  2
2026-12-06_154814     6.249    250  83   3  83=4 @227    +0.575            3
2026-12-06_155053     2.942    117  83  34  83=6 @86     +0.775            4
2026-12-06_160151     3.729    149  8F  25  83=6 @137    +0.300            1
2026-12-06_160151    18.128    725  93  27  81=4 @689    +0.900   14   +2  1
2026-12-06_160151    28.378   1135  97  27  -                 -    5   +0  1
2026-12-06_161045     3.903    156  8F  32  83=6 @135    +0.525            1
2026-12-06_161045    17.352    694  93  37  81=4 @687    +0.175   13   +5  1
2026-12-06_161045    28.576   1143  97  35  -                 -    6   +0  2
2026-12-06_161045    46.126   1845  93  40  81=4 @1834   +0.275   12   +5  1
2026-12-06_161045    55.350   2214  97  40  -                 -    4   +0  1
2026-12-06_162519     7.889    315  83  27  83=6 @301    +0.350            3
2026-12-06_162823    14.489    579  83   4  83=6 @565    +0.350            2
2026-12-06_162823    30.963   1238  8F   7  83=6 @1217   +0.525   11   +2  1
2026-12-06_163143     3.515    140  83  16  83=6 @128    +0.300            2
2026-12-06_163143    14.790    591  83  16  83=6 @569    +0.550    6   +0  2
2026-12-06_163143    30.164   1206  83  16  83=6 @1178   +0.700    3   +0  2
2026-12-06_170827    81.818   3272  8F  32  83=6 @3260   +0.300   43   +5  1
2026-12-06_171555    14.005    560  8F  26  83=6 @546    +0.350            1
2026-12-06_171555    36.579   1463  97  27  83=4 @1445   +0.450   20   +2  3
2026-12-06_172359    28.588   1143  8F  35  83=6 @1131   +0.300            1
2026-12-06_172359    50.162   2006  97  37  83=4 @2007   -0.025    0   +1  1
2026-12-06_172359   108.710   4348  8F   1  83=6 @4319   +0.725   44   +4  1
2026-12-06_172359   134.333   5373  97   1  83=4 @5353   +0.500   21   +1  1
2026-12-06_172359   168.282   6731  8F   6  83=6 @6708   +0.575   31   +5  1
2026-12-06_173551     9.266    370  8F   0  83=6 @337    +0.825            1
2026-12-06_173551    28.715   1148  97  40  83=4 @1142   +0.150   16   +0  2
2026-12-06_173829     3.824    153  8F  29  83=6 @137    +0.400            1
2026-12-06_173829     7.898    316  97  28  83=4 @292    +0.600    2   +0  3
2026-12-06_173954     4.349    174  8F   9  83=6 @140    +0.850            1
2026-12-06_173954    32.073   1283  97  11  83=4 @1263   +0.500   26   +3  2
2026-12-06_174738     4.204    168  8F   3  83=6 @139    +0.725            1
2026-12-06_174738    69.626   2785  96  37  -                 -   61   -8  1
2026-12-06_180552     4.224    169  8F   4  83=6 @160    +0.225            1
2026-12-06_180912     4.146    165  8F   0  83=6 @135    +0.750            1
2026-12-06_180912    11.296    451  0A  40  81=4 @432    +0.475    6   +0  1
2026-12-06_181526     3.798    151  8F  27  83=6 @133    +0.450            1
2026-12-06_181526    11.973    478  97  26  83=4 @452    +0.650    8   -1  3
2026-12-06_181731     3.847    153  8F  29  83=6 @125    +0.700            1
2026-12-06_181937     4.295    171  8F   6  83=6 @131    +1.000            1
2026-12-06_181937    20.694    827  8F   6  83=6 @798    +0.725   15   +1  1
2026-12-06_182348     3.861    154  8F  30  83=6 @130    +0.600            1
2026-12-06_182657     3.917    156  8F  32  83=6 @136    +0.500            1
2026-12-06_182924     3.983    159  8F  35  83=6 @126    +0.825            1
2026-12-06_183326     3.836    153  8F  29  83=6 @141    +0.300            1
2026-12-06_183326    69.633   2785  96  37  -                 -   61   +8  1
2026-12-06_183326   132.480   5299  96   9  -                 -   61  +13  1
2026-12-06_183326   195.277   7811  96  20  -                 -   61  +11  1
2026-12-06_185139     2.694    107  83  24  83=6 @90     +0.425            1
2026-12-06_185139    10.893    435  83  24  83=6 @403    +0.800    8   +0  1
2026-12-06_185139    28.417   1136  8F  28  83=6 @1122   +0.350   17   +4  1
2026-12-06_185139    41.717   1668  83  27  83=6 @1640   +0.700   11   +0  2
2026-12-06_185503    23.918    956  8F  12  83=6 @923    +0.825    7   +1  1
2026-12-06_190225     7.654    306  83  18  83=6 @290    +0.400            2
2026-12-06_190557    32.568   1302  97  30  -                 -    1  -13  1
2026-12-06_191715     9.054    362  8F  33  85=4 @330    +0.800            1
2026-12-06_191715    16.279    651  97  35  85=4 @626    +0.625    7   +2  2
2026-12-06_191715    36.803   1472  93  36  81=4 @1460   +0.300   15   +1  3
2026-12-06_192057     4.120    164  8F  40  83=6 @128    +0.900            1
2026-12-06_192057    13.319    532  97  39  81=4 @499    +0.825    9   -1  4
2026-12-06_192057    49.468   1978  0E   9  81=4 @1951   +0.675   17   +4  1
2026-12-06_192356     3.333    133  83   9  83=6 @129    +0.100            3
2026-12-06_192356    35.131   1405  83  10  83=6 @1398   +0.175    9   +0  4
2026-12-06_192704     0.318     12  83  11  -                 -            2
2026-12-06_194818     2.008     80  8F  38  83=6 @73     +0.175            3
2026-12-06_194818    23.532    941  97  38  83=4 @942    -0.025    0   +1  2
2026-12-06_194818    29.706   1188  97  39  85=4 @1184   +0.100    1   +2  3
2026-12-06_194818    51.306   2052  97   1  83=6 @2034   +0.450    6   +1  2
2026-12-06_195129    48.136   1925  0A  38  82=4 @1912   +0.325    4   +0  1
2026-12-06_195524     3.212    128  8F   4  83=6 @129    -0.025            1
2026-12-06_202901     0.531     21  83  20  83=4 @1      +0.500            2
2026-12-06_202901    35.529   1421  83  26  83=6 @1426   -0.125   16   +3  3
2026-12-06_203434     3.022    120  83  37  83=4 @121    -0.025            1
2026-12-06_203434    43.045   1721  83  39  83=4 @1697   +0.600   39   +2  1
2026-12-06_203952     0.695     27  83  26  83=6 @24     +0.075            2
2026-12-06_203952     8.844    353  83  24  -                 -    3   +0  1
2026-12-06_203952    32.493   1299  83  27  83=4 @1267   +0.800   23   +3  1
2026-12-06_204241    20.101    805  83  25  83=4 @781    +0.600    6  +16  1
2026-12-06_204825     2.390     95  83  12  83=6 @100    -0.125            5
2026-12-06_204825    29.038   1161  83  12  83=6 @1148   +0.325    6   +0  1
2026-12-06_204825    72.285   2891  83  20  83=4 @2858   +0.825    6  -16  2
2026-12-06_204825    92.884   3715  83  24  83=4 @3717   -0.050   15   +3  1
2026-12-06_205741     6.810    272  83  25  83=6 @238    +0.850            3
2026-12-06_210216     2.471     98  83  15  83=6 @79     +0.475            1
2026-12-06_210404     1.944     77  83  35  83=4 @82     -0.125            11
2026-12-06_210659     4.288    171  83   6  -                 -            2
2026-12-06_211530     2.362     94  8F  11  83=6 @60     +0.850            1
2026-12-06_211530    23.961    958  8F  14  83=6 @959    -0.025   10   +2  1
2026-12-06_211530    38.410   1536  8F  18  83=6 @1509   +0.675   14   +4  1
2026-12-06_224021    10.261    410  0E  40  81=4 @371    +0.975            5
2026-12-06_224021    43.159   1726  8F   3  83=6 @1727   -0.025   12   +4  2
2026-12-06_224021    54.459   2178  97   4  83=4 @2139   +0.975    6   +1  3
2026-12-06_224935    13.931    557  8F  23  83=6 @522    +0.875            1
2026-12-06_224935    30.305   1212  8B  22  85=4 @1188   +0.600   13   +0  1
2026-12-06_224935   103.351   4134  92  33  -                 -   66   +9  1
2026-12-06_225745     6.772    270  8F  23  83=6 @246    +0.600            1
2026-12-06_225745    73.394   2935  96  23  -                 -   63   +0  1
2026-12-06_230208     2.095     83  83   0  83=6 @73     +0.250            9
2026-12-06_230454     6.150    246  8F  40  83=6 @236    +0.250            1
2026-12-06_230454    18.424    737  0A  39  81=4 @700    +0.925   10   -3  1
2026-12-06_230454    32.849   1314  83   1  83=6 @1286   +0.700    9   +3  1
2026-12-06_230454    59.548   2382  8F   3  83=6 @2348   +0.850   26   +2  1
2026-12-06_230454    65.697   2628  97   3  83=4 @2598   +0.750    6   +0  2
2026-12-06_230454    76.972   3079  93   3  81=4 @3048   +0.775    6   +0  1
2026-12-06_230454    86.196   3448  97   3  -                 -    4   +0  2
2026-12-06_231453    34.391   1375  83  21  83=6 @1380   -0.125   10   +6  1
2026-12-06_233356     2.774    110  23  27  83=6 @96     +0.350            2
2026-12-06_233356    22.298    891  2F  29  83=6 @865    +0.650   14   +2  3
2026-12-06_234331     8.597    343  2F  14  83=6 @325    +0.450            1
2026-12-06_234331    16.771    670  37  13  83=4 @664    +0.150    8   -1  3
2026-12-06_234457     9.043    361  2F  32  83=6 @324    +0.925            4
2026-12-07_000014     4.455    178  83  13  -                 -            3
2026-12-07_000014    37.328   1493  83  16  83=6 @1472   +0.525   15   +0  1
```

## Appendix C. Helper scripts

Run from any folder with `PYTHONDONTWRITEBYTECODE=1 python3 NAME.py`; `starts_stats.py` takes
the saved output of `--starts` as its argument. They only re-count what
`tools/alert_grid.py` computes.

`cycle5.py`:

```python
"""Is the 5-tick ring cycle free-running? For each run start that has an earlier R alert in the same capture:
ticks since that alert (round(gap/41)) modulo 5, and the remainder of the gap modulo 205 polls."""
import sys, glob, collections
sys.dont_write_bytecode = True
sys.path.insert(0, '~/workspace/merlin-atl/tools')
import alert_grid as G
h = collections.Counter(); rows = []
for f in sorted(glob.glob('~/workspace/merlin-atl/captures/*.txt')):
    P = G.load(f); O = G.observations(P)
    R = G.runs(O)
    for a, b in zip(R, R[1:]):
        n1, c1, p1 = a[-1]; n2, c2, p2 = b[0]
        gap = n2 - n1; k = round(gap / 41)
        if gap > 2000: continue          # grid drift makes k uncertain beyond ~50 s
        h[k % 5] += 1
        rows.append((G.cid(f), '%02X' % c1, n1, '%02X' % c2, n2, gap, k, k % 5, gap - 41 * k))
for r in rows: print(*r)
print('k mod 5 histogram (gaps up to 2000 polls):', sorted(h.items()), 'n', sum(h.values()))
```

`drift.py`:

```python
"""Mean slip of the tick grid: consecutive grid observations (R or L) of one capture, residual per tick.
Also: slips by what happened in between (status changes at the tapped set)."""
import sys, glob, collections
sys.dont_write_bytecode = True
sys.path.insert(0, '~/workspace/merlin-atl/tools')
import alert_grid as G
sk = sr = 0; n = 0; byact = collections.defaultdict(lambda: [0, 0, 0])
per = []
for f in sorted(glob.glob('~/workspace/merlin-atl/captures/*.txt')):
    P = G.load(f); idx = {p['n']: i for i, p in enumerate(P)}
    O = [o for o in G.observations(P) if o[1] in ('R', 'L')]
    # drop observations in a power-up capture section (flagged words nearby) - keep simple: skip pairs with |res|>8
    tk = tr = 0
    for a, b in zip(O, O[1:]):
        d = b[0] - a[0]; k = round(d / 41); r = d - 41 * k
        if k == 0 or abs(r) > 8 or k > 40: continue
        seg = P[idx.get(a[0], 0):idx.get(b[0], 0) + 1]
        act = sum(1 for x, y in zip(seg, seg[1:]) if x['sraw'] != y['sraw'])
        key = 'no status change' if act == 0 else 'status changes'
        byact[key][0] += k; byact[key][1] += r; byact[key][2] += 1
        sk += k; sr += r; n += 1; tk += k; tr += r
    if tk >= 40: per.append((G.cid(f), tk, tr, round(tr / tk, 3)))
print('pairs %d, ticks %d, summed residual %+d polls -> %.4f polls per tick -> mean tick %.3f polls = %.4f s; ring period %.3f s' % (n, sk, sr, sr / sk, 41 + sr / sk, (41 + sr / sk) * .025, 5 * (41 + sr / sk) * .025))
for k, v in byact.items(): print(k, 'pairs %d ticks %d residual %+d -> %.4f polls per tick' % (v[2], v[0], v[1], v[1] / v[0]))
print('captures with 40 or more ticks covered: id, ticks, summed residual, polls per tick')
for r in per: print('  ', *r)
```

`offhook.py`:

```python
"""Every on-hook -> off-hook transition (status bit 8 rising): is a non-scan zero sent within the next 46 polls,
and how long after? Also Speaker-key (4C) presses that switch the speaker on (18=4)."""
import sys, glob
sys.dont_write_bytecode = True
sys.path.insert(0, '~/workspace/merlin-atl/tools')
import alert_grid as G
from collections import Counter
tot = hit = 0; delays = Counter(); miss = []
for f in sorted(glob.glob('~/workspace/merlin-atl/captures/*.txt')):
    P = G.load(f)
    Z = [(n, kl) for n, kl, code, p in G.observations(P) if kl in ('L', 'Q', 'E', 'S', 'R', 'K')]
    for a, b in zip(P, P[1:]):
        if a['s'] is not None and b['s'] is not None and not (a['s'] & 0x100) and (b['s'] & 0x100):
            if b['n'] > P[-1]['n'] - 50: continue
            tot += 1
            z = [n for n, kl in Z if b['n'] < n <= b['n'] + 46]
            if z:
                hit += 1; delays[(z[0] - b['n']) // 5 * 5] += 1
            else:
                miss.append((G.cid(f), round(b['t'], 3), a['sraw'], b['sraw']))
print('off-hook transitions', tot, 'followed by a non-scan zero (or alert zero) within 46 polls', hit)
print('delay histogram (polls, bins of 5):', sorted(delays.items()))
print('misses:', len(miss)); 
for m in miss: print('  ', *m)
```

`q6.py`:

```python
"""Program-mode reminder and Speaker presses: for every type-03 alert sent while key 4C is down:
press time, delay press->alert, time to the next regular reminder, and the regular-to-regular gap around it."""
import sys, glob
sys.dont_write_bytecode = True
sys.path.insert(0, '~/workspace/merlin-atl/tools')
import alert_grid as G
for f in sorted(glob.glob('~/workspace/merlin-atl/captures/*.txt')):
    P = G.load(f); O = G.observations(P)
    K = [o for o in O if o[1] == 'K' and (o[2] & 0x1F) == 3]
    if not K: continue
    R = [o for o in O if o[1] == 'R' and (o[2] & 0x1F) == 3]
    idx = {p['n']: i for i, p in enumerate(P)}
    for n, kl, code, p in K:
        i = idx[p['n']]
        while i > 0 and P[i - 1]['s'] is not None and (P[i - 1]['s'] & 0xFF) == 0x4C: i -= 1
        press = P[i]['n']
        before = [r for r in R if r[0] < n]; after = [r for r in R if r[0] > n]
        b = before[-1] if before else None; a = after[0] if after else None
        print(G.cid(f), 'press %8.3f  extra %02X %+4d ms  ' % (P[i]['t'], code, (p['n'] - press) * 25),
              'prev regular %02X %6.3f s before the extra;' % (b[2], (p['n'] - b[3]['n']) * .025) if b else 'no earlier regular;',
              'next regular %02X %6.3f s after;' % (a[2], (a[3]['n'] - p['n']) * .025) if a else 'none after;',
              'regular-to-regular %d polls (%d periods %+d)' % (a[0] - b[0], round((a[0] - b[0]) / 205), a[0] - b[0] - 205 * round((a[0] - b[0]) / 205)) if a and b else '')
```

`starts_stats.py`:

```python
import collections, sys
fam=collections.defaultdict(list); res=collections.defaultdict(list)
for l in open(sys.argv[1]):
    if l.startswith('#'): continue
    p=l.split(); cap,t,n,code,m41=p[0],float(p[1]),int(p[2]),p[3],int(p[4]); q=p[5:]
    if q[0]=='-': delay=None; q=q[2:]
    else: delay=float(q[2]); q=q[3:]
    k,r=(int(q[0]),int(q[1])) if len(q)==3 else (None,None)
    typ=int(code,16)&0x1f
    f={0x0f:'8F-type (outside ring)',0x17:'97-type (transfer ring)',0x03:'83-type (program reminder)',0x0e:'0E',0x0b:'8B',0x13:'93',0x0a:'0A',0x16:'96',0x12:'92'}[typ]
    if delay is not None: fam[f].append(delay)
    if r is not None: res[f].append((k,r,cap,t))
for f,v in fam.items():
    v.sort(); print(f,'n=%d'%len(v),'min %+.3f max %+.3f'%(v[0],v[-1]),'| per 0.25 s bin from -0.125:',sorted(collections.Counter(int((x+0.125)//0.25) for x in v).items()))
print()
for f,v in res.items():
    near=[x for x in v if -3<=x[1]<=5]
    print(f,'independent residuals n=%d, within -3..+5: %d'%(len(v),len(near)),' outliers:',[(x[2],x[3],x[0],x[1]) for x in v if not -3<=x[1]<=5])
```


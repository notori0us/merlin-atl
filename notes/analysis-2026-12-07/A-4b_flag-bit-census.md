# A-4b: census of the top bits (15 and 14) in control and status words

Date: 2026-12-07. Offline analysis of what is in `captures/`; no bench work, nothing
recorded, nothing driven. Answers `OPEN.md` A-4b and tests hypothesis A-2 against it.
Tags as in `CLAUDE.md`: [M] measured in two or more captures, [M1] measured once,
[I] inference, [D] documentation, [?] unknown.

**No control experiment exists.** Nothing has ever driven the line, withheld a frame
or corrupted one on purpose. Everything below is observation of faults that happened
by themselves. The meaning of the bits therefore stays [I]; only what was on the wire
is [M].

## 0. Result in short

1. Outside the known runs (power-up, unplug) the flag bits occur in 4 captures, 5
   places, 8 exchanges. All are on the wire with valid check bytes; none is a decoder
   artefact [M, raw-checked, section 4].
2. The decoded `.txt` files hide two of the flagged control words. The "two
   undecodable frames" of `2026-12-06_173954` lines 1339 and 1340 are complete frames,
   **0x9920** (check 0x58) and **0xD920** (check 0x82), whose first two or three bit
   cells are too weak for the decoder's 0.8 V threshold [M1, raw]. So the wire holds 7
   answered control words with bit 15, not 5, and control bit 14 twice, not once.
3. Every answered control word with bit 15 drew a status word with bit 14: **7 of 7**
   [M, 4 captures].
4. Status bit 15 occurred 3 times, always together with bit 14 (0xC042 twice, 0xC043
   once), each time in reply to a control frame that really was damaged on the wire:
   **3 of 3**. These three are the only damaged control frames a set ever answered in
   362,796 polls [M, 2 captures].
5. Control bit 14 occurred twice, both in the poll right after a status word with bit
   15. The third status word with bit 15 (plug-in) was followed by 0x8100, bit 15
   without bit 14: **2 of 3**.
6. Every flagged control word repeats the address and value of the word before it:
   **7 of 7** answered, and all five runs. The phase bit is not copied; it follows the
   clock [M].
7. Not shown: that control bit 15 means "no valid reply". In **5 of 5** cases the reply
   before the first flagged control word is a clean, valid frame at the tap. What the
   five have in common is on the other side: the control unit's own frame just before
   was weak on pin 1 (section 3.6) [M]. Why that leads to bit 15 is [?].
8. The 21 "damaged control frame" events in the decoded files are, with the three
   exceptions of item 4, complete valid frames sent at reduced amplitude; the sets
   answered all of them normally. They are a decoder-threshold artefact, not
   corruption, and so no counter-evidence against A-2 [M, raw].

## 1. Method

All commands from the project folder. `python3` is the system Python 3.14 (standard
library only). `PYTHONDONTWRITEBYTECODE=1` keeps `tools/__pycache__` from appearing.

Two tools were written for this and kept in `tools/` (they are not yet described in
`tools/README.md`; their `--help` is complete):

- `tools/flag_census.py`: reads the decoded `captures/*.txt`. Lists every line with
  bit 15 or 14 in a decoded 24-bit word (either column; a lone-burst line less than
  5 ms after the previous line is read as the set's reply), three lines each side,
  sorted into buckets; lists the attaches; lists every irregular line; with
  `--raw DIR` adds the tables from the raw listings.
- `tools/raw_window.py`: streams a `.csv.zst` and shows a time window of the raw
  samples: per burst a one-character-per-sample trace, the bits read on the nominal
  25 us grid (median of the middle 60 % of each cell; `decode_atl.py` fits the clock
  and takes one sample, so this is an independent reading), the CRC verdict and the
  cell voltages. `--brief` gives one line per burst and streams a whole file;
  `--samples` prints the samples.

The census from the decoded files (sections 2, 3.1 to 3.5):

    PYTHONDONTWRITEBYTECODE=1 python3 tools/flag_census.py

The raw level scan of all 124 captures (section 3.6; 27 s on 12 cores, about 5 min on
one), then the census with the raw tables:

    DIR=/tmp/a4b-raw; mkdir -p $DIR
    ls captures/*.csv.zst | PYTHONDONTWRITEBYTECODE=1 xargs -P 12 -I{} sh -c \
      'b=$(basename {}); python3 tools/raw_window.py {} 0:1e9 --brief --thr 0.3 > '$DIR'/$(echo $b | cut -c1-17).txt'
    PYTHONDONTWRITEBYTECODE=1 python3 tools/flag_census.py --raw $DIR

`--thr 0.3` means: a burst is anything above 0.15 V differential, a bit is 1 above
+0.3 V and 0 below -0.3 V. The decoder that made the `.txt` files uses 0.8 V for both.

The raw checks of section 4 (times in ms as in the `.txt`):

    python3 tools/raw_window.py captures/2026-12-06_140832_*.csv.zst 1844.4:1846.2 1869.4:1871.2 1894.4:1896.2
    python3 tools/raw_window.py captures/2026-12-06_140832_*.csv.zst 1594:2120 --brief
    python3 tools/raw_window.py captures/2026-12-06_173954_*.csv.zst 32920:33580 --brief
    python3 tools/raw_window.py captures/2026-12-06_173954_*.csv.zst 32973.0:32973.75 33173.0:33174.45 33323.0:33323.75 33397.95:33399.5 33422.95:33424.5 33447.9:33449.5 33523.0:33523.75
    python3 tools/raw_window.py captures/2026-12-06_173954_*.csv.zst 33398.04:33398.20 33423.04:33423.16 --samples
    python3 tools/raw_window.py captures/2026-12-06_212132_*.csv.zst 12304.4:12306 12329.4:12331 12354.4:12356
    python3 tools/raw_window.py captures/2026-12-06_023736_*.csv.zst 55810.7:55812.4 55835.7:55837.4 57435.7:57436.4 57460.7:57462.3 58335.7:58337.2 58360.7:58362.2
    python3 tools/raw_window.py captures/2026-12-06_190225_*.csv.zst 203.8:204.6            (control: unplug run)
    python3 tools/raw_window.py captures/2026-12-05_133529_*.csv.zst 1640:1700 --brief --thr 0.3   (control: power-up run)

Scale of the data: 124 decoded files, 362,814 lines; the raw scan finds 722,427
bursts in 362,796 polls, about 359,630 of them answered by a set, 359,625 with a
complete 24-bit control frame (123 captures have a set answering at some time).

## 2. The census

Every decoded line with bit 15 or 14 set in a 24-bit word, as printed by
`tools/flag_census.py`. `>` marks the flagged lines; three lines before and after
each run are context, decoder artefacts included. Columns as in `tools/README.md`
section 3: line number, time in ms, ms since the previous line, control word and
check byte, status word and check byte, decoder flags. CRC: the decoder prints
`C-crc!` or `S-crc!` on a wrong check byte; **no line in any file carries either
mark**, so every word printed as four hex digits plus a check byte has a valid CRC as
the decoder reports it. A column of raw bits (flag `len=`, `undef=`) could not be
checked by the decoder.

Buckets: `power-up` = the 0x9000 run; `unplug` = the run after a set stopped
answering; `plug-in` = first reply after a stretch without replies; `answered` =
everything else, the cases A-2 is about.

    [power-up] 2026-12-05_133529  lines 5-16  (12 flagged lines)
            3    989.492       -  C 0000 4e  S -  no-reply
            4   1642.070  652.58  C 1000 b5  S -  no-reply
      >     5   1664.467   22.40  C 9000 9a  S -  no-reply
      >     6   1689.467   25.00  C 9000 9a  S -  no-reply
      >     7   1714.465   25.00  C 9000 9a  S -  no-reply
      >     8   1739.465   25.00  C 9000 9a  S -  no-reply
      >     9   1764.465   25.00  C 9000 9a  S -  no-reply
      >    10   1789.462   25.00  C 9000 9a  S -  no-reply
      >    11   1814.463   25.00  C 9000 9a  S -  no-reply
      >    12   1839.463   25.00  C 9000 9a  S -  no-reply
      >    13   1864.460   25.00  C 9000 9a  S -  no-reply
      >    14   1889.460   25.00  C 9000 9a  S -  no-reply
      >    15   1914.457   25.00  C 9000 9a  S -  no-reply
      >    16   1939.457   25.00  C 9000 9a  S -  no-reply
           17   1964.457   25.00  C 0100 58  S -  no-reply
           18   1989.455   25.00  C 0100 58  S -  no-reply
           19   2014.455   25.00  C 0100 58  S -  no-reply

    [unplug] 2026-12-05_134154  lines 5022-5031  (10 flagged lines)
         5019 125453.865   75.02  C 00  S 000  len=2 bit=26.25us len=3 bit=25.83us
         5020 125454.040    0.18  C 00000000  S 000  len=8 len=3 bit=25.83us
         5021 125454.390    0.35  C 00  S -  len=2 bit=26.25us no-reply
      >  5022 125478.840   24.45  C 9100 8c  S -  no-reply
      >  5023 125503.840   25.00  C 9100 8c  S -  no-reply
      >  5024 125528.837   25.00  C 8100 77  S -  no-reply
      >  5025 125553.837   25.00  C 8100 77  S -  no-reply
      >  5026 125578.835   25.00  C 8100 77  S -  no-reply
      >  5027 125603.835   25.00  C 8100 77  S -  no-reply
      >  5028 125628.833   25.00  C 8100 77  S -  no-reply
      >  5029 125653.832   25.00  C 8100 77  S -  no-reply
      >  5030 125678.833   25.00  C 8100 77  S -  no-reply
      >  5031 125703.830   25.00  C 8100 77  S -  no-reply
         5032 125728.830   25.00  C 08e0 59  S -  no-reply
         5033 125753.827   25.00  C 08f0 6b  S -  no-reply
         5034 125778.827   25.00  C 0000 4e  S -  no-reply

    [power-up] 2026-12-05_222201  lines 5-16  (12 flagged lines)
            3  21450.768       -  C 0000 4e  S -  no-reply
            4  22103.693  652.92  C 1000 b5  S -  no-reply
      >     5  22125.743   22.05  C 9000 9a  S -  no-reply
      >     6  22150.743   25.00  C 9000 9a  S -  no-reply
      >     7  22175.740   25.00  C 9000 9a  S -  no-reply
      >     8  22200.740   25.00  C 9000 9a  S -  no-reply
      >     9  22225.740   25.00  C 9000 9a  S -  no-reply
      >    10  22250.737   25.00  C 9000 9a  S -  no-reply
      >    11  22275.738   25.00  C 9000 9a  S -  no-reply
      >    12  22300.735   25.00  C 9000 9a  S -  no-reply
      >    13  22325.735   25.00  C 9000 9a  S -  no-reply
      >    14  22350.735   25.00  C 9000 9a  S -  no-reply
      >    15  22375.733   25.00  C 9000 9a  S -  no-reply
      >    16  22400.733   25.00  C 9000 9a  S -  no-reply
           17  22425.732   25.00  C 0100 58  S -  no-reply
           18  22450.730   25.00  C 0100 58  S -  no-reply
           19  22475.730   25.00  C 0100 58  S -  no-reply

    [plug-in] 2026-12-06_023736  lines 1142-1143  (2 flagged lines)
         1139  55760.905 11050.80  C 0100 58  S -  no-reply
         1140  55785.902   25.00  C 0100 58  S -  no-reply
         1141  55810.902   25.00  C 00000001000000000101  S ?00  len=20 len=3 undef=1 bit=29.17us
      >  1142  55811.603    0.70  C c043 45  S -  no-reply
      >  1143  55835.903   24.30  C 8100 77  S 4043 6a
         1144  55860.900   25.00  C 0100 58  S 0043 b0
         1145  55885.900   25.00  C 0800 fe  S 0043 b0
         1146  55910.897   25.00  C 0900 e8  S 0043 b0

    [answered] 2026-12-06_140832  lines 77-77  (1 flagged line)
           74   1794.598   25.00  C 1a70 b7  S 0043 b0
           75   1819.595   25.00  C 1100 a3  S 0043 b0
           76   1844.595   25.00  C 1a80 22  S 0043 b0
      >    77   1869.592   25.00  C 8a80 f6  S 4043 6a
           78   1894.592   25.00  C 0a90 eb  S 0043 b0
           79   1919.592   25.00  C 0100 58  S 0043 b0
           80   1944.590   25.00  C 0aa0 bd  S 0043 b0

    [answered] 2026-12-06_173954  lines 1330-1330  (1 flagged line)
         1327  33098.100   25.00  C 0100 58  S 0042 2b
         1328  33123.100   25.00  C 0a90 eb  S 0042 2b
         1329  33148.097   25.00  C 1100 a3  S 0042 2b
      >  1330  33173.095   25.00  C 9100 8c  S 4042 f1
         1331  33198.095   25.00  C 1aa0 46  S 0042 2b
         1332  33223.095   25.00  C 1ab0 74  S 0042 2b
         1333  33248.092   25.00  C 1100 a3  S 0042 2b

    [answered] 2026-12-06_173954  lines 1339-1341  (3 flagged lines)
         1336  33323.165   25.08  C 110010001000000100001  S 0042 2b  len=21
         1337  33348.088   24.92  C 1100 a3  S 0042 2b
         1338  33373.087   25.00  C 1920 77  S 0042 2b
      >  1339  33398.160   25.07  C 110010010000001011000  S c042 de  len=21
      >  1340  33423.135   24.98  C 0110010010000010000010  S c042 de  len=22
      >  1341  33448.082   24.95  C d920 82  S 4042 f1
         1342  33473.082   25.00  C 1930 45  S 0042 2b
         1343  33498.083   25.00  C 1940 db  S 0042 2b
         1344  33523.155   25.07  C 110010101000011101001  S 0042 2b  len=21

    [unplug] 2026-12-06_190225  lines 11-22  (12 flagged lines)
            8    128.913   25.00  C 09b0 b5  S 0042 2b
            9    153.912   25.00  C 0100 58  S 0042 2b
           10    178.910   25.00  C 09c0 2b  S -  no-reply
      >    11    203.910   25.00  C 89c0 04  S -  no-reply
      >    12    228.908   25.00  C 89c0 04  S -  no-reply
      >    13    253.907   25.00  C 89c0 04  S -  no-reply
      >    14    278.905   25.00  C 89c0 04  S -  no-reply
      >    15    303.905   25.00  C 89c0 04  S -  no-reply
      >    16    328.902   25.00  C 89c0 04  S -  no-reply
      >    17    353.903   25.00  C 89c0 04  S -  no-reply
      >    18    378.900   25.00  C 89c0 04  S -  no-reply
      >    19    403.900   25.00  C 99c0 ff  S -  no-reply
      >    20    428.897   25.00  C 99c0 ff  S -  no-reply
      >    21    453.898   25.00  C 99c0 ff  S -  no-reply
      >    22    478.895   25.00  C 99c0 ff  S -  no-reply
           23    503.895   25.00  C 18a0 6a  S -  no-reply
           24    528.895   25.00  C 1880 0e  S -  no-reply
           25    553.893   25.00  C 1860 a9  S -  no-reply

    [unplug] 2026-12-06_190225  lines 615-626  (12 flagged lines)
          612  15053.210   25.00  C 0100 58  S 0042 2b
          613  15078.208   25.00  C 0a70 4c  S 0042 2b
          614  15103.208   25.00  C 0100 58  S -  no-reply
      >   615  15128.205   25.00  C 8100 77  S -  no-reply
      >   616  15153.205   25.00  C 8100 77  S -  no-reply
      >   617  15178.202   25.00  C 8100 77  S -  no-reply
      >   618  15203.202   25.00  C 8100 77  S -  no-reply
      >   619  15228.202   25.00  C 8100 77  S -  no-reply
      >   620  15253.200   25.00  C 8100 77  S -  no-reply
      >   621  15278.200   25.00  C 8100 77  S -  no-reply
      >   622  15303.198   25.00  C 8100 77  S -  no-reply
      >   623  15328.198   25.00  C 8100 77  S -  no-reply
      >   624  15353.195   25.00  C 8100 77  S -  no-reply
      >   625  15378.195   25.00  C 8100 77  S -  no-reply
      >   626  15403.192   25.00  C 9100 8c  S -  no-reply
          627  15428.192   25.00  C 1a80 22  S -  no-reply
          628  15453.190   25.00  C 1a90 10  S -  no-reply
          629  15478.190   25.00  C 1aa0 46  S -  no-reply

    [answered] 2026-12-06_212132  lines 500-500  (1 flagged line)
          497  12329.770    0.20  C 000000  S 101  len=6 bit=26.67us len=3 bit=22.50us
          498  12330.045    0.28  C 0  S 00  len=1 bit=15.00us len=2 bit=26.25us
          499  12330.265    0.22  C 0143 a6  S -  no-reply
      >   500  12354.570   24.31  C 9100 8c  S 4143 7c
          501  12379.568   25.00  C 1185 f2  S 0143 a6
          502  12404.568   25.00  C 1190 9a  S 0143 a6
          503  12429.565   25.00  C 1100 a3  S 0143 a6

Totals from the decoded files (66 lines; 71 flagged words, because five lines carry
one in both columns):

| Bucket | Places | Lines | Control 10 (bit 15) | Control 11 (15+14) | Status 01 (bit 14) | Status 11 (15+14) |
|---|---|---|---|---|---|---|
| power-up (`133529`, `222201`) | 2 | 24 | 24 | 0 | 0 | 0 |
| unplug (`134154`, `190225` twice) | 3 | 34 | 34 | 0 | 0 | 0 |
| plug-in (`023736`) | 1 | 2 | 1 | 0 | 1 | 1 |
| answered (`140832`, `173954` twice, `212132`) | 4 | 6 | 3 | 1 | 4 | 2 |

Never seen in any column: control top bits 01 (bit 14 alone), status top bits 10 (bit
15 alone) [M, all 124 files].

Two flagged control words are missing from this table because the decoder could not
read them: `173954` line 1339 is 0x9920 and line 1340 is 0xD920 (section 4.2). With
them the "answered" bucket holds control 10 four times and control 11 twice.

### 2.1 The answered and plug-in cases as exchanges, raw reading

One row per poll. "Weakest" = smallest bit-cell voltage of the control frame (normal
is 1.2 to 1.4 V at the tap). "Gap" = quiet time between control frame and reply
(normal 80 to 105 us).

| Capture, line | Time ms | Control | Weakest V | Status | Gap us | Control word one poll earlier, its weakest cell, its reply |
|---|---|---|---|---|---|---|
| `023736` 1141-1142 | 55810.900 | 0x0100, bit 21 cut by a 15 us dropout | 0.95 | **0xC043** | 102.5 | 0x0100, 1.24 V, no reply (no set yet) |
| `023736` 1143 | 55835.900 | **0x8100** | 1.16 | **0x4043** | 115.0 | the row above |
| `140832` 77 | 1869.592 | **0x8A80** | 1.25 | **0x4043** | 115.0 | 0x1A80, 1.08 V, reply 0x0043 valid |
| `173954` 1330 | 33173.095 | **0x9100** | 1.15 | **0x4042** | 90.0 | 0x1100, 0.93 V, reply 0x0042 valid |
| `173954` 1339 | 33398.085 | **0x9920** (first cell +0.24 V) | 0.24 | **0xC042** | 170.0 | 0x1920, 0.83 V, reply 0x0042 valid |
| `173954` 1340 | 33423.082 | **0xD920** (first two cells +0.44 V) | 0.44 | **0xC042** | 142.5 | the row above |
| `173954` 1341 | 33448.082 | **0xD920** | 1.14 | **0x4042** | 92.5 | the row above |
| `212132` 496-500 | 12354.567 | **0x9100** | 1.20 | **0x4143** | 115.0 | 0x1100, 0.70 V, reply 0x0143 valid |

### 2.2 Attaches (first reply after a stretch without replies)

      2026-12-05_133529 line   368  t  10739.128 ms  C 1100     first reply 0042
      2026-12-05_134154 line   517  t  12858.662 ms  C 0100     first reply 0042
      2026-12-05_222201 line   602  t  37050.173 ms  C 1100     first reply 0043
      2026-12-05_223640 line   275  t   6818.880 ms  C 1100     first reply 0042
      2026-12-06_023736 line  1141  t  55810.902 ms  C 00000001000000000101 first reply c043  <- flagged
      2026-12-06_190225 line   290  t   7003.590 ms  C 0100     first reply 0442
      2026-12-06_190225 line   753  t  18578.042 ms  C 1100     first reply 0842

One first reply in seven is flagged, and that one answers a damaged frame. "First
reply after plug-in" is therefore not a class of its own: plug-in does not set the
bits, a damaged frame does [M for the six unflagged, M1 for the flagged one].
The three power-ups with a set attached (`2026-12-05_002832`, `2026-12-06_204241`,
`204825`) also start with unflagged replies.

## 3. A-2 against the census

### 3.1 Does every answered control word with bit 15 draw status bit 14?

**For: 7. Against: 0.** 0x8100, 0x8A80, 0x9100, 0x9920, 0xD920, 0xD920, 0x9100 (table
2.1), in four captures, from sets with idle code 0x43 (display sets) and 0x42
(10-button set) [M]. Five of
the seven are plain in the decoded files; two rest on the raw reading of section 4.2.

The converse is 7 of 8: one status word has bit 14 without a flagged control word
before it, the 0xC043 at plug-in, which answers a plain 0x0100. So status bit 14 is
not simply an echo of control bit 15; whenever status bit 15 is set, bit 14 is set
too.

### 3.2 Does status bit 15 occur only after an unreadable control frame or as first reply after plug-in?

**For: 3. Against: 0**, and the two alternatives are one. All three status words with
bit 15 answer a control frame that is damaged on the wire:

- `023736` 55810.900 ms: 0x0100 at reduced level with a 15 us dropout inside bit 21,
  while a set was being plugged in.
- `173954` 33398.085 ms: 0x9920 whose first bit cell is +0.24 V and next two -0.55 V.
- `173954` 33423.082 ms: 0xD920 whose first two cells are +0.44 V.

In the other direction: these are the only three answered control frames in all
captures with a cell below 0.65 V or a dropout. None of the 359,623 other answered
control frames drew status bit 15 (table 5b in section 3.6) [M].

Not as the patent text in `PROTOCOL.md` 3.2 has it [D, "not tested"]: there the set
drops a bad frame. Here the set answered all three, late in the two `173954` cases
(reply starts 767.5 and 742.5 us after the start of the control frame instead of
690 to 700 us). Whether the set could read the word in these frames cannot be known
from outside.

### 3.3 When does control bit 14 occur?

Twice, both in `173954`, both as 0xD920, both in the poll right after a 0xC042 reply.
The third reply with bit 15 (0xC043 at plug-in) was followed by 0x8100, without bit
14. **2 of 3** [M1: one capture]. A reading that fits all three, [I]: the control
unit did not take in the 0xC043 at all (the port was still in the "no set" state, or
the same contact fault hid it), so it only knew "no valid reply".

### 3.4 Is a flagged control word a repeat of the previous one?

**Yes in 7 of 7 answered cases**, comparing address and value (bits 11 to 0):

| Flagged word | Word one poll earlier | Same address and value |
|---|---|---|
| 0x8100 (`023736`) | 0x0100 | yes (filler) |
| 0x8A80 (`140832`) | 0x1A80 | yes; the phase bit changed with the clock |
| 0x9100 (`173954`) | 0x1100 | yes (filler) |
| 0x9920 (`173954`) | 0x1920 | yes |
| 0xD920 (`173954`) | 0x9920 | yes |
| 0xD920 (`173954`) | 0xD920 | yes |
| 0x9100 (`212132`) | 0x1100 | yes (filler) |

And in all five runs (0x1000 then 0x9000 twelve times, twice; the unanswered `9C=0`
and the unanswered filler in `190225`; in `134154` the word before the run is lost in
the transient). The phase bit is rebuilt, not replayed: 0x89C0 becomes 0x99C0 after
eight polls, 0x9100 becomes 0x8100, 0x1A80 comes back as 0x8A80 [M].

The repeat takes a poll slot and the scan then catches up by leaving out fillers
[M, 2 captures]: `173954` sends 0x0A90, 0x1100, **0x9100**, 0x1AA0, 0x1AB0, 0x1100
(two lamp words back to back), and later 0x1920, **0x9920, 0xD920, 0xD920**, 0x1930,
0x1940, 0x1950, 0x1100. In `140832` the repeat simply took the filler slot.

The repeat ends when the reply carries bit 14 without bit 15. While the reply had
both bits, the word was sent again with both bits (once) [M1].

### 3.5 Corrupted exchanges that were not followed by a flag

As the decoder sees it. `tools/flag_census.py` section 3 lists every irregular line
(110 lines: 24 at the edges of recordings, 35 in plug-in, unplug and power-up
transients, 51 in mid-stream). The 51 mid-stream lines are 21 damaged-looking control
frames, each answered by the set, plus one poll that came 0.48 ms early
(`2026-12-05_222201` line 4745, both words normal):

| Outcome of the 21 | Count |
|---|---|
| Unflagged reply at the normal delay, next control word unflagged | 18 |
| Unflagged reply, next control word flagged (`212132`, 0x9100) | 1 |
| The frame is itself a flagged repeat and drew 0xC042 (`173954` 1339, 1340) | 2 |

So at decoder level 18 of 21 "corrupted" exchanges passed without any flag. That
looked like counter-evidence. It is not, because of what the raw samples show:

As the wire has it. Re-read at 0.3 V, 19 of the 21 are complete 24-bit frames with a
valid check byte (17 have a whole bit cell under 0.8 V, 4 only a few samples), and
the remaining two are the 0x9920 and the plug-in frame. The control unit's driver was
weak on pin 1 for that frame; the frame was not corrupt. The decoder then cuts the
frame at the weak cells and prints the reply as a "lone burst". The set answered all
19 with a normal word after a normal gap, so it evidently read them.

Base rate, whole collection, raw reading at 0.3 V:

| What | Count |
|---|---|
| Bursts | 722,427 |
| Polls / answered by a set, control frame complete | 362,796 / 359,625 |
| Bursts that are not a clean frame with a valid check byte | 26 |
| ... cut by the start or end of a recording | 13 |
| ... power-up, plug-in and unplug transients with no set answering | 10 |
| ... control frames damaged on the wire with a set answering | 3 (plug-in frame in two pieces, 0x9920) |
| Answered control frames with a cell under 0.8 V (decoder threshold) | 17 in 11 captures |
| Answered control frames with a cell under 1.0 V | 387 in 46 captures |
| Answered control frames with a cell under 1.1 V | 1,383 |

(The plug-in frame counts as two of the 26 bursts; the 0xD920 at 33423 ms decodes at
0.3 V and is not among the 26.)

Lines of the mid-stream and transient classes, for reference:

      transient  2026-12-05_002832  1359  40745.362 6857.75  C 0000 4e  S 0443 e8
      transient  2026-12-05_002832  1360  41422.182  676.82  C 1000 b5  S 0443 e8
      transient  2026-12-05_002832  1361  41445.330   23.15  C 1100 a3  S 0443 e8
      transient  2026-12-05_133529     5   1664.467   22.40  C 9000 9a  S -  no-reply   <- flag within 3 polls
      transient  2026-12-05_134154  5019 125453.865   75.02  C 00  S 000  len=2 bit=26.25us len=3 bit=25.83us   <- flag within 3 polls
      transient  2026-12-05_134154  5020 125454.040    0.18  C 00000000  S 000  len=8 len=3 bit=25.83us   <- flag within 3 polls
      transient  2026-12-05_134154  5021 125454.390    0.35  C 00  S -  len=2 bit=26.25us no-reply   <- flag within 3 polls
      transient  2026-12-05_134154  5022 125478.840   24.45  C 9100 8c  S -  no-reply   <- flag within 3 polls
      transient  2026-12-05_222201     5  22125.743   22.05  C 9000 9a  S -  no-reply   <- flag within 3 polls
      mid-stream 2026-12-05_222201  4745 140620.610   24.52  C 0100 58  S 0043 b0
      transient  2026-12-06_023736  1138  44710.110 16346.37  C 000  S -  len=3 bit=28.33us no-reply
      transient  2026-12-06_023736  1139  55760.905 11050.80  C 0100 58  S -  no-reply   <- flag within 3 polls
      transient  2026-12-06_023736  1141  55810.902   25.00  C 00000001000000000101  S ?00  len=20 len=3 undef=1 bit=29.17us   <- flag within 3 polls
      transient  2026-12-06_023736  1142  55811.603    0.70  C c043 45  S -  no-reply   <- flag within 3 polls
      transient  2026-12-06_023736  1143  55835.903   24.30  C 8100 77  S 4043 6a   <- flag within 3 polls
      mid-stream 2026-12-06_023736  1207  57435.827   25.00  C 00010001000000001010001  S 0043 b0  len=23
      mid-stream 2026-12-06_023736  1208  57460.825   25.00  C 0001100010  S 00000000001110  len=10 len=14
      mid-stream 2026-12-06_023736  1209  57461.515    0.69  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_023736  1210  57485.825   24.31  C 1100 a3  S 0043 b0
      mid-stream 2026-12-06_023736  1244  58335.785   25.00  C 0001000100000000101000  S 1  len=22 len=1 bit=37.50us
      mid-stream 2026-12-06_023736  1245  58336.478    0.69  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_023736  1246  58360.795   24.32  C 00?  S 00011001000010011010  len=3 undef=1 bit=24.17us len=20
      mid-stream 2026-12-06_023736  1247  58361.478    0.68  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_023736  1248  58385.783   24.30  C 1100 a3  S 0043 b0
      mid-stream 2026-12-06_140241  3293  82265.900   25.00  C 00001010100  S 000011101011  len=11 len=12
      mid-stream 2026-12-06_140241  3294  82266.590    0.69  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_140241  3295  82290.898   24.31  C 0100 58  S 0043 b0
      mid-stream 2026-12-06_163143  1599  39913.368   25.00  C 0000100110  S 0000010000111  len=10 len=13 bit=25.77us
      mid-stream 2026-12-06_163143  1600  39914.057    0.69  C 0042 2b  S -  no-reply
      mid-stream 2026-12-06_163143  1601  39938.365   24.31  C 0100 58  S 0042 2b
      mid-stream 2026-12-06_173954  1322  32973.125   25.02  C 00010100110000001111110  S 0042 2b  len=23
      mid-stream 2026-12-06_173954  1336  33323.165   25.08  C 110010001000000100001  S 0042 2b  len=21   <- flag within 3 polls
      mid-stream 2026-12-06_173954  1337  33348.088   24.92  C 1100 a3  S 0042 2b   <- flag within 3 polls
      mid-stream 2026-12-06_173954  1339  33398.160   25.07  C 110010010000001011000  S c042 de  len=21   <- flag within 3 polls
      mid-stream 2026-12-06_173954  1340  33423.135   24.98  C 0110010010000010000010  S c042 de  len=22   <- flag within 3 polls
      mid-stream 2026-12-06_173954  1341  33448.082   24.95  C d920 82  S 4042 f1   <- flag within 3 polls
      mid-stream 2026-12-06_173954  1344  33523.155   25.07  C 110010101000011101001  S 0042 2b  len=21
      mid-stream 2026-12-06_173954  1345  33548.077   24.92  C 1100 a3  S 0042 2b
      mid-stream 2026-12-06_183326  1810  45183.920   25.00  C 00000001  S 000010100001001  len=8 len=15
      mid-stream 2026-12-06_183326  1811  45184.613    0.69  C 0042 2b  S -  no-reply
      mid-stream 2026-12-06_183326  1812  45208.920   24.31  C 0100 58  S 0042 2b
      mid-stream 2026-12-06_183326  1892  47208.827   25.00  C 0?0000010000000001011000  S 0042 2b  undef=1
      transient  2026-12-06_190225   273   6751.030   22.43  C 11111111111111111111111111111111  S -  len=32 no-reply
      transient  2026-12-06_190225   274   6753.675    2.65  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   275   6754.000    0.32  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   276   6754.150    0.15  C 11  S -  len=2 bit=26.25us no-reply
      transient  2026-12-06_190225   277   6778.672   24.52  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   278   6778.998    0.33  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   279   6779.148    0.15  C 11  S -  len=2 bit=26.25us no-reply
      transient  2026-12-06_190225   280   6803.673   24.53  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   281   6803.998    0.33  C 1  S 1  len=1 bit=27.50us len=1 bit=27.50us
      transient  2026-12-06_190225   282   6804.148    0.15  C 11  S -  len=2 bit=26.25us no-reply
      transient  2026-12-06_190225   283   6828.597   24.45  C 1100 a3  S -  no-reply
      mid-stream 2026-12-06_194818  2354  58780.235   25.00  C 000110  S 00001000000011011  len=6 len=17
      mid-stream 2026-12-06_194818  2355  58780.925    0.69  C 0142 3d  S -  no-reply
      mid-stream 2026-12-06_194818  2356  58805.235   24.31  C 1100 a3  S 0142 3d
      mid-stream 2026-12-06_195129   182   4488.415   25.04  C 0000010000000001011000  S 0042 2b  len=22
      mid-stream 2026-12-06_195129   183   4513.373   24.96  C 0990 d1  S 0042 2b
      mid-stream 2026-12-06_202901   500  12430.317   25.00  C 000100010000000010  S 00011  len=18 len=5
      mid-stream 2026-12-06_202901   501  12431.010    0.69  C 0042 2b  S -  no-reply
      mid-stream 2026-12-06_202901   502  12455.317   24.31  C 1a80 22  S 0042 2b
      mid-stream 2026-12-06_203952   689  17168.733   25.00  C 0000000  S 000000000  len=7 len=9
      mid-stream 2026-12-06_203952   690  17169.180    0.45  C 011000  S 0443 e8  len=6
      mid-stream 2026-12-06_203952   691  17193.730   24.55  C 0910 da  S 0443 e8
      mid-stream 2026-12-06_203952   990  24668.377   25.00  C 0001100001000000  S 1001101  len=16 len=7
      mid-stream 2026-12-06_203952   991  24669.070    0.69  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_203952   992  24693.375   24.30  C 1100 a3  S 0043 b0
      transient  2026-12-06_204241   128  12875.913 9765.04  C 0000 4e  S 0043 b0
      transient  2026-12-06_204241   129  13549.030  673.12  C 1000 b5  S 0043 b0
      transient  2026-12-06_204241   130  13564.780   15.75  C 1100 a3  S 0043 b0
      transient  2026-12-06_204241   131  13580.755   15.97  C 1100 a3  S 0043 b0
      transient  2026-12-06_204241   132  13600.877   20.12  C 1100 a3  S 0043 b0
      transient  2026-12-06_204825  2024  64623.298 14110.94  C 0000 4e  S 0043 b0
      transient  2026-12-06_204825  2025  66284.967 1661.67  C 0000 4e  S 0043 b0
      transient  2026-12-06_204825  2026  66523.033  238.07  C 0000 4e  S 0043 b0
      transient  2026-12-06_204825  2027  66538.755   15.72  C 0100 58  S 0043 b0
      transient  2026-12-06_204825  2028  66559.955   21.20  C 0100 58  S 0043 b0
      mid-stream 2026-12-06_204825  2508  78559.390   25.00  C 0000?0100111000001001100  S 0443 e8  undef=1
      mid-stream 2026-12-06_212132   496  12329.570   25.00  C 000  S 000  len=3 bit=27.50us len=3 bit=25.83us
      mid-stream 2026-12-06_212132   497  12329.770    0.20  C 000000  S 101  len=6 bit=26.67us len=3 bit=22.50us   <- flag within 3 polls
      mid-stream 2026-12-06_212132   498  12330.045    0.28  C 0  S 00  len=1 bit=15.00us len=2 bit=26.25us   <- flag within 3 polls
      mid-stream 2026-12-06_212132   499  12330.265    0.22  C 0143 a6  S -  no-reply   <- flag within 3 polls
      mid-stream 2026-12-06_212132   500  12354.570   24.31  C 9100 8c  S 4143 7c   <- flag within 3 polls
      mid-stream 2026-12-06_234457  2378  59390.455   25.00  C 00010001000000001  S 00011  len=17 len=5 bit=26.50us
      mid-stream 2026-12-06_234457  2379  59391.150    0.70  C 0043 b0  S -  no-reply
      mid-stream 2026-12-06_234457  2380  59415.455   24.30  C 1185 f2  S 0043 b0

### 3.6 What the raw levels add: the weak control frames

Output of `tools/flag_census.py --raw DIR`, section 5:

    bursts: 722427

    5a. bursts that are not a clean 24-bit frame with a good check byte: 26
      2026-12-04_235323 C    89999.867 ms    5.3 bit times  00010  weakest 1.39 V
      2026-12-05_133529 C      599.835 ms   12.0 bit times  ???00000000?  weakest 0.15 V
      2026-12-05_134154 C   125433.790 ms  847.3 bit times  0000000000000000000000000000000000000000  weakest 0.44 V
      2026-12-05_222201 C    20958.870 ms    9.7 bit times  ???000000?  weakest 0.15 V
      2026-12-05_222201 S    20959.123 ms    0.3 bit times  ?  weakest 0.18 V
      2026-12-05_233244 C        0.000 ms   17.5 bit times  001000011101100000  weakest 1.52 V
      2026-12-05_235934 C   149999.897 ms    4.1 bit times  0001  weakest 1.38 V
      2026-12-06_022000 C    59999.690 ms   12.4 bit times  000110001111  weakest 1.26 V
      2026-12-06_022902 C    49999.622 ms   15.1 bit times  000100010000000  weakest 1.29 V
      2026-12-06_023736 C    28416.158 ms   48.3 bit times  1111111111111111111111111111111111111111  weakest 0.39 V
      2026-12-06_023736 C    44710.105 ms   13.7 bit times  00000000000???  weakest 0.26 V
      2026-12-06_023736 C    44713.067 ms   35.0 bit times  00000000000000000000000000000000000  weakest 0.34 V
      2026-12-06_023736 C    55810.900 ms   20.0 bit times  00000001000000000101  weakest 0.95 V
      2026-12-06_023736 S    55811.412 ms    3.6 bit times  1000  weakest 0.53 V
      2026-12-06_024237 C        0.000 ms   20.5 bit times  10000010000001100001  weakest 1.29 V
      2026-12-06_161045 C    64999.753 ms    9.9 bit times  0001000100  weakest 1.41 V
      2026-12-06_173829 C        0.000 ms    4.9 bit times  01011  weakest 1.53 V
      2026-12-06_173954 C        0.000 ms    9.9 bit times  0001000100  weakest 1.32 V
      2026-12-06_173954 C    33398.085 ms   24.0 bit times  ?00110010010000001011000  weakest 0.24 V
      2026-12-06_180552 C        0.000 ms    6.4 bit times  101011  weakest 1.53 V
      2026-12-06_182211 C        0.000 ms    9.8 bit times  0000110111  weakest 1.41 V
      2026-12-06_185757 C    34999.537 ms   18.5 bit times  000110100111000010  weakest 1.44 V
      2026-12-06_190225 C     6751.030 ms  1132.7 bit times  1111111111111111111111111111111111111111  weakest 0.26 V
      2026-12-06_190225 C     6779.800 ms  981.9 bit times  1111111111111111111111111111111111111111  weakest 0.25 V
      2026-12-06_190225 C     6804.797 ms  635.1 bit times  1111111111111111111111111111111111111111  weakest 0.39 V
      2026-12-06_211336 C        0.000 ms   15.4 bit times  000000001011000  weakest 1.21 V

    5b. answered control frames (24 bits) by weakest bit cell |pin1 - pin2|:
      weakest cell (V)    frames   reply has S15   reply has S14   next control word has C15
      0.00 - 0.50              2          2               2               2
      0.50 - 0.65              0          0               0               0
      0.65 - 0.80             15          0               0               1
      0.80 - 0.90             64          0               0               1
      0.90 - 1.00            306          0               0               1
      1.00 - 1.10            996          0               0               1
      1.10 - up           358242          0               5               0

    5c. answered control frames with a cell under 0.8 V (the decoder's threshold): 17
      2026-12-06_023736    57435.825 ms  C 1100                     weakest 0.76 V  S 0043 after 95.0 us  next C 1880
      2026-12-06_023736    58360.783 ms  C 1190                     weakest 0.77 V  S 0043 after 97.5 us  next C 1100
      2026-12-06_140241    82265.898 ms  C 0a90                     weakest 0.70 V  S 0043 after 90.0 us  next C 0100
      2026-12-06_163143    39913.365 ms  C 09a0                     weakest 0.79 V  S 0042 after 90.0 us  next C 0100
      2026-12-06_173954    32973.105 ms  C 0a60                     weakest 0.76 V  S 0042 after 92.5 us  next C 0100
      2026-12-06_173954    33323.088 ms  C 1910                     weakest 0.70 V  S 0042 after 92.5 us  next C 1100
      2026-12-06_173954    33398.085 ms  C ?00110010010000001011000 weakest 0.24 V  S c042 after 170.0 us  next C d920
      2026-12-06_173954    33423.082 ms  C d920                     weakest 0.44 V  S c042 after 142.5 us  next C d920
      2026-12-06_173954    33523.077 ms  C 1950                     weakest 0.69 V  S 0042 after 92.5 us  next C 1100
      2026-12-06_183326    45183.920 ms  C 0185                     weakest 0.68 V  S 0042 after 90.0 us  next C 0100
      2026-12-06_194818    58780.235 ms  C 1a10                     weakest 0.72 V  S 0142 after 90.0 us  next C 1100
      2026-12-06_195129     4488.373 ms  C 0100                     weakest 0.65 V  S 0042 after 92.5 us  next C 0990
      2026-12-06_202901    12430.317 ms  C 1100                     weakest 0.75 V  S 0042 after 90.0 us  next C 1a80
      2026-12-06_203952    17168.730 ms  C 0100                     weakest 0.79 V  S 0443 after 97.5 us  next C 0910
      2026-12-06_203952    24668.375 ms  C 1840                     weakest 0.72 V  S 0043 after 92.5 us  next C 1100
      2026-12-06_212132    12329.570 ms  C 1100                     weakest 0.70 V  S 0143 after 97.5 us  next C 9100
      2026-12-06_234457    59390.452 ms  C 1100                     weakest 0.75 V  S 0043 after 97.5 us  next C 1185

    5d. answered exchanges with a top bit in either word (raw reading):
      2026-12-06_023736    55835.900 ms  C 8100                     weakest 1.16  S 4043 after 115.0 us | poll before: C c043 weakest 1.61, S -
      2026-12-06_140832     1869.592 ms  C 8a80                     weakest 1.25  S 4043 after 115.0 us | poll before: C 1a80 weakest 1.08, S 0043 weakest 1.55 after 92.5 us
      2026-12-06_173954    33173.095 ms  C 9100                     weakest 1.15  S 4042 after  90.0 us | poll before: C 1100 weakest 0.93, S 0042 weakest 1.17 after 92.5 us
      2026-12-06_173954    33398.085 ms  C ?00110010010000001011000 weakest 0.24  S c042 after 170.0 us | poll before: C 1920 weakest 0.83, S 0042 weakest 1.51 after 92.5 us
      2026-12-06_173954    33423.082 ms  C d920                     weakest 0.44  S c042 after 142.5 us | poll before: C ?00110010010000001011000 weakest 0.24, S c042 weakest 1.39 after 170.0 us
      2026-12-06_173954    33448.082 ms  C d920                     weakest 1.14  S 4042 after  92.5 us | poll before: C d920 weakest 0.44, S c042 weakest 1.33 after 142.5 us
      2026-12-06_212132    12354.567 ms  C 9100                     weakest 1.20  S 4143 after 115.0 us | poll before: C 1100 weakest 0.70, S 0143 weakest 1.58 after 97.5 us

    5e. quiet time between control frame and reply (us): count
      unflagged replies (359622): 80.0 to 105.0 us; above 105 us: 0
      flagged replies (7): 90.0: 1, 92.5: 1, 115.0: 3, 142.5: 1, 170.0: 1

(In 5d the first row's "poll before: C c043" is the set's 0xC043 reply, which the
pairing takes for a control frame because the plug-in frame before it is in two
pieces; table 2.1 has it right.)

Reading of these tables:

- **The set's threshold.** 15 control frames with a weakest cell of 0.65 to 0.79 V
  were answered normally; the two with cells of 0.24 and 0.44 V drew 0xC042. A set
  accepts a 0.65 V cell and complains at 0.44 V [M1 for the lower bound: one capture,
  one set; the weak cells there are the first cells of the frame]. The patent's
  figures are "logic beyond 1.2 V, quiet within 0.5 V" [D].
- **What precedes control bit 15.** In all five places the control unit's frame one
  poll before the first flagged word is weak on pin 1: 1.08 V (and a sudden step from
  a steady 1.33 V, section 4.1), 0.93 V, 0.83 V, 0.70 V, and at plug-in 0.95 V with a
  dropout. Frames under 1.1 V are 0.38 % of all answered frames (1,383 of 359,625),
  so five of five is not chance. But weakness alone does not trigger the flag: 1,377
  of the 1,383 were not followed by a flagged word (the other six are the four first
  flags in mid-stream and the two repeats in `173954`).
- **The reply was fine at the tap.** In the same five places the set's reply to that
  weak frame is a clean frame with a valid check byte (0x0043, 0x0042, 0x0042, 0x0143;
  0xC043 at plug-in), at full level, after a normal gap. If control bit 15 means "I
  got no valid reply", the control unit did not receive what the tap recorded.
- **Late replies.** No unflagged reply in 359,622 starts later than 105 us after the
  control frame. The BIS-34D's three replies with bit 14 alone start at 115 us
  (`023736`, `140832`, `212132`) [M]; the 10-button set's two came at 90 and 92.5 us
  [M1]; the two 0xC042 at 170 and 142.5 us.

Only pin 1 of the control unit's driver sags (its high level 2.4 to 2.9 V instead of
3.0 V, its low level 1.9 to 2.2 V instead of 1.8 V); pin 2 hardly moves, and the
set's own frames 0.7 ms later are at full level on both pins.

Two explanations fit, both [I], neither tested:

- (a) A series fault on pin 1 between the control unit and the tap (cord, jack,
  breadboard contact). It would weaken the control unit's frames at the tap and at
  the set, leave the set's frames whole at the tap, and weaken them at the control
  unit, which then misses a reply the tap saw. This would make control bit 15 "no
  valid reply" in every case, as A-2 says.
- (b) A fault inside the control unit's line circuit that weakens its driver and
  upsets its receiver at the same moment, or a control unit that flags its own bad
  transmission.

The weak frames cluster in time (60 in `2026-12-06_154242`, 43 in `153237`, 42 in
`163143`, 24 in the four seconds after the plug-in of `023736`), which suits a
mechanical cause, but that is no proof.

## 4. Raw checks

Method: `tools/raw_window.py`, bits read on the nominal 25 us grid from the first
driven sample, independent of the decoder's fitted clock. Voltages are pin 1 minus
pin 2; 400 kS/s, ten samples per bit. Trace characters: `#` above +0.8 V, `_` below
-0.8 V, `+` and `-` between 0.4 and 0.8 V, `.` quiet.

Every flagged word of table 2.1 was re-read. The first four cells hold the top bits:

| Capture | Burst at ms | Word, check, CRC | First four cells, V | Verdict |
|---|---|---|---|---|
| `140832` | 1869.5925 | 8a80 f6 ok | +1.25 -1.29 -1.29 -1.29 | bit 15 on the wire |
| `140832` | 1870.3100 | 4043 6a ok | -1.57 +1.58 -1.55 -1.56 | bit 14 on the wire |
| `173954` | 33173.0950 | 9100 8c ok | +1.33 -1.33 -1.35 +1.31 | bit 15 on the wire |
| `173954` | 33173.7875 | 4042 f1 ok | -1.38 +1.38 -1.35 -1.30 | bit 14 on the wire |
| `173954` | 33398.0850 | 9920 58 (see 4.2) | +0.24 -0.53 -0.55 +0.97 | bit 15 weak but positive |
| `173954` | 33398.8525 | c042 de ok | +1.41 +1.39 -1.41 -1.39 | bits 15, 14 on the wire |
| `173954` | 33423.0825 | d920 82 ok at 0.3 V | +0.44 +0.44 -0.97 +1.01 | bits 15, 14 weak but positive |
| `173954` | 33423.8250 | c042 de ok | +1.38 +1.46 -1.44 -1.36 | bits 15, 14 on the wire |
| `173954` | 33448.0825 | d920 82 ok | +1.14 +1.15 -1.30 +1.30 | bits 15, 14 on the wire |
| `173954` | 33448.7725 | 4042 f1 ok | -1.41 +1.39 -1.41 -1.40 | bit 14 on the wire |
| `212132` | 12354.5675 | 9100 8c ok | +1.20 -1.23 -1.23 +1.20 | bit 15 on the wire |
| `212132` | 12355.2825 | 4143 7c ok | -1.56 +1.58 -1.56 -1.56 | bit 14 on the wire |
| `023736` | 55811.6025 | c043 45 ok | +1.63 +1.64 -1.65 -1.63 | bits 15, 14 on the wire |
| `023736` | 55835.9000 | 8100 77 ok | +1.16 -1.25 -1.31 -1.30 | bit 15 on the wire |
| `023736` | 55836.6175 | 4043 6a ok | -1.56 +1.58 -1.56 -1.56 | bit 14 on the wire |
| `190225` (control, unplug run) | 203.9075 | 89c0 04 ok | +1.68 -1.71 -1.71 -1.70 | bit 15 on the wire |
| `133529` (control, power-up run) | 1664.4675 | 9000 9a ok | weakest cell 1.74 | bit 15 on the wire |

A flagged cell is a full bit cell at full level, ten samples wide, with clean edges
on both sides; the check byte fits the flagged word and not the unflagged one
(0x8A80 gives 0xF6, 0x0A80 gives 0xD9, 0x1A80 gives 0x22). The flags are not decoder
artefacts [M].

### 4.1 `2026-12-06_140832`, line 77 (0x8A80, 0x4043)

    burst at 1869.5925 ms, 600.0 us = 24.00 bit times -> 24 bits  word 8a80 check f6  CRC ok
      trace ########## -_________ __________ __________ +######### -_________ +######### -_________ +######### -_________ __________ ...
    quiet for 120.0 us
    burst at 1870.3100 ms, 600.0 us = 24.00 bit times -> 24 bits  word 4043 check 6a  CRC ok
      trace _________- ########## __________ __________ __________ __________ __________ __________ __________ ########## __________ ...

The neighbourhood (`--brief --thr 0.3`; columns: start ms, quiet before it in us,
length in bit times, word, check, CRC, weakest cell, then pin 1 and pin 2 during a 1
and during a 0, volts against pin 6):

       1819.5950         -  24.10  1100 a3 ok  1.33  3.00 1.66  1.82 3.17
       1820.2900      95.0  24.10  0043 b0 ok  1.55  3.14 1.56  1.59 3.14
       1844.5925   23702.5  24.10  1a80 22 ok  1.08  2.74 1.66  2.08 3.19
       1845.2850      92.5  24.10  0043 b0 ok  1.55  3.13 1.56  1.57 3.17
       1869.5925   23707.5  24.10  8a80 f6 ok  1.25  2.94 1.67  1.88 3.17
       1870.3075     115.0  24.10  4043 6a ok  1.55  3.14 1.56  1.59 3.15
       1894.5925   23685.0  24.00  0a90 eb ok  1.18  2.97 1.66  1.85 3.18
       1895.2825      92.5  24.10  0043 b0 ok  1.57  3.14 1.56  1.58 3.16

In the stretches looked at before the event (19 to 120 ms and 1594 to 1820 ms) every
control frame has pin 1 at 3.00 or 3.01 V high and 1.81 or 1.82 V low. At 1844.6 ms, the poll before the flag, pin 1
reaches only 2.74 V and 2.08 V; afterwards it wanders between 2.94 and 3.10 V. Pin 2
and the set's frames do not change. The reply to the weak 0x1A80 is a clean 0x0043.

### 4.2 `2026-12-06_173954`, lines 1322 to 1345 (33.0 to 33.5 s)

`tools/README.md` files this stretch under plug and unplug transients. Nothing was
plugged: the set answers every poll. For half a second the levels of both ends wander
(idle level 2.16 to 2.25 V instead of 2.33 V) and five control frames start weak:

    burst at 32973.1050 ms  bits ?00010100110000001111110   cells -0.76 -0.86 -0.88 -0.88   = 0a60 7e, reply 0042 normal
    burst at 33323.0900 ms  bits ???110010001000000100001   cells -0.71 -0.73 -0.73 +1.21   = 1910 21, reply 0042 normal
    burst at 33398.1100 ms  bits  ??110010010000001011000   (23 bits at 0.8 V; first cell missing)
    burst at 33423.0850 ms  bits ??0110010010000010000010   cells +0.44 +0.44 -0.97 +1.01   = d920 82
    burst at 33523.0800 ms  bits ???110010101000011101001   cells -0.69 -0.69 -0.69 +1.13   = 1950 e9, reply 0042 normal

The frame at 33398 ms, sample by sample (ms, pin 1, pin 2, difference):

    33398.0825  2.258  2.263 -0.005      quiet
    33398.0850  2.457  2.263 +0.194      first cell: ten samples +0.19 to +0.29 V
    33398.1050  2.528  2.239 +0.290
    33398.1100  1.953  2.422 -0.469      second and third cell: -0.47 to -0.61 V
    33398.1575  1.930  2.455 -0.525
    33398.1600  2.891  2.061 +0.830      fourth cell: +0.83 to +0.99 V, then full level

The last 20 bits read `1001 0010 0000 0101 1000`: address and value 0x920, check
byte 0x58. Of the sixteen words 0x0920 to 0xF920 only **0x9920** has check byte 0x58
(0x1920 gives 0x77, 0xD920 gives 0x82). The first cell is positive (pin 1 higher =
1), the second and third negative, which is 0x9920 bit for bit. The frame at
33423 ms decodes at 0.3 V as 0xD920 with a valid check byte.

So the sequence is: 0x1920 (weakest cell 0.83 V) answered 0x0042; 0x9920 (weak start)
answered 0xC042, 75 us late; 0xD920 (weak start) answered 0xC042, 50 us late; 0xD920
at full level answered 0x4042; 0x1930 answered 0x0042.

The earlier flag in this stretch, line 1330:

    burst at 33173.0950 ms, 600.0 us  word 9100 check 8c  CRC ok   cells +1.33 -1.33 -1.35 +1.31
    quiet for 95.0 us
    burst at 33173.7875 ms, 600.0 us  word 4042 check f1  CRC ok   cells -1.38 +1.38 -1.35 -1.30

The poll before it (33148.0975 ms) is 0x1100 with a weakest cell of 0.93 V, answered
by a valid 0x0042 whose own weakest cell is 1.17 V (normal 1.5 V).

### 4.3 `2026-12-06_212132`, lines 496 to 500

The four decoder lines 496 to 499 are one exchange:

    burst at 12329.5700 ms, 600.0 us = 24.00 bit times   bits at 0.8 V 000?000?000000??10?000??   at 0.3 V: 1100 a3, CRC ok
      trace __________ __________ _________- ###++++++. __________ __________ _________- #++++++++. __________ ... #########+ _________- #####++++. ______---- ---_______ _________- #++#++++++ ++++++++++
      levels: bit 1 pin1 2.43 pin2 1.73; bit 0 pin1 2.05 pin2 2.95
    quiet for 97.5 us
    burst at 12330.2650 ms  word 0143 check a6  CRC ok
    burst at 12354.5675 ms  word 9100 check 8c  CRC ok   cells +1.20 -1.23 -1.23 +1.20
    quiet for 117.5 us
    burst at 12355.2825 ms  word 4143 check 7c  CRC ok   cells -1.56 +1.58 -1.56 -1.56

A complete filler at about half level on its 1 bits, a normal reply, then the flagged
filler. "9100 after a corrupted exchange" in `OPEN.md` should read "after a weak but
complete filler that the set answered normally".

### 4.4 `2026-12-06_023736`, lines 1141 to 1143 (plug-in) and 1207 to 1248

    burst at 55810.9025 ms, 497.5 us -> 20 bits  00000001000000000101      cells about 1.0 V
    quiet for 15.0 us
    burst at 55811.4125 ms,  90.0 us ->  4 bits  ?000   trace #####+____ __________ __________ _____-
    quiet for 102.5 us
    burst at 55811.6025 ms  word c043 check 45  CRC ok   cells +1.63 +1.64 -1.65 -1.63
    burst at 55835.9000 ms  word 8100 check 77  CRC ok   cells +1.16 -1.25 -1.31 -1.30
    quiet for 117.5 us
    burst at 55836.6175 ms  word 4043 check 6a  CRC ok   cells -1.56 +1.58 -1.56 -1.56

The control frame is 0x0100 0x58 (20 + 4 bits fit it) with the line falling quiet for
15 us at the start of bit 21: a real fault on the wire, at the moment a set is being
plugged in.

The four later events in this file (lines 1207, 1208, 1244, 1246), which the log
counted as glitches, decode at 0.3 V as 0x1100, 0x1880, 0x1100, 0x1190 with valid
check bytes; cells down to 0.76 V; all answered 0x0043 normally; no flag followed.

### 4.5 Contradicting cases

Looked for: a damaged exchange without a flag, a flag without a cause, a flagged
control word without status bit 14. Found none on the wire. What does not fit A-2 as
written:

- the 0xC043 at plug-in has status bit 14 although the control word had no bit 15;
- the 0x8100 after it has no bit 14 although the reply before it had bit 15;
- the reply before each first flagged control word is valid at the tap (5 of 5).

## 5. Conclusion

Measured, on the wire, raw-checked:

- [M] Top bits occur outside the power-up and unplug runs: 7 answered control words
  with bit 15 (two of them also bit 14), 8 status words with bit 14 (three of them
  also bit 15), in 4 captures. Control 01 and status 10 never occur.
- [M] Every answered control word with bit 15 drew status bit 14 (7 of 7).
- [M] Status bit 15 appeared only in reply to a control frame damaged on the wire
  (3 of 3, two captures), and every such frame drew it (3 of 3).
- [M] A flagged control word repeats the previous word's address and value with the
  current phase bit (7 of 7 and all runs); the scan catches up afterwards.
- [M] The decoder's "damaged control frames" are complete frames at reduced pin 1
  level (19 of 21); sets answer them normally down to a 0.65 V cell.
- [M] The control unit's frame before each first flag is weak on pin 1 (5 of 5), and
  the reply to it is valid at the tap (5 of 5).
- [M] The BIS-34D answers 20 to 25 us later than usual when it sets bit 14 alone (3
  of 3, three captures).
- [M1] Control bit 14 follows a reply with status bit 15 (2 of 3; one capture).
- [M1] A frame whose first cells are at 0.44 V or less draws status bit 15; the reply
  is 50 to 75 us late.

Stays [I]:

- A-2 as a whole: bit 15 control = "no valid reply to my last poll", status bit 15 =
  "your frame was bad", bit 14 = acknowledgement. The census is compatible with it
  and sharpens it (status takes the values 00, 01, 11; control 00, 10, 11), but
  nothing was provoked. The "no valid reply" reading of control bit 15 for the
  answered cases needs explanation (a) of section 3.6, which is itself [I].
- That the retransmission scheme is the one of the link patent.

Contradicted in the existing documents (details for whoever integrates):

- `OPEN.md` line 87: "two undecodable frames, then `d920`" are 0x9920 and 0xD920.
- `OPEN.md` lines 90 to 92: "Control bit 14 came once" is twice; "status bit 15 ...
  in a first reply after plug-in" is one of seven attaches and the same damaged-frame
  case; line 88 "after a corrupted exchange" is a weak but valid filler.
- `PROTOCOL.md` lines 147 to 149: "five control words in four captures" is seven;
  "five of five" is seven of seven.
- `PROTOCOL.md` lines 150 to 151: status 0xC042 / 0xC043 are listed for four
  captures; they occur only in `023736` (once) and `173954` (twice). `140832` and
  `212132` have status bit 14 only.
- `tools/README.md` line 147: "Control frame damaged in mid-frame" is a complete
  frame below the 0.8 V threshold; the list of captures there lacks `173954` (five
  frames), `195129` and `204825`. Line 149: `173954` at 33.0 to 33.5 s is not a plug
  or unplug transient.
- `captures/INDEX.md` line 223 (`140832`, "One glitch poll at 1.87 s"), line 287
  (`212132`, "Corrupt burst 12.33 s") and line 243 (`173954`, "Undecodable frames
  33.0-33.5 s"): these are flag exchanges and weak but valid frames, not corruption.

Open, and what would settle it:

- [?] Why the control unit's pin 1 level sags, and whether its receiver is deaf at
  that moment. Passive check on the bench as it is (needs Chris, no driving): one
  capture while the tap cord on the control-unit side is moved or reseated, and one
  with the probes on the other side of that cord; if flags and weak frames follow the
  cord, explanation (a) holds.
- H-3 remains the real test: withhold or corrupt single frames with a device that
  drives the line. Predictions from this census: a withheld reply gives the same word
  again with bit 15; a control frame with bit 15 gives status bit 14 in the reply; a
  control frame the set cannot read gives status 11, and the control unit answers
  that with control 11.
- A decoder threshold of 0.3 V instead of 0.8 V decodes all but two of the answered
  control frames in the collection. Nothing was changed; for one file:
  `python3 tools/decode_atl.py captures/2026-12-06_173954_*.csv.zst --ch diff --thr 0.3`
  prints lines 1322, 1336, 1340 and 1344 as `0a60 7e`, `1910 21`, `d920 82` and
  `1950 e9` (run 2026-12-07; the project's own decoder, so a third reading).

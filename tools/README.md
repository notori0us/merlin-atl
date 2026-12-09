# tools/README.md: every tool, how to run it, what it cannot do

This is the one description of the tools. Other documents link here and do not repeat
it. Bench procedures (hookup, markers, what may be connected) are in `BENCH.md`; what
each capture holds is in `captures/INDEX.md`; what the words on the wire mean is in
`PROTOCOL.md`.

Every command below is run from the project folder (`~/workspace/merlin-atl`).
State as of 2026-12-07; section 9 lists what changed that day.

## 1. Overview

| Tool | Does | Interpreter | Touches hardware |
|---|---|---|---|
| `capture_atl.py` | records the data pair (pins 1-2) with the AD3, writes `.csv` + decoded `.txt`, then compresses the `.csv` to `.csv.zst` in the background | `python3` | **yes** (AD3) |
| `capture_audio.py` | records an audio pair (pins 4-5 or 7-8) with the AD3, writes `.wav` + `.npz` + `.png` | `.venv/bin/python` | **yes** (AD3) |
| `ring_merlin.sh` | makes the house PBX call one of the 410's line jacks (141-144) | `bash` | **yes** (places a call) |
| `decode_atl.py` | sample CSV to one line per poll; the decoder library of `capture_atl.py` | `python3` | no |
| `atl_frames.py` | word list or decoded `.txt` to the two generator voltages for a set, decoded back as a check; writes a `.words` file. Offline only: rung 0 of `DRIVE-AD3-DRAFT.md`, nothing plays it yet (2026-12-08) | `python3` | no |
| `drive_atl.py` | plays a `.words` file from the AD3's two generator outputs and records them with its scope. Loopback hookup only (generator into scope, nothing on the tap); written 2026-12-08, **not yet run on the device** | `.venv/bin/python` | **yes** (enables the generator outputs) |
| `timeline.py` | decoded `.txt` to one line per change, and the alert-word listing (`--alerts`) | `python3` | no |
| `scan_gaps.py` | where the lamp scan runs late or early against 2 polls per slot, per capture or counted over all (`OPEN.md` A-21); first look, 2026-12-08 | `python3` | no |
| `captures_index.py` | lists the capture sets and checks them against `captures/INDEX.md` | `python3` | no |
| `alert_grid.py` | decoded `.txt` to alert words, lone 0x0000 words and their place on the 41-poll (1.025 s) tick | `python3` | no |
| `flag_census.py` | decoded `.txt` (all of them) to every word with bit 15 or 14, with context, and every irregular line | `python3` | no |
| `raw_window.py` | raw `.csv.zst` to the bursts of a time window: sample trace, bits, check byte, cell voltages | `python3` | no |
| `audio_tones.py` | audio-pair `.npz` to tones per 0.1 s window | `.venv/bin/python` | no |
| `dtmf_bursts.py` | audio-pair `.npz` to bursts in the DTMF band with exact frequencies | `.venv/bin/python` | no |
| `mic_events.py` | microphone `.wav` to sound events (start, length, level, spectrum) | `.venv/bin/python` | no |
| `mic_slots.py` | microphone `.wav` to the low / mid / high pattern of each ring | `.venv/bin/python` | no |
| `transcribe.py` | `.wav` to text, locally (faster-whisper) | `.venv/bin/python` | no |
| `sound_analysis.py` | microphone `.wav` and audio-pair `.npz` to exact pitches, warble period, burst edges, divider fits; compares each recorded alert with its synthesis | `.venv/bin/python` | no |
| `synth_sounds.py` | alert code, tone name or DTMF digits to a synthesised `.wav` (never into `captures/`); decodes any alert code | `.venv/bin/python` | no (writes a file, plays nothing) |

Every analysis tool prints its full description with `--help`, and a usage line with
exit status 2 when the arguments are wrong. The two capture tools print the option
list of `argparse`.

**Which Python.** The system `python3` (3.14) has no numpy; it runs the tools that
need only the standard library. `.venv/bin/python` is the project-local environment
(numpy 2.5, matplotlib 3.11, faster-whisper 1.2); it runs everything else. Running a
numpy tool with `python3` fails with `ModuleNotFoundError`. Prefix analysis runs with
`PYTHONDONTWRITEBYTECODE=1` or delete `tools/__pycache__/` afterwards: it is build
output, not part of the project.

**Hardware tools.** `capture_atl.py`, `capture_audio.py` and `ring_merlin.sh` are run
only in a bench session with Chris. An agent working on documents or analysis never
runs them, not even to "check that they still work"; read the source instead. Their
`--help` is harmless. The rules for the bench are in `BENCH.md`, section 1 (never a
signal lead on pin 3; WaveForms closed; test calls only to 141-144).

## 2. Recording tools

### capture_atl.py (data pair)

    python3 tools/capture_atl.py LABEL --seconds N --rate 400000 --quiet

| | |
|---|---|
| Input | AD3 scope channel 1 on pin 1, channel 2 on pin 2, both against pin 6 |
| Output | `captures/<id>_<LABEL>.csv` (time, ch1, ch2 for the samples around each burst) and `captures/<id>_<LABEL>.txt` (decoded, format in section 3). After both are written the `.csv` is handed to a detached, low-priority `zstd -19 --rm`, so a few minutes later it is `<id>_<LABEL>.csv.zst` (since 2026-12-07; not yet run on the bench, only the helper was tested on a scratch file [M1]). `--keep-csv` skips that; without `zstd` installed the `.csv` simply stays |
| Options | `--seconds` (default 2), `--rate` (default 1e6; 400000 is what every capture after the first two used), `--range` (default 50 V p-p), `--thr` decode threshold (default 0.8 V differential), `--quiet` (print the summary only), `--uniq` |
| Prints | header, levels, lost / corrupt sample counts, number of polls, the 20 most frequent control and status words |

Limits and pitfalls:

- The id (`YYYY-MM-DD_HHMMSS`) is taken when the tool starts, before the AD3 is opened
  and before a fixed 2 s settling wait. Sample 0 is at least 2 s later than the id,
  and its wall-clock time is stored nowhere. This is why a microphone recording and a
  data capture have to be aligned by hand (recipe 6.3).
- LABEL is typed before the take, so it describes the plan. Keep it short, and write
  what happened into `captures/INDEX.md`. The file is never renamed.
- The header always says `ch1=pin1 ch2=pin2 vs pin6`, whatever is connected.
- There is no field for the set, the jack or the other stations: they go into the
  index row.
- The whole recording is held in memory before anything is written. 240 s at 400 kS/s
  worked (`2026-12-06_172359`); longer has not been tried.
- A burst is kept in the `.csv` when the pair differs by more than 0.4 V (half the
  decode threshold), with 150 us before and after.
- The Adept runtime writes `DebugErc.log` into the current folder at each run [I, from
  the file's content and time stamp]. It is not project data.
- Only one program can own the AD3: close WaveForms first.

### capture_audio.py (audio pairs)

    .venv/bin/python tools/capture_audio.py LABEL --seconds N --range 50

| | |
|---|---|
| Input | AD3 channel 1 and 2 on the two wires of one pair (4-5 or 7-8), against pin 6 |
| Output | `.npz` (`ch1`, `ch2` in volts as float32, `rate`; 50 kS/s), `.wav` (ch1 - ch2, 16-bit mono, **peak-normalised**), `.png` (both traces, the difference, spectrogram 0-5 kHz) |
| Options | `--seconds` (default 10), `--rate` (default 50000), `--range` (default 5: **do not use the default**) |
| Prints | mean, min, max and rms per channel; per second: rms of the difference, rms of the common mode, three strongest frequencies. This table is printed only, not saved |

Limits and pitfalls:

- **Always pass `--range 50`.** The default `--range 5` (+/-2.5 V) clips: both wires
  sit near 3.0 V during a call. `2026-12-06_013704` is unusable for this reason.
- The `.wav` is scaled to its own peak, so its level means nothing and cannot be
  compared between files. Take every level from the `.npz`.
- The `.npz` does not record the pins, the range or the lost / corrupt counts. Put the
  pins in LABEL (`pins4-5`, `pins7-8`); `captures_index.py` reads the kind from there.
- Same id caveat as `capture_atl.py`.
- Key presses are not visible on an audio pair. If the question is what was pressed
  when, record the data pair.

### ring_merlin.sh (test call)

    tools/ring_merlin.sh [141|142|143|144] [--dry-run] [--silent] [--seconds=N]

Sends one Asterisk CLI `channel originate` to the house PBX through two ssh hops. It
returns at once and prints `originate sent at HH:MM:SS.mmm`; write that time into the
log entry. Default target 141. Unanswered, the line rings 30 s. Answered, the far end
plays hold music for up to N seconds (default 120, range 1-240), or silence with
`--silent`. `--dry-run` only asks for the endpoint state; nothing rings. Any other
argument is refused. It changes no configuration anywhere.

Limits: `--help` prints the first 24 comment lines of the script. The refusal message
names only "141, 142, 143, 144 and --dry-run" although `--silent` and `--seconds=N`
are accepted too. Which numbers may be called, and by whom, is in `BENCH.md`, sections
1 and 6.

### The microphone (no tool)

    pw-record --rate 48000 --channels 1 captures/$(date +%F_%H%M%S)_mic-laptop_LABEL.wav

Stop it with Ctrl-C. Check the input first: `wpctl get-volume @DEFAULT_AUDIO_SOURCE@`
must print `Volume: 0.30` without `[MUTED]` (1.00 clipped, `2026-12-06_221602`; a muted
input cost take 10), and the laptop's microphone privacy switch must be on. The
recording starts with a pop; the analysis tools skip the first 0.6 s.

## 3. The decoded `.txt` and its artefacts

    # 2026-12-06_233356  <label>  60.00 s at 0.400 MS/s  range 50 Vpp  ch1=pin1 ch2=pin2 vs pin6
    # ch1 median 2.34 V, min 1.55, max 3.16; ch2 min 1.52, max 3.17; lost 0, corrupt 0
        23.695       -  C 0880 f5  S 0043 b0
        48.693   25.00  C 0100 58  S 0043 b0
    ...
    # unique control frames: N        (then one line per distinct word with its count)
    # unique status frames: N

Columns: time of the poll in ms from sample 0; ms since the previous line; `C` control
word (16 data bits as hex) and its check byte; `S` status word and check byte, or `-`
when the set did not reply; flags. Flags: `len=N` (the frame is not 24 bits, and its
bits are then printed raw instead of hex), `undef=N` (bits between the thresholds),
`bit=X us` (bit clock more than 3 % off), `no-reply`, `C-crc!` / `S-crc!` (check byte
wrong; none occurs in any capture so far).

Four things in these files look like data and are not [M, found by scanning all
decoded files, 2026-12-06 and 2026-12-07; the second re-read from the raw samples,
`notes/analysis-2026-12-07/A-4b_flag-bit-census.md`]:

| Artefact | Looks like | How to tell | Where |
|---|---|---|---|
| Burst cut off by the end of the recording | a short bit string in the C column; when it is four bits long it reads as a hex word: `C 0001  S -  len=4 no-reply` looks like alert 01 | last line of the file, a `len=` flag, no check byte after the word | `2026-12-04_235323` (`C 00010`), `2026-12-05_235934` (`C 0001`) |
| Control frame with bit cells under the 0.8 V threshold. On the wire it is complete and valid (the control unit's pin 1 level sagged for that frame) and the set answers it normally; it is not damaged | the frame is printed as one bit string with `len=` or `undef=`, or as two bit strings with the set's reply as a line of its own, status word in the C column: `C 0042 2b  S -  no-reply` | a raw bit string in the C column in mid-stream; the lone line comes 0.2 to 0.7 ms after the previous one instead of 25 ms. `raw_window.py --thr 0.3` reads the frame | `2026-12-06_023736` (four), `2026-12-06_140241`, `2026-12-06_163143`, `2026-12-06_173954` (five, at 33.0-33.5 s; two of them are the flagged words 9920 and d920), `2026-12-06_183326` (two), `2026-12-06_194818`, `2026-12-06_195129`, `2026-12-06_202901`, `2026-12-06_203952` (two), `2026-12-06_204825`, `2026-12-06_212132`, `2026-12-06_234457` |
| Recording starts in the middle of a poll | first line `C 0042 2b  S -  no-reply`: the set's reply without its control frame | first line of the file; the next line follows after 24.3 ms | `2026-12-06_153709`, `2026-12-06_154814` |
| Plug and unplug transients | runs of junk frames of odd length (`C 1  S 1  len=1 ...`) | `len=` flags, lines a fraction of a ms apart | `2026-12-05_134154`, `2026-12-06_190225`, `2026-12-06_023736` at 44.7 and 55.8 s (its frame at 55.81 s is really damaged on the wire) |

`0043` and `0042` are the idle status words of the sets (`0043` = line 10 (BIS-34D),
`0042` = the other sets), and `0043` is also a genuine alert word (program reminder in
ring choice 2, in `2026-12-05_235336` and `2026-12-06_230208`). The genuine ones are
ordinary polls with a status reply. `timeline.py` separates all of these (section 4).

A check that helps: in all 124 decoded captures every genuine alert word (368 of 368)
follows a `0000` control word one poll earlier [M, counted 2026-12-07 with
`timeline.py`]. `timeline.py` marks an alert-looking word without that `0000` with
"no 0000 one poll before".

## 4. Analysis tools for the data pair

### timeline.py

    python3 tools/timeline.py [--hide-scan] FILE.txt [T0 [T1]]
    python3 tools/timeline.py --alerts FILE.txt [FILE.txt ...] [T0 [T1]]

Input: a decoded `.txt`. Default output: one line per poll in which something
happened, time in seconds, items separated by `;`:

| Item | Meaning |
|---|---|
| `S 0043->0143` | the status word changed (`-` = the set did not reply) |
| `C 83=6 (was 2)` | a control word wrote value 6 to address 83 and the last value written there was 2 (`-` = first write in the file) |
| `C ALERT 8F` | alert word 0x008F. Every alert word is printed, repeats included |
| `C alert 00 (was 8F)` | the first 0x0000 word after an alert, unless another alert follows on the next poll (the 0x0000 that precedes every alert word is not printed) |
| `C top bits 9000` | a control word with any of bits 15-13 set |
| `C? ...`, `S? ...` | a frame that is not 24 clean bits; shown, never used as data |
| `?? stray burst +0.69 ms, not a poll: ...` | a decoder line less than 5 ms after the previous one (second artefact of section 3); shown, never used as data |

`T0 T1` (seconds) limit what is printed. Lamps and status are tracked from the start
of the file, so a window in the middle shows only real changes.

`--hide-scan` drops the items that are the first write of 0 to an address
(`=0 (was -)`: about 35 lines of the first lamp scan at the top of every file, and
80 / 90 / A0 = 0 when program mode is first entered) and nothing else on those lines.

`--alerts` prints the alert words only:

    #     t_s   +prev_s code note
       12.130        -  05
       12.955    0.825  00  first 0000 after 05
       14.555    2.425  05

`+prev_s` is the time since the previous alert word; on a `00` line it is the time
since the alert it follows, which is the length of a signal beep (05, 01) or the moment
ringing stopped. With several files every line starts with the capture id.

Limits and pitfalls:

- **Do not pipe the output through `grep -v "=0 (was -)"`**, the recipe that used to
  be in `CLAUDE.md`. It deletes whole lines, and a status change that shares a line
  with a first zero write disappears with it (in `2026-12-06_233356` the T/P switch
  going to P at 2.174 s). Use `--hide-scan`.
- No names: status words, key codes, lamp addresses and alert codes are raw hex.
  Look them up in `PROTOCOL.md`.
- Bit 12 of the control word (the phase clock) is ignored; fillers are never printed.
- It prints changes, so a lamp rewritten with the same value does not show.
- The `00` lines are a reading aid, not a protocol statement: 0x0000 is also part of
  every lamp scan.
- Intervals ("12.70 s after the last digit") have to be subtracted by hand.

### decode_atl.py

    python3 tools/decode_atl.py captures/<id>_<label>.csv.zst --ch diff --uniq
    python3 tools/decode_atl.py --selftest

Input: a `.csv` or `.csv.zst` of samples (a `capture_atl.py` burst-window file or a
WaveForms scope export); a `.zst` is decompressed while reading, with the standard
library (`compression.zstd`, Python 3.14 or later). Output: the text format of section 3 on standard output. With `--ch diff
--uniq` the output is identical to the stored `.txt`, so it only needs running to try
another `--thr` (threshold, default 0.8 V) or `--invert`. It is also the library that
`capture_atl.py` decodes with.

Limits and pitfalls:

- **`--ch diff` is required on this project's captures.** The default `--ch 1`
  decodes one wire alone and prints garbage (every poll `1111...1 len=64`). The tool
  now warns on standard error when it sees a `capture_atl.py` header without
  `--ch diff`; the default itself was left alone.
- A frame that is not 24 clean bits is printed as raw bits in the same column as hex
  words (first artefact of section 3). Not changed, because that would change the
  format of every future `.txt`.
- A lone burst is always called the control frame (second and third artefact).
- The default threshold of 0.8 V cuts frames that are complete but weak (second
  artefact). At `--thr 0.3` all but two answered control frames in the collection
  decode. The default and the stored `.txt` files were left as they are; whether to
  change either is `OPEN.md` A-17.
- Reading a large raw file (100 MB as `.csv`, about 13 MB as `.csv.zst`) takes minutes
  and a lot of memory; the `.txt` is already there.
- The self-test synthesises frames at the patent's 25.3 ms period, not the measured
  25.00 ms. Harmless.
- "Never run on a real capture" in older notes is out of date: every capture goes
  through `decode()`, and the command line reproduces the stored `.txt`.

### captures_index.py

    python3 tools/captures_index.py              every capture set: id, kind, seconds, files, label
    python3 tools/captures_index.py 2026-12-06_22        only ids that start so
    python3 tools/captures_index.py --check      compare with captures/INDEX.md (exit 1 on a difference)
    python3 tools/captures_index.py --rows       skeleton rows for sets that have no row yet

Reads file names, the first line of each `.txt` and the header of each `.wav`. It
never reads the raw samples (`.csv.zst`, or a `.csv` not yet compressed). The kind comes from the extensions and from `pins4-5`,
`pins7-8` or `mic-` in the name; a file named otherwise is "other". The hand-written
columns of `INDEX.md` are not checked.

### alert_grid.py

    python3 tools/alert_grid.py --summary captures/*.txt        counts and residual histograms
    python3 tools/alert_grid.py --alerts | --zeros | --starts | --gaps FILE.txt [...]
    python3 tools/alert_grid.py --events FILE.txt [T0 [T1]]     timeline plus the non-scan zeros
    python3 tools/alert_grid.py --words FILE.txt N0 N1          non-filler control words by poll index

Input: decoded `.txt` files, read with the parser of `timeline.py` (which it imports).
It gives every poll an index counted from time, so a lost or split line does not shift
it, and places alert words and 0x0000 words on the 41-poll tick: `m41` is the tick
phase, `res` the distance in polls from the previous tick observation of the same
capture, less whole ticks. `--starts` sets the first alert of each run against the lamp
word that announced the call; `--gaps` lists the repeat gaps; `--events` is the
`timeline.py` listing with poll index, tick phase, phase-bit position and scan position
on every line. The classes (R ringing alert, K key-caused alert, L lone zero, E, S, Q)
are defined in `--help`. Written for the timing study
(`notes/analysis-2026-12-07/A-3_timing-study.md`), which shows its output.

Limits: poll index and phases are per capture and must never be compared between two
captures. The tick is only known where something was sent on it. The classes are
rules of thumb (class Q is "doubtful" by name). Read-only, standard library.

### flag_census.py

    python3 tools/flag_census.py                       every captures/*.txt
    python3 tools/flag_census.py --raw DIR             the same, plus tables from raw listings

Prints every decoded line that carries a 24-bit word with bit 15 or 14 in either
column, with three lines before and after, sorted into power-up, unplug, plug-in and
answered; every attach with its first status word; every irregular line (`len=`,
`undef=`, `bit=`, a lone burst, a poll off the 25.00 ms period) as edge, transient or
mid-stream; totals. A lone-burst line is read as the set's reply. `--raw DIR` adds what
the `.txt` cannot show (weakest bit cell of each answered control frame, reply delays,
bursts that are no clean frame even at 0.3 V); DIR holds one `raw_window.py --brief
--thr 0.3` listing per capture, named `<id>.txt` (the loop is in `--help`; about 5
minutes on one core for all 124 captures). Written for the flag-bit census
(`notes/analysis-2026-12-07/A-4b_flag-bit-census.md`).

Limits: an argument that is not `--raw DIR` is taken as a file name, so a mistyped
option gives "no decoded captures found" and exit status 0. The buckets are decided
from neighbouring lines; the report corrects one pairing by hand (its section 3.6).
Read-only, standard library.

### raw_window.py

    python3 tools/raw_window.py captures/<id>_<label>.csv.zst T0:T1 [T0:T1 ...] [--brief | --samples] [--thr 0.8]

T0 and T1 are milliseconds on the time scale of the decoded `.txt`. The raw file is
streamed and reading stops after the last window, so a look at one poll costs seconds.
For every burst in a window it prints start, length, a one-character-per-sample trace,
the bits read on the nominal 25 us grid (median of the middle 60 % of each cell), the
word with check byte and CRC verdict when the burst is 24 clean bits, and cell and
driver voltages. `--brief` prints one line per burst (with the quiet time before it and
the weakest bit cell); `FILE 0:1e9 --brief --thr 0.3` lists a whole capture. `--samples`
prints the samples themselves.

It does not use `decode_atl.py`, which fits the bit clock and takes one sample per
bit; so it is a second, independent reading of a suspect frame. Limits: `--thr` sets
both what counts as a bit (above it) and as a burst (above half of it), so the same
frame reads differently at 0.8 and 0.3 V; bits between the thresholds print as `?`.
Read-only, standard library.

## 5. Analysis tools for audio and microphone files

Two containers, two scales:

| File | Scale | Tools |
|---|---|---|
| `.npz` (audio pair) | volts | `audio_tones.py`, `dtmf_bursts.py`, `sound_analysis.py` (`cu`, `dtmf`) |
| `.wav` from the microphone | fraction of full scale (1.00 = clipping); levels compare only within one recording | `mic_events.py`, `mic_slots.py`, `transcribe.py`, `sound_analysis.py` (the other subcommands) |
| `.wav` from an audio pair | scaled to the file's own peak: no level at all | `transcribe.py`; `mic_events.py` runs on it but its levels mean nothing |

### audio_tones.py

    .venv/bin/python tools/audio_tones.py captures/<id>_<label>.npz

Prints a line each time the tones change: time, rms of the 0.1 s window in mV, and up
to four spectral lines as (Hz, mV peak). A window counts as loud above 8 mV rms; lines
under 4 mV are not listed.

Limits: frequencies are multiples of 10 Hz. It cannot give the exact tone figures
quoted in `SOUNDS.md` (355.130 Hz and so on); `sound_analysis.py cu` does (since
2026-12-07; before that they came from long FFTs done by hand). Hook-switch thumps
appear as tones at 0-30 Hz. Times are 0.1 s coarse.

### dtmf_bursts.py

    .venv/bin/python tools/dtmf_bursts.py captures/<id>_<label>.npz

Part 1: every burst of energy between 650 and 1700 Hz: start and end (2.5 ms steps),
length, the strongest line in 650-1000 Hz and in 1150-1700 Hz with their level in mV
(frequency from a zero-padded FFT, steps of 0.19 Hz). Part 2 (indented): when the whole
signal goes above or below 8 mV rms, in 0.1 s steps.

Limits and pitfalls:

- Nothing checks that a burst is DTMF. The 434 Hz ringing tone is listed by its
  harmonics (`low 868.0  high 1302.1`), and hook thumps and the end of a dial tone are
  listed as short bursts. A real key has both tones at tens of mV (about 40 and 57 mV
  in these recordings).
- A burst longer than 5.2 s is measured on its first 5.2 s.
- Bursts under 20 ms are dropped and gaps under 15 ms bridged, so it cannot answer
  "what is the shortest digit the 410 sends" below that.
- Fixed 2026-12-07: a recording that started inside a tone printed the gaps instead
  of the bursts (section 9).

### mic_events.py

    .venv/bin/python tools/mic_events.py FILE.wav [THRESHOLD [MIN_MS]]

One line per sound event: start (s), length (ms), rms x 1000, peak, and for events
over 150 ms the six strongest spectral lines above 100 Hz as (Hz, relative height).
THRESHOLD (default 0.004 of full scale; the log mostly used 0.003) decides what counts
as sound. MIN_MS (default 40) is the shortest event printed; give 15 to see key clicks.

Limits and pitfalls:

- **A length is only meaningful with its threshold.** The same reminder ring is 585 ms
  at 0.004 and 605 ms at 0.003. Quote both.
- Key clicks are 25-35 ms and are hidden at the default MIN_MS. Each key press makes
  two clicks 70-80 ms apart.
- The first 0.6 s is skipped (start-up pop). Times printed are file times.
- An event over 2.73 s has its spectrum taken from its first 2.73 s.
- If the noise floor is above the threshold the whole file is one event
  (`2026-12-06_221602`, recorded at input level 1.00): raise the threshold.
- Levels depend on where the laptop stood and on the set's volume control. Compare
  within one recording only.
- Needs a 16-bit mono `.wav`; it says so and stops otherwise.

### mic_slots.py

    .venv/bin/python tools/mic_slots.py FILE.wav [THRESHOLD]

One line per event: start, length, one letter per 50 ms step for the strongest of
three bands (L 480-620 Hz, M 690-800 Hz, H 1020-1160 Hz), peak level x 1000. A 200 ms
ring slot reads as four letters, so personalized ring 1 reads `HHHHLLLLLLLL`.
THRESHOLD default 0.0015.

Limits: it answers one question, which slot pattern a ring has. A steady 758 Hz beep
and the warbled standard ring both read M; the 651 Hz announce beep lies between the
bands. Starts and lengths are 50 ms coarse and differ from `mic_events.py` (7.80 s /
0.65 s here against 7.83 s / 585 ms there for one sound). A second set ringing in the
room covers the slots (`2026-12-06_232905`, `2026-12-06_234457`).

### transcribe.py

    HF_HUB_OFFLINE=1 .venv/bin/python tools/transcribe.py FILE.wav [FILE.wav ...] [--model small.en]

Prints each recognised segment with start and end time and the words with their start
times. Runs on the CPU; a 6 s clip takes about 4 s. The model is in
`~/.cache/huggingface`; with `HF_HUB_OFFLINE=1` the run stays off the network.

Limits (each seen in the log of 2026-12-06): it prints "You" on music or silence,
invents a sentence now and then, repeats the last sentence over a silent stretch, and
its word times are not reliable. Use it to learn what was said; take times from the
level trace (`audio_tones.py`, `mic_events.py`).

### sound_analysis.py

    .venv/bin/python tools/sound_analysis.py SUBCOMMAND

Measures the recorded sounds and compares them with `synth_sounds.py`. Reads
`captures/` (microphone `.wav`, audio-pair `.npz`) and writes nothing. It produced the
figures of `notes/analysis-2026-12-07/A-6_sound-synthesis.md`, which gives the method
and its checks (section 2).

| Subcommand | Prints |
|---|---|
| `warble` | warble period and carrier of every M, H, L segment |
| `lines` | line pattern of the warble against 100 % on/off keying |
| `beeps` | steady beeps: frequency, harmonics, length |
| `bursts` | burst timing of the close BIS-10 recordings |
| `cu` | control-unit tones on the audio pair: exact frequency, level, harmonics, divider fit, low-pass fit, cadence |
| `dtmf` | DTMF per key, divider fit, clock per line |
| `validate` | every recorded alert code against its synthesis, and the control (does the comparison tell codes apart); about two minutes |
| `selftest` | the estimators on synthesised sound, clean and through an artificial reverberation |
| `flips` | inverted warble periods in `2026-12-06_222723` |

Limits and pitfalls:

- The list of recordings and where each alert word lies in them is a table inside the
  tool (`TAKES`): data-pair time of the word plus the clock offset of
  `captures/INDEX.md`. A new recording needs a new row. Offsets are good to 0.05 s, so
  each sound is aligned on its own onset, not on the word.
- A pitch read inside a warble is good to about 0.5 % in a room, and is taken from the
  harmonics above 1.5 kHz only; the fundamental band is pulled by the room. A steady
  tone reads to about 1e-4.
- Burst edges are half height of the rms: a 4 ms window for the close recordings, 30 ms
  in `validate` (which adds 8 ms to both sides). Room recordings read 5 to 37 ms long.
- `validate` does not use level, so it does not tell a quiet form from its full form.
- `flips` covers one file. The per-period check of the other takes quoted in the
  report was a throw-away script and cannot be re-run.

### synth_sounds.py

    .venv/bin/python tools/synth_sounds.py describe CODE             # decode an alert code, no audio
    .venv/bin/python tools/synth_sounds.py alert CODE -o FILE.wav    # [--repeat N] [--steady S] [--timbre square|beep-take2] [--quiet-db DB]
    .venv/bin/python tools/synth_sounds.py tone NAME -o FILE.wav     # dial | ringback | busy | error | beep; [--seconds S]
    .venv/bin/python tools/synth_sounds.py dtmf DIGITS -o FILE.wav   # [--line A|B|C|D|nominal] [--on MS] [--off MS]
    .venv/bin/python tools/synth_sounds.py examples sounds           # the example set in sounds/

Renders the sounds from the measured model (`SOUNDS.md` R8; evidence and fit errors in
the report): 48 kHz, 16-bit mono `.wav`. It reads nothing from `captures/` and refuses
to write there. `describe` prints the segments of any code 00 to FF and says whether
the code is matched to a recording or a prediction.

Limits and pitfalls:

- **Its output is not evidence.** `sounds/README.md` marks every example "matched" or
  "PREDICTION". D6, BE and every code the 410 never sent are predictions from the
  hypothesis `OPEN.md` A-1; the pitch of BE is a placeholder; DTMF `A`-`D` use a
  guessed divider.
- The sounder's timbre is not reproduced: alerts are a band-limited square wave.
  `--timbre beep-take2` copies one microphone position, not the sounder.
- The files were checked numerically only (`sound_analysis.py validate`); nobody has
  listened to them (`OPEN.md` D-21). The tool plays nothing itself.
- 05 and 01 last until the stop word on a real set; `--steady` sets the length here.
- Small figures differ from the report (low-pass corner, line C's clock): `OPEN.md`
  A-20.

## 6. Recipes

### 6.1 Look at a data capture

    ls captures/2026-12-06_233356*                                  # id to file names
    grep 2026-12-06_233356 captures/INDEX.md                        # what it holds
    python3 tools/timeline.py --hide-scan captures/2026-12-06_233356_take9b*.txt
    python3 tools/timeline.py captures/2026-12-06_233356_take9b*.txt 20 40     # a window

To search every capture, search the `.txt` files only, for example
`grep -l "S 006b" captures/*.txt` (the files in which Drop, key 6B, was pressed on
hook). Never let a search run over `captures/*`: the raw `.csv.zst` files are binary and
large, and a new `.csv` can be 100 MB.

### 6.2 List alert words

    python3 tools/timeline.py --alerts captures/2026-12-06_233356_take9b*.txt
    python3 tools/timeline.py --alerts captures/*.txt | awk '$4=="0A"'     # one code, all captures
    python3 tools/timeline.py --alerts captures/*.txt | awk '!/^#/ && $4!="00" {print $4}' | sort | uniq -c

The last line is the census of alert codes (22 distinct codes plus two flagged stray
words on 2026-12-07). This replaces `awk '$4~/^.0[0-9a-f][0-9a-f]$/ && $4!~/^.000$/'`,
which also matched the artefacts of section 3.

### 6.3 Combined take: microphone and data pair, with a timed test call

Bench side (marker, which sets to unplug, the pitfalls found in eleven takes):
`BENCH.md`, section 7 ("Combined take"). Tool side, as one sequence. The log does not record the exact
command lines used on 2026-12-06, so this sequence is reconstructed from the tools and
from what the files look like (microphone file about 5.9 s longer than the data file,
microphone clock 2.8 to 4.4 s ahead); it has not been run as written [I]:

    cd ~/workspace/merlin-atl
    wpctl get-volume @DEFAULT_AUDIO_SOURCE@          # expect "Volume: 0.30", no [MUTED]
    L=line10-bis34d_what-is-tested                   # short label, one for both files
    N=60                                             # seconds of data capture
    pw-record --rate 48000 --channels 1 \
        captures/$(date +%F_%H%M%S)_mic-laptop_take16-with-data-pair_$L.wav &
    MIC=$!
    (sleep 15; tools/ring_merlin.sh 141) &           # only if the take needs a call
    python3 tools/capture_atl.py take16-with-mic_$L --seconds $N --rate 400000 --quiet
    sleep 3; kill -INT $MIC

Then, in this order: Chris presses Hold once on hook about 5 s after the start (the
marker; earlier than that it falls before the data starts, as in takes 5, 8 and 9b);
the steps of the take; the call arrives at the chosen delay. `ring_merlin.sh` prints
when the originate was sent; the data file shows the call itself (line lamp to 6,
`ALERT 8F`). Afterwards: check that both files exist and are not empty
(`python3 tools/captures_index.py $(date +%F)`), align them (6.4), write the log entry
and the two index rows.

For a microphone plus audio-pair take replace the capture line with
`.venv/bin/python tools/capture_audio.py take16-with-mic_pins4-5_$L --seconds $N --range 50`;
there is then no key code to align on, so make a clap at the mouthpiece with the
handset off hook.

### 6.4 Align a microphone file to a data file

The offset is "time in the microphone file minus time in the data file". Expect 2.8
to 3.0 s, but 3.4 and 4.4 s have occurred: measure it for every take.

From a key click (best when a key was pressed on hook in a quiet moment):

    python3 tools/timeline.py --hide-scan DATA.txt | grep "S "      # e.g.  0.661  S 0043->0063   (Hold)
    .venv/bin/python tools/mic_events.py MIC.wav 0.004 15           # e.g.  3.53    25 ms ...       (click)

Offset = click time minus key time (3.53 - 0.661 = 2.87 s for take 2, the figure in
the log). Look for a short event with no spectrum, 2.8 to 4.4 s after the key time.
Each press makes two clicks 70-80 ms apart, so the result is uncertain by 0.08 s
unless the pair is resolved; several keys in one take show the spread. Do not use T/P
switch clicks (they precede the contact by 0.06-0.09 s).

From an alert word (when no key was pressed after the data started):

    python3 tools/timeline.py --alerts DATA.txt                     # e.g.  10.261  ...  0E
    .venv/bin/python tools/mic_events.py MIC.wav 0.003              # e.g.  13.14   675 ms ... (758, 1.0)

Offset = sound onset minus word time (13.14 - 10.261 = 2.88 s for take 2). This leans
on the set starting to sound within one poll of the word, which is measured for 8F,
0E and 97 [M, take 2]. Do not use the program reminder (type 03: 83, A3, 23 ...): its
sound starts 0.6 s after the word.

Then check the offset on a second event of another kind, and write it with its method
into the microphone row of `captures/INDEX.md` and into the log entry. The existing
offsets are in `captures/INDEX.md`, "Simultaneous recordings".

### 6.5 Tap check after re-cabling

    python3 tools/capture_atl.py tap-check_line11_10button_idle --seconds 6 --rate 400000 --quiet

(bench session only). The summary shows the status word: `0043` = line 10 (BIS-34D)
is on the tap, `0042` = one of the other sets, no status frames = no set or the control
unit is off (`2026-12-06_203146`). Then `python3 tools/timeline.py FILE.txt` shows the
lamp state the control unit holds for that set.

### 6.6 Tones on an audio pair

    .venv/bin/python tools/audio_tones.py captures/<id>_<label>.npz      # what is there, 10 Hz coarse
    .venv/bin/python tools/dtmf_bursts.py captures/<id>_<label>.npz      # DTMF band: length and exact pair
    .venv/bin/python tools/sound_analysis.py cu                          # exact frequency and cadence, the recordings in its table only

For the cadence of a tone read the `loud` / `quiet` lines of `dtmf_bursts.py` (0.1 s
steps) or its burst list when the tone or a harmonic lies in 650-1700 Hz (the 434 Hz
ringing tone does, through its harmonics; the 355 Hz dial tone does not).

### 6.7 Keep the capture index current

    python3 tools/captures_index.py --check       # start and end of every session
    python3 tools/captures_index.py --rows        # skeleton rows for new captures

Rules for the hand-written columns: `captures/INDEX.md`, "Keeping this file current".

## 7. Fixed numbers inside the tools

| Tool | Number | Value |
|---|---|---|
| `decode_atl.py` | nominal bit | 25 us (40 kb/s) |
| | same-burst gap | under 0.5 bit |
| | control-to-status gap | under 8 bits (200 us) |
| | decode threshold | 0.8 V differential (`--thr`) |
| | bit-clock warning | more than 3 % off |
| `capture_atl.py` | burst gate | 0.4 V differential, 150 us margin |
| | settle time before recording | 2 s |
| `timeline.py`, `flag_census.py` | stray-burst limit | a line under 5 ms after the previous one |
| `alert_grid.py` | tick; ring period | 41 polls; 205 polls |
| `raw_window.py` | bit threshold; burst gate | 0.8 V differential (`--thr`); half of it |
| `audio_tones.py` | window | 0.1 s (10 Hz steps) |
| | loud / listed line | 8 mV rms / 4 mV peak |
| `dtmf_bursts.py` | band | 650-1700 Hz; low group 650-1000, high group 1150-1700 |
| | step, threshold | 2.5 ms, 8 mV rms in the band |
| | bridge / drop | gaps under 15 ms / bursts under 20 ms |
| `mic_events.py` | skipped at the start | 0.6 s |
| | window, threshold | 5 ms, 0.004 of full scale |
| | bridge / drop | gaps under 30 ms / events under 40 ms (MIN_MS) |
| | spectrum | events over 150 ms, lines at least 12 Hz apart, nothing under 100 Hz |
| `mic_slots.py` | bands | L 480-620, M 690-800, H 1020-1160 Hz |
| | step, threshold | 50 ms, 0.0015 of full scale |
| | skipped at the start | 0.6 s |
| `transcribe.py` | model | `small.en`, CPU, int8, English, no voice-activity filter |
| `sound_analysis.py` | slot bands | L 480-620, M 690-830, H 1020-1160 Hz, per 50 ms |
| | pitch inside a warble | autocorrelation at lags of 1 to 12 cycles, signal above 1.5 kHz |
| | warble period | folding at trial periods, 16x oversampled |
| `synth_sounds.py` | ringer | half-periods 660, 464, 928 us; 38, 54, 27 half-cycles per keying half; prefix 12 periods, slot 4; beep 587 ms |
| | tones, DTMF | 3906.25 Hz x 1.000047 / 11, 9, 8, 6; cadence unit 0.26298 s; DTMF clock 80 kHz nominal, one figure per line |

## 8. Done by hand so far (no tool)

| Job | How it was done | Where it hurt |
|---|---|---|
| Aligning microphone and wire clocks | recipe 6.4, by reading two listings | takes 5, 8, 9b, 10 had no usable marker |
| Launching a combined take | commands retyped each time (recipe 6.3) | microphone muted, privacy switch off, AD3 not connected, marker too early |
| Matching each alert word to its sound and level | timeline and `mic_events.py` side by side, or a subagent with throw-away scripts (not kept) | the take 5 numbers cannot be regenerated |
| Exact frequency and cadence of a tone outside the DTMF band | long FFT in a scratch script | until 2026-12-07; now `sound_analysis.py cu`, for the recordings listed inside it |
| Burst length at a stated definition | threshold crossing against half height, by hand | lengths of 92 and 96 are not strictly comparable |
| Intervals between two events of one capture | subtracting timeline times | T10, T11, T19 |
| Naming keys, lamps and alert codes | looked up in `PROTOCOL.md` for every line | every log entry |
| Census over all captures (which codes or values occur) | one-off scripts | now `timeline.py --alerts captures/*.txt` for alerts; lamp values still by hand |
| Cutting a clip for listening | by hand; the three `*_call-only_clip.wav` | no record of the cut points |
| Placing the test call on the capture's time axis | send time from `ring_merlin.sh` written into the log | sample 0 has no wall-clock time |

Proposals for these (an alignment tool, a take launcher that checks the microphone
first, names in the timeline, one tone tool for both containers) are not decisions. A
launcher would drive hardware and place calls, so it needs Chris's say-so before it is
written (`OPEN.md`, D-17); recipe 6.3 is typed by hand until then.

## 9. Changes of 2026-12-07

Made during the documentation reorganisation; each change was run before and after on
existing captures. Capture tools were not run.

| Tool | Change | Effect on output |
|---|---|---|
| `timeline.py` | alert words printed as `C ALERT XY`, every one; they were shown as lamp writes (`C 02=F` for 2F, `C 09=7` for 97) and repeats were dropped | `2026-12-06_233356`: five alert lines instead of two |
| | frames that are not 24 clean bits and stray bursts are shown as `C?` / `S?` / `??` and no longer used as data | `2026-12-05_235934` ended with a false `C 00=1`; `2026-12-06_183326` had a false `C 04=2` at 45.185 s |
| | a time window no longer opens with a full scan marked `(was -)` | `2026-12-06_183326` from 60 to 80 s: one line instead of 41 |
| | new `--alerts` (replaces the awk line) and `--hide-scan` (replaces the grep recipe); usage text | |
| `dtmf_bursts.py` | bursts found from explicit rising and falling edges; before, a file that started loud had every pair inverted | `2026-12-06_220903`: the two real bursts (1.417-1.790 s 768.5 + 1332.1 Hz, 10.912-11.363 s 771.3 + 1336.9 Hz) instead of the gaps between them; five other files unchanged |
| `mic_events.py` | same edge fix; an event still sounding at the end of the file is now reported; optional MIN_MS; refuses a file that is not 16-bit mono | five files unchanged at both thresholds; `2026-12-06_221602` (noise above threshold) prints one long event instead of nothing |
| `mic_slots.py` | ignores the first 0.6 s like `mic_events.py` | the false first line (`0.00s  0.20s  LLLL`) is gone; other lines unchanged |
| `audio_tones.py` | docstring and usage only | none |
| `transcribe.py` | `--help` no longer loads the model; unknown options are refused | none |
| `decode_atl.py` | docstring; warning on standard error when a project capture is decoded without `--ch diff` | none on standard output |
| `capture_atl.py`, `capture_audio.py`, `ring_merlin.sh` | docstring and usage comment only (code compared with the earlier copy: identical) | none |
| `captures_index.py` | new | |
| `flag_census.py`, `raw_window.py`, `alert_grid.py` | new (02:00, written by the two offline analyses); they read files only | |
| `sound_analysis.py`, `synth_sounds.py` | new (03:00, written by the sound analysis A-6); the first reads files only, the second writes `.wav` files outside `captures/` | |
| `tools/__pycache__/` | removed (stale bytecode of 2026-12-04, build output) | |

Known defects left alone because the fix is not clearly safe: the default `--ch 1` of
`decode_atl.py`; raw bit strings in the hex column of the `.txt` format; the default
`--range 5` of `capture_audio.py`; the unsaved statistics and missing pin record of
`capture_audio.py`; the missing wall-clock time of sample 0 in both capture tools; the
help text and refusal message of `ring_merlin.sh`. The first four would change files
or defaults of tools that drive hardware; they need a bench session to test.

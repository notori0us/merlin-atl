# Hand-over, agent E: captures/INDEX.md, tools/README.md, analysis-tool fixes

Written 2026-12-07. Project folder ~/workspace/merlin-atl. No capture file was
renamed, moved, changed or deleted. No hardware tool was run (capture_atl.py,
capture_audio.py, ring_merlin.sh: source read only; `bash -n` and `ast.parse` only).

## 1. Files written

| File | Lines | State |
|---|---|---|
| captures/INDEX.md | 328 | new: header (naming rule, kinds, columns, flag words, pair offsets, raw .csv note, upkeep) + 180 rows |
| tools/README.md | 529 | new: the one description of every tool, artefacts of the .txt, recipes, fixed numbers, change list |
| tools/captures_index.py | 164 | new: lists sets, `--check` against INDEX.md, `--rows` skeleton rows |
| tools/timeline.py | 238 | rewritten (was 27 lines) |
| tools/dtmf_bursts.py | 104 | rewritten around the same arithmetic (was 21) |
| tools/mic_events.py | 114 | rewritten around the same arithmetic (was 17) |
| tools/mic_slots.py | 96 | usage, first 0.6 s ignored |
| tools/audio_tones.py | 73 | docstring + usage only |
| tools/transcribe.py | 81 | argument handling only |
| tools/decode_atl.py | 247 | docstring + a stderr warning in main(); decode/report/fmt untouched |
| tools/capture_atl.py, capture_audio.py | 196, 120 | module docstring only; AST without the docstring identical to orig/tools |
| tools/ring_merlin.sh | 75 | two comment lines (usage line gains `[--seconds=N]`, "default,120" -> "default,<N>"); same line count, `bash -n` clean |
| tools/__pycache__/ | - | removed: two .pyc of 2026-12-04, untracked build output (not a git repository) |

Scratch (outside the project): work-E/run_all.sh (the test runs), work-E/before/ and
work-E/after/ (60 output files each), work-E/gen_index.py + fin_index.py + index_head.md
(how INDEX.md was assembled from the audit data; one-off, the Markdown is now the source).

## 2. captures/INDEX.md

- 180 capture sets = the audit's 177 name stems + takes 13, 14, 15 (`2026-12-06_235655`,
  `2026-12-07_000014`, `2026-12-07_000407`). Nothing else is new in the folder.
  `python3 tools/captures_index.py --check` reports 180 sets, 180 rows, 0 problems.
- One row per name stem, keyed by id + kind (a microphone file and a data file started
  in the same second are two rows with the same id). The four files without a time in
  their name (three screenshots, the WaveForms workspace) use the whole name as id.
- Columns as asked: id, kind, set and jack, s, really holds, flags, discussed in. I left
  out a "label" column: the label is in the file name (`ls captures/<id>*`,
  `captures_index.py` prints it) and repeating 150-character plans would bury the
  correction. Say if you want it.
- "really holds" and "flags" are the audit's condensation of the log, with its line
  numbers removed, "station NN" written "line NN", audit-internal references removed,
  and the pair flags rewritten to one form. Rows for takes 11 to 15 are from the log
  tail (orig/NOTES.md L3384-3545). Chris's own number is not written; the take 14 row
  warns that the key codes in that file spell it.
- "discussed in" = the heading text of the log entry, verbatim, found mechanically from
  the audit's line numbers and checked against notes/ as agent A left it (headings are
  kept verbatim there). First-night captures are bullets, cited by bullet text.
- Re-checked in the files by me on 2026-12-07: `2026-12-04_235323` has no word with
  address 01; `2026-12-05_235934` and `235323` end in a cut-off burst; take 6 has key 63
  at 1.200-1.350 s and no click near 4.2 s in the microphone file; `231453` P at 34.2 s;
  `203146` empty; `221602` 3.41 % and `222242` 0.57 % of samples at full scale;
  `234331` microphone first sound at 54.5 s; durations of all 180 sets (script).
  Everything else in the hand columns rests on the log as condensed by the audit.
- Not carried over from the audit: its list of 55 stems that the log never cites by
  full name (only the wrong-stamp cases are in the flags); the SCENARIOS row verdicts;
  the remark that 337 files and the folder are world-writable (untouched).
- Raw .csv: 5.7 GB of 6.1 GB. Recommendation written, nothing done: keep the folder
  flat, compress in place to .csv.zst (one 3.5 MB file: zstd -3 to 24 %, xz to 10 %),
  teach captures_index.py the extension. Chris to decide.

## 3. Tool changes: before and after

Runs: work-E/run_all.sh with orig/tools (before) and tools/ (after), same captures.

timeline.py (nine files + one window; all 124 .txt run without error after)
- `2026-12-06_233356` (take 9b): before 62 lines, alerts shown as `C 02=3 (was -)` and
  `C 02=F (was 3)` (2 lines for 5 alert words). After: `C ALERT 23` at 2.774 and 7.898,
  `C alert 00 (was 23)` at 9.948, `C ALERT 2F` at 22.298, 27.398, 32.522; first scan zero
  now `C alert 00 (was -)`. Lamp and status lines unchanged.
- `2026-12-05_235934`: before `25.406 C 08=F` once, `103.302 C 09=6`, last line
  `150.000 S 0043->-; C 00=1 (was 0)`. After: three `C ALERT 8F`, `C alert 00 (was 8F)` at
  39.755 (the answer), `C ALERT 96`, last line `C? 0001 len=4 no-reply`.
- `2026-12-06_183326`: before one `C 09=6` and the false `45.185 ... C 04=2 (was -)` with
  two false status changes. After: `C ALERT 96` at 69.633, 132.480, 195.277; the 45.18 s
  lines read `S? ...; C? 00000001 len=8 len=15` and `?? stray burst +0.69 ms, not a poll`.
  Window 60-80 s: before 41 lines (a full scan marked "(was -)"), after 1 line.
- `2026-12-06_224021`, `230208`, `234457`, `2026-12-05_232746`, `190225`,
  `2026-12-04_235323`: same pattern (every alert, artefacts marked); `234457` loses the
  false `C 04=3` at 59.391 s; `190225` plug transients become `C?` / `??` lines.
- New `--alerts` (replaces the awk line; several files allowed, each line then starts
  with the capture id) and `--hide-scan` (replaces `grep -v "=0 (was -)"`).
- Default format kept for status and lamp lines; changed only where it was wrong.

dtmf_bursts.py (six files)
- `2026-12-06_220903`: before 6 "bursts" that are the gaps (0.003-1.417, 1.790-10.912,
  11.363-14.495 ... at 0.0-0.6 mV). After: 1.417-1.790 s 372.5 ms 768.5 + 1332.1 Hz and
  10.912-11.363 s 450.0 ms 771.3 + 1336.9 Hz (the log's figures), then three hook
  transients. `212551`, `213847`, `220441`, `234806`, `235254`: byte-identical.

mic_events.py (six files, thresholds 0.004 and 0.003)
- `222345`, `223016`, `224021`, `233356`, `234331`: byte-identical at both thresholds.
  `221602` (clipped, noise above threshold): before no output, after one 35.28 s event.
- Added optional third argument MIN_MS (default 40 = old behaviour). Reason found while
  testing the alignment recipe: key clicks are 25 ms events and were dropped, so the
  tool could not list the Hold click the log aligned take 2 on (3.524 s). With
  `0.004 15` it prints 3.53 s; 3.53 - 0.661 = 2.87 s, the log's offset.

mic_slots.py (six files): the false first line (`0.00s 0.20s LLLL` etc.) is gone in
`223016`, `224021`, `233356`; `222345`, `234331` identical; `221602` one long event now
starting at 0.60 s. audio_tones.py (six files), transcribe.py (the 5.8 s clip: "7, 8,
9."), decode_atl.py (`--selftest` PASS; three real .csv with `--ch diff --uniq`):
byte-identical. All seven now print usage and exit 2 on wrong arguments (before:
IndexError tracebacks; transcribe.py exited 0 silently after loading the model).

Not fixed, documented in tools/README.md section 9: decode_atl.py default `--ch 1`
(now warns), raw bits in the hex column, capture_audio.py default `--range 5` and
unsaved statistics, no wall-clock time of sample 0, ring_merlin.sh help and refusal
text. These change defaults or file formats of tools that drive hardware.

## 4. Observations for other documents (not written anywhere by me except README)

1. Count over all 124 decoded captures (timeline.py, 2026-12-07): every genuine alert
   word, 368 of 368, has a 0x0000 control word one poll earlier. PROTOCOL.md says this
   for 0E and 0A only. timeline.py uses it to flag stray words. Census, not a new bench
   result; it is stated in tools/README.md section 3 as a count.
2. HYPOTHESIS only (one capture read in raw lines, `2026-12-05_232746`, 7.0-11.6 s): while
   a ring is pending the lamp scan seems to leave out its 00 word (8E, 8F, then 18, 19),
   and the 0x0000 comes one poll before the next 8F. Not checked across captures (for
   83 the first zero is often in the scan slot). For the PROTOCOL.md owner to verify.
3. The stray lines `C 0042 2b S - no-reply` 0.7 ms after a damaged control frame mean
   the set still replied to a frame the decoder could not read. Belongs with the
   "glitch frame" hypothesis in OPEN.md; I only label them.

## 5. For the coordinator

- BENCH.md 7.1-7.3 (agent's text) still describes the old tools: timeline "prints alert
  words as if they were lamp addresses", the awk line, "dtmf_bursts.py gives wrong
  output when a recording does not start quiet". All three are fixed; point to
  `timeline.py --alerts` / `--hide-scan` and to mic_events MIN_MS for key clicks.
- CLAUDE.md layout table: drop the awk one-liner and the grep recipe, drop "never run
  on a real capture" for decode_atl.py, add captures_index.py, describe captures/ as
  data + audio + microphone files. PROTOCOL.md section 9 (tools) should become a
  pointer to tools/README.md.
- OPEN.md A-12 (tool faults) can be updated: timeline, dtmf_bursts, mic_events fixed;
  the leftovers are the list at the end of section 3 above. D-17 (take launcher) is
  respected: README 6.3 is a hand-typed command sequence, reconstructed, NOT run.
- Rule to put in CLAUDE.md: a capture is finished when it has a log entry and an
  INDEX.md row; run `captures_index.py --check` at the start and end of a session;
  never search captures/ without `*.txt`.
- The log entries for takes 13-15 (now in notes/) spell out digits of Chris's own
  number (take 14 lists every key). The brief says not to write the number anywhere;
  whether the log copy is edited is your call. INDEX.md and README.md do not contain it.
- Decisions for Chris: compress the .csv files or not; change the two bad defaults
  (`--ch`, `--range`) at the next bench session; whether INDEX.md should also carry the
  label and the SCENARIOS row ids.
- Not verified by me: recipe 6.3 as a whole (hardware); that `kill -INT` ends
  `pw-record` cleanly; the audit's statements I copied without re-checking (most of the
  "really holds" column); DebugErc.log coming from the Adept runtime [I].

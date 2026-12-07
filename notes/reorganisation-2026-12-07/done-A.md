# done-A: notes/ split and notes/INDEX.md (agent A), 2026-12-07

## 1. What was written

All in `~/workspace/merlin-atl/notes/` (new folder; nothing else in the project
was touched, `NOTES.md` included).

| File | Old NOTES.md lines | Header lines | Total lines |
|---|---|---|---|
| `2026-11-24_bench-inventory_pin-measurements.md` | L1-60 | 28 | 88 |
| `2026-12-04a_ad3-hookup_patent-and-system25-reading_tools-stub.md` | L361-414 | 33 | 87 |
| `2026-12-04b_night_2333-0101_first-captures_crc_buttons_lamps.md` | L61-360 | 49 | 349 |
| `2026-12-05a_afternoon_1335-1341_10-button-and-bis10-on-jack-10.md` | L415-460 | 23 | 69 |
| `2026-12-05b_night_2222-2359_tap-on-jack-11_calls_transfer_alerts.md` | L461-645 | 41 | 226 |
| `2026-12-06a_night_0003-0245_features_admin_audio-pairs_dialling.md` | L646-1325 | 47 | 727 |
| `2026-12-06b_afternoon_1402-1640_speed-dial_button-free_receiving-set.md` | L1326-1720 | 32 | 427 |
| `2026-12-06c_evening_1700-1927_gap-list_two-stations.md` | L1721-2326 | 46 | 652 |
| `2026-12-06d_evening_1935-2048_three-stations_switches_power-off.md` | L2327-2704 | 32 | 410 |
| `2026-12-06e_evening_2055-2214_display_t22_tones_dtmf.md` | L2705-3001 | 34 | 331 |
| `2026-12-06f_night_2216-2320_microphone-takes-1-8.md` | L3002-3289 | 38 | 326 |
| `2026-12-06g_night_2329-0004_ring-1_takes-9-15_hardware-evaluations.md` | L3290-3545 | 38 | 294 |
| `planning_next-session_not-done-yet_as-of-2026-12-07.md` | L3546-3605 | 40 | 100 |
| `INDEX.md` | (new) | - | 662 |

Each session file is: a header block (title, what it covers, the split line with the old
line range and the line shift, the list "Corrections that apply to this file"), the
marker line `<!-- END OF SPLIT HEADER: the lines below are NOTES.md La-b, unchanged -->`,
then lines a to b of the old file and nothing else.

`INDEX.md` has: 1 how the log works, 2 the files in time order (with old line range and
the old-line-to-new-line subtraction), 3 every entry in true time order (189 rows: all
157 headings of the old file plus the dated bullets of the first days; columns When,
Old L, Heading as written, Captures, Flags), 4 topic finder (eight tables, including one
row per T1 to T24), 5 the proof and a command that repeats it, 6 a table from the file
names the audit proposed to the real ones.

## 2. Proof that the text is verbatim

The split is by contiguous line ranges, done by script, never retyped. The ranges
partition L1-3605 (asserted in the build script). Check, run last after the final
rebuild: for each file in old line order (2026-11-24, 2026-12-04b, 2026-12-04a, then the
rest in name order) the header through the marker line is removed and the stated number
of body lines kept; the concatenation is 3605 lines, 237479 bytes, `cmp` reports it
identical to `orig/NOTES.md`, sha256
`5f0a816d32f86e4bf41e76479008f8bf86b929b12833629026ce06e6ed8adedf`. Each file holds
exactly header + its range, nothing after it. The command printed in INDEX.md section 5
was extracted from the published file and run; it prints the same checksum.

The live `~/workspace/merlin-atl/NOTES.md` was compared with the snapshot at the
end of my work: still byte-identical (3605 lines), so nothing was appended to it while I
worked.

Scripts (all in `.../scratchpad/reorg/work-A/`):

- `build_notes.py`: the ranges, titles and correction lists; rewrites the 13 files and
  `files.json`.
- `verify_notes.sh`: the proof above.
- `index_rows.py`: the 189 rows of the entry table (old line, true time, captures, flags).
- `index_template.md` + `build_index.py`: writes INDEX.md; asserts that every capture id
  in the table exists in `captures/`, reports ids and headings left out (none), and
  refuses em dashes.

## 3. Decisions I took that others should know

- **Names.** I did not use the coarser names proposed in audit-knowledge 5.3. A file is one
  session, and is referred to by the part of its name before the first underscore
  (`2026-12-06c`); an entry as prefix + heading time ("`2026-12-06c` 18:23"). INDEX.md
  section 6 maps the audit's names to mine. I checked the other new documents at the
  end: they cite the log by date and time ("log 12-06 22:40") and point to
  `notes/INDEX.md`; none cites a notes file name, so nothing is broken. Section 1 of the
  index says how to resolve such citations.
- **Time order against old order.** Only one pair is swapped: old L361-414 (AD3 hookup,
  patent and System 25 reading notes, "Tools" stub) stood after the first-night captures
  but is older, so it is `2026-12-04a` and the first night is `2026-12-04b`. Inside a
  file nothing was reordered; out-of-order entries are flagged in the header and in the
  index (15:43 before 15:42; 19:25 before 19:23; 20:10 before 20:06; 20:55, 21:00 and the
  display research before 20:57; take 6 before take 5).
- **Material after old L3383** (takes 9b to 15, the ESP32-C3 evaluation, the hardware
  options report): all in `2026-12-06g`, which runs to 2026-12-07 00:04. The two
  planning sections ("Next session", "Not done yet") are their own file, named
  `planning_...` so that it sorts last.
- **"When" in the entry table is the file stamp**, so seven rows differ from the time in
  the heading (21:32 is 213658; 21:34 is 213847; 22:31 is 223016; 22:58 is 225745; 23:05
  is 230454; 23:12 is 230946; 23:18 is 231452/231453). The heading text is quoted
  unchanged in the next column, so a search for the heading time still finds the row.
- **Header correction lists** come from audit-knowledge 2.2 (X-25 to X-42) and
  audit-captures-tools 1.3, plus my own reading. Where two measurements differ and
  neither withdraws the other I say so and give both (ten against twelve polls with bit
  15; about 3 s against 6.6 s start-up wait). Nothing is upgraded. One line is my own
  inference and is tagged so: in `2026-12-06g`, the "93=1" of take 14 read as the set's own
  busy lamp (same word at `2026-12-06a` 02:26) after the button had been reprogrammed and
  the unit had lost power. It is not tested.
- The two hypotheses of the brief (alert code = ring data word of US 4,477,697; frames
  with bits 14/15 = retransmission) appear nowhere in my files as facts; the index only
  lists where the stray bursts are logged.

## 4. What I checked against the capture files, and what I did not

Checked in the decoded `.txt` files (read-only):

- `2026-12-04_235323`: no word with address 01; the last line is a cut-off burst
  (`C 00010 ... len=5`). The entry's "a new address 01 also appeared" is flagged.
- `2026-12-05_235934`: ends with a no-reply line, as the audit says.
- Take 6 (`2026-12-06_230454`): the data file has key 63 at 1.200 to 1.350 s, against the
  entry's "no Hold marker was pressed".
- Take 8: the data file ends with the set at P from 34.2 s.
- Take 14: button 65 appears once, at 21.35 s; no second press.
- Every capture id in the entry table exists in `captures/` (165 distinct stamps, all
  cited at least once), and every wrong or shortened file name cited in the log was
  resolved to the real id (022903 is 022902; 023043 is 023042; 153232 is 153237; 153913
  is 153912; 160152 is 160151; 162824 is 162823; `2258xx` is 225745; the wildcards and
  `xx` forms of 2347, 2349, 2216, 2233, 2237).

Not checked by me: the remaining "file name describes the plan" flags are taken from
audit-captures-tools section 1.3 as written. I did not open any `.csv`.

## 5. Could not be placed or has no home

- Capture `2026-12-06_192704` has no heading of its own; it is discussed inside the 19:23
  entry (flagged there).
- `captures/myworkspace.dwf3work` is named nowhere in the log (said in the index).
- The first night has bullets, not headings; the index rows quote the leading words.
- The planning file is stale as a whole (most items done or overtaken); its header says
  which. It is a snapshot, not a todo list; `OPEN.md` / `PLAN.md` own the live list.

## 6. For the coordinator to decide

1. **Chris's own number is in the verbatim log text.** The task said the note text does
   not contain it. It does: the take 13 entry (old L3484-3485) and the take 15 entry (old
   L3534) give the decoded last four digits, and the take 14 entry (old L3509-3510) lists
   all the keyed digits with their key codes. These lines are now in
   `notes/2026-12-06g_...md` (file lines 233-234, 258-259, 283), moved verbatim as
   instructed. INDEX.md and all headers were checked by script and do not contain the
   digits. The decoded data file of take 14 (capture `2026-12-07_000014`) necessarily
   holds the same key codes, and the take 13 and 15 recordings (`2026-12-06_235655`,
   `2026-12-07_000407`) hold the DTMF. Redacting the log lines would break the
   byte-for-byte proof for that file unless the frozen reference is redacted the same
   way; that is a decision for Chris. A scripted scan of the project's other text files
   (top-level `*.md`, `captures/INDEX.md`, `tools/`) on 2026-12-07 found the digit groups
   only in `NOTES.md` itself (old L3484, L3509-3510; L3534 by reading) and in the notes
   file; the scan matched exact forms only, so a document that spells the number another
   way would not be caught.
2. `NOTES.md` stub: point it at `notes/INDEX.md`. If old "N L1234" references survive
   anywhere, INDEX.md section 2 converts them.
3. If any document does cite an audit-proposed file name, INDEX.md section 6 resolves it;
   better to rewrite such a citation as date + time.
4. New entries: INDEX.md section 1 says a new session gets a new file and that the header
   block is the only editable part of a notes file. The project `CLAUDE.md` should carry
   the same rule in one line (not my file).

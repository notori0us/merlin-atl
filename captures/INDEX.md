# captures/INDEX.md: what every capture really holds

One row per capture set. A capture set is the group of files that share a name up to
the extension. The key of a capture everywhere in this project is its **id**, the
timestamp at the front of the file name (for example `2026-12-06_233356`). To get from
an id to the files: `ls captures/2026-12-06_233356*`. To get from an id to its meaning:
this file. Other documents cite captures by id only.

Written 2026-12-07 from the lab log (`notes/`, formerly `NOTES.md`) and the decoded
files. 180 sets: 124 data pair, 23 audio pins 4-5, 8 audio pins 7-8, 18 microphone,
7 other. The "really holds" and "flags" columns are the log's account, condensed
[M unless the row says otherwise]; where a statement was checked again in the files on
2026-12-07 the row says so.

## Naming rule

    captures/<YYYY-MM-DD>_<HHMMSS>_<label>.<ext>

- `<YYYY-MM-DD>_<HHMMSS>` is the id. `tools/capture_atl.py` and
  `tools/capture_audio.py` take it from the laptop clock when they are started, before
  the Analog Discovery 3 is opened and before a fixed 2 s settling wait, so sample 0 of
  a file is at least 2 s later than its id says. The wall-clock time of sample 0 is not
  stored anywhere. Microphone files are named by hand in the same pattern.
- `<label>` is typed before the take and describes **the plan**. About a quarter of the
  labels do not match what was recorded (a step was skipped, the wrong key was pressed,
  the call was answered after all). The label is never evidence; the row below is.
- In labels, `line10`, `line11`, `jack11` mean the station jack the tap is on (line 10
  (BIS-34D) and so on), not an outside line; outside lines are `line-a` to `line-d`.
  Early names carry no position (2026-12-04 and 2026-12-05 up to 13:41: all on line
  10) or write it as `jack11_bis34d`; `line11-10button-on-tap` is line 11 (10-button).
- **Names are never changed after the fact.** The log cites the names about 150 times,
  the name is written inside the files (line 1 of every `.txt` and `.csv`, the title
  of every `.png`), and the id is what every other document cites. A label that turned
  out wrong is corrected in the flags column here, not in the file name. Nothing is
  moved to sub-folders either (a `failed/` folder would break every cited path).
- An id is unique except where a microphone file and a wire file were started in the
  same second (they are two rows with the same id and different kinds) and for the
  three hand-cut clips, which reuse the id of the recording they were cut from. In
  four takes the two files of one take have ids one second apart.

## Kinds and files

| Kind | Files | Made by | What is inside |
|---|---|---|---|
| data pair | `.csv.zst` + `.txt` | `tools/capture_atl.py` | Pins 1-2. `.csv.zst`: raw samples around each burst (large, see below). `.txt`: one line per poll, decoded; this is the file to read |
| audio pins 4-5, audio pins 7-8 | `.wav` + `.npz` + `.png` | `tools/capture_audio.py` | One analog pair. `.npz`: volts of both wires (use this for levels); `.wav`: the difference, peak-normalised, for listening; `.png`: overview plot |
| microphone | `.wav` | `pw-record` by hand | Laptop microphone next to a set, 48 kHz mono 16-bit |
| other | `.wav`, `.png`, `.dwf3work` | by hand | Three clips cut for listening, three WaveForms screenshots, one WaveForms workspace |

How to read the files and which tool to use: `tools/README.md`.

## Columns

| Column | Content | Filled by |
|---|---|---|
| id | timestamp id; the whole file name for the four files without a time | `tools/captures_index.py` |
| kind | as in the table above | `tools/captures_index.py` |
| set and jack | the set whose jack was probed, or next to which the microphone stood | hand |
| s | length of the recording in seconds, from the `.txt` header or the `.wav` header | `tools/captures_index.py` |
| really holds | what is in the file, from the log entry | hand |
| flags | see the next table; empty means the label is a fair description and the take is good | hand |
| discussed in | heading of the log entry, quoted in full with its date. The log is in `notes/`, one file per session; `notes/INDEX.md` lists them and the date and time of the heading lead to the file. For the first night the entry is a bullet, not a heading | hand |

Flag words:

| Flag | Meaning |
|---|---|
| LABEL | the label says something the file does not hold (it describes the plan) |
| FAILED | the take did not record what it was for; a by-product may still be useful |
| EMPTY | nothing of interest was recorded |
| CLIPPED | the input range or level was too low or too high; levels are not usable |
| PARTIAL | part of the plan is in the file |
| SUPERSEDED by id | a later take replaces it |
| DERIVED | cut by hand from another recording |
| PAIR with id | recorded at the same time as another file; the microphone row gives the clock offset |

Tags used in the rows: T1-T24 are the items of the gap list in `SCENARIOS.md`; alert
codes (8F, 97, ...) and lamp writes (83=6) are explained in `PROTOCOL.md`.

## Simultaneous recordings and their clock offsets

The two recordings of a pair are started by separate commands, so their clocks differ.
Offset = time in the microphone file minus time in the wire file, as measured in the
log [M]. It is not constant (2.8 to 4.4 s) and is not stored in any file: measure it
for each take (recipe in `tools/README.md`).

| Take | Microphone id | Wire id and kind | Offset | Measured from |
|---|---|---|---|---|
| 1 | `2026-12-06_223345` | `2026-12-06_223345` audio pins 4-5 | about 3.4 s | not stated in the entry |
| sync | `2026-12-06_223735` | `2026-12-06_223736` audio pins 4-5 | 2.90 s | off-hook click and a clap, agreeing to 30 ms |
| 2 | `2026-12-06_224021` | `2026-12-06_224021` data pair | 2.87 s (+-15 ms) | Hold key 63 at 0.661 s against its click at 3.524 s |
| 3 | `2026-12-06_224934` | `2026-12-06_224935` data pair | 2.917 s | five key clicks, spread 10 ms over 113 s |
| 4 | `2026-12-06_225745` | `2026-12-06_225745` data pair | 2.90 s | alert 8F at 6.772 s against the ring onset at 9.67 s |
| 5 | `2026-12-06_230207` | `2026-12-06_230208` data pair | 2.958 s (or 2.88 s) | eight Speaker key clicks, spread 2 ms; 2.88 s if the weaker first click is the press |
| 6 | `2026-12-06_230454` | `2026-12-06_230454` data pair | 3.00 s (+-0.02) | two 8F rings |
| 7 | `2026-12-06_230946` | `2026-12-06_230946` data pair | about 2.85 s (+-0.08) | Hold key 63 at 6.834 s against a click at 9.68 s; which click of the pair is unknown |
| 8 | `2026-12-06_231452` | `2026-12-06_231453` data pair | not measured | no Hold key in the data; 2.9 s (+-0.1) assumed |
| 9 | `2026-12-06_232905` | none (AD3 not connected) | - | - |
| 9b | `2026-12-06_233356` | `2026-12-06_233356` data pair | 4.40 s | alert words against ring onsets |
| 10 | `2026-12-06_234331` | `2026-12-06_234331` data pair | none | microphone muted |
| 10b | `2026-12-06_234457` | `2026-12-06_234457` data pair | 2.81 s | not stated in the entry |

"Take 11" to "take 15" in the names of 2026-12-06 23:48 to 2026-12-07 00:04 are single
recordings; there the word "take" does not mean a pair. Microphone files run about
5.9 s longer than their wire files.

## The raw sample files: `.csv.zst`

The 124 raw sample files hold the samples around every burst. They were written as
`.csv` (5.74 GB together, of the 6.1 GB in this folder) and were compressed in place on
2026-12-07 to `<same name>.csv.zst` with `zstd -19`: 0.79 GB, 14 % of the original (the
longest, `2026-12-06_172359`, went from 149 MB to 20 MB). Each file was decompressed
again and compared byte for byte with its `.csv` before the `.csv` was removed; id,
label and modification time are unchanged, so every citation still resolves. The decoded
`.txt` files are about 15 MB together and hold everything the analysis tools read; only
`tools/decode_atl.py` reads the raw samples, and only to decode again with another
threshold.

- `tools/decode_atl.py` reads a `.csv.zst` directly. To get the `.csv` back:
  `zstd -d --keep FILE.csv.zst`.
- `tools/capture_atl.py` writes `.csv` + `.txt` as before and then compresses the `.csv`
  in the background, so a new capture shows as `.csv` for a few minutes.
  `tools/captures_index.py` takes either as the raw half of a data pair.
- Never open, `grep` or `cat` a raw sample file, and never search `captures/` without
  limiting the search to `*.txt`.
- The `.csv.zst` files are the only raw evidence. A second copy exists only if the
  snapshot on sagitta is refreshed (`OPEN.md`, D-20).

## Keeping this file current

1. `python3 tools/captures_index.py --check` lists capture sets that have no row here,
   rows that have no files, and rows whose kind or seconds disagree with the files.
   Run it at the start and at the end of every bench session.
2. `python3 tools/captures_index.py --rows` prints a skeleton row (id, kind, seconds)
   for each new set. Paste it at the end of the table and fill in the four hand
   columns in the same edit that writes the log entry. A capture is finished when it
   has a log entry and a row here without `TODO`.
3. One physical line per row, however long, so that `grep 2026-12-06_1809
   captures/INDEX.md` returns the whole row and the script can parse it. The id goes in
   backticks in the first cell. Rows are in file-name order (so the three screenshots
   of 2026-12-04, which have no time in their names, follow the 23:58 capture).
4. Write what the file holds, not what was planned; if the label differs, say so with
   LABEL. For a pair, name the other id and give the offset and how it was measured.
5. Never rename, move or delete a capture file to make the index tidy. (The one
   change of this kind ever made is the `.csv` to `.csv.zst` compression of 2026-12-07,
   which kept every name and only added the suffix.)

## The table

| id | kind | set and jack | s | really holds | flags | discussed in |
|---|---|---|---|---|---|---|
| `2026-12-04_234938` | data pair | line 10 (BIS-34D) | 3 | Idle: 120 polls, 25.00 ms, 39-word lamp scan, status 0043, CRC confirmed. | Recorded at 1 MS/s (all later ones 0.4 MS/s). | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "FIRST SCRIPTED CAPTURE 2026-12-04 23:49" |
| `2026-12-04_235254` | data pair | line 10 (BIS-34D) | 3 | Idle after Line 2 pressed (press not recorded): lamp 2 moved 83 -> 85. |  | first night (2026-12-04 23:33 to 2026-12-05 01:01), sub-bullet "23:52" of "FIRST SCRIPTED CAPTURE 2026-12-04 23:49" |
| `2026-12-04_235323` | data pair | line 10 (BIS-34D) | 90 | Line buttons L2,L3,L4,L3,L2,L1 on hook: codes 68/78/79/7A, lamps 83/85/87/89. | Last burst cut off by the end of the recording: junk last line `C 00010 ... len=5`. The log's "a new address 01 also appeared" has no matching word in the `.txt` (no control word with address 01, that is of the form 0x001Y; checked 2026-12-07). | first night (2026-12-04 23:33 to 2026-12-05 01:01), sub-bullet "23:53 BUTTON PRESSES" |
| `2026-12-04_235829` | data pair | line 10 (BIS-34D) | 40 | Handset up/down (93=1, 83=3) and Speakerphone on/off (4C, 18=4, 8E=1). | Label omits the speakerphone part. | first night (2026-12-04 23:33 to 2026-12-05 01:01), sub-bullet "23:58 HANDSET + SPEAKERPHONE" |
| `2026-12-04_jack10_no-set_idle-poll_30ms-div` | other | line 10, no set |  | WaveForms scope screenshot: empty jack polled every ~25 ms; no bit detail (54.6 kS/s). | No time in the file name (taken 23:33). | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "FIRST CAPTURE 2026-12-04 23:33" |
| `2026-12-04_jack10_no-set_one-poll_100us-div` | other | line 10, no set |  | WaveForms scope screenshot: one 24-bit control frame, 600 us, read by eye as 0x0100 / 58. | No time in the file name (taken 23:39). | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "SECOND CAPTURE 2026-12-04 23:39" |
| `2026-12-04_jack10_set-attached_poll-and-reply_200us-div` | other | line 10 (BIS-34D) |  | WaveForms scope screenshot: control frame + status reply; idle 2.35 V; read by eye 0x1100 / A3 and 0x0043 / B0. | No time in the file name (taken 23:44). | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "THIRD CAPTURE 2026-12-04 23:44" |
| `2026-12-05_002323` | data pair | line 10 (BIS-34D) | 120 | T/P to P, Administer with Admin switch off (ignored) then on (A1=2); reminder 83. |  | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "T/P SWITCH + ADMINISTER 2026-12-05 00:23"; first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "RING COMMAND CANDIDATE (2026-12-05 ...)" |
| `2026-12-05_002832` | data pair | line 10 (BIS-34D) | 120 | Admin mode, *99 System Reset (alert BE), power off 6.86 s, power-up words 0000/1000, handset check. |  | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "SYSTEM RESET (*99) + POWER CYCLE 2026-12-05 00:28" |
| `2026-12-05_003355` | data pair | line 10 (BIS-34D) | 150 | All 34 lamp buttons + gray buttons + bottom row (46 presses); own Auto Dial 54 -> alert 05, 93=8. | LABEL: dial pad NOT pressed. Bottom row unresolved here. | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "BUTTON SWEEP 2026-12-05 00:33" |
| `2026-12-05_004032` | data pair | line 10 (BIS-34D) | 90 | Privacy off, Recall 4E, Message 4D, Speakerphone x2, dial pad 1-9 * 0 # (all 12 codes). | HFAI / Microphone presses leave nothing on the wire. | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "BOTTOM ROW + DIAL PAD 2026-12-05 00:40" |
| `2026-12-05_004954` | data pair | line 10 (BIS-34D) | 60 | Voice-announced intercom call from 11 (18=1, 81=4->6, 94=8); 34D calls 11 back. |  | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "INTERCOM CALL FROM THE SECOND SET 2026-12-05 00:49" |
| `2026-12-05_010130` | data pair | line 10 (BIS-34D) | 60 | Program mode, Line A ring option 6 -> D -> 4 -> 6; reminder 83 every ~5 s. |  | first night (2026-12-04 23:33 to 2026-12-05 01:01), bullet "LAMP VALUES 4, 6, D 2026-12-05 01:01" |
| `2026-12-05_133529` | data pair | line 10 (10-button) | 150 | Power-up with no set (0000, 1000, 9000 x12), plug-in at 10.74 s (status 0042), handset, all buttons, dial pad, P, T. |  | "2026-12-05 13:35 capture: classic 10-button on jack 10 (plug-in, buttons, T/P)" |
| `2026-12-05_134154` | data pair | line 10 (BIS-10) | 150 | Plug-in 12.86 s, buttons, P (chattering bit), T, unplug at 125.45 s (bit-15 polls, clean-up words). | Label omits the unplug. Only 10 bit-15 polls decoded here (2 lost in the transient); 190225 shows 12. | "2026-12-05 13:41 capture: BIS-10 on jack 10 (plug-in, buttons, T/P, unplug)" |
| `2026-12-05_222201` | data pair | line 11 (BIS-34D); 10-button on line 10 | 150 | 410 power-up at 21.45 s, attach 37.05 s, handset, intercom both ways, P; lamp 5 (held elsewhere) at the end. | LABEL: 'top-buttons' step skipped. | "2026-12-05 22:22 capture: tap moved to jack 11 (ordinary station), BIS-34D on the tap" |
| `2026-12-05_222909` | data pair | line 11 (BIS-34D) | 90 | Hold from 11 (3->7->3->1->8), hold from 10 (lamp 5), retrieve; all 34 buttons at an ordinary station. |  | "2026-12-05 22:29 capture: hold on Line A from 11 and from 10; all buttons at jack 11" |
| `2026-12-05_223640` | data pair | line 11 (classic 34-button) | 60 | Plug-in 6.82 s (0042), handset, top button of each column. |  | "2026-12-05 22:36 capture: classic 34-button (non-display) on jack 11" |
| `2026-12-05_232746` | data pair | line 11 (BIS-34D) | 90 | First outside ring (8F every 5.125 s, 83=6), answer, hold, retrieve, hang up. |  | "2026-12-05 23:27 capture: incoming call on Line A (rung from the PBX), BIS-34D on jack 11" |
| `2026-12-05_233244` | data pair | line 11 (BIS-34D) | 120 | Ring, answer, Transfer + 10 (3->7->5->8); line 10 answered, then call came back with alert 97 once. | LABEL: not an 'unanswered return': line 10 took the line at 35.97 s, and what it did between 28 and 45 s is not described. The 'lamp 5' seen here is not part of a clean return; the clean sender-side return is `2026-12-06_003027`. | "2026-12-05 23:32 capture: incoming call, Transfer to 10, call comes back" |
| `2026-12-05_233718` | data pair | line 11 (BIS-34D) | 45 | Two voice-announced intercom calls from 10 (one per Intercom button): identical words. |  | "2026-12-05 23:37 capture: intercom calls 10 -> 11 from each Intercom button" |
| `2026-12-05_233922` | data pair | line 11 (BIS-34D) | 60 | Voice Announcement Disable on (81=0 in P); intercom call rings with alert 0E every 5.125 s. | LABEL: 'restore' step not in capture. | "2026-12-05 23:39 capture: Voice Announcement Disable on station 11, ringing intercom call" |
| `2026-12-05_234746` | data pair | line 11 (BIS-34D) | 50 | Line A on Delayed Ring: lamp 6 -> 4, marker to B; 8.9 s later 6 and 8F; answered 35.1 s. | LABEL: 'unanswered' but it was answered. The log cites it only as `2347*`. | "2026-12-05 23:47 capture: Line A on Delayed Ring at station 11, incoming call" |
| `2026-12-05_234909` | data pair | line 11 (BIS-34D) | 50 | Line A on No Ring: lamp 6 -> 4, no alert, lamp 0 when caller gives up at 40.9 s. | The log cites it only as `2349*`. | "2026-12-05 23:49 capture: Line A on No Ring at station 11, incoming call" |
| `2026-12-05_235336` | data pair | line 11 (BIS-34D) | 100 | Speaker x8 in P: reminder codes 83,A3,C3,E3,03,23,43,63,83 (ring choice field). |  | "2026-12-05 23:53 capture: personalized ring, Speaker x8 in program mode, station 11" |
| `2026-12-05_235934` | data pair | line 11 (BIS-34D) | 150 | Ring, answer, Hold, hang up; alert 96 once at 103.3 s (60.1 s after Hold). | 'restore-ring' was done before the recording. Last burst cut off by the end of the recording: last line `C 0001  S -  len=4`, which looks like alert 01 and is not (`timeline.py` marks it `C?`). | "2026-12-05 23:59 capture: hold reminder, station 11" |
| `2026-12-06_000351` | data pair | line 11 (BIS-34D) | 60 | Line Request (press busy Line A on hook; alert 96 when freed); voice announce arriving while off hook on a line. |  | "2026-12-06 00:03 capture: Line Request, then intercom call to an off-hook set" |
| `2026-12-06_000744` | data pair | line 11 (BIS-34D) | 120 | Wrong button: 7A (Line D ring option D,4,6) and 72 + *71; test call rang normally (8F). | LABEL, FAILED: button 67 not pressed, DND never on. By-product: digits in P draw no control word. | "2026-12-06 00:07 capture: Do Not Disturb attempt (wrong button pressed; my instruction was ambiguous)" |
| `2026-12-06_001108` | data pair | line 11 (BIS-34D) | 120 | DND programmed on button 67 (*71), 9C=1; incoming call: 6 -> 4, no alert. | LABEL: no 'dnd-off' in capture. | "2026-12-06 00:11 capture: Do Not Disturb programmed on button 67, incoming call" |
| `2026-12-06_001556` | data pair | line 11 (BIS-34D) | 90 | *72 back on button 72, *610 on button 5F; Privacy/DND toggles; 5F pressed x10 (signal goes to 10: nothing here); 9B=1 busy lamp. | The signal itself is not visible (target not on tap). | "2026-12-06 00:15 capture: reprogram Privacy (*72), program Auto Dial 10 (*610), signal 10" |
| `2026-12-06_001956` | data pair | line 11 (BIS-34D) | 60 | Two signal beeps received (alert 05 ... 0000, 9B=8); voice announce answered by handset (18=1->5). | LABEL: off-hook signalling step not in capture. | "2026-12-06 00:19 capture: Manual Signaling received at station 11" |
| `2026-12-06_002434` | data pair | line 11 (BIS-34D) | 45 | Signal beeps on hook (05, 0.83 and 2.03 s) and off hook (01, 2.45 and 0.25 s). |  | "2026-12-06 00:24 capture: Manual Signaling, short and long, on hook and off hook" |
| `2026-12-06_002638` | data pair | line 11 (BIS-34D) | 90 | Transfer from 10 arriving at 11: alert 97 x7; nothing marks the return to 10; tail holds a second call (97 x1). | 8 x 97 in file (7 + 1 in the tail). The two long gaps are ordinary tick slips, not a trace of the return (`BEHAVIOUR-SEQUENCES.md` C.6). | "2026-12-06 00:26 capture: transfer from 10 to 11, unanswered, returns to 10" |
| `2026-12-06_003027` | data pair | line 11 (BIS-34D) | 90 | Transfer from 11 to 10 unanswered: lamp stays 8, return 16.9 s after hang-up: 4, 6, alert 97. | This, not 233244, is the clean sender-side return. | "2026-12-06 00:30 capture: transfer from 11 to 10, unanswered, return ring at 11" |
| `2026-12-06_005158` | data pair | line 11 (BIS-34D) | 90 | Call waiting: second line lamp 4, alert 8B once; hold and swap; switching lines without Hold releases. | Started without Chris's 'go'. | "2026-12-06 00:51 capture: call waiting (two CO lines), station 11" |
| `2026-12-06_005634` | data pair | line 11 (BIS-34D) | 90 | Call waiting again (8B), Conference + held line (8->A->3), Drop + line. | LABEL: Line A was dropped first, not Line B. | "2026-12-06 00:56 capture: conference of Lines A and B, then Drop" |
| `2026-12-06_010019` | data pair | line 11 (BIS-34D) | 100 | line 10 bridges (3->6->F), Privacy blocks it (8A=1), three rounds. |  | "2026-12-06 01:00 capture: station 10 bridges onto station 11's call; Privacy blocks it" |
| `2026-12-06_010530` | data pair | line 11 (BIS-34D) | 60 | Intercom to 99 and to own number (no control word); Transfer/Conference/Drop idle (nothing). |  | "2026-12-06 01:05 capture: invalid intercom calls and idle fixed buttons, station 11" |
| `2026-12-06_011212` | data pair | line 10 (BIS-34D) | 120 | Admin mode lamp picture, select 11, Line D off/on, *21 (deselects), *23. | LABEL: refusal ('administer-busy-line') not triggered. *21 did not take. | "2026-12-06 01:12 capture: administration mode at jack 10 (tap moved back, BIS-34D)" |
| `2026-12-06_011535` | data pair | line 10 (BIS-34D) | 40 | Admin refusal: Line A of off-hook line 11 -> alert D6 x3, no lamp change. | Ended still in admin mode. | "2026-12-06 01:15 capture: administration refusal ring" |
| `2026-12-06_012437` | data pair | line 10 (BIS-34D) | 120 | Own ring changed to 5 (reminder A3), refusal still D6 x6; Auto Dial selection lamps 95-9C. | Left line 10 on ring choice 5. | "2026-12-06 01:24 capture: does the refusal ring follow the set's ring choice? (no)" |
| `2026-12-06_013151` | audio pins 7-8 | line 10 (BIS-34D) | 3 | Idle sanity check, +/-25 V range: 1.3 mV rms. |  | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_013204` | audio pins 7-8 | line 10 (BIS-34D) | 30 | Voice announce from 11: 0.2 V step, 651.07 Hz beep 26.12-26.44 s (first read as 650.2 Hz; `SOUNDS.md` 2), 4 s of speech. | PARTIAL: call started late; no talk-back. | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_013400` | other | line 10 (BIS-34D) | 17.5 | Hand-cut clip of the 013400 pins 7-8 recording for listening (17.5 s): "One, two, three." (caller), "Four, five, six." (very faint, Microphone off), "Four, five, six with the microphone on this time." (full level). | DERIVED from the recording with the same id (no `.npz`, no `.png`); the log cites the clips only as `*_call-only_clip.wav`. | "2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)"; "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_013400` | audio pins 7-8 | line 10 (BIS-34D) | 40 | Announce beep 4.0 s, caller speech, faint mic-off reply (1 mV), then full-level reply with Microphone on. | The first reading in the 01:31 entry ("reply not on 7-8") described the microphone-off state only; corrected in the 01:44-01:55 entry. | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10"; "2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)"; "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_013659` | audio pins 4-5 | line 10 (BIS-34D) | 2 | Idle sanity check: +2.45 V, 1.5 mV rms. |  | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_013704` | audio pins 4-5 | line 10 (BIS-34D) | 40 | Unusable: both wires above the +/-2.5 V range for the 5 s call. | FAILED, CLIPPED: recorded on the low range (the label was written after the fact and says so). | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_013812` | audio pins 4-5 | line 10 (BIS-34D) | 40 | Idle only; started before Chris was ready. | FAILED, EMPTY: no call in it (the label was written after the fact and says so). | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_014219` | other | line 10 (BIS-34D) | 5.8 | Hand-cut clip of 014219 (5.8 s): '7, 8, 9.' | DERIVED from the recording with the same id; the log cites the clips only as `*_call-only_clip.wav`. | "2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)"; "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_014219` | audio pins 4-5 | line 10 (BIS-34D) | 45 | One call 19.8-24.8 s: wires 2.45 -> 3.02 V, three speech bursts, no 650 Hz beep on 4-5. | Label 'both-directions' not established. | "2026-12-06 01:31 first audio captures: pins 7-8 at station 10" |
| `2026-12-06_014442` | other | line 10 (BIS-34D) | 12 | Hand-cut clip of 014442 (12 s): 'Testing, testing, one, two, three.' twice. | DERIVED from the recording with the same id; the log cites the clips only as `*_call-only_clip.wav`. | "2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)"; "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_014442` | audio pins 4-5 | line 10 (BIS-34D) | 50 | One call 30.7-41.7 s with speech; procedure wrong. | LABEL, FAILED: one call, not two; Chris 'I did it wrong'. | "2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure)" |
| `2026-12-06_015038` | audio pins 4-5 | line 10 (BIS-34D) | 60 | Narrated: pins 4-5 live only 35-41 s ('speaking into the handset of line 10'). |  | "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_015344` | audio pins 4-5 | line 10 (BIS-34D) | 45 | Outside call on handset: +/-2 V lift transient, 3.0 V, hold music 24-70 mV rms. |  | "2026-12-06 01:50 audio pairs identified (transcription tool added)" |
| `2026-12-06_015741` | audio pins 7-8 | line 10 (BIS-34D) | 60 | Pins 7-8 stay idle (1 mV) for all 60 s of an outside call on the speakerphone. | Label lists the plan; file is silence. Steps 'to confirm'. | "2026-12-06 01:57 pins 7-8 during an outside call on the speakerphone: silent" |
| `2026-12-06_020015` | audio pins 7-8 | line 10 (BIS-34D) | 40 | Voice announce (Intercom + 10): 650 Hz beep 21.25 s, speech. | LABEL: NOT a group page; 70 gave busy. | "2026-12-06 02:00 pins 7-8: group page attempt (70 gave busy), voice announce instead" |
| `2026-12-06_020629` | audio pins 7-8 | line 10 (BIS-34D) | 40 | Real group page 70: speech on 7-8, no beep anywhere. |  | "2026-12-06 02:06 pins 7-8: real group page" |
| `2026-12-06_020905` | audio pins 7-8 | line 10 (BIS-34D) | 55 | Announce + hands-free reply with Microphone on: caller only, reply only, both at once (bursts only). |  | "2026-12-06 02:09 pins 7-8: hands-free reply, one talker at a time and both at once" |
| `2026-12-06_021217` | audio pins 7-8 | line 10 (BIS-34D) | 55 | Reply with line 11's handset unplugged: reply still on 7-8 at the same level. |  | "2026-12-06 02:12 pins 7-8: reply with the caller's handset unplugged (Chris's control)" |
| `2026-12-06_021515` | audio pins 4-5 | line 10 (BIS-34D) | 50 | Outside call on speakerphone, handset down: 0.6 V step, hold music on 4-5. | Speech not distinguishable from music. | "2026-12-06 02:15 pins 4-5: outside call on the speakerphone, handset down" |
| `2026-12-06_021733` | audio pins 4-5 | line 10 (BIS-34D) | 50 | Silent far end: speakerphone mic speech on 4-5, then handset, then speakerphone. |  | "2026-12-06 02:17 pins 4-5: outside call with a silent far end, speakerphone and handset" |
| `2026-12-06_022000` | data pair | line 10 (BIS-34D) | 60 | Outgoing call on Line A: off hook, 1 0 1, hang up; no control word for digits. |  | "2026-12-06 02:20 dialling out on Line A (first outgoing call captured)" |
| `2026-12-06_022302` | data pair | line 10 (BIS-34D) | 100 | Eleven short calls using Last Number (64) and Saved Number (5C) buttons; no control word for either. | Decode gap near 80.5 s. | "2026-12-06 02:23 Last Number Redial and Saved Number Redial (default buttons)" |
| `2026-12-06_022613` | data pair | line 10 (BIS-34D) | 75 | *90 101 on button 74; on-hook use: 18=4, 8E=1, 93=1, 83=3; Line B ring option cycle; ended in P. |  | "2026-12-06 02:26 Outside Auto Dial: programming (`*90` + number) and use" |
| `2026-12-06_022902` | data pair | line 10 (BIS-34D) | 50 | Call answered by lifting, Intercom dropped it, #311 with nothing ringing: 81=3->2->0 after 4.2 s. | LABEL: not a pickup. The log cites it as `022903` (no such file). | "2026-12-06 02:29 Call Pickup, first attempt: my steps answered the call instead" |
| `2026-12-06_023042` | data pair | line 10 (BIS-34D) | 50 | Working Call Pickup: Intercom first, #311 -> 81=3->2->0, 83=4->1->3. | The log cites it as `023043` (no such file). | "2026-12-06 02:30 Call Pickup, working (`#3` + 11)" |
| `2026-12-06_023311` | data pair | line 10 (BIS-34D) | 50 | Send Message + Auto Dial 11: 94=2; cleared from line 11; lone Auto Dial press = signal. |  | "2026-12-06 02:33 Send Message from the attendant set to station 11" |
| `2026-12-06_023529` | data pair | BIS-34D on the tap, jack not stated | 6 | 6 s idle check, status 0043. | Jack unknown. | "2026-12-06 02:35-02:37 Message Waiting seen from the receiving set (tap moved to jack 11)" |
| `2026-12-06_023736` | data pair | line 11 (10-button) | 60 | Message lamp 8F=1 / 0 (Message key 4D clears it); one signal beep 05; set swapped at 44.7-55.8 s. | From 55.8 s a display set answers (0043): tail is a different set. | "2026-12-06 02:35-02:37 Message Waiting seen from the receiving set (tap moved to jack 11)" |
| `2026-12-06_024237` | data pair | line 10 (BIS-34D) | 65 | Admin: line 11 restriction cycle on left Intercom: 81 = 3 -> 2 -> 6 -> 3. |  | "2026-12-06 02:42 Administration: call restriction of station 11 (last capture of the night)" |
| `2026-12-06_140241` | data pair | line 10 (BIS-34D) | 90 | Admin #60 *90 101 (after a false start with *60), then #60 off hook: nothing sent for any of it. |  | "2026-12-06 14:02 System Speed Dial: store `#60` = 101 in administration, then use it" |
| `2026-12-06_140832` | data pair | line 10 (BIS-34D) | 35 | Intercom + 6: nothing after the 6, 81 stays 3. | Flag exchange at 1.87 s (8a80 / 4043, valid check bytes; `OPEN.md` A-2), not a glitch. | "2026-12-06 14:08 Loudspeaker Paging (Intercom + 6), nothing on the paging terminals" |
| `2026-12-06_143850` | data pair | line 10 (BIS-34D) | 40 | Ring 8F x4, answered on Speakerphone: line 10 back on ring choice 4. |  | "2026-12-06 14:38 quick incoming call test (Chris's request)" |
| `2026-12-06_152611` | data pair | line 10 (BIS-34D) | 75 | Admin: *31 / *32 / *34 for line 11 -> 94 = 8 / 4 / 1. |  | "2026-12-06 15:26 Administration: button-free line operation of station 11 (`*31`, `*32`, `*34`)" |
| `2026-12-06_153158` | data pair | line 11 (10-button) | 6 | 6 s idle check: status 0042, 83=2. |  | "2026-12-06 15:32 button-free operation seen from the button-free set (tap on jack 11)" |
| `2026-12-06_153237` | data pair | line 11 (10-button) | 100 | Button-free *31 takes effect (83 2->0), off hook: nothing; ring 8F only; back to *34. | The log cites it as `153232` (no such file). | "2026-12-06 15:32 button-free operation seen from the button-free set (tap on jack 11)" |
| `2026-12-06_153709` | data pair | line 11 (10-button) | 65 | Receives a voice announce (18=1), two group pages (18=3), four signal beeps (05). |  | "2026-12-06 15:37 what the receiving set is told: voice announce, group page, signal beep" |
| `2026-12-06_153912` | data pair | line 11 (10-button) | 65 | Transfer arriving: 83 = 5, then 4 -> 6, alert 97; answered. | The log cites it as `153913` (no such file). | "2026-12-06 15:39 a transfer seen from the receiving set" |
| `2026-12-06_154242` | data pair | line 11 (10-button) | 80 | Nothing until 49.5 s; then 101, #24, *23 (star, not #), no #60. | LABEL, PARTIAL: only #24 of the three codes. | "2026-12-06 15:42 dial codes on the 10-button set, partial (started late in the window)" |
| `2026-12-06_154814` | data pair | line 11 (10-button) | 120 | P, #01 twice, never *90: nothing stored. By-product: leaving P off hook leaves no line selected. | LABEL, FAILED: 'filename describes the plan'. | "2026-12-06 15:48 personal speed dial attempt on the 10-button set: not completed" |
| `2026-12-06_155053` | data pair | line 11 (10-button) | 120 | Personal Speed Dial #01 stored and used, #23 save and redial, #60: no control word for any. |  | "2026-12-06 15:50 10-button set: Personal Speed Dial, Saved Number by code, System Speed Dial" |
| `2026-12-06_160151` | data pair | line 11 (10-button) | 65 | Announced transfer arriving: 18=1 ..., new alert 93 once, then 97 after the sender hangs up. | The log cites it as `160152` (no such file). | "2026-12-06 16:01 an announced transfer seen from the receiving set: new alert code 93" |
| `2026-12-06_161045` | data pair | line 11 (10-button) | 65 | Announced transfer two and a half times: 93 at the start of each, 97 after. |  | "2026-12-06 16:10 announced transfer, second run (alert 93 repeats)" |
| `2026-12-06_162519` | data pair | line 11 (10-button) | 100 | *70 Auto Answer on button 71: lamp 88 = 1/0; intercom call identical with it on or off. |  | "2026-12-06 16:25 Auto Answer-Intercom (`*70`) on the 10-button set (no Hands-Free Unit)" |
| `2026-12-06_162823` | data pair | line 11 (10-button) | 80 | *85 Call Pickup on button 70; pickup of a call ringing at 10: same words as #3. | The log cites it as `162824` (no such file). | "2026-12-06 16:28 Call Pickup button (`*85`) on the 10-button set" |
| `2026-12-06_163143` | data pair | line 11 (10-button) | 70 | ** B A (twice), then ** A B C D: selected-line lamp follows the first listed line. |  | "2026-12-06 16:31 Automatic Line Selection order (`**` + line buttons) on the 10-button set" |
| `2026-12-06_170827` | data pair | line 11 (10-button) | 150 | DND on at 10: intercom to 10 gets no control word (busy); transfer parked at lamp 8 until DND off. | First test call never showed. First 2 s 'event' was the lamp scan. | "2026-12-06 17:08 capture: Do Not Disturb at station 10 seen from station 11 (T3)" |
| `2026-12-06_171555` | data pair | line 11 (10-button) | 180 | Transfer to DND station returns after 12.5 s with alert 97. | Label 'wait-90s': returned much sooner. 'dnd-off' not described. | "2026-12-06 17:15 capture: transfer to a Do Not Disturb station, left alone until it returns (T3)" |
| `2026-12-06_172359` | data pair | line 11 (10-button) | 240 | DND toggle invisible; plain and DND transfer both return ~15.6 s after the last digit; DND off delivers a parked transfer. | Longest capture (240 s, 149 MB csv). | "2026-12-06 17:23 capture: one long run: DND toggle, plain transfer return, DND intercom, DND transfer return, DND off delivers" |
| `2026-12-06_173551` | data pair | line 11 (10-button) | 100 | Transfer Return *23: return 12.70 s after the last digit. | Cited with `_..._` ellipsis. | "2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button)" |
| `2026-12-06_173829` | data pair | line 11 (10-button) | 45 | *21: return 0.65 s after the last digit. |  | "2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button)" |
| `2026-12-06_173954` | data pair | line 11 (10-button) | 60 | *25: return 21.95 s; done on the speakerphone. | 33.0-33.5 s: five weak but complete control frames that the decoder cut (two are 9920 and d920), and flag exchanges (`OPEN.md` A-2). Nothing was unplugged. | "2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button)" |
| `2026-12-06_174738` | data pair | line 11 (10-button) | 75 | *20: no return; alert 96 to the sender after ~60 s; sender takes the call back. |  | "2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button)" |
| `2026-12-06_180552` | data pair | line 11 (10-button) | 50 | Hold, far end hangs up after 20 s: 83=0, marker back, no alert. |  | "2026-12-06 18:05 capture: Automatic Hold Release (T1)" |
| `2026-12-06_180912` | data pair | line 11 (10-button) | 45 | Off hook on Line A with announce disabled, intercom call from 10: 81=4, new alert 0A once. |  | "2026-12-06 18:09 capture: intercom call to a set that is on a call, Voice Announcement Disable on (T4)" |
| `2026-12-06_181526` | data pair | line 11 (10-button) | 45 | PLAIN transfer to a set with announce disabled: 97 rings only. | LABEL: not an announced transfer. | "2026-12-06 18:15 capture: announced transfer to a set with Voice Announcement Disable (T5)" |
| `2026-12-06_181731` | data pair | line 11 (10-button) | 45 | Speaker during a handset call: 18=4, 8E=1; hang up: 18=5 then 4; lift: 18=5, 8E=0. | Ends before the last hang-up. | "2026-12-06 18:17 capture: Speaker pressed during a handset call (T8: Group Listening, Monitor-on-Hold)" |
| `2026-12-06_181937` | data pair | line 11 (10-button) | 40 | Recall (4E) during a call: no control word; line rings back after hang-up. |  | "2026-12-06 18:19 capture: Recall during an outside call (T7, first half)" |
| `2026-12-06_182211` | data pair | line 11 (10-button) | 40 | Group page answered by lifting: 18=3->5, 81=6->3, 8E=0, 8A=8->1; twice. | Line 10's busy lamp is 8A on this set in the captures from 17:08 to 19:05 and 86 before and after; unexplained (see the 19:17 entry). | "2026-12-06 18:22 capture: group page answered by lifting the handset (T12)" |
| `2026-12-06_182348` | data pair | line 11 (10-button) | 40 | On-hook flicks of 50, 200, 450, 2000 ms: 50 ms ignored, >=200 ms ends the call. |  | "2026-12-06 18:23 capture: hookswitch flicks during an outside call (T19, first part)" |
| `2026-12-06_182657` | data pair | line 11 (10-button) | 60 | Conference + free line B, digits, Hold of both legs (7, 3, 8), one button retrieves both. | Hang-up during the hold not done. | "2026-12-06 18:26 capture: conference by adding a free line, conference on hold (T9, first part)" |
| `2026-12-06_182924` | data pair | line 11 (10-button) | 60 | Drop of an undialled leg; held conference with handset hung up; a leg released by itself. | No step-by-step account from Chris. | "2026-12-06 18:29 capture: Drop of a conference leg; conference held, handset hung up (T9, second part)" |
| `2026-12-06_183326` | data pair | line 11 (10-button) | 200 | Hold 190 s: alert 96 at 69.6, 132.5, 195.3 s (every 62.8 s). | Stray burst at 45.18 s (status word in the control slot). | "2026-12-06 18:33 capture: outside call held for 190 s, hold reminders counted (T10)" |
| `2026-12-06_185139` | data pair | line 11 (10-button) | 70 | ** with no lines: marker stays on A until after the next call, then 83=0, 81=2. | PARTIAL: the idle 'lift' step was skipped. | "2026-12-06 18:51 capture: Automatic Line Selection with no lines (T13)" |
| `2026-12-06_185503` | data pair | line 11 (10-button) | 45 | Outward restricted: off hook normal, digits get nothing; incoming and intercom unaffected. |  | "2026-12-06 18:55 capture: outward-restricted station tries to dial out (T6, first part)" |
| `2026-12-06_185757` | data pair | line 11 (10-button) | 35 | Toll restricted: 1 0 1 and 0: no control word (tones withheld per Chris). |  | "2026-12-06 18:57 capture: toll-restricted station dials `101` and `0` (T6, second part)" |
| `2026-12-06_185941` | data pair | line 11 (10-button) | 20 | Toll restricted control on the speaker: 5 sent, 1 withheld; identical on the data pair. |  | "2026-12-06 18:59 capture: toll restriction control: first digit 5 against first digit 1" |
| `2026-12-06_190225` | data pair | line 11 (10-button) | 40 | Unplug (12 bit-15 polls), plug in at P (attach then program mode), unplug, plug in at T (fillers only until centre). | Junk bursts from plug transients. | "2026-12-06 19:02 capture: set plugged in with T/P at P, then with T/P at T (T18)" |
| `2026-12-06_190557` | data pair | line 11 (10-button) | 70 | Line B removed: its key gets nothing; transferred Line B call = alert 97, no lamp; Hold; #* retrieves. | Marker on Line C unexplained. Plain transfer. | "2026-12-06 19:05 capture: Line B removed from station 11; its button; a Line B call transferred in, held, retrieved with `#*` (T2, T17)" |
| `2026-12-06_191715` | data pair | line 11 (10-button) | 60 | Line B back: plain transfer (97), then proper announced transfer (18=1 ..., 93, then 97). | Label says only 'announced-transfer'; holds both. | "2026-12-06 19:17 capture: Line B back on station 11; plain transfer, then a proper announced transfer, both from line 10" |
| `2026-12-06_192057` | data pair | line 11 (10-button) | 50 | Announced transfer to a set with announce disabled: 81=4, 97 at once, no 93/18=1; then an intercom call (0E). |  | "2026-12-06 19:20 capture: announced transfer (Transfer, Intercom, 11) to a set with Voice Announcement Disable (T5, done properly)" |
| `2026-12-06_192356` | data pair | line 11 (10-button) | 60 | Announce back on; with A busy the set takes C (B missing from selection); ** entry went wrong (C, D to Delayed Ring); re-entered. | LABEL, PARTIAL: second marker check not in capture. | "2026-12-06 19:23 capture: line selection after Line B was removed and restored; reprogrammed" |
| `2026-12-06_192704` | data pair | line 11 (10-button) | 25 | Lines D and C stepped D -> 4 -> 6 back to Ring. | No heading of its own. | "2026-12-06 19:23 capture: line selection after Line B was removed and restored; reprogrammed" |
| `2026-12-06_194818` | data pair | line 11 (10-button) | 70 | Two transfers at once: newer takes lamp 6, older drops to 4, alert 97 restarts. | Stray burst 58.78 s. | "2026-12-06 19:48 capture: two transfers to one set at once (T20), three stations" |
| `2026-12-06_195129` | data pair | line 11 (10-button) | 60 | Second intercom call from 12: lamp 82 = 1 / 4; announced over a handset call; 0A when the speaker is busy. |  | "2026-12-06 19:51 capture: a second intercom call to a set already on one (three stations): the second Intercom lamp (82)" |
| `2026-12-06_195524` | data pair | line 11 (10-button) | 45 | Group page from 12 while on an outside call: 18=3, 81=4, 8E=1. |  | "2026-12-06 19:55 capture: group page (70) from line 12 reaching line 11 while it is on an outside call" |
| `2026-12-06_195855` | data pair | line 11 (10-button) | 30 | Group page from 12 to idle 11 (no caller lamp); answered and dropped by a 200 ms lift. |  | "2026-12-06 19:58 capture: check of paging group 70 = 10, 11, 12; page from line 12 to idle line 11" |
| `2026-12-06_200005` | data pair | line 11 (10-button) | 60 | All four lines busy: no lamp at 2; off hook gets no control word; held line taken by its button. |  | "2026-12-06 20:00 capture: every line busy, then off hook (T14)" |
| `2026-12-06_200325` | data pair | line 11 (10-button) | 55 | Pulse then Tone dialling of 101: same key codes, no control word. |  | "2026-12-06 20:03 capture: Tone/Pulse switch on Pulse, then back on Tone (T21, first part)" |
| `2026-12-06_200627` | data pair | line 11 (10-button) | 55 | Toll restricted, five dial tries; switch 6 was UP (Area Code). | The label is right only by accident: the switch was not moved for this take (it had been at Area Code all along). The entry heading's "switch moved to" is the wrong part; see the 20:15 correction entry. | "2026-12-06 20:06 capture: toll-restricted station, switch moved to (what Chris took as) Area Code"; "2026-12-06 20:15 which option switch is which (Administration Manual p. 5 drawing), and a correction" |
| `2026-12-06_201757` | data pair | line 11 (10-button) | 50 | Same five tries with switch 6 DOWN (Toll Prefix). |  | "2026-12-06 20:17 capture: toll-restricted station with switch 6 DOWN (Toll Prefix): the control" |
| `2026-12-06_202901` | data pair | line 11 (10-button) | 50 | No lines selected: 83=0, 81=2 at once; lift = 81=3; dial 10 places an intercom call; restore A B C D. | Stray burst 12.43 s. | "2026-12-06 20:29 capture: no lines in the selection, off hook with Intercom selected (T13, rest)" |
| `2026-12-06_203146` | data pair | line 10 (BIS-34D) | 5 | EMPTY: control unit was off; 0 V, no polls (257-byte csv). | FAILED, EMPTY: control unit was off. | "2026-12-06 20:32 bench change: tap moved to line 10; control unit power-cycled" |
| `2026-12-06_203320` | data pair | line 10 (BIS-34D) | 6 | 6 s idle after power-on: 240 polls, 0043, 83=2. |  | "2026-12-06 20:32 bench change: tap moved to line 10; control unit power-cycled" |
| `2026-12-06_203434` | data pair | line 10 (BIS-34D) | 60 | Admin entered by #01; station selected by dialling 11; *70 shows 94/95/96 (group 11, 12, 13). | LABEL: 'fourth-member-13-refused' did not happen. | "2026-12-06 20:34 capture: administration entered by `#01`; station selected by dialling; group 70 read back" |
| `2026-12-06_203952` | data pair | line 10 (BIS-34D) | 60 | Group 70 -> 10, 11, 12 and read back; five presses of a fourth member: no control word. | Administer ignored after other programming keys. | "2026-12-06 20:39 capture: group 70 changed to 10, 11, 12 and read back; fourth member refused (T15, part)" |
| `2026-12-06_204241` | data pair | line 10 (BIS-34D) | 70 | Power off 9.77 s; group 70 reads 11, 12, 13 again; 6.6 s before the CU acts after power-on. |  | "2026-12-06 20:42 capture: power cycle, then group 70 read back: the change is gone" |
| `2026-12-06_204825` | data pair | line 10 (BIS-34D) | 110 | Line D delayed, announce off, line 11 restricted; power off 14.1 s; all three back to default. | LABEL: restriction set was outward, not toll. | "2026-12-06 20:48 capture: three settings set, power cycle, read back: all three gone" |
| `2026-12-06_205741` | data pair | line 10 (BIS-34D) | 130 | #60 *90 101 without Administer; own Auto Dial -> 05/01; *66 dialled onto line A; Send Message to 11 left on. | LABEL, FAILED: 'filename describes the plan'. | "2026-12-06 20:57 capture: T22 first attempt, not as scripted [M]" |
| `2026-12-06_210216` | data pair | line 10 (BIS-34D) | 45 | Admin #60 *90 101: no control word for any key. |  | "2026-12-06 21:02 capture: T22a System Speed Dial #60 stored in administration [M]" |
| `2026-12-06_210404` | data pair | line 10 (BIS-34D) | 100 | Buttons programmed: 54 *66, 5D *95 (no #60), 65 *90 1 Hold 0 Drop 1, 66 *90 + 17 digits: all silent. | LABEL: #60 not dialled for 5D. | "2026-12-06 21:04 capture: T22b button programming on the BIS-34D, all silent [M]" |
| `2026-12-06_210659` | data pair | line 10 (BIS-34D) | 90 | 5D *95 #60 programmed; 5D does nothing; 65 dials like E3; 66 pressed by mistake; Loudspeaker Page button lamp 93=1. | 17-digit number went out to the PBX for 4 s. | "2026-12-06 21:06 capture: T22c using the programmed buttons [M]" |
| `2026-12-06_211107` | data pair | line 10 (BIS-34D) | 55 | #60 dialled on hook: 18=4, 8E=1, 83=3; 5D nothing; 65 twice (fresh start each time). | 'pressed-twice' is not a press while stopped. | "2026-12-06 21:11 capture: T22d `#60` by dial pad works; `*95` button does not [M]" |
| `2026-12-06_211336` | data pair | line 10 (BIS-34D) | 30 | Four clock buttons pressed: all 1200 status words 0043. |  | "2026-12-06 21:13 capture: BIS-34D clock buttons are not reported [M]" |
| `2026-12-06_211530` | data pair | line 10 (BIS-34D) | 65 | 100-125 ms off-hook flicks answer and end a ringing call; held line; lamp A for 0.85 s. |  | "2026-12-06 21:15 capture: T19 short off-hook flicks on ringing and held calls [M]" |
| `2026-12-06_212132` | data pair | line 10 (BIS-34D) | 45 | Recall with line 11 bridged (lamp F): no control word; twice. | 12.33 s: a weak but complete filler printed as stray bursts, answered normally; then a flag exchange (9100 / 4143; `OPEN.md` A-2). | "2026-12-06 21:21 capture: T7 Recall with a second set bridged on the line [M]" |
| `2026-12-06_212551` | audio pins 4-5 | line 10 (BIS-34D) | 35 | Outside dial tone 350+440 Hz, DTMF 5 (768.6+1332.2 Hz, 0.85 s), reorder, intercom dial tone 355.1 Hz. |  | "2026-12-06 21:25 audio capture: dial tones and a DTMF digit on pins 4-5 [M]" |
| `2026-12-06_212819` | audio pins 4-5 | line 10 (BIS-34D) | 45 | Caller's side: announce beep 651.1 Hz 0.32 s; group page silent; busy tone 488.3 Hz 0.525/0.52 s. |  | "2026-12-06 21:28 audio capture: what an intercom caller hears, pins 4-5 [M]" |
| `2026-12-06_213658` | audio pins 4-5 | line 10 (BIS-34D) | 40 | Intercom ringing tone 434.1 Hz, 1.05 s on per 4.21 s, eight bursts. | LABEL: DTMF taps not done. Heading time 4 min off the file stamp. | "2026-12-06 21:32 audio capture: intercom ringing tone as the caller hears it [M]" |
| `2026-12-06_213847` | audio pins 4-5 | line 10 (BIS-34D) | 40 | Ringing tone again; three DTMF 5 taps of 80/80/77.5 ms. | Heading time off the file stamp. | "2026-12-06 21:34 audio capture: ringing tone again, and three short DTMF taps [M]" |
| `2026-12-06_220146` | audio pins 4-5 | line 10 (BIS-34D) | 40 | All twelve DTMF keys on dead line C (table of frequencies). | LABEL: '#60' part not reached. | "2026-12-06 22:01 audio capture: all twelve DTMF keys on dead line C [M]" |
| `2026-12-06_220330` | audio pins 4-5 | line 10 (BIS-34D) | 22 | Nothing useful: #60 did nothing (number lost at power-off). | FAILED: nothing useful in it. | "2026-12-06 22:01 audio capture: all twelve DTMF keys on dead line C [M]" |
| `2026-12-06_220441` | audio pins 4-5 | line 10 (BIS-34D) | 35 | #60 twice: stored digits 55-75 ms, ~105 ms per digit; two hand-keyed 5s, both on a dead line. | LABEL: neither 5 was on live line A. | "2026-12-06 22:04 audio capture: speed-dialled digits are short [M]" |
| `2026-12-06_220903` | audio pins 4-5 | line 10 (BIS-34D) | 22 | 5 on line A (768.5+1332.1) and on line C (771.3+1336.9) in one recording. | Starts inside the dial tone: `tools/dtmf_bursts.py` printed the gaps of this file in place of its bursts until it was fixed on 2026-12-07. | "2026-12-06 22:09 audio capture: same DTMF key on line A and on line C, one recording [M]" |
| `2026-12-06_221602` | microphone | line 10 (BIS-34D); other sets unplugged | 35.9 | Outside ring x7, clipped (mic input at 1.00). | FAILED, CLIPPED: microphone input at 1.00, 3.4 % of all samples at full scale; levels and harmonics are not usable. | "2026-12-06 22:16 microphone: outside-call ring of the BIS-34D, laptop mic (rough) [M]" |
| `2026-12-06_222242` | microphone | line 10 (BIS-34D) | 61.9 | Earlier take: three rings and one more event. | SUPERSEDED by `2026-12-06_222345`; 0.57 % of the samples at full scale. The log mentions it only as "the 22:22:42 take before it". | "2026-12-06 22:23 microphone: BIS-34D ring, key click, program reminder (laptop mic) [M]" |
| `2026-12-06_222345` | microphone | line 10 (BIS-34D) | 62 | Ring x7 (1.20-1.27 s per 5.12 s), Hold key = clicks only, reminder x2 (0.605 s). | Volume changed mid-take: levels not comparable. 'chirp' in the label turned out to be a click. | "2026-12-06 22:23 microphone: BIS-34D ring, key click, program reminder (laptop mic) [M]" |
| `2026-12-06_222723` | microphone | line 12 (BIS-10); only set plugged in | 61.9 | Ring x8 (1.22 s per 5.12 s), Hold clicks, reminder x3 (0.59 s, 10 dB lower). | Label says reminder x2; three in file. | "2026-12-06 22:27 microphone: BIS-10 on line 12 alone, right next to the laptop [M]" |
| `2026-12-06_223016` | microphone | line 12 (BIS-10) | 79.9 | Intercom ring x4 (steady 758 Hz, 0.60 s), outside ring x2, transfer ring x3 (0.18 + gap + 0.6 s). | Caller 'taken to be' line 10; VAD at 12 not verified on the wire. | "2026-12-06 22:31 microphone: intercom ring and transfer ring at the BIS-10 [M]" |
| `2026-12-06_223345` | microphone | line 10 (BIS-34D) | 103.9 | Take 1 mic: Hold click, intercom ring x3, reminder x2, outside ring x2, transfer ring x3. | PAIR with `2026-12-06_223345` (audio pins 4-5): mic = wire + about 3.4 s. | "2026-12-06 22:33 take 1: microphone + audio pair 4-5 together, sounds made by line 10 [M]" |
| `2026-12-06_223345` | audio pins 4-5 | line 10 (BIS-34D) | 100 | Take 1 wire: pins 4-5 silent (1.5 mV) through every ring and beep. | PAIR with `2026-12-06_223345` (microphone). | "2026-12-06 22:33 take 1: microphone + audio pair 4-5 together, sounds made by line 10 [M]" |
| `2026-12-06_223735` | microphone | line 12 (BIS-10) | 51.9 | Sync take mic: click, clap, rings at 12 every 5.11-5.16 s. | PAIR with `2026-12-06_223736` (audio pins 4-5): mic = wire + 2.90 s. | "2026-12-06 22:37 sync take: caller's ringing tone (pins 4-5 of line 10) against the ring at line 12 (mic) [M]" |
| `2026-12-06_223736` | audio pins 4-5 | line 10 (BIS-34D) | 46 | Sync take wire: caller's ringing tone at 10, 1.055 s per 4.205 s. | PAIR with `2026-12-06_223735` (microphone); the two stamps differ by one second. | "2026-12-06 22:37 sync take: caller's ringing tone (pins 4-5 of line 10) against the ring at line 12 (mic) [M]" |
| `2026-12-06_224021` | microphone | line 10 (BIS-34D) | 105.9 | Take 2, microphone: the sounds of the data file with the same id (intercom ring 0E x3, reminder 83 x2, outside ring 8F x2, transfer ring 97 x3). | PAIR with `2026-12-06_224021` (data pair): mic = wire + 2.87 s. | "2026-12-06 22:40 take 2: microphone + data pair together, sounds made by line 10 [M]" |
| `2026-12-06_224021` | data pair | line 10 (BIS-34D) | 100 | Take 2 data: 0E x3, 83 x2, 8F x2, 97 x3, each matched to its sound. | PAIR with `2026-12-06_224021` (microphone). | "2026-12-06 22:40 take 2: microphone + data pair together, sounds made by line 10 [M]" |
| `2026-12-06_224934` | microphone | line 10 (BIS-34D); line 12 unplugged | 129.9 | Take 3, microphone: the sounds of data file `2026-12-06_224935`. | PAIR with `2026-12-06_224935` (data pair): mic = wire + 2.917 s. | "2026-12-06 22:49 take 3: signal beep, call waiting, hold reminder off hook; mic + data pair [M]" |
| `2026-12-06_224935` | data pair | line 10 (BIS-34D) | 125 | Take 3 data: 05 (own button), 8F, 8B once, new code 92 (hold reminder to an off-hook set). | PAIR with `2026-12-06_224934` (microphone). LABEL: the handset was never on hook from 16.3 to 119.3 s, so 'hold-reminder' is the off-hook form (92). | "2026-12-06 22:49 take 3: signal beep, call waiting, hold reminder off hook; mic + data pair [M]" |
| `2026-12-06_225745` | microphone | line 10 (BIS-34D) | 99.9 | Take 4, microphone: the sounds of the data file with the same id. | PAIR with `2026-12-06_225745` (data pair): mic = wire + 2.90 s. The log writes the stamp as `2258xx`; the files are stamped 225745. | "2026-12-06 22:58 take 4: hold reminder with the handset down (96); mic + data pair [M]" |
| `2026-12-06_225745` | data pair | line 10 (BIS-34D) | 95 | Take 4 data: Hold, on hook 11.746 s, alert 96 once at 73.394 s. | PAIR with `2026-12-06_225745` (microphone). The log writes the stamp as `2258xx`. A first start at 22:57 was deleted. | "2026-12-06 22:58 take 4: hold reminder with the handset down (96); mic + data pair [M]" |
| `2026-12-06_230207` | microphone | line 10 (BIS-34D) | 84.9 | Take 5 mic: 17 reminder sounds, eight ring patterns. | PAIR with `2026-12-06_230208` (data pair): mic = wire + 2.958 s (2.88 s if the weaker of the two clicks per key is the press). | "2026-12-06 23:02 take 5: all eight personalized rings (program reminder sweep); mic + data pair [M]" |
| `2026-12-06_230208` | data pair | line 10 (BIS-34D) | 80 | Take 5 data: Speaker x8 in P: 83, A3, C3, E3, 03, 23, 43, 63, 83. | PAIR with `2026-12-06_230207` (microphone). LABEL: the Hold marker ('hold-click') fell before the data started. Analysed by a subagent whose scratch scripts were not kept. | "2026-12-06 23:02 take 5: all eight personalized rings (program reminder sweep); mic + data pair [M]" |
| `2026-12-06_230454` | microphone | line 10 (BIS-34D) | 124.9 | Take 6, microphone: the sounds of the data file with the same id. | PAIR with `2026-12-06_230454` (data pair): mic = wire + 3.00 s (+-0.02). | "2026-12-06 23:05 take 6: subdued intercom beep (0A) and announced-transfer ring (93); mic + data pair [M]" |
| `2026-12-06_230454` | data pair | line 10 (BIS-34D) | 120 | Take 6 data: 0A once, 83, plain transfer 97, announced transfer 93, then 97. | PAIR with `2026-12-06_230454` (microphone). The log says no Hold marker was pressed; the data has key 63 at 1.200-1.350 s, but the microphone file has no click near the expected 4.2 s, so the marker is unusable all the same (checked 2026-12-07). | "2026-12-06 23:05 take 6: subdued intercom beep (0A) and announced-transfer ring (93); mic + data pair [M]" |
| `2026-12-06_230946` | microphone | line 10 (BIS-34D) | 54.9 | Take 7, microphone: the sounds of the data file with the same id. | PAIR with `2026-12-06_230946` (data pair): mic = wire + about 2.85 s (+-0.08). | "2026-12-06 23:12 take 7: signal beep on hook (05) and off hook (01), announce beep by mic; mic + data pair [M]" |
| `2026-12-06_230946` | data pair | line 10 (BIS-34D) | 50 | Take 7 data: 05 on hook, 01 off hook, two voice-announce calls from 12. | PAIR with `2026-12-06_230946` (microphone). | "2026-12-06 23:12 take 7: signal beep on hook (05) and off hook (01), announce beep by mic; mic + data pair [M]" |
| `2026-12-06_231452` | microphone | line 10 (BIS-34D) | 39.9 | Take 8 mic: announce beeps 651 Hz, 0.345 s. | PAIR with `2026-12-06_231453` (data pair): offset not measured (2.9 s +-0.1 assumed). | "2026-12-06 23:18 take 8: announce beep with the speakerphone volume turned up; mic + data pair [M]" |
| `2026-12-06_231453` | data pair | line 10 (BIS-34D) | 35 | Take 8 data: two voice-announce calls from 12; call to 12; P entered at 34.2 s (83). | PAIR with `2026-12-06_231452` (microphone). LABEL: no Hold key ('hold-click') in the data. The visit to P at 34.2 s (alert 83) is not in the log. | "2026-12-06 23:18 take 8: announce beep with the speakerphone volume turned up; mic + data pair [M]" |
| `2026-12-06_232905` | microphone | line 10 (BIS-34D) | 64.9 | Take 9 mic only: reminders in ring 1 (H L L), outside ring = M 0.6 s + H 0.2 s + L 0.45 s. | LABEL: 'with-data-pair', but there is NO data file (the AD3 was not connected). The first ring reads M again in its last part (unexplained; possibly line 12 ringing at the same moment). | "2026-12-06 23:29 take 9: outside ring with personalized ring 1 (mic only) [M]" |
| `2026-12-06_233356` | microphone | line 10 (BIS-34D); line 12 unplugged | 64.9 | Take 9b, microphone: the sounds of the data file with the same id (reminder and outside ring in ring choice 1). | PAIR with `2026-12-06_233356` (data pair): mic = wire + 4.40 s. | "2026-12-06 23:33 take 9b: outside ring in ring 1, mic + data pair: confirmed on the wire [M]" |
| `2026-12-06_233356` | data pair | line 10 (BIS-34D) | 60 | Take 9b data: reminder 0x0023 x2, outside ring 0x002F x3 (ring choice 1 on the wire). | PAIR with `2026-12-06_233356` (microphone). LABEL: the Hold marker ('hold-click') fell before the data started. | "2026-12-06 23:33 take 9b: outside ring in ring 1, mic + data pair: confirmed on the wire [M]" |
| `2026-12-06_234331` | microphone | line 10 (BIS-34D) | 64.9 | Take 10 mic: no ring recorded (microphone muted; first sound at 54.5 s). | FAILED, EMPTY: the microphone was muted. PAIR with `2026-12-06_234331` (data pair); no offset possible. | "2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M]" |
| `2026-12-06_234331` | data pair | line 10 (BIS-34D) | 60 | Take 10 data: outside ring 2F once, then transfer ring 0x0037 x3 (16.771, 21.896, 27.021 s): ring choice 1 on a type-17 alert. | PAIR with `2026-12-06_234331` (microphone, which is empty). First capture of alert code 37. | "2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M]" |
| `2026-12-06_234457` | microphone | line 10 (BIS-34D) | 64.9 | Take 10b mic: ring M,H,(M); transfer ring = M 0.19-0.22 s (first read as 0.30-0.35 s, not reproduced; `SOUNDS.md` R1), silence, H 0.2 s, L 0.5 s. | PAIR with `2026-12-06_234457` (data pair): mic = wire + 2.81 s. Line 12 rang at the same moment in ring 4 and covers line 10's low slots in the outside ring. | "2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M]" |
| `2026-12-06_234457` | data pair | line 10 (BIS-34D) | 60 | Take 10b data: 2F once, 37 x3 (14.143, 19.267, 24.442 s). | PAIR with `2026-12-06_234457` (microphone). One damaged poll at 59.39 s (end of the capture). | "2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M]" |
| `2026-12-06_234806` | audio pins 4-5 | line 10 (BIS-34D) | 50 | Take 11: DTMF 5 on lines A, B, C, D (768.5-771.3 + 1332.1-1337.1 Hz); from 33.2 s intercom dial tone then a 434 / 651 Hz alternating error tone. | LABEL covers 8.5-29 s only: from 33.2 s the file also holds the intercom error tone. One recording, no data pair. | "2026-12-06 23:48 take 11: DTMF key 5 on lines A, B, C, D in one recording (pins 4-5) [M / M1]"; "2026-12-06 23:48 (same take 11) new tone: intercom error tone, two tones alternating [M1]" |
| `2026-12-06_235254` | audio pins 4-5 | line 10 (BIS-34D) | 25 | Take 12: first intercom call to 12 goes through (announce beep 651 Hz); second, with Do Not Disturb on at 12, gets the 488 Hz busy tone. | LABEL: Do Not Disturb was off for the first of the two calls (forgotten), on for the second. One recording. | "2026-12-06 23:52 take 12: intercom call to a Do Not Disturb set, busy tone (pins 4-5) [M1]" |
| `2026-12-06_235655` | audio pins 4-5 | line 10 (BIS-34D) | 50 | Take 13: Outside Auto Dial button with a pause (Hold) and a stop (Drop) in the stored number, used on hook: line seized 10.16 s, first three digits at 13.47 s (60-65 ms on, about 45 ms off), pause 1.65 s, digits 4-6, then nothing (the stop held); 19.67 s line released for 0.75 s and re-taken (dial tone again); 26.68 s the last four digits go out on the new dial tone, so no call was placed. | LABEL describes the plan: Chris pressed the button twice after the stop, and what each press did is open. One recording on pins 4-5, so no key is in it (press times are inferred). The stored number is Chris's own number. | "2026-12-06 23:56 take 13: Outside Auto Dial with pause and stop, second press (pins 4-5) [M1]" |
| `2026-12-07_000014` | data pair | line 10 (BIS-34D) | 90 | Take 14: programming of the pause / stop Auto Dial button in P (button 65, `*90`, digits, Hold = pause, digits, Drop = stop, digits: fifteen keys, no control word for any), T/P back to centre at 18.03 s; one press of the button on hook at 21.354 s: 18=4, 8E=1, 93=1, 83=3; no key after that until T/P to P at 36.50 s ended the call. | LABEL: 'press-once-after-stop' did not happen (no second press in the status words). 93=1 at an Auto Dial start is unexplained. The key codes spell Chris's own number: do not copy the digits into any document. | "2026-12-07 00:00 take 14: programming the pause/stop Auto Dial, then one press (data pair) [M]" |
| `2026-12-07_000407` | audio pins 4-5 | line 10 (BIS-34D) | 45 | Take 15: the same stored number, on hook on the speaker: line A seized 1.98 s, digits 1-3 at 5.29 s, pause 1.65 s, digits 4-6, stop; a small click at 8.353 s and the last four digits from 8.450 s with the line still up; then ringing tone and far-end sound: the call completed. | One recording on pins 4-5, so the second press is inferred from the click. The call went to Chris's own number. | "2026-12-07 00:04 take 15: second press after Stop sends the rest; call completes (pins 4-5) [M1]" |
| `myworkspace` | other | - |  | WaveForms workspace file (`.dwf3work`, 859 KB) saved 2026-12-04 23:49, the session of the three screenshots. | Not a capture. | not mentioned in the notes |

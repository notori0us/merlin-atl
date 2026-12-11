# notes/: the dated lab log of merlin-atl, and its index

This folder is the lab log of the project: what was done on the bench, what each capture
showed and what Chris saw and heard, in the order it happened. Until 2026-12-07 it was one
file, `NOTES.md` (3605 lines). On 2026-12-07 that file was cut into the thirteen files
listed in section 2. The text was moved by line range, not retyped; section 5 gives the
proof and the command that repeats it.

The log is evidence, not reference. The distilled facts live in the documents one level
up (`PROTOCOL.md`, `BEHAVIOUR.md`, `SOUNDS.md`, `BENCH.md`, `SOURCES.md`, `DESIGN.md`,
`OPEN.md`, `SCENARIOS.md`), which cite the log by date and time. Use this index to get
from such a citation, or from a topic, to the entry.

Contents:

1. How the log works
2. The files, in time order
3. Every entry, in true time order, with its captures and flags
4. Topic finder
5. Proof that the split is verbatim
6. File names used in the audit reports of 2026-12-06

## 1. How the log works

**Append-only.** An entry is written once and never edited afterwards. That holds for
wrong entries too: a wrong reading stays where it is, and a new entry says what was
wrong.

**Where a new entry goes.** At the end of the file of the session that is running. A new
bench session, or a change of the bench that starts a new line of work, gets a new file.
Name it so that the folder sorts by time:
`YYYY-MM-DD<letter>_<part of day>_<HHMM-HHMM>_<topics>.md`, for example
`2026-12-07a_afternoon_1400-1630_line-jack-flash.md` (letters a, b, c within one date).
Add the file to the table in section 2 and its entries to section 3. The thirteen files
of the split end at 2026-12-07 00:04; the proof in section 5 counts only their original
lines, so text appended to the last of them does not break it, but a new file is the
cleaner choice.

**Form of an entry.** One heading per capture or event, with date and time:
`## YYYY-MM-DD HH:MM what was done`. Use the time of the capture's file stamp. Under it:
the capture id (see below), what was done, what the wire showed, what Chris reported in
his words, and the reading, each with its provenance tag: [M] measured, [M1] measured
once, [I] inference, [D] documentation, [?] unknown. If the file name of a capture says
more than the capture holds, say so in the first lines ("the filename describes the
plan").

**Captures are cited by their timestamp id**, `YYYY-MM-DD_HHMMSS`, for example
`2026-12-06_233356`. `captures/INDEX.md` resolves an id to its files. Write the id in
full; older entries that cut the name short or got the seconds wrong are listed in the
flag column of section 3.

**Corrections are new entries.** To correct an earlier entry, write a new dated entry
that names the entry it corrects and says what is withdrawn. Then record the pointer in
two places, neither of which is log text: the list "Corrections that apply to this file"
in the header block of the file that holds the corrected entry, and the flag column of
section 3 here. The header block (everything above the line
`<!-- END OF SPLIT HEADER ... -->`) is the only part of a notes file that may be edited.
A few entries of 2026-12-06 were corrected in place on the same evening and say so
("Corrected 17:30", "CORRECTION 19:20", "CORRECTION (Chris)"); that was the practice
then and is not to be repeated.

**The reference documents follow the log, not the other way round.** When an entry
changes a fact, update the document that owns the fact and cite the entry there as
`notes/<file prefix> HH:MM`.

**How to cite and how to read citations.**

- A file is referred to by the part of its name before the first underscore:
  `2026-12-06c` is `notes/2026-12-06c_evening_1700-1927_gap-list_two-stations.md`.
- An entry is referred to by file prefix and the time in its heading: "`2026-12-06c`
  18:23". The first night (`2026-12-04b`) has bullets instead of headings; they are
  referred to by their time or their leading words ("23:53 bullet", "CHECK FIELD
  SOLVED").
- Older documents and the two audit reports cite `NOTES.md` by line ("N L2183",
  "NOTES.md L2183"). Section 2 gives, for every file, the old line range and the
  subtraction that turns an old line number into a line number of the new file. Section 3
  gives the old line number of every heading.
- The reference documents cite entries by date and time alone ("log 12-06 22:40",
  "2026-12-06 18:23"). Section 3 is sorted by time, and its "Heading as written" column
  holds the time exactly as the heading gives it, so a search of this file for the time
  finds the row and, with it, the file.

**Things to know before trusting an old entry.**

- Read the header of the file first. It lists what later entries corrected.
- Bench state ("Privacy is on at station 10", "group 70 = ...") written before a
  re-cabling is void: Chris switches the control unit off to move cords, and this unit
  loses all programming at every power-off (`2026-12-06d` 20:48, `2026-12-06e` 21:40).
- In entries before 2026-12-05 23:39 alerts are written as an address and a value
  (`08=F`, `09=7`, `08=3`, `0B=E`). From that entry on they are 8-bit alert codes (8F, 97,
  83, BE); the forms `08F`, `097`, `083` in later entries are the same words.
- "Station 10", "jack 10" and "line 10" all mean the set on station jack 10; "Line A" to
  "Line D" are the outside lines.
- Entries headed "research agent" or "agent report" are documentation read by an agent,
  not bench facts.

## 2. The files, in time order

File names sort by time. "Old line N is line" converts a line number of the old
`NOTES.md` into a line number of the file (the header block of each file has a fixed
length). The files do not overlap in time. Two of them are not in the position they had
in `NOTES.md`: `2026-12-04a` stood after the first-night captures (old L361-414) although
its content is older, and the planning sections stood at the very end and are not a
session.

| # | File (in `notes/`) | Covers | Old NOTES.md lines | Old line N is line | Lines | What is in it |
|---|---|---|---|---|---|---|
| 1 | `2026-11-24_bench-inventory_pin-measurements.md` | 2026-11-24 to 2026-12-04 (dated bullets, no times) | L1-60 | N + 28 | 88 | What is on the bench (410 with Feature Package 2, four set models, gateway, AD3, breakout tap) and the multimeter measurements of 2026-12-04: the four pairs, 48 V on pins 3 and 6, the pinout as measured, the caution about pin 3. |
| 2 | `2026-12-04a_ad3-hookup_patent-and-system25-reading_tools-stub.md` | 2026-12-04, before the first capture, and undated reading notes | L361-414 | N - 327 | 87 | AD3 input limits, the data-pair hookup and the WaveForms install; reading notes on US 4,454,383 (timing, transmitter, receiver) and on the System 25 manual's ATL port; the first, now stale, note on tools. |
| 3 | `2026-12-04b_night_2333-0101_first-captures_crc_buttons_lamps.md` | 2026-12-04 23:33 to 2026-12-05 01:01 | L61-360 | N - 11 | 349 | First scope shots (empty jack, one frame, frame and reply), the CRC-8 solution, then the first scripted captures on jack 10 with the BIS-34D: scan and phase bit, key codes of all buttons and the dial pad, hook and T/P bits, lamp addresses, lamp values 1 to 8 and D, administration entry, System Reset and power cycle, first intercom call. |
| 4 | `2026-12-05a_afternoon_1335-1341_10-button-and-bis10-on-jack-10.md` | 2026-12-05 13:35 to 13:41 | L415-460 | N - 391 | 69 | Classic 10-button set and BIS-10 on jack 10: power-up words with no set attached, attach sequence, idle status 0042, T position (bit 11, self-test local to the set), unplug and the polls with bit 15. |
| 5 | `2026-12-05b_night_2222-2359_tap-on-jack-11_calls_transfer_alerts.md` | 2026-12-05 22:22 to 23:59 | L461-645 | N - 419 | 226 | Tap on jack 11. Lamp values 5 and 7 (hold), first outside calls through the gateway, alert codes 8F, 97, 0E, 96 and the alert-code model, Voice Announcement Disable, Delayed Ring and No Ring, the eight personalized rings on the wire, the hold reminder. |
| 6 | `2026-12-06a_night_0003-0245_features_admin_audio-pairs_dialling.md` | 2026-12-06 00:03 to 02:45 | L646-1325 | N - 598 | 727 | Line Request, Do Not Disturb, Manual Signaling (05 / 01), transfer and its return, call waiting (8B), conference, bridging and Privacy (lamp F), administration and the refusal ring (D6). Which audio pair carries what (pins 4-5 conversation, pins 7-8 announcements and pages). Dialling, redial, Outside Auto Dial, Call Pickup, Send Message and the Message lamp (8F), call restriction. |
| 7 | `2026-12-06b_afternoon_1402-1640_speed-dial_button-free_receiving-set.md` | 2026-12-06 "(later)", then 14:02 to 16:40 | L1326-1720 | N - 1293 | 427 | General Purpose Adapter report and "Other" jack (parked). System Speed Dial, Loudspeaker Page, button-free operation, what the called set is told (address 18 = 1 or 3), announced transfer (alert 93), dial codes and programming on the 10-button set, Auto Answer, Call Pickup button, Automatic Line Selection. `SCENARIOS.md` created; first emulator plan. |
| 8 | `2026-12-06c_evening_1700-1927_gap-list_two-stations.md` | 2026-12-06 17:00 to 19:27 | L1721-2326 | N - 1674 | 652 | Manual gap check (list T1-T24) and emulator phasing. Do Not Disturb, Transfer Return counts, Automatic Hold Release, alert 0A, announced transfer done properly, Speaker during a handset call, Recall, group page answered, hookswitch flicks, conference variants, hold reminder period, line selection with no lines, restrictions, plug-in at P and at T, a line removed from a station. |
| 9 | `2026-12-06d_evening_1935-2048_three-stations_switches_power-off.md` | 2026-12-06 19:35 to 20:48 | L2327-2704 | N - 2294 | 410 | Third station on jack 12. Two transfers at once, second Intercom lamp (82), group pages, all lines busy, Tone/Pulse, the option switches and the toll-restriction rule in both switch positions, administration by `#01`, paging-group changes, and the finding that this unit loses all programming at power-off. |
| 10 | `2026-12-06e_evening_2055-2214_display_t22_tones_dtmf.md` | 2026-12-06 20:55 to 22:14 | L2705-3001 | N - 2670 | 331 | Display: address census, what Chris sees, research, clock buttons not reported. T22 (programming is silent; `#60` works; the `*95` button does not), off-hook flicks, Recall while bridged. Tones on pins 4-5: dial tones, announce beep, busy tone, ringing tone. DTMF frequencies, lengths and the per-line pitch difference. Why programming is lost (21:40). |
| 11 | `2026-12-06f_night_2216-2320_microphone-takes-1-8.md` | 2026-12-06 22:16 to 23:20 | L3002-3289 | N - 2963 | 326 | Set sounds by microphone, from take 2 on with the data pair alongside: outside ring, intercom ring, program reminder, transfer ring, signal beep, call waiting, hold reminder on and off hook, the quieter codes with bit 2 clear, all eight personalized rings (three 200 ms slots), announce beep. Caller's ringing tone against the ring at the called set. |
| 12 | `2026-12-06g_night_2329-0004_ring-1_takes-9-15_hardware-evaluations.md` | 2026-12-06 23:29 to 2026-12-07 00:04 | L3290-3545 | N - 3251 | 294 | Ring choice 1 on the wire (codes 23, 2F, 37) and the two-halves structure of the long ring; DTMF key 5 on lines A to D; intercom error tone; busy tone from a Do Not Disturb set; Outside Auto Dial with pause and stop (a second press sends the rest). Research reports: ESP32-C3 board evaluation, hardware options for the emulators. |
| 14 | `2026-12-07a_night_0005-0100_reorganisation_session-facts.md` | 2026-12-06 23:47 to 2026-12-07 03:00 | never part of `NOTES.md` | - | - | What Chris said in the session that was not logged at the time (ring 4 restored, Do Not Disturb off, micro Merlin idea, decisions); the reorganisation itself; findings the rewrite agents made from decoded captures; 01:10 tidy-up: knowledge bank as tables (A-14), raw captures compressed to `.csv.zst` (A-15); 02:00 offline analyses, not bench work: flag-bit census (A-4b) and timing study (A-3, A-4), reports in `notes/analysis-2026-12-07/`; 03:00 offline sound analysis and synthesis (A-6, A-7), not bench work, nothing played aloud: ringer pitches and on/off keying, tone and DTMF dividers, `tools/synth_sounds.py`, `sounds/` |
| 15 | `2026-12-07b_evening_1830-1925_direction-decided_emulation-first.md` | 2026-12-07 19:25 | never part of `NOTES.md` | - | - | Not bench work. Chris decides the direction: the 410 emulation first with SIP for the outside lines, the SIP-phone project parked (D-22); audio switching opened as a decision (D-23); he wants the remaining measuring wrapped up soon |
| 16 | `2026-12-07c_evening_1955-_last-passive-session_meter-and-captures.md` | 2026-12-07 19:55 to 22:30 | never part of `NOTES.md` | - | - | Last passive bench session: unplugged-set resistances; supply voltage and current of three models by sense resistor (the Fluke's fuse is blown); two holds and the 5.234 s reminder beat; refusal ring D6 by microphone (take 16); lamp videos (codes 4, 6, D, then 6, F, 8, A); movement test of the tap; recordings that failed and why |
| 17 | `2026-12-08a_evening_2138-_music-on-hold-input_first-test.md` | 2026-12-08 21:38 on | never part of `NOTES.md` | - | - | Laptop headphone jack on the cartridge's music input: a test tone is heard by a held caller (by ear, once). Page output not testable with that cable. No recording. |
| 18 | `2026-12-09a_bench-v2_neon-checks.md` | 2026-12-09, on sagitta | never part of `NOTES.md` | - | - | Not bench work. The five outside checks of `BENCH-V2.md` by Gemini 4 Neon (High) through `agy` (priorities, goals and ladder, circuit, firmware, parts): a table of what was done with each finding, then the replies as received. Its datasheet figures are from its memory. |
| 19 | `2026-12-10a_bench-pcb-draft1_reviews.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Bench port board draft 1: the agent's and Gemini 4 Neon's reviews merged, what was done with each finding (draft 2), Neon's reply as received. |
| 20 | `2026-12-10b_bench-pcb-draft2_reviews.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. The same two reviews of draft 2: merged findings, the figures corrected in `BENCH-PCB.md`, Neon's reply as received. |
| 21 | `2026-12-10c_bench-pcb-draft3.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Draft 3: what was done with each draft 2 finding. Not reviewed. Then the pass for simple routing and its two corrections. |
| 22 | `2026-12-10d_bench-pcb-draft4.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Draft 4: the simplicity pass applied, six Pico pins moved (C12). Not reviewed. |
| 23 | `2026-12-10e_bench-pcb-draft4_reviews.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. The two reviews of draft 4: merged findings, Neon's reply as received. |
| 24 | `2026-12-10f_bench-pcb-draft5.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Draft 5: what was done with each draft 4 finding (one not fixed). Not reviewed. |
| 25 | `2026-12-10g_bench-pcb-draft5_reviews_draft6.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Neon's review of draft 5 (reply as received), what draft 6 did with it. |
| 26 | `2026-12-10h_bench-pcb-draft6_reviews_draft7.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Reviews of draft 6 (Neon: ready to order; agent: no must-fix) and the late agent report on draft 5; what draft 7 did with them. |
| 27 | `2026-12-10i_bench-pcb-draft7_reviews.md` | 2026-12-10, on sagitta | never part of `NOTES.md` | - | - | Not bench work. The two reviews of draft 7: Neon "order as it is", agent no must-fix and no should-fix; what is left for the owner. |
| 28 | `2026-12-11a_bench-pcb-ordered.md` | 2026-12-11, on sagitta | never part of `NOTES.md` | - | - | Not bench work. Board explained to the owner (the guide), Mouser parts list, merge to `main`, the owner's word that parts and boards are ordered; what is still to buy. |
| 13 | `planning_next-session_not-done-yet_as-of-2026-12-07.md` | written 2026-12-05, amended to 2026-12-06 02:00; frozen 2026-12-07 00:07 | L3546-3605 | N - 3505 | 100 | "Next session" list of 2026-12-05 with later todos (two emulators, scenario enumeration, functions not yet captured, list of sounds, deferred idea of driving the pair from the AD3) and "Not done yet". Mostly overtaken; kept as a snapshot. |

Old line order, for the proof in section 5: 1, 3, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13.

## 3. Every entry, in true time order

One row per heading of the old `NOTES.md` (all 157, the title line apart), plus one
row per dated bullet where the log had no headings yet. 189 rows; every one of the
165 capture ids in `captures/` on 2026-12-07 00:07 appears in at least one row.

- **When**: the true time. Where a capture exists it is the time of the file stamp, so it
  can differ from the time written in the heading; the flag column says so. Entries with
  no time in the heading are placed where they stand, with the bracket they fall into.
- **Old L**: line of the heading in the old `NOTES.md`.
- **Heading as written**: the heading text without the `#` marks, so that a search for
  it finds the entry. Rows marked "(bullet)" quote the leading words of a bullet.
- **Captures**: timestamp ids of the captures the entry discusses. Where two files of
  one take share a stamp or differ by a second, the flag column says which is which.
- **Flags**: "corrected by", "retracted", "corrected in place" point to where the later
  reading is. "File name describes the plan" means the label of the capture file says
  more than, or something other than, the capture holds. "Cites a file name that does
  not exist" gives the real id. "Out of order" means the entry does not stand where its
  time would put it in the file. "Cited by a shortened name" means a search for the full
  file name does not find the entry.

### 3.1 `2026-11-24`: 2026-11-24 to 2026-12-04: bench inventory and pin measurements (bullets)

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 11-24 | 5 | (section heading) `## Bench (per Chris, 2026-11-24)` | - | - |
| 11-24 | 6 | (bullet) "From eBay order emails ...": control unit, four sets, gateway | - | set models settled later (see file header) |
| 11-29 | 15 | (bullet) "Per Chris 2026-11-29: ... Feature Package 2" | - | - |
| 11-18 | 18 | (bullet) "Digilent Analog Discovery 3 ..." (delivered 2026-11-18) | - | older than the bullets around it |
| 11-29 | 20 | (bullet) "RJ45 breakout (per Chris 2026-11-29)" | - | - |
| 12-04 | 23 | (bullet) "Tap as built (per Chris 2026-12-04)" | - | - |
| 12-04 | 27 | (bullet) "MEASURED 2026-12-04 (Chris, multimeter, ohms)" | - | - |
| 12-04 | 44 | (bullet) "MEASURED 2026-12-04 (Chris, multimeter, DC volts ...)", with "PINOUT AS MEASURED" and the pin 3 caution | - | pair functions settled by `2026-12-06a` 01:31 to 02:17 |

### 3.2 `2026-12-04a`: 2026-12-04 and undated: AD3 hookup, reading notes, tools stub

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-04 | 361 | (bullet) "AD3 limits, VERIFIED 2026-12-04 ..." | - | in NOTES.md after the first-night captures |
| 12-04 | 368 | (bullet) "AD3 hookup (2026-12-04)" | - | data-pair hookup only |
| 12-04 | 371 | (bullet) "WaveForms 3.25.1 + Adept runtime 2.30.1 installed on lyra 2026-12-04" | - | - |
| undated | 379 | (section heading) "US 4,454,383 read in full (text + all 5 figures)", which goes on "corrections to handoff sec 2.1" | - | no date; documentation [D]; bench values in `2026-12-04b` |
| undated | 401 | System 25 Reference Manual, "ATL Line (ZTN79)" (p. 3-22, Fig. 3-11) | - | no date; documentation [D]; "-24 V" does not hold for this 410 (48 V, `2026-11-24`) |
| undated | 411 | Tools | - | stale: "not yet run on a real capture" (see file header) |

### 3.3 `2026-12-04b`: 2026-12-04 23:33 to 2026-12-05 01:01: first night (bullets)

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-04 23:33 | 61 | (bullet) "FIRST CAPTURE 2026-12-04 23:33" | `2026-12-04_jack10_no-set_idle-poll_30ms-div.png` (screenshot, no time in its name) | - |
| 12-04 23:39 | 68 | (bullet) "SECOND CAPTURE 2026-12-04 23:39" | `2026-12-04_jack10_no-set_one-poll_100us-div.png` (screenshot) | frame read by eye; confirmed at 23:49 |
| 12-04 23:44 | 83 | (bullet) "THIRD CAPTURE 2026-12-04 23:44" | `2026-12-04_jack10_set-attached_poll-and-reply_200us-div.png` (screenshot) | frames read by eye; confirmed at 23:49 |
| 12-04 | 95 | (bullet) "CHECK FIELD SOLVED (2026-12-04 ...)" | - | confirmed on real data at 23:49 |
| 12-04 | 106 | (bullet) "Per Chris 2026-12-04 ...: no analog (CO) lines are connected" | - | Line A connected from `2026-12-05b` 23:27 |
| 12-04 | 109 | (bullet) "Tools 2026-12-04" | - | - |
| 12-04 23:49 | 113 | (bullet) "FIRST SCRIPTED CAPTURE 2026-12-04 23:49" | `2026-12-04_234938` | recorded at 1 MS/s; "Not yet known" list settled later (see file header) |
| 12-04 23:52 | 133 | (sub-bullet) "23:52, after Chris pressed Line 2" | `2026-12-04_235254` | the press itself is not recorded |
| 12-04 23:53 | 139 | (sub-bullet) "23:53 BUTTON PRESSES" | `2026-12-04_235323` | "A new address 01 also appeared": no such word in the decoded file (checked 2026-12-07; last line is a cut-off burst) |
| 12-04 23:58 | 159 | (sub-bullet) "23:58 HANDSET + SPEAKERPHONE" | `2026-12-04_235829` | lamp 93 reading corrected by "BUTTON LAYOUT vs ADDRESSES"; file name omits the speakerphone part |
| 12-05 | 185 | (bullet) "MANUALS ADDED 2026-12-05" | - | no time |
| 12-05 | 190 | (bullet) "BUTTON LAYOUT vs ADDRESSES" | - | no time; inference, confirmed piece by piece later |
| 12-05 | 207 | (bullet) "SYSTEM RESET procedure" | - | no time; [D]. System Reset is not to be run again |
| 12-05 | 212 | (bullet) "ADMIN/NORMAL SWITCH on a 410 (2026-12-05)" | - | no time; confirmed on the unit at `2026-12-06d` 20:15, 20:17 |
| 12-05 00:23 | 223 | (bullet) "T/P SWITCH + ADMINISTER 2026-12-05 00:23" | `2026-12-05_002323` | "address 08 = 3" is alert code 83 (`2026-12-05b` 23:39) |
| 12-05 00:28 | 246 | (bullet) "SYSTEM RESET (*99) + POWER CYCLE 2026-12-05 00:28" | `2026-12-05_002832` | "address 0B value E" is alert code BE; start-up wait about 3 s here against 6.6 s at `2026-12-06d` 20:42 (both measured) |
| 12-05 00:33 | 269 | (bullet) "BUTTON SWEEP 2026-12-05 00:33" | `2026-12-05_003355` | file name describes the plan: the dial pad was not pressed; bottom-row guess corrected at 00:40 |
| 12-05 00:40 | 296 | (bullet) "BOTTOM ROW + DIAL PAD 2026-12-05 00:40" | `2026-12-05_004032` | - |
| 12-05 | 309 | (bullet) "2026-12-05: wrote `PROTOCOL.md`" | - | no time |
| 12-05 | 311 | (bullet) "RING COMMAND CANDIDATE (2026-12-05 ...)" | `2026-12-05_002323`, `2026-12-05_002832` | no time; re-reading of two earlier captures; confirmed by ear (planning file, item 3) |
| 12-05 00:49 | 318 | (bullet) "INTERCOM CALL FROM THE SECOND SET 2026-12-05 00:49" | `2026-12-05_004954` | - |
| 12-05 01:01 | 350 | (bullet) "LAMP VALUES 4, 6, D 2026-12-05 01:01" | `2026-12-05_010130` | - |

### 3.4 `2026-12-05a`: 2026-12-05 afternoon

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-05 13:35 | 415 | 2026-12-05 13:35 capture: classic 10-button on jack 10 (plug-in, buttons, T/P) | `2026-12-05_133529` | - |
| 12-05 13:41 | 444 | 2026-12-05 13:41 capture: BIS-10 on jack 10 (plug-in, buttons, T/P, unplug) | `2026-12-05_134154` | file name omits the unplug at 125.45 s; ten polls with bit 15 here against twelve at `2026-12-06c` 19:02 (both measured) |

### 3.5 `2026-12-05b`: 2026-12-05 night

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-05 22:22 | 461 | 2026-12-05 22:22 capture: tap moved to jack 11 (ordinary station), BIS-34D on the tap | `2026-12-05_222201` | file name describes the plan: the "top-buttons" step was skipped |
| 12-05 22:29 | 483 | 2026-12-05 22:29 capture: hold on Line A from 11 and from 10; all buttons at jack 11 | `2026-12-05_222909` | - |
| 12-05 22:36 | 503 | 2026-12-05 22:36 capture: classic 34-button (non-display) on jack 11 | `2026-12-05_223640` | - |
| 12-05 23:27 | 520 | 2026-12-05 23:27 capture: incoming call on Line A (rung from the PBX), BIS-34D on jack 11 | `2026-12-05_232746` | writes the ring as `08=F` (alert code 8F, see 23:39) |
| 12-05 23:32 | 535 | 2026-12-05 23:32 capture: incoming call, Transfer to 10, call comes back | `2026-12-05_233244` | file name describes the plan: not an unanswered return (station 10 took the line). "The figure repeats inside one command" corrected by `2026-12-06f` 22:40 (take 2) |
| 12-05 23:37 | 556 | 2026-12-05 23:37 capture: intercom calls 10 -> 11 from each Intercom button | `2026-12-05_233718` | own guess (the two Intercom buttons select ring or voice) retracted in the entry |
| 12-05 23:39 | 573 | 2026-12-05 23:39 capture: Voice Announcement Disable on station 11, ringing intercom call | `2026-12-05_233922` | file name describes the plan: the "restore" step is not in the capture. "05 unknown" settled by `2026-12-06a` 00:19, 00:24 |
| 12-05 23:47 | 590 | 2026-12-05 23:47 capture: Line A on Delayed Ring at station 11, incoming call | `2026-12-05_234746` | cites the file with a wildcard (`2347*`); file name says "unanswered", the call was answered at 35.1 s |
| 12-05 23:49 | 605 | 2026-12-05 23:49 capture: Line A on No Ring at station 11, incoming call | `2026-12-05_234909` | cites the file with a wildcard (`2349*`) |
| 12-05 23:53 | 620 | 2026-12-05 23:53 capture: personalized ring, Speaker x8 in program mode, station 11 | `2026-12-05_235336` | meaning of the ring-choice bits measured at `2026-12-06f` 23:02 and `2026-12-06g` 23:29 to 23:44 |
| 12-05 23:59 | 634 | 2026-12-05 23:59 capture: hold reminder, station 11 | `2026-12-05_235934` | timing corrected by `2026-12-06c` 18:33 (repeats every 62.8 s) and `2026-12-06f` 22:58. "restore-ring" of the file name was done before the recording. The decoded file ends in a cut-off burst printed `C 0001`, which is not an alert word |

### 3.6 `2026-12-06a`: 2026-12-06 night, 00:03 to 02:45

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 00:03 | 646 | 2026-12-06 00:03 capture: Line Request, then intercom call to an off-hook set | `2026-12-06_000351` | source of the announce beep [?] settled at 01:31 (audio on pins 7-8) |
| 12-06 00:07 | 665 | 2026-12-06 00:07 capture: Do Not Disturb attempt (wrong button pressed; my instruction was ambiguous) | `2026-12-06_000744` | file name describes the plan: wrong button pressed, Do Not Disturb never on |
| 12-06 00:11 | 680 | 2026-12-06 00:11 capture: Do Not Disturb programmed on button 67, incoming call | `2026-12-06_001108` | file name describes the plan: no "dnd-off" in the capture |
| 12-06 00:15 | 694 | 2026-12-06 00:15 capture: reprogram Privacy (*72), program Auto Dial 10 (*610), signal 10 | `2026-12-06_001556` | the signal itself is not on this tap (its target is station 10) |
| 12-06 00:19 | 720 | 2026-12-06 00:19 capture: Manual Signaling received at station 11 | `2026-12-06_001956` | file name describes the plan: the off-hook step is not in the capture |
| 12-06 00:24 | 737 | 2026-12-06 00:24 capture: Manual Signaling, short and long, on hook and off hook | `2026-12-06_002434` | back-reference to "address 01": no such word in `2026-12-04_235323` (checked 2026-12-07) |
| 12-06 00:26 | 751 | 2026-12-06 00:26 capture: transfer from 10 to 11, unanswered, returns to 10 | `2026-12-06_002638` | the 26 s return stays unexplained (`2026-12-06c` 17:23, 17:35) |
| 12-06 00:30 | 773 | 2026-12-06 00:30 capture: transfer from 11 to 10, unanswered, return ring at 11 | `2026-12-06_003027` | "16.9 s after the transferring set hung up" corrected by `2026-12-06c` 17:23 (the timer runs from the last digit) |
| 12-06 00:51 | 788 | 2026-12-06 00:51 capture: call waiting (two CO lines), station 11 | `2026-12-06_005158` | loudness of 8B measured at `2026-12-06f` 22:49 (take 3) |
| 12-06 00:56 | 807 | 2026-12-06 00:56 capture: conference of Lines A and B, then Drop | `2026-12-06_005634` | file name describes the plan: Line A was dropped first, not Line B |
| 12-06 01:00 | 822 | 2026-12-06 01:00 capture: station 10 bridges onto station 11's call; Privacy blocks it | `2026-12-06_010019` | - |
| 12-06 01:05 | 843 | 2026-12-06 01:05 capture: invalid intercom calls and idle fixed buttons, station 11 | `2026-12-06_010530` | - |
| 12-06 01:12 | 855 | 2026-12-06 01:12 capture: administration mode at jack 10 (tap moved back, BIS-34D) | `2026-12-06_011212` | file name describes the plan: the refusal ring was not triggered. `*21` did not take (`2026-12-06c` 17:35) |
| 12-06 01:15 | 875 | 2026-12-06 01:15 capture: administration refusal ring | `2026-12-06_011535` | - |
| 12-06 01:24 | 889 | 2026-12-06 01:24 capture: does the refusal ring follow the set's ring choice? (no) | `2026-12-06_012437` | "ring is now choice 5" corrected by `2026-12-06b` 14:38 |
| 12-06 01:31 | 908 | 2026-12-06 01:31 first audio captures: pins 7-8 at station 10 | `2026-12-06_013151`, `2026-12-06_013204`, `2026-12-06_013400`, `2026-12-06_013659`, `2026-12-06_013704`, `2026-12-06_013812`, `2026-12-06_014219` | "reply ... is not on pins 7-8" corrected by 01:44-01:55 and 01:50 (the Microphone button was off). `013704` (clipped) and `013812` (idle only) are failed takes, cited by shortened names |
| 12-06 01:44 | 951 | 2026-12-06 01:44-01:55 audio direction tests: not conclusive (my procedure) | `2026-12-06_014442`, clips `2026-12-06_013400`, `2026-12-06_014219`, `2026-12-06_014442` (`*_call-only_clip.wav`) | file name describes the plan: one call, not two ("I did it wrong"); file cited by a shortened name; the three clips were cut by hand |
| 12-06 01:50 | 969 | 2026-12-06 01:50 audio pairs identified (transcription tool added) | `2026-12-06_015038`, `2026-12-06_015344` | "pins 7-8 = speakerphone/announcement pair" narrowed by 01:57, 02:15, 02:17 |
| 12-06 01:57 | 993 | 2026-12-06 01:57 pins 7-8 during an outside call on the speakerphone: silent | `2026-12-06_015741` | file name describes the plan: the pair stayed silent for the whole 60 s |
| 12-06 02:00 | 1010 | 2026-12-06 02:00 pins 7-8: group page attempt (70 gave busy), voice announce instead | `2026-12-06_020015` | file name describes the plan: not a group page (70 gave busy) but a voice announce |
| 12-06 02:06 | 1023 | 2026-12-06 02:06 pins 7-8: real group page | `2026-12-06_020629` | "group 70 is now 10, 11, 13" corrected by `2026-12-06d` 19:55 |
| 12-06 02:09 | 1040 | 2026-12-06 02:09 pins 7-8: hands-free reply, one talker at a time and both at once | `2026-12-06_020905` | - |
| 12-06 02:12 | 1062 | 2026-12-06 02:12 pins 7-8: reply with the caller's handset unplugged (Chris's control) | `2026-12-06_021217` | - |
| 12-06 02:15 | 1077 | 2026-12-06 02:15 pins 4-5: outside call on the speakerphone, handset down | `2026-12-06_021515` | - |
| 12-06 02:17 | 1092 | 2026-12-06 02:17 pins 4-5: outside call with a silent far end, speakerphone and handset | `2026-12-06_021733` | - |
| 12-06 02:20 | 1113 | 2026-12-06 02:20 dialling out on Line A (first outgoing call captured) | `2026-12-06_022000` | [I] on who makes the DTMF: measured at `2026-12-06e` 21:25 to 22:09 |
| 12-06 02:23 | 1136 | 2026-12-06 02:23 Last Number Redial and Saved Number Redial (default buttons) | `2026-12-06_022302` | - |
| 12-06 02:26 | 1166 | 2026-12-06 02:26 Outside Auto Dial: programming (`*90` + number) and use | `2026-12-06_022613` | - |
| 12-06 02:29 | 1192 | 2026-12-06 02:29 Call Pickup, first attempt: my steps answered the call instead | `2026-12-06_022902` | cites a file name that does not exist (`..._022903_...`; real one: `2026-12-06_022902`). File name describes the plan: not a pickup, the call was answered |
| 12-06 02:30 | 1211 | 2026-12-06 02:30 Call Pickup, working (`#3` + 11) | `2026-12-06_023042` | cites a file name that does not exist (`..._023043_...`; real one: `2026-12-06_023042`) |
| 12-06 02:33 | 1231 | 2026-12-06 02:33 Send Message from the attendant set to station 11 | `2026-12-06_023311` | - |
| 12-06 02:35 | 1262 | 2026-12-06 02:35-02:37 Message Waiting seen from the receiving set (tap moved to jack 11) | `2026-12-06_023529`, `2026-12-06_023736` | `023529` is a 6 s tap check. In `023736` a display set is on the tap from 55.8 s, not the 10-button set of the file name |
| 12-06 02:42 | 1286 | 2026-12-06 02:42 Administration: call restriction of station 11 (last capture of the night) | `2026-12-06_024237` | - |
| 12-06 02:45 | 1309 | 2026-12-06 02:45 end of session: bench state left behind | - | bench-state list, void: group 70 corrected by `2026-12-06d` 19:55, ring choice by `2026-12-06b` 14:38, everything by the power-off rule (`2026-12-06d` 20:48) |

### 3.7 `2026-12-06b`: 2026-12-06 afternoon

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 (later) | 1326 | 2026-12-06 (later) second-hand data point: General Purpose Adapter on a Model 820 | - | no time in heading; second-hand report, not our bench; pins 7-8 hypothesis left unproven by `2026-12-06c` 17:00 |
| 12-06 (later) | 1345 | 2026-12-06 (later) "Other" jack: parked for later | - | no time in heading; nothing is to be plugged into "Other" before the map described here |
| 12-06 14:02 | 1361 | 2026-12-06 14:02 System Speed Dial: store `#60` = 101 in administration, then use it | `2026-12-06_140241` | bench state: a stored speed dial does not survive a power-off (`2026-12-06e`, 22:03 bullet of the 22:01 entry) |
| 12-06 14:08 | 1382 | 2026-12-06 14:08 Loudspeaker Paging (Intercom + 6), nothing on the paging terminals | `2026-12-06_140832` | - |
| 12-06 14:38 | 1401 | 2026-12-06 14:38 quick incoming call test (Chris's request) | `2026-12-06_143850` | closes the ring-choice item of the 02:45 list |
| 12-06 15:26 | 1410 | 2026-12-06 15:26 Administration: button-free line operation of station 11 (`*31`, `*32`, `*34`) | `2026-12-06_152611` | - |
| 12-06 15:32 | 1433 | 2026-12-06 15:32 button-free operation seen from the button-free set (tap on jack 11) | `2026-12-06_153158`, `2026-12-06_153237` | cites a file name that does not exist (`..._153232_...`; real one: `2026-12-06_153237`). `153158` is a 6 s tap check |
| 12-06 15:37 | 1461 | 2026-12-06 15:37 what the receiving set is told: voice announce, group page, signal beep | `2026-12-06_153709` | - |
| 12-06 15:39 | 1490 | 2026-12-06 15:39 a transfer seen from the receiving set | `2026-12-06_153912` | cites a file name that does not exist (`..._153913_...`; real one: `2026-12-06_153912`) |
| 12-06 15:42 | 1529 | 2026-12-06 15:42 dial codes on the 10-button set, partial (started late in the window) | `2026-12-06_154242` | out of order: stands after the 15:43 entry. File name describes the plan: only `#24` of the three codes is in the capture |
| 12-06 15:43 | 1509 | 2026-12-06 15:43 User's Guide found (research agent, at Chris's request) | - | out of order: stands before the 15:42 entry; documentation [D], partly an agent's reading |
| 12-06 15:48 | 1546 | 2026-12-06 15:48 personal speed dial attempt on the 10-button set: not completed | `2026-12-06_154814` | file name describes the plan: nothing was stored, none of the "use" steps happened |
| 12-06 15:50 | 1564 | 2026-12-06 15:50 10-button set: Personal Speed Dial, Saved Number by code, System Speed Dial | `2026-12-06_155053` | - |
| 12-06 16:01 | 1584 | 2026-12-06 16:01 an announced transfer seen from the receiving set: new alert code 93 | `2026-12-06_160151` | cites a file name that does not exist (`..._160152_...`; real one: `2026-12-06_160151`). "bit 2 = subdued" [I] measured at `2026-12-06f` 22:49 to 23:12 |
| 12-06 16:10 | 1608 | 2026-12-06 16:10 announced transfer, second run (alert 93 repeats) | `2026-12-06_161045` | - |
| 12-06 16:25 | 1624 | 2026-12-06 16:25 Auto Answer-Intercom (`*70`) on the 10-button set (no Hands-Free Unit) | `2026-12-06_162519` | - |
| 12-06 16:28 | 1647 | 2026-12-06 16:28 Call Pickup button (`*85`) on the 10-button set | `2026-12-06_162823` | cites a file name that does not exist (`..._162824_...`; real one: `2026-12-06_162823`) |
| 12-06 16:31 | 1674 | 2026-12-06 16:31 Automatic Line Selection order (`**` + line buttons) on the 10-button set | `2026-12-06_163143` | - |
| 12-06 16:40 | 1695 | 2026-12-06 16:40 scenario list written; end of the afternoon session | - | bench-state list, void (group 70: `2026-12-06d` 19:55; power-off rule: `2026-12-06d` 20:48) |

### 3.8 `2026-12-06c`: 2026-12-06 evening, 17:00 to 19:27

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 17:00 | 1721 | 2026-12-06 17:00 manual gap check by four agents (Chris's request) | - | the agents' reading of the manuals [D], not bench facts; holds a 17:10 note by Chris |
| 12-06 17:08 | 1780 | 2026-12-06 17:08 capture: Do Not Disturb at station 10 seen from station 11 (T3) | `2026-12-06_170827` | corrected in place at 17:30 (the "write to every address" is the lamp scan). First test call never showed [?] |
| 12-06 17:15 | 1810 | 2026-12-06 17:15 capture: transfer to a Do Not Disturb station, left alone until it returns (T3) | `2026-12-06_171555` | corrected in place at 17:30 (Do Not Disturb does not shorten the return). File name says "wait-90s"; the call returned after 12.5 s |
| 12-06 17:23 | 1827 | 2026-12-06 17:23 capture: one long run: DND toggle, plain transfer return, DND intercom, DND transfer return, DND off delivers | `2026-12-06_172359` | "count + 2 ring periods" [I] retracted at 17:35 |
| 12-06 17:35 | 1855 | 2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button) | `2026-12-06_173551`, `2026-12-06_173829`, `2026-12-06_173954`, `2026-12-06_174738` | four captures (17:35 to 17:47) under one heading, cited by shortened names |
| 12-06 18:05 | 1900 | 2026-12-06 18:05 capture: Automatic Hold Release (T1) | `2026-12-06_180552` | - |
| 12-06 18:09 | 1915 | 2026-12-06 18:09 capture: intercom call to a set that is on a call, Voice Announcement Disable on (T4) | `2026-12-06_180912` | which set heard the two beeps is left open [?] (see file header) |
| 12-06 18:15 | 1939 | 2026-12-06 18:15 capture: announced transfer to a set with Voice Announcement Disable (T5) | `2026-12-06_181526` | heading and file name wrong: a plain transfer, not an announced one (corrected in place at 19:20). T5 is done at 19:20 |
| 12-06 18:17 | 1962 | 2026-12-06 18:17 capture: Speaker pressed during a handset call (T8: Group Listening, Monitor-on-Hold) | `2026-12-06_181731` | - |
| 12-06 18:19 | 1980 | 2026-12-06 18:19 capture: Recall during an outside call (T7, first half) | `2026-12-06_181937` | - |
| 12-06 18:22 | 1996 | 2026-12-06 18:22 capture: group page answered by lifting the handset (T12) | `2026-12-06_182211` | - |
| 12-06 18:23 | 2011 | 2026-12-06 18:23 capture: hookswitch flicks during an outside call (T19, first part) | `2026-12-06_182348` | - |
| 12-06 18:26 | 2032 | 2026-12-06 18:26 capture: conference by adding a free line, conference on hold (T9, first part) | `2026-12-06_182657` | "hold, hang up, come back" not done here; done at 18:29 |
| 12-06 18:29 | 2054 | 2026-12-06 18:29 capture: Drop of a conference leg; conference held, handset hung up (T9, second part) | `2026-12-06_182924` | - |
| 12-06 18:33 | 2078 | 2026-12-06 18:33 capture: outside call held for 190 s, hold reminders counted (T10) | `2026-12-06_183326` | "about 59.85 s after the hang-up" [I] corrected by `2026-12-06f` 22:58 (take 4) |
| 12-06 18:51 | 2096 | 2026-12-06 18:51 capture: Automatic Line Selection with no lines (T13) | `2026-12-06_185139` | file name describes the plan: the idle "lift" step was skipped; rest of T13 at `2026-12-06d` 20:29 |
| 12-06 18:55 | 2116 | 2026-12-06 18:55 capture: outward-restricted station tries to dial out (T6, first part) | `2026-12-06_185503` | - |
| 12-06 18:57 | 2138 | 2026-12-06 18:57 capture: toll-restricted station dials `101` and `0` (T6, second part) | `2026-12-06_185757` | switch position settled at `2026-12-06d` 20:15 (Area Code) |
| 12-06 18:59 | 2159 | 2026-12-06 18:59 capture: toll restriction control: first digit 5 against first digit 1 | `2026-12-06_185941` | - |
| 12-06 19:02 | 2176 | 2026-12-06 19:02 capture: set plugged in with T/P at P, then with T/P at T (T18) | `2026-12-06_190225` | - |
| 12-06 19:05 | 2200 | 2026-12-06 19:05 capture: Line B removed from station 11; its button; a Line B call transferred in, held, retrieved with `#*` (T2, T17) | `2026-12-06_190557` | the transfer was a plain one (corrected in place at 19:20); marker on Line C explained at 19:23 |
| 12-06 19:17 | 2238 | 2026-12-06 19:17 capture: Line B back on station 11; plain transfer, then a proper announced transfer, both from line 10 | `2026-12-06_191715` | file name says "announced-transfer" only; the capture holds a plain and an announced transfer. Busy lamp 86 against 8A: open [?] |
| 12-06 19:20 | 2262 | 2026-12-06 19:20 capture: announced transfer (Transfer, Intercom, 11) to a set with Voice Announcement Disable (T5, done properly) | `2026-12-06_192057` | - |
| 12-06 19:23 | 2297 | 2026-12-06 19:23 capture: line selection after Line B was removed and restored; reprogrammed | `2026-12-06_192356`, `2026-12-06_192704` | out of order: stands after the 19:25 entry. File name describes the plan: the second marker check is not in the capture. `192704` (19:27) has no heading of its own |
| 12-06 19:25 | 2284 | 2026-12-06 19:25 todo from Chris: record the tones on the audio pairs | - | out of order: stands before the 19:23 entry; its guess is confirmed there |

### 3.9 `2026-12-06d`: 2026-12-06 evening, 19:35 to 20:48

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 19:35 | 2327 | 2026-12-06 19:35 bench change: third station | - | - |
| 12-06 19:48 | 2335 | 2026-12-06 19:48 capture: two transfers to one set at once (T20), three stations | `2026-12-06_194818` | - |
| 12-06 19:51 | 2362 | 2026-12-06 19:51 capture: a second intercom call to a set already on one (three stations): the second Intercom lamp (82) | `2026-12-06_195129` | own remark that lamp 82 had never been seen lit retracted in the entry |
| 12-06 19:55 | 2397 | 2026-12-06 19:55 capture: group page (70) from line 12 reaching line 11 while it is on an outside call | `2026-12-06_195524` | holds the 20:00 note that corrects "group 70 = 10, 11, 13"; why the earlier change was gone is shown by 20:42 and 20:48 (power-off) |
| 12-06 19:58 | 2423 | 2026-12-06 19:58 capture: check of paging group 70 = 10, 11, 12; page from line 12 to idle line 11 | `2026-12-06_195855` | - |
| 12-06 20:00 | 2435 | 2026-12-06 20:00 capture: every line busy, then off hook (T14) | `2026-12-06_200005` | - |
| 12-06 20:03 | 2457 | 2026-12-06 20:03 capture: Tone/Pulse switch on Pulse, then back on Tone (T21, first part) | `2026-12-06_200325` | - |
| 12-06 20:06 | 2489 | 2026-12-06 20:06 capture: toll-restricted station, switch moved to (what Chris took as) Area Code | `2026-12-06_200627` | out of order: stands after the 20:10 entry. Heading wrong: the switch was not moved (corrected by 20:15); it was at Area Code throughout, so the data stand |
| 12-06 20:10 | 2481 | 2026-12-06 20:10 control unit option switches, as found (Chris) | - | out of order: stands before the 20:06 entry. "has not been established" settled at 20:15 and 20:17 |
| 12-06 20:15 | 2508 | 2026-12-06 20:15 which option switch is which (Administration Manual p. 5 drawing), and a correction | - | - |
| 12-06 20:17 | 2530 | 2026-12-06 20:17 capture: toll-restricted station with switch 6 DOWN (Toll Prefix): the control | `2026-12-06_201757` | - |
| 12-06 20:29 | 2564 | 2026-12-06 20:29 capture: no lines in the selection, off hook with Intercom selected (T13, rest) | `2026-12-06_202901` | - |
| 12-06 20:32 | 2584 | 2026-12-06 20:32 bench change: tap moved to line 10; control unit power-cycled | `2026-12-06_203146`, `2026-12-06_203320` | `203146` is empty (control unit off, no polls); both cited by shortened names |
| 12-06 20:34 | 2595 | 2026-12-06 20:34 capture: administration entered by `#01`; station selected by dialling; group 70 read back | `2026-12-06_203434` | file name describes the plan: "fourth-member-13-refused" did not happen |
| 12-06 20:39 | 2617 | 2026-12-06 20:39 capture: group 70 changed to 10, 11, 12 and read back; fourth member refused (T15, part) | `2026-12-06_203952` | - |
| 12-06 20:42 | 2639 | 2026-12-06 20:42 capture: power cycle, then group 70 read back: the change is gone | `2026-12-06_204241` | 6.6 s start-up wait here against about 3 s at `2026-12-04b` 00:28 (both measured) |
| 12-06 20:48 | 2662 | 2026-12-06 20:48 capture: three settings set, power cycle, read back: all three gone | `2026-12-06_204825` | file name says "restrict-11-toll"; the restriction set was outward. States the rule that bench-state lists are void after a power-off |

### 3.10 `2026-12-06e`: 2026-12-06 evening, 20:55 to 22:14

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 20:55 | 2705 | 2026-12-06 20:55 display question: census of control addresses sent to the BIS-34D | - | analysis of 58 existing capture files, no new capture. Stands before the 20:57 entry |
| 12-06 20:57 | 2743 | 2026-12-06 20:57 capture: T22 first attempt, not as scripted [M] | `2026-12-06_205741` | out of order: stands after the 21:00 entry and the display research. File name describes the plan: not as scripted, no T22 result; cited by a shortened name |
| 12-06 21:00 | 2715 | 2026-12-06 21:00 BIS-34D display: what Chris sees [M, Chris's observation] | - | out of order: stands before the 20:57 entry |
| 12-06 (21:00 to 21:13) | 2723 | 2026-12-06 display research (agent report; documentation, not bench facts) | - | no time in heading; stands between the 21:00 and 20:57 entries; agent report, documentation, not bench facts |
| 12-06 21:02 | 2756 | 2026-12-06 21:02 capture: T22a System Speed Dial #60 stored in administration [M] | `2026-12-06_210216` | whether the number was stored: yes (21:11) |
| 12-06 21:04 | 2766 | 2026-12-06 21:04 capture: T22b button programming on the BIS-34D, all silent [M] | `2026-12-06_210404` | file name describes the plan: `#60` was not dialled for button 5D; cited by a shortened name |
| 12-06 21:06 | 2778 | 2026-12-06 21:06 capture: T22c using the programmed buttons [M] | `2026-12-06_210659` | cited by a shortened name; holds a 21:10 note by Chris |
| 12-06 21:11 | 2802 | 2026-12-06 21:11 capture: T22d `#60` by dial pad works; `*95` button does not [M] | `2026-12-06_211107` | cited by a shortened name. File name "pressed-twice": two fresh starts, not a press while stopped (that is tested in `2026-12-06g`, takes 13 to 15) |
| 12-06 21:13 | 2814 | 2026-12-06 21:13 capture: BIS-34D clock buttons are not reported [M] | `2026-12-06_211336` | - |
| 12-06 21:15 | 2823 | 2026-12-06 21:15 capture: T19 short off-hook flicks on ringing and held calls [M] | `2026-12-06_211530` | cited by a shortened name |
| 12-06 21:21 | 2844 | 2026-12-06 21:21 capture: T7 Recall with a second set bridged on the line [M] | `2026-12-06_212132` | - |
| 12-06 21:25 | 2857 | 2026-12-06 21:25 audio capture: dial tones and a DTMF digit on pins 4-5 [M] | `2026-12-06_212551` | cited by a shortened name |
| 12-06 21:28 | 2875 | 2026-12-06 21:28 audio capture: what an intercom caller hears, pins 4-5 [M] | `2026-12-06_212819` | - |
| 12-06 21:36 | 2890 | 2026-12-06 21:32 audio capture: intercom ringing tone as the caller hears it [M] | `2026-12-06_213658` | heading says 21:32, file stamp is 21:36:58. File name describes the plan: the DTMF taps were not done |
| 12-06 21:38 | 2901 | 2026-12-06 21:34 audio capture: ringing tone again, and three short DTMF taps [M] | `2026-12-06_213847` | heading says 21:34, file stamp is 21:38:47. "fixed minimum of about 75-80 ms" [I] corrected by 22:04. Holds a correction in place (Chris) |
| 12-06 21:40 | 2917 | 2026-12-06 21:40 Chris: why programming is lost at power-off | - | Chris's statement and design decision; battery not inspected |
| 12-06 22:01 | 2925 | 2026-12-06 22:01 audio capture: all twelve DTMF keys on dead line C [M] | `2026-12-06_220146`, `2026-12-06_220330` | file name describes the plan: the `#60` part was not reached. Warm-up caveat settled by 22:09. The 22:03 bullet at its end is a failed take (`220330`) |
| 12-06 22:04 | 2966 | 2026-12-06 22:04 audio capture: speed-dialled digits are short [M] | `2026-12-06_220441` | file name describes the plan: neither 5 was on a live line A. Retracts the 80 ms minimum of 21:34 |
| 12-06 22:09 | 2984 | 2026-12-06 22:09 audio capture: same DTMF key on line A and on line C, one recording [M] | `2026-12-06_220903` | ends with the 22:14 bullet: first microphone recording silent, file deleted |

### 3.11 `2026-12-06f`: 2026-12-06 night, 22:16 to 23:20 (microphone takes 1 to 8)

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 22:16 | 3002 | 2026-12-06 22:16 microphone: outside-call ring of the BIS-34D, laptop mic (rough) [M] | `2026-12-06_221602` | cites the file as `2216xx`. Clipped: levels and harmonics not usable |
| 12-06 22:23 | 3014 | 2026-12-06 22:23 microphone: BIS-34D ring, key click, program reminder (laptop mic) [M] | `2026-12-06_222345`, `2026-12-06_222242` | `222242` is the superseded take before the redo. "mechanical key, not an electronic chirp" corrected by 23:02 (take 5) |
| 12-06 22:27 | 3037 | 2026-12-06 22:27 microphone: BIS-10 on line 12 alone, right next to the laptop [M] | `2026-12-06_222723` | file name says reminder x2; three are in the file |
| 12-06 22:30 | 3051 | 2026-12-06 22:31 microphone: intercom ring and transfer ring at the BIS-10 [M] | `2026-12-06_223016` | heading says 22:31, file stamp is 22:30:16 |
| 12-06 22:33 | 3068 | 2026-12-06 22:33 take 1: microphone + audio pair 4-5 together, sounds made by line 10 [M] | `2026-12-06_223345` | microphone file and pins 4-5 file share the stamp; the microphone file is cited as `2233xx` |
| 12-06 22:37 | 3087 | 2026-12-06 22:37 sync take: caller's ringing tone (pins 4-5 of line 10) against the ring at line 12 (mic) [M] | `2026-12-06_223735`, `2026-12-06_223736` | cited as `2237xx` and by a shortened name; microphone `223735`, pins 4-5 `223736` |
| 12-06 22:40 | 3104 | 2026-12-06 22:40 take 2: microphone + data pair together, sounds made by line 10 [M] | `2026-12-06_224021` | microphone file and data file share the stamp. "0 means plain tone" [I] corrected by 23:02 (take 5) |
| 12-06 22:49 | 3135 | 2026-12-06 22:49 take 3: signal beep, call waiting, hold reminder off hook; mic + data pair [M] | `2026-12-06_224934`, `2026-12-06_224935` | microphone `224934`, data `224935`. File name "hold-reminder": the handset was never on hook, so it is the off-hook form (code 92) |
| 12-06 22:57 | 3163 | 2026-12-06 22:58 take 4: hold reminder with the handset down (96); mic + data pair [M] | `2026-12-06_225745` | heading says 22:58. Cites a file name that does not exist (`2026-12-06_2258xx_...`; real one: `2026-12-06_225745`, microphone and data share the stamp) |
| 12-06 23:02 | 3207 | 2026-12-06 23:02 take 5: all eight personalized rings (program reminder sweep); mic + data pair [M] | `2026-12-06_230207`, `2026-12-06_230208` | out of order: stands after take 6. Microphone `230207`, data `230208`. Analysed by a subagent; scratch scripts not kept |
| 12-06 23:04 | 3181 | 2026-12-06 23:05 take 6: subdued intercom beep (0A) and announced-transfer ring (93); mic + data pair [M] | `2026-12-06_230454` | out of order: stands before take 5. Heading says 23:05, file stamp is 23:04:54. "no Hold marker was pressed": the data file has key 63 at 1.200 to 1.350 s (checked 2026-12-07) |
| 12-06 23:09 | 3252 | 2026-12-06 23:12 take 7: signal beep on hook (05) and off hook (01), announce beep by mic; mic + data pair [M] | `2026-12-06_230946` | heading says 23:12, file stamp is 23:09:46; files cited by shortened names |
| 12-06 23:14 | 3270 | 2026-12-06 23:18 take 8: announce beep with the speakerphone volume turned up; mic + data pair [M] | `2026-12-06_231452`, `2026-12-06_231453` | heading says 23:18, file stamps are 23:14:52 (microphone) and 23:14:53 (data). Ends with a 23:20 note by Chris. The data file ends in program mode from 34.2 s, not mentioned in the entry |

### 3.12 `2026-12-06g`: 2026-12-06 23:29 to 2026-12-07 00:04 (takes 9 to 15, hardware evaluations)

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-06 23:29 | 3290 | 2026-12-06 23:29 take 9: outside ring with personalized ring 1 (mic only) [M] | `2026-12-06_232905` | file name says "with-data-pair": there is no data file (AD3 not connected). Reading [I] confirmed at 23:33 |
| 12-06 (23:29 to 23:33) | 3312 | 2026-12-06 ESP32-C3-DevKitM-1 v1.0 evaluation (research agent; documentation, not bench facts) | - | no time in heading; research agent, documentation, not bench facts |
| 12-06 23:33 | 3340 | 2026-12-06 23:33 take 9b: outside ring in ring 1, mic + data pair: confirmed on the wire [M] | `2026-12-06_233356` | microphone file and data file share the stamp |
| 12-06 (23:33 to 23:43) | 3356 | 2026-12-06 hardware options for the emulators (research agent follow-up; documentation, not bench facts) | - | no time in heading; research agent, documentation, not bench facts |
| 12-06 23:43 | 3384 | 2026-12-06 23:43 / 23:44 takes 10 and 10b: transfer ring in ring 1, mic + data pair [M] | `2026-12-06_234331`, `2026-12-06_234457` | two takes under one heading; the microphone file of take 10 (`234331`) is silent (muted) |
| 12-06 23:48 | 3407 | 2026-12-06 23:48 take 11: DTMF key 5 on lines A, B, C, D in one recording (pins 4-5) [M / M1] | `2026-12-06_234806` | the file also holds the error tone of the next entry |
| 12-06 23:48 | 3433 | 2026-12-06 23:48 (same take 11) new tone: intercom error tone, two tones alternating [M1] | `2026-12-06_234806` | same recording as the entry before; one recording, no data pair [M1] |
| 12-06 23:52 | 3453 | 2026-12-06 23:52 take 12: intercom call to a Do Not Disturb set, busy tone (pins 4-5) [M1] | `2026-12-06_235254` | file name "with-dnd-on" holds for the second call only. "22:0x tone captures" should read 21:28 (`2026-12-06_212819`) |
| 12-06 23:56 | 3470 | 2026-12-06 23:56 take 13: Outside Auto Dial with pause and stop, second press (pins 4-5) [M1] | `2026-12-06_235655` | open question on the second press answered by take 15 (00:04); why the line was released stays open |
| 12-07 00:00 | 3503 | 2026-12-07 00:00 take 14: programming the pause/stop Auto Dial, then one press (data pair) [M] | `2026-12-07_000014` | file name describes the plan: no press after Stop is in the capture. The [?] on 93=1: see file header |
| 12-07 00:04 | 3525 | 2026-12-07 00:04 take 15: second press after Stop sends the rest; call completes (pins 4-5) [M1] | `2026-12-07_000407` | - |

### 3.13 `planning`: Planning sections (not a session)

| When | Old L | Heading as written | Captures | Flags |
|---|---|---|---|---|
| 12-05, amended to 12-06 02:00 | 3546 | Next session (agreed with Chris 2026-12-05) | - | stale as a whole (see file header); items 4 and 6 are done |
| undated | 3601 | Not done yet | - | stale: pinout verification, first capture and check-field solve are done |

One file in `captures/` is named nowhere in the log: `myworkspace.dwf3work` (a WaveForms
workspace file). The three hand-cut `*_call-only_clip.wav` files are mentioned only by
that pattern (`2026-12-06a` 01:44-01:55). Recordings that the log says
were started and discarded, so that no file exists: the cancelled first attempts noted in
the 01:00, 01:12, 02:42 and 15:26 entries of 2026-12-06, a take "killed unwritten" in the
01:31 entry, the silent microphone recording of 22:14, and the first start of take 4 at
22:57.

## 4. Topic finder

Entries are given as file prefix and heading time. Within one cell a prefix holds for
the times that follow it. For `2026-12-04b` the time or name is that of the bullet. This
finder points into the log only; for the settled facts go to the reference documents.

### 4.1 The link: electrical, frames, start-up

| Topic | Entries |
|---|---|
| Pinout, the four pairs, DC measurements, pin 3 caution | `2026-11-24` (both "MEASURED" bullets) |
| Line levels, bit time, line code (by scope) | `2026-12-04b` 23:33, 23:39, 23:44 |
| Patent values for timing, transmitter, receiver; System 25 ATL port | `2026-12-04a` |
| CRC (check field) | `2026-12-04b` "CHECK FIELD SOLVED", 23:49 (confirmed on 240 frames) |
| Poll period, filler word, phase bit 12, lamp scan and its order | `2026-12-04b` 23:49; `2026-12-06c` 17:08 (scan mistaken for an event, corrected) |
| Start-up after power-on | `2026-12-04b` 00:28 (set attached); `2026-12-05a` 13:35 (no set: `0000`, `1000`, `9000` x12); `2026-12-05b` 22:22; `2026-12-06d` 20:42, 20:48 |
| Attach sequence (set plugged in) | `2026-12-05a` 13:35, 13:41; `2026-12-05b` 22:22, 22:36; `2026-12-06c` 19:02 (plugged in at P and at T) |
| Set unplugged, polls with bit 15 | `2026-12-05a` 13:41; `2026-12-06c` 19:02 |
| Idle status per set model (`0043`, `0042`) | `2026-12-04b` 23:49; `2026-12-05a` 13:35, 13:41; `2026-12-05b` 22:36 |
| Status bits: off hook (bit 8), T/P at P (bit 10), T/P at T (bit 11) | `2026-12-04b` 23:58, 00:23, 00:28; `2026-12-05a` 13:35; `2026-12-06c` 19:02; `2026-12-06b` 16:31 (overshoot to T) |
| Key codes: line and feature buttons, fixed buttons, dial pad | `2026-12-04b` 23:53, 00:33, 00:40; `2026-12-05a` 13:35; `2026-12-06b` 16:28 (dial pad complete) |
| Buttons that are not reported (HFAI, Microphone, clock buttons) | `2026-12-04b` 00:40; `2026-12-05a` 13:41; `2026-12-06e` 21:13 |
| Lamp addresses and button layout | `2026-12-04b` "BUTTON LAYOUT vs ADDRESSES", 00:33; `2026-12-06a` 00:11, 00:15 (9C, 9B), 01:24 (95-9C), 02:35-02:37 (8F Message); `2026-12-06b` 16:25 (88); `2026-12-06d` 19:51 (82) |
| Lamp values 1, 2, 3 | `2026-12-04b` 23:49, 23:58 |
| Lamp values 4, 6, D | `2026-12-04b` 00:23, 01:01; `2026-12-05b` 23:47, 23:49; `2026-12-06c` 19:23 |
| Lamp value 8 | `2026-12-04b` 00:33, 00:49; `2026-12-05b` 22:29 (held here) |
| Lamp values 5 and 7 (hold) | `2026-12-05b` 22:22, 22:29 |
| Lamp value A | `2026-12-06a` 00:56; `2026-12-06e` 21:15 |
| Lamp value F (bridged) | `2026-12-06a` 01:00; `2026-12-06e` 21:21 |
| Auto Dial lamp showing busy and message (1, 2, 3, 8) | `2026-12-04b` 00:49; `2026-12-06a` 02:33; `2026-12-06e` 21:21 |
| Address 18 (speaker control) values 5, 4, 1, 3 | `2026-12-04b` 23:58, 00:49; `2026-12-06a` 02:26; `2026-12-06b` 15:37; `2026-12-06c` 18:17 |
| Addresses 80 / 90 / A0, 19, 00; census of all addresses ever sent | `2026-12-04b` 00:23; `2026-12-05a` 13:35; `2026-12-06e` 20:55 |
| Corrupt polls, stray bursts, undecodable frames | `2026-12-06a` 02:23; `2026-12-06b` 14:08; `2026-12-06c` 17:35 (run 3), 18:33; `2026-12-06d` 19:48, 20:29, 20:39; `2026-12-06e` 21:21; `2026-12-06g` 23:43 |

### 4.2 Alert codes (what the control unit sends) and their sounds

| Topic | Entries |
|---|---|
| Alert-code model: ring choice (top 3 bits) and type (low 5 bits) | `2026-12-05b` 23:39, 23:53 |
| Bit 2 of the type: full against subdued | `2026-12-06b` 16:01, 16:10; `2026-12-06c` 18:09; measured: `2026-12-06f` 22:49, 22:58, 23:05 (take 6), 23:12 |
| Structure of the ring sound (slots, halves, what type and ring choice select) | `2026-12-06f` 22:40, 23:02; `2026-12-06g` 23:29, 23:33, 23:43 |
| 8F outside ring (2F in ring 1) | `2026-12-05b` 23:27; `2026-12-06b` 14:38; sound: `2026-12-06f` 22:16, 22:23, 22:27, 22:40; `2026-12-06g` 23:29, 23:33 |
| 97 transfer ring (37 in ring 1) | `2026-12-05b` 23:32; `2026-12-06a` 00:26, 00:30; `2026-12-06b` 15:39; sound: `2026-12-06f` 22:31, 22:33, 22:40; `2026-12-06g` 23:43 |
| 93 ring of an announced transfer | `2026-12-06b` 16:01, 16:10; `2026-12-06c` 19:17; sound: `2026-12-06f` 23:05 (take 6) |
| 83 program reminder (and A3, C3, E3, 03, 23, 43, 63) | `2026-12-04b` 00:23, "RING COMMAND CANDIDATE", 01:01; `2026-12-05b` 23:53; sound: `2026-12-06f` 22:23, 22:27, 22:40, 23:02 |
| 0E intercom ring | `2026-12-05b` 23:39; `2026-12-06c` 19:20; sound: `2026-12-06f` 22:31, 22:33, 22:40 |
| 0A subdued intercom beep | `2026-12-06c` 18:09; `2026-12-06d` 19:51; sound: `2026-12-06f` 23:05 (take 6) |
| 05 and 01 signal beep (Manual Signaling) | `2026-12-04b` 00:33; `2026-12-06a` 00:19, 00:24, 02:35-02:37; `2026-12-06b` 15:37; sound: `2026-12-06f` 22:49, 23:12 |
| 8B call waiting | `2026-12-06a` 00:51, 00:56; sound: `2026-12-06f` 22:49 |
| 96 and 92 hold reminder; 96 for Line Request and after Transfer Return off | `2026-12-05b` 23:59; `2026-12-06a` 00:03; `2026-12-06c` 17:35 (run 4), 18:33; `2026-12-06f` 22:49 (92), 22:58 (96) |
| BE two-beep confirmation | `2026-12-04b` 00:28 |
| D6 refusal ring in administration | `2026-12-06a` 01:15, 01:24 |
| Personalized ring (ring choice), all eight | `2026-12-05b` 23:53; `2026-12-06a` 01:24; `2026-12-06b` 14:38; `2026-12-06f` 23:02; `2026-12-06g` 23:29 to 23:44 |
| List of documented set sounds (`ALERT-SOUNDS.md`) started | `2026-12-05b` 23:49 (last bullet) |

### 4.3 The manual gap list T1 to T24

The list was made at `2026-12-06c` 17:00 and is kept in `SCENARIOS.md`.

| Item | Entries |
|---|---|
| T1 Automatic Hold Release | `2026-12-06c` 18:05 (also 18:29) |
| T2 transfer on a line the target has no button for; `#*` | `2026-12-06c` 19:05 |
| T3 Do Not Disturb seen from another set | `2026-12-06c` 17:08, 17:15, 17:23 |
| T4 intercom call to an off-hook set with announce disabled | `2026-12-06c` 18:09; also `2026-12-06d` 19:51, `2026-12-06f` 23:05 |
| T5 announced transfer to a set with announce disabled | `2026-12-06c` 18:15 (failed: plain transfer), 19:17 (control), 19:20 (done) |
| T6 restricted station dials out | `2026-12-06c` 18:55, 18:57, 18:59; `2026-12-06d` 20:06, 20:15, 20:17 |
| T7 Recall during a call | `2026-12-06c` 18:19; `2026-12-06e` 21:21 |
| T8 Speaker pressed during a handset call | `2026-12-06c` 18:17 |
| T9 conference variants | `2026-12-06c` 18:26, 18:29 |
| T10 hold for more than three minutes | `2026-12-06c` 18:33; also `2026-12-06f` 22:49, 22:58 |
| T11 Transfer Return counts | `2026-12-06c` 17:35 (four runs); background 17:23 |
| T12 group page answered by lifting the handset | `2026-12-06c` 18:22 |
| T13 line selection with no lines | `2026-12-06c` 18:51; `2026-12-06d` 20:29 |
| T14 all lines busy, then off hook | `2026-12-06d` 20:00 |
| T15 refusals in administration | `2026-12-06d` 20:39 (also 20:42) |
| T16 administration by `#01` | `2026-12-06d` 20:34 |
| T17 line removed from a station | `2026-12-06c` 19:05, 19:23, 19:25 |
| T18 set plugged in with T/P at P or at T | `2026-12-06c` 19:02 |
| T19 hookswitch flicks | `2026-12-06c` 18:23; `2026-12-06e` 21:15 |
| T20 two transfers to one set at once | `2026-12-06d` 19:48 |
| T21 Tone/Pulse switch | `2026-12-06d` 20:03 |
| T22 Loudspeaker Page button, System Speed Dial button, long number, pause and stop | `2026-12-06e` 20:57 (failed), 21:02, 21:04, 21:06, 21:11; `2026-12-06g` 23:56, 00:00, 00:04 |
| T23 control unit without the cartridge; T24 brief power cut with the classic set | not done; no entry |

### 4.4 Calls and features

| Topic | Entries |
|---|---|
| Incoming outside call: ring, answer | `2026-12-05b` 23:27; `2026-12-06b` 14:38 |
| Outgoing call, dialling; pulse dialling | `2026-12-06a` 02:20; `2026-12-06d` 20:03 |
| Hold and retrieve | `2026-12-05b` 22:22, 22:29, 23:27 |
| Hold reminder | see 96 / 92 in 4.2 |
| Automatic Hold Release | `2026-12-06c` 18:05, 18:29 |
| Transfer | `2026-12-05b` 23:32; `2026-12-06a` 00:26, 00:30; `2026-12-06b` 15:39; `2026-12-06c` 19:05 |
| Transfer return and its count | `2026-12-06a` 00:26, 00:30, 01:12; `2026-12-06c` 17:15, 17:23, 17:35; `2026-12-06d` 19:48 |
| Announced transfer | `2026-12-06b` 16:01, 16:10; `2026-12-06c` 18:15 (not one), 19:17, 19:20; `2026-12-06f` 23:05 (take 6) |
| Two transfers at once | `2026-12-06d` 19:48 |
| Conference and Drop | `2026-12-06a` 00:56; `2026-12-06c` 18:26, 18:29 |
| Second call while off hook (call waiting) | `2026-12-06a` 00:51, 00:56; `2026-12-06f` 22:49 |
| Bridging onto a call; Privacy | `2026-12-06a` 01:00; `2026-12-06e` 21:21 |
| Line Request | `2026-12-06a` 00:03 |
| Line ring options: Ring, Delayed Ring, No Ring | `2026-12-04b` 01:01; `2026-12-05b` 23:47, 23:49; `2026-12-06a` 00:07; `2026-12-06c` 19:23 |
| Intercom call with voice announce | `2026-12-04b` 00:49; `2026-12-05b` 22:22, 23:37; `2026-12-06a` 00:03, 00:19; `2026-12-06b` 15:37 |
| Intercom: second call to a busy set, invalid numbers, dialling with Intercom selected | `2026-12-06d` 19:51; `2026-12-06a` 01:05; `2026-12-06d` 20:29; `2026-12-06g` 23:48 (error tone) |
| Voice Announcement Disable | `2026-12-05b` 23:37, 23:39; `2026-12-06c` 18:09, 19:20, 19:23 |
| Group page | `2026-12-06a` 02:00, 02:06; `2026-12-06b` 15:37; `2026-12-06c` 18:22; `2026-12-06d` 19:55, 19:58 |
| Loudspeaker Page | `2026-12-06b` 14:08; `2026-12-06e` 21:04, 21:06 |
| Manual Signaling | `2026-12-06a` 00:15, 00:19, 00:24 |
| Do Not Disturb | `2026-12-06a` 00:07, 00:11, 00:15; `2026-12-06c` 17:08, 17:15, 17:23; `2026-12-06g` 23:52 |
| Call Pickup (`#3`, `*85` button) | `2026-12-06a` 02:29, 02:30; `2026-12-06b` 16:28 |
| Send Message, Message Waiting | `2026-12-06a` 02:33, 02:35-02:37; `2026-12-06e` 20:57, 21:02, 21:21 |
| Last Number and Saved Number redial | `2026-12-06a` 02:23; `2026-12-06b` 15:42, 15:50 |
| Outside Auto Dial | `2026-12-06a` 02:26 |
| Outside Auto Dial with pause and stop | `2026-12-06e` 21:04, 21:06, 21:11; `2026-12-06g` 23:56, 00:00, 00:04 |
| System Speed Dial (`#60`) | `2026-12-06b` 14:02, 15:50; `2026-12-06e` 20:57, 21:02, 21:06, 21:11, 22:01 (22:03 bullet), 22:04 |
| Personal Speed Dial | `2026-12-06b` 15:43, 15:48, 15:50 |
| Auto Answer-Intercom | `2026-12-06b` 16:25, 16:28 |
| Automatic Line Selection | `2026-12-06b` 15:37, 16:31; `2026-12-06c` 18:51, 19:05, 19:23, 19:25; `2026-12-06d` 20:00, 20:29 |
| Button-free operation | `2026-12-06b` 15:26, 15:32 |
| Recall | `2026-12-06c` 18:19; `2026-12-06e` 21:21 |
| Hookswitch flicks | `2026-12-06c` 18:23; `2026-12-06e` 21:15 |
| Speakerphone; Speaker during a handset call | `2026-12-04b` 23:58; `2026-12-06a` 01:57, 02:15, 02:17, 02:26; `2026-12-06c` 18:17 |
| Program mode (T/P at P) | `2026-12-04b` 00:23, 01:01; `2026-12-06b` 15:48, 16:28; `2026-12-06c` 19:02 |
| Self-test at T | `2026-12-05a` 13:35; `2026-12-06c` 19:02 |
| BIS-34D display | `2026-12-05b` 23:32 (last bullets); `2026-12-06e` 20:55, 21:00, "display research", 21:13 |

### 4.5 Administration, switches, memory

| Topic | Entries |
|---|---|
| Entering administration (Administer, `#01`); when Administer is ignored | `2026-12-04b` 00:23, 00:28; `2026-12-06a` 01:12; `2026-12-06d` 20:34, 20:39, 20:48 |
| System Reset `*99` (not to be run again) | `2026-12-04b` "SYSTEM RESET procedure", 00:28 |
| Admin / Normal switch, the row of option switches | `2026-12-04b` "ADMIN/NORMAL SWITCH"; `2026-12-06d` 20:03 (last bullet), 20:10, 20:15, 20:17 |
| Toll Prefix / Area Code switch and the toll-restriction rule | `2026-12-06c` 18:57, 18:59; `2026-12-06d` 20:06, 20:15, 20:17 |
| Call restriction of a station | `2026-12-06a` 02:42; `2026-12-06c` 18:55, 18:57, 18:59; `2026-12-06d` 20:48 |
| Line assignment (add, remove) | `2026-12-06a` 01:12, 01:15, 01:24; `2026-12-06c` 19:05, 19:23 |
| Refusals: refusal ring, silent refusal | `2026-12-06a` 01:15, 01:24; `2026-12-06d` 20:39, 20:42 |
| Transfer Return count (`*2n`) | `2026-12-06a` 01:12; `2026-12-06c` 17:35 |
| Paging groups (`*70`) | `2026-12-06a` 02:06; `2026-12-06d` 19:55, 20:34, 20:39, 20:42 |
| Programming buttons (`*71`, `*72`, `*6nn`, `*70`, `*85`, `*90`, `*66`, `*95`) | `2026-12-06a` 00:07, 00:11, 00:15, 02:26; `2026-12-06b` 16:25, 16:28; `2026-12-06e` 21:04, 21:06 |
| Programming lost at power-off; cause; design decision | `2026-12-06d` 20:32, 20:34, 20:42, 20:48; `2026-12-06e` 21:40, 22:01 |

### 4.6 Audio pairs, tones, DTMF, microphone

| Topic | Entries |
|---|---|
| Which audio pair carries what; levels on pins 4-5 and 7-8 | `2026-12-06a` 01:31, 01:44-01:55, 01:50, 01:57, 02:00, 02:06, 02:09, 02:12, 02:15, 02:17; `2026-12-06f` 22:33 (rings are never on pins 4-5), 23:18 (23:20 note: two sound outputs) |
| Outside dial tone, intercom dial tone | `2026-12-06e` 21:25 |
| Announce beep (651 Hz) | `2026-12-06a` 01:31, 02:00 (pins 7-8); `2026-12-06e` 21:28 (caller's pins 4-5); `2026-12-06f` 23:12, 23:18 (microphone); `2026-12-06g` 23:52 |
| Busy tone (488 Hz) | `2026-12-06e` 21:28; `2026-12-06g` 23:52 |
| Intercom ringing tone as the caller hears it (434 Hz) | `2026-12-06e` 21:32, 21:34; `2026-12-06f` 22:37 |
| Intercom error tone (434 / 651 Hz alternating) | `2026-12-06g` 23:48 (second entry); Chris heard "alternating tones" after Intercom + 99 at `2026-12-06a` 01:05 |
| Divider-chain reading of the tone frequencies | `2026-12-06e` 21:28, 21:32; `2026-12-06g` 23:48 |
| DTMF: frequencies, levels, lengths, per-line pitch | `2026-12-06e` 21:25, 21:34, 22:01, 22:04, 22:09; `2026-12-06g` 23:48 (take 11) |
| DTMF of stored numbers: digit timing, pause length | `2026-12-06e` 22:04; `2026-12-06g` 23:56, 00:04 |
| DTMF withheld from a restricted station | `2026-12-06c` 18:55, 18:57, 18:59; `2026-12-06d` 20:06, 20:17 |
| Pulse dialling | `2026-12-06d` 20:03 |
| Todo that started the tone recordings | `2026-12-06c` 19:25 |
| Microphone recordings before the numbered takes | `2026-12-06e` 22:09 (22:14 bullet); `2026-12-06f` 22:16, 22:23, 22:27, 22:31 |
| Take 1 (microphone + pins 4-5) and the sync take | `2026-12-06f` 22:33, 22:37 |
| Takes 2 to 8 (microphone + data pair) | `2026-12-06f` 22:40 (2), 22:49 (3), 22:58 (4), 23:02 (5), 23:05 (6), 23:12 (7), 23:18 (8) |
| Takes 9, 9b, 10, 10b (ring choice 1) | `2026-12-06g` 23:29, 23:33, 23:43 / 23:44 |
| Takes 11 to 15 (not microphone takes: pins 4-5, take 14 data pair) | `2026-12-06g` 23:48, 23:52, 23:56, 00:00, 00:04 |
| Clock offset between microphone and wire recordings | each take entry; method: `2026-12-06f` 22:37, 22:40 |
| Key click of the set; the "chirp" | `2026-12-06f` 22:23, 22:49, 23:02; `2026-12-06c` 19:05 |
| Whine from the classic sets' speaker | `2026-12-05b` 22:36 |
| Transcription of recordings | `2026-12-06a` 01:50 |

### 4.7 Bench, tools, sources

| Topic | Entries |
|---|---|
| Bench inventory | `2026-11-24`; `2026-12-06d` 19:35 (third station, what is not available) |
| Known faults of the bench units | `2026-12-05a` 13:35 (dead red lamp on Line B of the 10-button set), 13:41 (worn T/P switch on the BIS-10); `2026-12-06b` 16:31 (the same lamp); `2026-12-06e` 21:40 (aged memory battery) |
| Where the tap was, re-cablings | `2026-12-05b` 22:22; `2026-12-06a` 01:12, 02:35-02:37; `2026-12-06b` 14:02, 15:32; `2026-12-06d` 20:32 |
| Probes moved to the audio pairs | `2026-12-06a` 01:31, 01:57, 02:20; `2026-12-06e` 21:25 |
| Bench-state lists (all void after a power-off) | `2026-12-06a` 02:45; `2026-12-06b` 16:40; `2026-12-06d` 20:48 (the rule) |
| AD3 limits and hookup, WaveForms install | `2026-12-04a` |
| Outside lines on the gateway, test calls, `tools/ring_merlin.sh` | `2026-12-05b` 23:27 (Line A); `2026-12-06a` 00:51 (Line B), 02:17 (`--silent`), 02:20 (tester 101); `2026-12-06c` 18:05 (`--seconds`), 18:19 (gateway and flash) |
| Tools as they appeared | `2026-12-04a` "Tools"; `2026-12-04b` "Tools 2026-12-04"; `2026-12-06a` 01:31 (`capture_audio.py`), 01:50 (`transcribe.py`); `2026-12-06c` 17:08 (`timeline.py` filter); `2026-12-06f` 22:49 (`timeline.py`, `mic_events.py`); `2026-12-06g` 23:29 (`mic_slots.py`), 23:48 (`dtmf_bursts.py`) |
| Manuals and patents: what was found and read | `2026-12-04a`; `2026-12-04b` "MANUALS ADDED"; `2026-12-05b` 23:37; `2026-12-06b` 15:43; `2026-12-06c` 17:00; `2026-12-06e` "display research" |
| General Purpose Adapter, "Other" jack | `2026-12-06b` both "(later)" entries; `2026-12-06c` 17:00 |

### 4.8 Plans, decisions, open puzzles

| Topic | Entries |
|---|---|
| Emulator goals, phasing, the visual set simulator | `2026-12-06b` 16:40; `2026-12-06c` 17:00; `planning` |
| Rule: nothing is connected to drive a set before a written plan and Chris's agreement | `2026-12-06b` 16:40, "(later) Other jack"; `planning` |
| Design decision: do not copy the memory loss | `2026-12-06e` 21:40 |
| Direction: the 410 emulation first, SIP for the outside lines; the SIP-phone project parked; audio switching opened as a decision | `2026-12-07b` 19:25 |
| Hardware evaluations (ESP32-C3 board, Pico class, line interface, what to measure before a PCB) | `2026-12-06g` "ESP32-C3-DevKitM-1 v1.0 evaluation", "hardware options for the emulators" |
| `SCENARIOS.md` created; gap list; `PROTOCOL.md` written | `2026-12-06b` 16:40; `2026-12-06c` 17:00; `2026-12-04b` "wrote PROTOCOL.md" |
| Puzzles left open in the log | `2026-12-06a` 00:26 (26 s return); `2026-12-06c` 17:08 (test call that never showed), 17:35 (spread of the return time; undecodable frames), 18:09 (two beeps), 19:17 (busy lamp 86 against 8A); `2026-12-06d` 20:29 (marker moved at once); `2026-12-06e` 21:06, 21:11 (`*95` button does nothing), 21:15 (look of lamp A); `2026-12-06g` 23:56, 00:04 (line released in take 13) |

## 5. Proof that the split is verbatim

Each of the thirteen files is a header block, then the marker line
`<!-- END OF SPLIT HEADER: the lines below are NOTES.md La-b, unchanged -->`, then lines
a to b of the old `NOTES.md` and nothing else. The ranges are L1-60, L61-360, L361-414,
L415-460, L461-645, L646-1325, L1326-1720, L1721-2326, L2327-2704, L2705-3001,
L3002-3289, L3290-3545 and L3546-3605: every line of the 3605 exactly once, each range
in its original order.

Check run on 2026-12-07: for each file, in old line order, the header was removed and the
stated number of lines kept; the concatenation is 3605 lines and 237479 bytes, compares
equal byte for byte (`cmp`) with the `NOTES.md` frozen for the reorganisation on
2026-12-07 00:07, and has the same SHA-256:

`5f0a816d32f86e4bf41e76479008f8bf86b929b12833629026ce06e6ed8adedf`

To repeat it, run this from the project folder (it prints the checksum above):

```sh
while read -r name count; do
  sed '1,/^<!-- END OF SPLIT HEADER/d' "notes/$name" | head -n "$count"
done <<'EOF' | sha256sum
2026-11-24_bench-inventory_pin-measurements.md 60
2026-12-04b_night_2333-0101_first-captures_crc_buttons_lamps.md 300
2026-12-04a_ad3-hookup_patent-and-system25-reading_tools-stub.md 54
2026-12-05a_afternoon_1335-1341_10-button-and-bis10-on-jack-10.md 46
2026-12-05b_night_2222-2359_tap-on-jack-11_calls_transfer_alerts.md 185
2026-12-06a_night_0003-0245_features_admin_audio-pairs_dialling.md 680
2026-12-06b_afternoon_1402-1640_speed-dial_button-free_receiving-set.md 395
2026-12-06c_evening_1700-1927_gap-list_two-stations.md 606
2026-12-06d_evening_1935-2048_three-stations_switches_power-off.md 378
2026-12-06e_evening_2055-2214_display_t22_tones_dtmf.md 297
2026-12-06f_night_2216-2320_microphone-takes-1-8.md 288
2026-12-06g_night_2329-0004_ring-1_takes-9-15_hardware-evaluations.md 256
planning_next-session_not-done-yet_as-of-2026-12-07.md 60
EOF
```

The check keeps only the original number of lines of each file, so entries appended later
do not disturb it. It fails if a line of the old text is changed, lost or moved.

Things in the old text that a reader should not take for damage: it uses em dashes in a
few headings and "->" arrows throughout, it has entries out of time order (flagged in
section 3), and the heading levels change at 2026-12-06 21:00 from `##` to `###`.

## 6. File names used in the audit reports of 2026-12-06

`audit-knowledge.md` section 5.3 proposed a coarser split. If a document cites one of its
file names, use this table. Its `N L...` line numbers are old `NOTES.md` lines and hold up
to L3383; the entries from old L3384 to L3545 (takes 10 to 15) were written during or
after the audits.

| Name proposed in the audit | Old lines | Real file or files |
|---|---|---|
| `2026-11-24_to_12-05_bench-setup-and-first-captures.md` | L1-413 | `2026-11-24`, `2026-12-04a`, `2026-12-04b` |
| `2026-12-05.md` | L415-645 | `2026-12-05a`, `2026-12-05b` |
| `2026-12-06_a_night_0003-0245.md` | L646-1325 | `2026-12-06a` |
| `2026-12-06_b_afternoon_1402-1640.md` | L1326-1720 | `2026-12-06b` |
| `2026-12-06_c_gap-list_1700-2048.md` | L1721-2704 | `2026-12-06c`, `2026-12-06d` |
| `2026-12-06_d_evening_2055-2333.md` | L2705-3382 | `2026-12-06e`, `2026-12-06f`, `2026-12-06g` (which goes on to 2026-12-07 00:04) |
| `planning-as-of-2026-12-06.md` | then L3384-3443, now L3546-3605 | `planning` |

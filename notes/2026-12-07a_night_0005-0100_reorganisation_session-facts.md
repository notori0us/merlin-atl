# 2026-12-07a: end of the bench session, things said in the session, the reorganisation

Covers 2026-12-06 23:47 to 2026-12-07 about 01:00. Written directly as a notes file
(it was never part of `NOTES.md`). Index: `notes/INDEX.md`.

### 2026-12-07 00:40 things Chris said during the 2026-12-06 evening session that were not logged at the time

Recorded here from the session, with his words. Times are approximate.
- 2026-12-06 about 23:47, after take 10b: "done, back on ring 4". Line 10 (BIS-34D) was
  put back from personalized ring 1 to ring 4 by three Speaker presses in program mode.
  Capture `2026-12-07_000014` agrees (reminder code 83). No power-off was involved.
- About 23:50, on the intercom error tone of take 11: "I just did intercom, pressed 5,
  then intercom gave an error tone we might not have heard before"; asked whether the
  lamps change with it: "it doesn't change lights at all". [Chris, not captured]
- About 23:55, after take 12: "dnd is off on 12". Do Not Disturb on line 12 (BIS-10) was
  switched off; the button stays programmed.
- About 23:56: Chris offered his own phone number as an outside target for ring and
  Auto Dial tests ("for ringing tests if needed"). It is not written in the reference
  documents; the entries for takes 13 to 15 show its digits as decoded tones.
- Between takes 14 and 15: he had not known a Stop needs a second press of the same
  button ("oh I have to press it twice? I see"), tried it unrecorded, and it worked
  ("that did it"); take 15 is the recording of that.
- On driving a set (about 23:25): "ehhh, let's not do that right now."
- On which emulator first and whether enough behaviour is collected: discussed, no
  commitment; the order in `PLAN.md` phases 5 to 9 is the assistant's recommendation.
- Design direction: "The long term is we'll actually get a mini merlin made by one of
  those online electronics/pcb shops."
- 2026-12-07 about 00:40: "mini merlin is interesting, but micro merlin (SIP phone to a
  single merlin line, simplified feature set) is interesting, just note for future."
- On the documents: "We want things to get more simple as we understand more, with
  knowledge banks of things that must be tedious."

### 2026-12-07 00:10-01:00 knowledge reorganisation (phase 4 of `PLAN.md`)

Chris: "the project has run on a long time. have an agent organize all our knowledge,
protocol, ideas, etc so far ... how our knowledge and tools are organized is important",
and later "I need one more section which is our plan generally and our progress along it".
- Two read-only audits (knowledge; captures, scenarios and tools), then five rewrite
  agents working from a frozen snapshot. Their reports and the brief are kept in
  `notes/reorganisation-2026-12-07/`. Backups of the documents and tools as they were:
  `backups/2026-12-06_2340_...tar.gz` and `backups/2026-12-07_0010_...tar.gz`.
- Result: `PLAN.md`, `PROTOCOL.md` (wire only), `BEHAVIOUR.md` (rules) with
  `BEHAVIOUR-SEQUENCES.md` (the detailed bank), `SOUNDS.md` (replaces `ALERT-SOUNDS.md`,
  removed; its text is in the backups), `SCENARIOS.md` (160 rows), `OPEN.md`,
  `DESIGN.md`, `BENCH.md`, `SOURCES.md`, `notes/` (this log, split verbatim from
  `NOTES.md`, proof in `notes/INDEX.md` section 5), `captures/INDEX.md`,
  `tools/README.md`. `NOTES.md` is now a pointer.
- Tools changed (before/after runs in `notes/reorganisation-2026-12-07/done-E.md`):
  `timeline.py` prints alert words as alerts, no longer reports truncated last frames,
  has `--alerts` and `--hide-scan`; `dtmf_bursts.py` and `mic_events.py` no longer
  assume a quiet start; new `captures_index.py`. Capture and ring tools: text only.

### 2026-12-07 findings made by the rewrite agents from the decoded captures (not bench work) [as tagged]

Read from existing captures while rewriting; each is carried in the new documents and
listed with its evidence in `done-B.md` / `done-C.md`. Checked by the agents, not
re-checked by hand.
- Power-up to first lamp words: 6.45-6.69 s in all three captures that show it; the
  log's "about 3 s" (2026-12-05) was a misreading. Both readings are stated in
  `PROTOCOL.md`. [M]
- Unplug: ten or twelve flagged polls; the ten-poll capture lost three slots in the
  unplug transient. The "closing sequence 8E, 8F, 00" is the next three scan words. [M]
- One lamp scan pass is 2.200 s (39 words in 44 slots), not 1.95 s. [M]
- All 368 alert words in the 124 decoded captures follow a 0x0000 word one poll
  earlier. [M]
- CRC verified on 722,380 frames with no mismatch. [M]
- A Speaker press in program mode adds one reminder word and does not move the 5.125 s
  reminder grid. [M]
- `80=0`, `90=0`, `A0=0` are also sent on leaving program mode. [M]
- Take 14 (`2026-12-07_000014`): after the T/P switch went to P the line lamps show a
  held call (83=8, then A), not an ended one as the 00:00 entry says. [M1]
- Hypotheses, not accepted as fact (`OPEN.md` A-1, A-2): the alert code is the ring
  data word of US 4,477,697; frames with bits 14/15 set and valid CRC are the link
  patent's retransmission scheme. [I]

### 2026-12-07 01:10 tidy-up after the reorganisation: A-14 and A-15 (not bench work)

Chris: "let's look at - The knowledge bank is still prose, not tables ... 5.7 GB of raw
capture files could be compressed in place ... let's clean that up".
- Backup of the documents and tools before either change:
  `backups/2026-12-07_0058_docs-and-tools_before-A14-A15.tar.gz`.
- A-15: all 124 `captures/*.csv` compressed to `.csv.zst` with `zstd -19`. Each
  compressed file was decompressed and compared with its `.csv` by `cmp` before the
  `.csv` was removed; `zstd -t` passed on all 124 afterwards; the 124 `.txt` files have
  the same SHA-256 as before. 5,740,484,425 bytes became 786,532,239 (13.7 %). Names
  and modification times kept. The folder is on btrfs with `compress=zstd:3`, so the
  `.csv` files already took about a fifth of their nominal size on disk [I, from the
  `zstd -3` figure and the compressed-extent flag of `filefrag`; not measured]; the real gain
  is smaller than the nominal one, and the files are now also small to copy.
  Levels tried on one 31.6 MB file: `zstd -3` 21.4 %, `-12` 17.1 %, `-17` 13.5 %,
  `-19` 13.0 % (77 s), `xz -6` 10.3 % (44 s). zstd chosen: read by Python's standard
  library and fast to decompress.
- Tools: `decode_atl.py` reads `.csv.zst` (re-decoding `2026-12-06_190557` from the
  compressed file gives the stored `.txt` line for line); `captures_index.py` takes
  `.csv.zst` or `.csv` as the raw half of a data pair (`--check`: 180 sets, 180 rows, 0
  problems); `timeline.py` refuses a `.csv.zst` like a `.csv`; `capture_atl.py`
  compresses a new `.csv` in the background after writing (`--keep-csv` to skip). That
  last change has not run on the bench: only the helper was tested, on a scratch file.
- A-14: `BEHAVIOUR-SEQUENCES.md` rewritten as tables, one row per case with words, tag
  and captures. Section numbers unchanged. Section 0 no longer restates R1 to R11; 0.7
  (timers) is now a pointer table, its values being in R10 and in the sections. Checked
  by script against the old text: all 130 capture ids, all 242 code spans, all quoted
  remarks and all figures are present, except three figures of the old 0.7 table
  (the stored-number "65 ms" / "40 to 45 ms" and the hold-reminder "58.8 to 62.6 s"),
  which are in R10 and, as measured, in E.2 and C.3. No fact or tag was changed on
  purpose; the rewrite was not proof-read against the captures (that is A-5).
- New: D-20 (the sagitta snapshot predates both changes).

### 2026-12-07 02:00 offline analyses A-4b and A-3 (not bench work) [as tagged]

Two analysis agents worked from the decoded captures, with checks against the raw
samples; nothing was recorded, driven or re-decoded. Reports:
`notes/analysis-2026-12-07/A-4b_flag-bit-census.md` and
`notes/analysis-2026-12-07/A-3_timing-study.md` (the second also answers A-4). The main
session spot-checked two results: the hidden frames 0x9920 / 0xD920 at 33398 to 33423 ms
in `2026-12-06_173954` with `tools/raw_window.py`, and the tick residuals of the ten
`2026-12-06_19*` captures with `tools/alert_grid.py --summary`.
Flag-bit census:
- Outside the power-up and unplug runs, bits 15 / 14 occur in 4 captures, 8 exchanges,
  all on the wire with valid check bytes. [M, raw-checked]
- The "two undecodable frames" of `2026-12-06_173954` lines 1339 and 1340 are 0x9920
  and 0xD920, complete frames whose first cells (0.24 and 0.44 V) are under the
  decoder's 0.8 V threshold. So seven answered control words carry bit 15, not five,
  and control bit 14 occurs twice, not once. [M1, raw]
- Every answered control word with bit 15 drew status bit 14: 7 of 7. [M] Status bit 15
  (always with bit 14) answered the only three control frames damaged on the wire: 3 of
  3. [M] Control bit 14 followed a reply with status bit 15 in 2 of 3. [M1] A flagged
  word repeats the previous address and value with the current phase bit. [M]
- "First reply after plug-in" is not a class of its own: one first reply in seven is
  flagged, and it answers a damaged frame. [M]
- The 21 "damaged control frames" of the decoded files are complete frames sent weak on
  pin 1 (the two hidden flagged words among them); the sets answered them normally down
  to a 0.65 V cell. A decoder-threshold artefact, not corruption. [M]
- Before each first flagged word the control unit's own frame was weak on pin 1 and the
  reply to it was valid at the tap, 5 of 5. [M] Why that leads to bit 15: [?]. A series
  fault on pin 1 between control unit and tap would explain it. [I]
- The meaning of the bits (A-2) stays [I]: no control experiment exists.
Timing study:
- Ringing alerts and most lone 0x0000 words sit on a free-running tick of 41 polls
  (1.025 s). A ring is every fifth tick counted from the first alert of its run; there
  is no free-running 5.125 s grid. [M] One clock or one per station: [?] (one tap).
- The first alert of a run waits for the next tick: -0.025 to +1.000 s after the lamp
  word. [M] This corrects "not tied to its lamp word, cause unknown" and the 0.97 s.
- The tick slips late by 1 to 3 polls, never back (mean ring period 5.134 s); gaps of
  5.050 to 5.100 s are the first gap of a run. [M] Cause of the slips: [I].
- All 368 alert words follow a 0x0000 (recount). Lone 0x0000 words are common: at the
  first tick after going off hook, one ring period after a once-only 8B, 93 or 0A,
  before the lamp words of a transfer or intercom ring, at the end of a signal beep; 58
  unexplained. [M] This corrects "a lone 0x0000 after 0A" as something special.
- Hold of a conference: the second step (`85=8`, `83=8`) is delivered by the lamp scan;
  the wait is the scan position at the Hold key plus 8 to 10 polls. [M]
- Hold reminder and Transfer Return are not on the tick and no multiple of a known
  period; the reminder is not timed from the hang-up [M1]; every first reminder is
  shorter than the repeat [M]. A slower second beat of about 4.19 s is a hypothesis. [I]
- The "about 26 s" return trace in `2026-12-06_002638` is withdrawn: the two long gaps
  are ordinary slips. [I]
- A Speaker press in program mode leaves the tick alone, 17 of 17. [M]
Documents changed: `OPEN.md` (A-2 rewritten; A-4, A-4b closed; A-3 narrowed; B-3, B-25,
B-26, B-27, H-3 updated; new B-42, H-13, A-16, A-17, A-18), `PROTOCOL.md` (2.1, 3.4,
4.4), `BEHAVIOUR.md` (R6, R10, R11, sections 4 and 5), `BEHAVIOUR-SEQUENCES.md` (0.5,
0.7, B.5, C.3, C.5, C.6, C.9, C.12, D.3, F.1, F.3, M), `SCENARIOS.md` (B6, C27, N7, T9,
T11), `captures/INDEX.md` (four flags cells), `tools/README.md` (three new tools, the
weak-frame artefact), `PLAN.md`. No capture file, decoder or stored `.txt` was changed.

### 2026-12-07 03:00 offline analysis A-6: sound synthesis (not bench work) [as tagged]

One analysis agent worked from the existing microphone and audio-pair recordings;
nothing was recorded, driven or changed in `captures/`. Report:
`notes/analysis-2026-12-07/A-6_sound-synthesis.md` (it also covers A-7 and B-33 as far
as the recordings go). It added `tools/sound_analysis.py` (measures), `tools/synth_sounds.py`
(renders) and 35 rendered examples in `sounds/`. The synthesis was validated
numerically only: nothing was played aloud (night), and Chris has not checked any of
it by ear. The integration re-ran `sound_analysis.py cu` and `dtmf` and
`synth_sounds.py describe` for D6, BE and 37; the printed figures match the report.
Set ringer:
- Pitches: M 757.6 Hz (seven steady beeps, spread 0.14 Hz), H 1077.6 Hz. [M] L 538.8 Hz
  as H / 2; read directly 537.2 to 538.0 Hz, inside the 0.5 % a room allows. [I] This
  corrects "L about 545, M 740-758, H about 1090 Hz": those were spectrum peaks pulled
  by the room.
- The warble is 100 % on/off keying at 50 % duty, not a change of pitch; period
  50.158 ms (M), 50.111 ms (H, L); the waveform repeats from period to period. [M] This
  corrects "738 Hz for 43 ms then 806 Hz for 7 ms" (738 Hz is a sideband) and "20 Hz".
- One period is 38, 54, 27 cycles; half-periods 660, 464, 928 us on a 4 us grid. [I]
- The patent's architecture holds [M]; its generator as written does not: no one clock
  divided by 20, 14, 28 gives M and H, and there is no common 20 Hz. [M] Pitches are
  +1.0 % (M) and +1.7 % (H, L) above the patent's.
- A ring is 12 warble periods of prefix and three slots of 4; it starts with an
  on-half and each part ends on a silent off-half. [M] for the recorded figures, [I] as
  a rule and for "4 periods" against "200 ms".
- Close recordings: 8F 1.180 to 1.182 s; 0E 0.583 to 0.589 s (eleven beeps), not the
  0.60 to 0.655 s read across the room. [M] Why 0.587 s: [?].
- First burst of code 37: 0.186 to 0.218 s, the same as 97; the 0.30 to 0.35 s is not
  reproduced. [M1: one take, line 12 ringing nearby]
- In `2026-12-06_222723` every other ring holds four or five warble periods with the
  waveform inverted and starts about 50 ms late. [M1 by tool; the report tags it M on
  the strength of a per-period script over the BIS-34D takes that was not kept] Cause: [?].
- The sounder's timbre is not recovered: harmonic levels move by up to 26 dB with the
  microphone position.
Control-unit tones and DTMF:
- 355.130, 434.048, 488.304, 651.072 Hz = one clock of 3906.434 Hz divided by 11, 9, 8,
  6, each under 1 ppm. [M] for the ratios; the clock being 1 MHz / 256 is [I].
- Square wave through what fits one RC low-pass at 1.83 kHz. [M as a fit, circuit I]
- Cadence unit 0.2630 s (ringback 4 of 16, busy 2 and 2, error 1 and 1); not a whole
  number of polls: the ringback period is 168.30 polls. [M; error tone M1] This
  corrects "42 of 168 polls". Origin of the unit: [?].
- The beep on pins 7-8 is 651.07 Hz in both recordings, not 650.2 Hz. The ringback
  fundamental is 92 to 94 mV through 30 s of `2026-12-06_213658`; the "83 mV sagging to
  70 mV" is not reproduced (possibly another measure of level). [M]
- DTMF: rows = clock / 115, 104, 94, 85, columns = clock / 66, 60, 54, seven tones to
  81 ppm rms. [M as ratios] 80 kHz nominal: [I]. The clock differs per line. [M for A
  and C, M1 for B and D]
Synthesiser: against 43 recorded alerts of 20 codes the pitches agree within 0.6 %,
the warble period within 100 ppm, the slot pattern in every case; each recording is
nearest to its own code. [M] D6, BE, unsent codes and the 1633 Hz column are
predictions. The alert code as the patent's ring word (A-1) stays [I].
Noted by the integration: the report and its tools disagree in small figures
(1.83 against 1.84 kHz; line C's clock 80 207, 80 218 and 80 204 Hz), now A-20.
Documents changed: `SOUNDS.md` (1.1 rules 2, 3, 7; 1.2; 1.3; section 2 rule and table;
section 3; section 4; R1, R5, R7; new R8), `OPEN.md` (A-1 updated; A-6, A-7 closed;
B-11, B-12, B-33, B-41, H-10, D-18 updated; new B-43, B-44, H-14, A-19, A-20, D-21),
`DESIGN.md` (short version, S10, C9, simulator, sections 5 and 6), `PLAN.md`,
`CLAUDE.md` (folders, state), `tools/README.md` (two new tools), `captures/INDEX.md`
(two "really holds" cells), `notes/INDEX.md`. `PROTOCOL.md`, `BEHAVIOUR.md` and
`BEHAVIOUR-SEQUENCES.md` needed no change: the figures they quote (1.05 s per 4.21 s,
0.6 s beep, stored-digit timing) stand as rounded.

### 2026-12-07 03:30 git repository; snapshot on sagitta refreshed (not bench work)

- The folder is a local git repository since tonight (no remote): documents, tools,
  decoded `.txt`, pictures, `sounds/`. Raw `.csv.zst`, audio `.wav` / `.npz`, `.venv/`
  and `DebugErc.log` are ignored (`.gitignore`).
- Chris: "you can do the sagitta snapshot copy". Whole folder except `.venv/` and
  `DebugErc.log` copied by tar over ssh (lyra has no rsync) into a new folder on sagitta;
  all files verified there by SHA-256 against a list made on lyra; then swapped in as
  `~/workspace/merlin-atl`. The earlier snapshot was renamed
  `~/workspace/merlin-atl.old-2026-12-07` and not deleted; apart from the uncompressed
  `.csv` files and a `DebugErc.log` it holds nothing the new one lacks (D-20).

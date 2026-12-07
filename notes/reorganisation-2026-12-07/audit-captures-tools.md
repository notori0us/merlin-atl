# Audit: captures, SCENARIOS.md and tools (merlin-atl)

Read-only audit of `~/workspace/merlin-atl`, written 2026-12-06 between 23:36 and midnight.
Nothing inside the project folder was edited, created, moved or deleted. No hardware
tool was run (`capture_atl.py`, `capture_audio.py`, `ring_merlin.sh`: `--help` only).

## 0. Snapshot, method, limits

**The bench session was still running during the audit.** Read this first:

- `NOTES.md` as first read: 3443 lines, sha256 `113ea3a8...` (identical to the copy in
  `backups/2026-12-06_2340_docs-and-tools_before-reorganisation.tar.gz`). By 23:54 it
  had grown to 3529 lines: 86 lines inserted in one block at L3384-3469 (takes 10, 10b,
  11, 12). I diffed the two versions: nothing else changed. **Every NOTES.md line
  number in this report up to L3383 is valid in both versions; the old L3384-3443
  ("Next session", "Not done yet") are now L3470-3529.** Line numbers are written
  `L123`. If the log has grown again, new entries will again sit just before
  "## Next session".
- `SCENARIOS.md`: 238 lines, last written 23:11, unchanged during the audit. The ten
  files in `tools/` are byte-identical to the backup.
- `captures/`: 346 files when the audit started, 358 at 23:55 (takes 10 and 10b at
  23:44-23:46, take 11 at 23:49, take 12 at 23:53). The inventory covers all 358 files
  = 177 name stems. Captures made after 23:55 are not in it.

Method: read `CLAUDE.md`, `SCENARIOS.md` and all of `NOTES.md`; read every file in
`tools/`; scanned every decoded `.txt` with scratch scripts kept outside the project
(`/tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/reorg/work/`:
`inv.py` header and poll statistics, `census.py` lamp values and alert codes,
`invdata.py` + `gentable.py` the table below). Durations come from the `.txt` header
line or the `.wav` header.

How far each claim goes:

- "What it really holds" is **NOTES.md's account**, condensed. I did not re-derive the
  timelines. Where I checked something against the capture file myself, the text says
  "checked".
- Checked by me in the files: existence and names of all files; duration; poll
  counts; which alert codes occur in which `.txt`; lamp values seen; bit-15 poll runs;
  the six points marked "checked" in section 2; the tool runs in section 3.
- Not done: no audio was listened to or transcribed except one 5.8 s clip (tool test);
  `.npz` contents were opened for two files only; `PROTOCOL.md` was not audited
  (another auditor has it); nothing was compared with the manuals.

## 1. Capture inventory

### 1.1 Overview

| Kind | Sets (stems) | Files per set | Made by |
|---|---|---|---|
| Data pair (pins 1-2) | 123 | `.csv` (burst windows, 5.6 GB in all) + `.txt` (decoded, 15 MB in all) | `tools/capture_atl.py` |
| Audio pair, pins 4-5 | 21 | `.wav` + `.npz` + `.png` | `tools/capture_audio.py` |
| Audio pair, pins 7-8 | 8 | `.wav` + `.npz` + `.png` | `tools/capture_audio.py` |
| Microphone | 18 | `.wav` (48 kHz mono 16-bit) | `pw-record`, by hand |
| Derived clip | 3 | `.wav` only (`*_call-only_clip.wav`) | cut by hand 2026-12-06 01:44, no tool |
| Scope screenshot | 3 | `.png` | WaveForms, 2026-12-04 |
| Other | 1 | `myworkspace.dwf3work` | WaveForms workspace |

Sessions: 2026-12-04 23:33 to 2026-12-05 01:02 (first night, 13 sets); 2026-12-05
13:35-13:44 (2); 2026-12-05 22:22 to 2026-12-06 02:43 (night two, 55); 2026-12-06
14:02-16:33 (14); 2026-12-06 17:08-23:53 (92, still running).

The stable key of a capture is its timestamp `YYYY-MM-DD_HHMMSS`. It is unique per
stem except where a microphone file and a wire file were started in the same second
(takes 1, 2, 4, 6, 7, 9b, 10, 10b) and for the three clips, which reuse the stamp of
the recording they were cut from. In five takes the two files of one take have stamps
one second apart (223735/223736, 224934/224935, 230207/230208, 231452/231453).

### 1.2 The table

Columns: file name is `<Timestamp>_<Label><ext>` in `captures/`. "s" = recording
length in seconds from the file header. "NOTES.md" = line of the entry heading / line
where the file is named. Flags in capitals are explained in 1.3. Sorted by file name,
so the three screenshots of 2026-12-04 (23:33-23:44, no time in their names) come
after the 23:58 capture.

| # | Timestamp | Label (file = `<timestamp>_<label><ext>`) | Ext | Kind | Set / jack | s | NOTES.md | What it really holds | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-04_234938 | `bis34d_idle` | .csv.txt | data pair | BIS-34D, jack 10 | 3 | L113 ('FIRST SCRIPTED CAPTURE 23:49') | Idle: 120 polls, 25.00 ms, 39-word lamp scan, status 0043, CRC confirmed. | Recorded at 1 MS/s (all later ones 0.4 MS/s). |
| 2 | 2026-12-04_235254 | `bis34d_idle-after-line2-press` | .csv.txt | data pair | BIS-34D, jack 10 | 3 | L133 (bullet '23:52') | Idle after Line 2 pressed (press not recorded): lamp 2 moved 83 -> 85. |  |
| 3 | 2026-12-04_235323 | `bis34d_press-line1-2-3-4` | .csv.txt | data pair | BIS-34D, jack 10 | 90 | L139 (bullet '23:53 BUTTON PRESSES') | Line buttons L2,L3,L4,L3,L2,L1 on hook: codes 68/78/79/7A, lamps 83/85/87/89. | Last burst cut off -> junk last line `C 00010`; NOTES L157 'new address 01' has no matching word in the .txt (see 1.3). |
| 4 | 2026-12-04_235829 | `bis34d_handset-lift-and-hangup` | .csv.txt | data pair | BIS-34D, jack 10 | 40 | L159 (bullet '23:58 HANDSET + SPEAKERPHONE') | Handset up/down (93=1, 83=3) and Speakerphone on/off (4C, 18=4, 8E=1). | Label omits the speakerphone part. |
| 5 | 2026-12-04 (no time) | `jack10_no-set_idle-poll_30ms-div` | .png | scope screenshot | no set, jack 10 (WaveForms screenshot) |  | L61 (Bench, 'FIRST CAPTURE 23:33') | Empty jack polled every ~25 ms; no bit detail (54.6 kS/s). | No time in filename (only date). |
| 6 | 2026-12-04 (no time) | `jack10_no-set_one-poll_100us-div` | .png | scope screenshot | no set, jack 10 (screenshot) |  | L68 ('SECOND CAPTURE 23:39') | One 24-bit control frame, 600 us, read by eye as 0x0100/58. | No time in filename. |
| 7 | 2026-12-04 (no time) | `jack10_set-attached_poll-and-reply_200us-div` | .png | scope screenshot | BIS-34D, jack 10 (screenshot) |  | L83 ('THIRD CAPTURE 23:44') | Control frame + status reply; idle 2.35 V; read by eye 0x1100/A3, 0x0043/B0. | No time in filename. |
| 8 | 2026-12-05_002323 | `bis34d_tp-switch-and-administer_admin-off-then-on` | .csv.txt | data pair | BIS-34D, jack 10 | 120 | L223; re-read L311 | T/P to P, Administer with Admin switch off (ignored) then on (A1=2); reminder 83. |  |
| 9 | 2026-12-05_002832 | `bis34d_system-reset-star99-and-power-cycle` | .csv.txt | data pair | BIS-34D, jack 10 | 120 | L246 | Admin mode, *99 System Reset (alert BE), power off 6.86 s, power-up words 0000/1000, handset check. |  |
| 10 | 2026-12-05_003355 | `bis34d_button-sweep_lamp-buttons_dark-buttons_dialpad` | .csv.txt | data pair | BIS-34D, jack 10 | 150 | L269 | All 34 lamp buttons + gray buttons + bottom row (46 presses); own Auto Dial 54 -> alert 05, 93=8. | MISLABEL: dial pad NOT pressed (L270). Bottom row unresolved here. |
| 11 | 2026-12-05_004032 | `bis34d_bottom-row-and-dialpad` | .csv.txt | data pair | BIS-34D, jack 10 | 90 | L296 | Privacy off, Recall 4E, Message 4D, Speakerphone x2, dial pad 1-9 * 0 # (all 12 codes). | HFAI / Microphone presses leave nothing on the wire. |
| 12 | 2026-12-05_004954 | `bis34d_intercom-call-from-10button-set` | .csv.txt | data pair | BIS-34D, jack 10 (classic 10-button on jack 11 calls) | 60 | L318 | Voice-announced intercom call from 11 (18=1, 81=4->6, 94=8); 34D calls 11 back. |  |
| 13 | 2026-12-05_010130 | `bis34d_program-mode_line-a-ring-option-cycle` | .csv.txt | data pair | BIS-34D, jack 10 | 60 | L350 | Program mode, Line A ring option 6 -> D -> 4 -> 6; reminder 83 every ~5 s. |  |
| 14 | 2026-12-05_133529 | `classic10_plug-in_handset_buttons_dialpad_tp-switch` | .csv.txt | data pair | classic 10-button, jack 10 | 150 | L415 heading / L417 | Power-up with no set (0000, 1000, 9000 x12), plug-in at 10.74 s (status 0042), handset, all buttons, dial pad, P, T. |  |
| 15 | 2026-12-05_134154 | `bis10_plug-in_handset_buttons_tp-switch` | .csv.txt | data pair | BIS-10, jack 10 | 150 | L444 / L446 | Plug-in 12.86 s, buttons, P (chattering bit), T, unplug at 125.45 s (bit-15 polls, clean-up words). | Label omits the unplug. Only 10 bit-15 polls decoded here (2 lost in the transient); 190225 shows 12. |
| 16 | 2026-12-05_222201 | `jack11_bis34d_plug-in_handset_intercom-both-ways_top-buttons_p-switch` | .csv.txt | data pair | BIS-34D on tap, jack 11 (10-button direct on 10) | 150 | L461 / L463 | 410 power-up at 21.45 s, attach 37.05 s, handset, intercom both ways, P; lamp 5 (held elsewhere) at the end. | MISLABEL: 'top-buttons' step skipped (L476, L481). |
| 17 | 2026-12-05_222909 | `jack11_bis34d_hold-line-a-from-11-then-from-10_top-buttons` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L483 / L485 | Hold from 11 (3->7->3->1->8), hold from 10 (lamp 5), retrieve; all 34 buttons at an ordinary station. |  |
| 18 | 2026-12-05_223640 | `jack11_classic34_plug-in_handset_top-button-each-column` | .csv.txt | data pair | classic 34-button, jack 11 | 60 | L503 / L505 | Plug-in 6.82 s (0042), handset, top button of each column. |  |
| 19 | 2026-12-05_232746 | `jack11_bis34d_incoming-call-line-a_ring_answer_hold_retrieve_hangup` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L520 / L522 | First outside ring (8F every 5.125 s, 83=6), answer, hold, retrieve, hang up. |  |
| 20 | 2026-12-05_233244 | `jack11_bis34d_incoming-call_answer_transfer-to-10_unanswered-return` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 120 | L535 / L537 | Ring, answer, Transfer + 10 (3->7->5->8); station 10 answered, then call came back with alert 97 once. | MISLABEL: not an 'unanswered return': station 10 took the line at 35.97 s; what it did 28-45 s was 'not described' (L551). Source of the wrong 'lamp 5' in SCENARIOS C8. |
| 21 | 2026-12-05_233718 | `jack11_bis34d_intercom-from-10_right-button-then-left-button` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 45 | L556 / L558 | Two voice-announced intercom calls from 10 (one per Intercom button): identical words. |  |
| 22 | 2026-12-05_233922 | `jack11_bis34d_voice-announce-disable_intercom-ring-from-10_restore` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 60 | L573 / L575 | Voice Announcement Disable on (81=0 in P); intercom call rings with alert 0E every 5.125 s. | MISLABEL: 'restore' step not in capture (L585). |
| 23 | 2026-12-05_234746 | `jack11_bis34d_line-a-delayed-ring_incoming-call_unanswered` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 50 | L590 / L592 (cited as `2347*` glob) | Line A on Delayed Ring: lamp 6 -> 4, marker to B; 8.9 s later 6 and 8F; answered 35.1 s. | MISLABEL: 'unanswered' but it was answered (L603). Cited in NOTES only by glob. |
| 24 | 2026-12-05_234909 | `jack11_bis34d_line-a-no-ring_incoming-call_unanswered` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 50 | L605 / L607 (cited as `2349*` glob) | Line A on No Ring: lamp 6 -> 4, no alert, lamp 0 when caller gives up at 40.9 s. | Cited only by glob. |
| 25 | 2026-12-05_235336 | `jack11_bis34d_personalized-ring_speaker-x8-in-program-mode` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 100 | L620 / L622 | Speaker x8 in P: reminder codes 83,A3,C3,E3,03,23,43,63,83 (ring choice field). |  |
| 26 | 2026-12-05_235934 | `jack11_bis34d_restore-ring_incoming-call_hold_hang-up_wait-for-hold-reminder` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 150 | L634 / L636 | Ring, answer, Hold, hang up; alert 96 once at 103.3 s (60.1 s after Hold). | 'restore-ring' was done before the recording. Truncated last burst prints as `C 0001` (phantom alert 01 for the awk recipe, see 3). |
| 27 | 2026-12-06_000351 | `jack11_bis34d_line-request-beep_then-intercom-call-while-off-hook` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 60 | L646 / L648 | Line Request (press busy Line A on hook; alert 96 when freed); voice announce arriving while off hook on a line. |  |
| 28 | 2026-12-06_000744 | `jack11_bis34d_program-dnd-star71-on-button-67_dnd-on_incoming-call_dnd-off` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 120 | L665 / L667 | Wrong button: 7A (Line D ring option D,4,6) and 72 + *71; test call rang normally (8F). | MISLABEL/FAILED: button 67 not pressed, DND never on (L668). By-product: digits in P draw no control word. |
| 29 | 2026-12-06_001108 | `jack11_bis34d_dnd-retry_program-star71_dnd-on_incoming-call_dnd-off` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 120 | L680 / L682 | DND programmed on button 67 (*71), 9C=1; incoming call: 6 -> 4, no alert. | MISLABEL: no 'dnd-off' in capture (L691). |
| 30 | 2026-12-06_001556 | `jack11_bis34d_reprogram-privacy-star72_program-autodial-star610_manual-signal-10` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L694 / L696 | *72 back on button 72, *610 on button 5F; Privacy/DND toggles; 5F pressed x10 (signal goes to 10: nothing here); 9B=1 busy lamp. | The signal itself is not visible (target not on tap). |
| 31 | 2026-12-06_001956 | `jack11_bis34d_manual-signal-received-from-10_on-hook-then-off-hook` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 60 | L720 / L722 | Two signal beeps received (alert 05 ... 0000, 9B=8); voice announce answered by handset (18=1->5). | MISLABEL: off-hook signalling step not in capture (L733). |
| 32 | 2026-12-06_002434 | `jack11_bis34d_manual-signal-from-10_short_long-hold_then-while-11-off-hook` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 45 | L737 / L739 | Signal beeps on hook (05, 0.83 and 2.03 s) and off hook (01, 2.45 and 0.25 s). |  |
| 33 | 2026-12-06_002638 | `jack11_bis34d_transfer-from-10-to-11_unanswered_returns-to-10` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L751 / L753 | Transfer from 10 arriving at 11: alert 97 x7; nothing marks the return to 10; tail holds a second call (97 x1). | 8 x 97 in file (7 + 1 in the tail). The 26 s return is unexplained (L1885). |
| 34 | 2026-12-06_003027 | `jack11_bis34d_transfer-from-11-to-10_unanswered_return-ring-at-11` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L773 / L775 | Transfer from 11 to 10 unanswered: lamp stays 8, return 16.9 s after hang-up: 4, 6, alert 97. | This, not 233244, is the clean sender-side return. |
| 35 | 2026-12-06_005158 | `jack11_bis34d_call-waiting_on-line-a_second-call-line-b_hold-and-swap` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L788 / L790 | Call waiting: second line lamp 4, alert 8B once; hold and swap; switching lines without Hold releases. | Started without Chris's 'go' (L793). |
| 36 | 2026-12-06_005634 | `jack11_bis34d_conference-line-a-and-b_then-drop-line-b` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 90 | L807 / L809 | Call waiting again (8B), Conference + held line (8->A->3), Drop + line. | MISLABEL: Line A was dropped first, not Line B (L816). |
| 37 | 2026-12-06_010019 | `jack11_bis34d_station-10-bridges-onto-line-a_then-privacy-blocks-it_hang-up` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 100 | L822 / L824 | Station 10 bridges (3->6->F), Privacy blocks it (8A=1), three rounds. |  |
| 38 | 2026-12-06_010530 | `jack11_bis34d_intercom-to-99_intercom-to-self_transfer-conference-drop-idle` | .csv.txt | data pair | BIS-34D on tap, jack 11 | 60 | L843 / L845 | Intercom to 99 and to own number (no control word); Transfer/Conference/Drop idle (nothing). |  |
| 39 | 2026-12-06_011212 | `jack10_bis34d_admin-mode_select-11_remove-add-line-d_star21-star23_administer-busy-line` | .csv.txt | data pair | BIS-34D, jack 10 (10-button on 11) | 120 | L855 / L857 | Admin mode lamp picture, select 11, Line D off/on, *21 (deselects), *23. | MISLABEL: refusal ('administer-busy-line') not triggered (L871). *21 did not take (L1872). |
| 40 | 2026-12-06_011535 | `jack10_bis34d_admin-select-station-11-while-it-is-off-hook_refusal-ring-attempt` | .csv.txt | data pair | BIS-34D, jack 10 | 40 | L875 / L877 | Admin refusal: Line A of off-hook station 11 -> alert D6 x3, no lamp change. | Ended still in admin mode. |
| 41 | 2026-12-06_012437 | `jack10_bis34d_change-own-ring-then-admin-refusal_does-d6-follow-ring-choice` | .csv.txt | data pair | BIS-34D, jack 10 | 120 | L889 / L891 | Own ring changed to 5 (reminder A3), refusal still D6 x6; Auto Dial selection lamps 95-9C. | Left station 10 on ring choice 5. |
| 42 | 2026-12-06_013151 | `pins7-8_idle_sanity-check_high-range` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 3 | L916 | Idle sanity check, +/-25 V range: 1.3 mV rms. |  |
| 43 | 2026-12-06_013204 | `pins7-8_line10_voice-announce-from-11_speech` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 30 | L918 | Voice announce from 11: 0.2 V step, 650.2 Hz beep 26.12-26.44 s, 4 s of speech. | PARTIAL: call started late; no talk-back. |
| 44 | 2026-12-06_013400 | `pins7-8_call-only_clip` | .wav | derived clip | AD3 on pins 7-8, jack 10 (BIS-34D) | 17.5 | L955-957 (as `*_call-only_clip.wav`), L975 | Hand-cut clip of 013400 for listening (17.5 s). | DERIVED file (no .npz/.png); not cited by name. |
| 45 | 2026-12-06_013400 | `pins7-8_line10_voice-announce-from-11_speech-both-directions` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 40 | L929; reinterpreted L957, L975 | Announce beep 4.0 s, caller speech, faint mic-off reply (1 mV), then full-level reply with Microphone on. | First reading ('reply not on 7-8', L932) corrected at L957-961. |
| 46 | 2026-12-06_013659 | `pins4-5_idle_sanity-check_high-range` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 2 | L938 | Idle sanity check: +2.45 V, 1.5 mV rms. |  |
| 47 | 2026-12-06_013704 | `pins4-5_line10_voice-announce-from-11_CLIPPED-low-range` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 40 | L939 (abbreviated `..._013704_...`) | Unusable: both wires above the +/-2.5 V range for the 5 s call. | FAILED (clipped; label says so). |
| 48 | 2026-12-06_013812 | `pins4-5_line10_idle-only_no-call-made_high-range` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 40 | L941 (abbreviated) | Idle only; started before Chris was ready. | FAILED/EMPTY (label says so). |
| 49 | 2026-12-06_014219 | `pins4-5_call-only_clip` | .wav | derived clip | AD3 on pins 4-5, jack 10 (BIS-34D) | 5.8 | L955, L978 | Hand-cut clip of 014219 (5.8 s): '7, 8, 9.' | DERIVED; not cited by name. |
| 50 | 2026-12-06_014219 | `pins4-5_line10_voice-announce-from-11_speech-both-directions_wide-range` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 45 | L944 | One call 19.8-24.8 s: wires 2.45 -> 3.02 V, three speech bursts, no 650 Hz beep on 4-5. | Label 'both-directions' not established (L948). |
| 51 | 2026-12-06_014442 | `pins4-5_call-only_clip` | .wav | derived clip | AD3 on pins 4-5, jack 10 (BIS-34D) | 12 | L955, L978 | Hand-cut clip of 014442 (12 s): 'Testing, testing, one, two, three.' twice. | DERIVED; not cited by name. |
| 52 | 2026-12-06_014442 | `pins4-5_line10_two-calls_first-speech-at-10-only_then-speech-at-11-only` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 50 | L953 (cited as `014442_pins4-5_line10_two-calls_...*`) | One call 30.7-41.7 s with speech; procedure wrong. | MISLABEL/FAILED: one call, not two; Chris 'I did it wrong' (L954). |
| 53 | 2026-12-06_015038 | `pins4-5_line10_narrated-by-chris_which-set-is-speaking` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 60 | L979 | Narrated: pins 4-5 live only 35-41 s ('speaking into the handset of line 10'). |  |
| 54 | 2026-12-06_015344 | `pins4-5_line10_outside-call-answered-on-handset_hold-music_no-speech` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 45 | L987 | Outside call on handset: +/-2 V lift transient, 3.0 V, hold music 24-70 mV rms. |  |
| 55 | 2026-12-06_015741 | `pins7-8_line10_outside-call-on-speakerphone_mic-on_mic-off_then-handset` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 60 | L993 / L995 | Pins 7-8 stay idle (1 mV) for all 60 s of an outside call on the speakerphone. | Label lists the plan; file is silence. Steps 'to confirm' (L1002). |
| 56 | 2026-12-06_020015 | `pins7-8_line10_group-page-from-11_intercom-70` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 40 | L1010 / L1012 | Voice announce (Intercom + 10): 650 Hz beep 21.25 s, speech. | MISLABEL: NOT a group page; 70 gave busy (L1013). |
| 57 | 2026-12-06_020629 | `pins7-8_line10_real-group-page-70-from-11_after-adding-10-to-group` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 40 | L1023 / L1030 | Real group page 70: speech on 7-8, no beep anywhere. |  |
| 58 | 2026-12-06_020905 | `pins7-8_line10_voice-announce_caller-only_reply-only_both-at-once_mic-on` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 55 | L1040 / L1042 | Announce + hands-free reply with Microphone on: caller only, reply only, both at once (bursts only). |  |
| 59 | 2026-12-06_021217 | `pins7-8_line10_voice-announce_reply-with-line11-handset-unplugged` | .npz.png.wav | audio pair 7-8 | AD3 on pins 7-8, jack 10 (BIS-34D) | 55 | L1062 / L1064 | Reply with station 11's handset unplugged: reply still on 7-8 at the same level. |  |
| 60 | 2026-12-06_021515 | `pins4-5_line10_outside-call-on-speakerphone_handset-down` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 50 | L1077 / L1079 | Outside call on speakerphone, handset down: 0.6 V step, hold music on 4-5. | Speech not distinguishable from music. |
| 61 | 2026-12-06_021733 | `pins4-5_line10_outside-call-on-speakerphone_silent-far-end_speech-at-10` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 50 | L1092 / L1098 | Silent far end: speakerphone mic speech on 4-5, then handset, then speakerphone. |  |
| 62 | 2026-12-06_022000 | `line10_dial-out-on-line-A_101-listen-test_handset` | .csv.txt | data pair | BIS-34D, jack 10 | 60 | L1113 / L1115 | Outgoing call on Line A: off hook, 1 0 1, hang up; no control word for digits. |  |
| 63 | 2026-12-06_022302 | `line10_last-number-redial_saved-number-redial_line-A` | .csv.txt | data pair | BIS-34D, jack 10 | 100 | L1136 / L1138 | Eleven short calls using Last Number (64) and Saved Number (5C) buttons; no control word for either. | Decode gap near 80.5 s (L1163). |
| 64 | 2026-12-06_022613 | `line10_program-outside-auto-dial-star90-101_then-use-it` | .csv.txt | data pair | BIS-34D, jack 10 | 75 | L1166 / L1168 | *90 101 on button 74; on-hook use: 18=4, 8E=1, 93=1, 83=3; Line B ring option cycle; ended in P. |  |
| 65 | 2026-12-06_022902 | `line10_call-pickup_intercom-hash3-11_while-line-A-rings` | .csv.txt | data pair | BIS-34D, jack 10 | 50 | L1192 / L1194 | Call answered by lifting, Intercom dropped it, #311 with nothing ringing: 81=3->2->0 after 4.2 s. | MISLABEL: not a pickup (L1206). NOTES cites it as `022903` (no such file). |
| 66 | 2026-12-06_023042 | `line10_call-pickup_intercom-first_hash3-11_while-line-A-rings` | .csv.txt | data pair | BIS-34D, jack 10 | 50 | L1211 / L1213 | Working Call Pickup: Intercom first, #311 -> 81=3->2->0, 83=4->1->3. | NOTES cites it as `023043` (no such file). |
| 67 | 2026-12-06_023311 | `line10_send-message-to-11_on-then-off` | .csv.txt | data pair | BIS-34D, jack 10 | 50 | L1231 / L1233 | Send Message + Auto Dial 11: 94=2; cleared from station 11; lone Auto Dial press = signal. |  |
| 68 | 2026-12-06_023529 | `tap-check_after-swap_idle` | .csv.txt | data pair | BIS-34D on the tap, intermediate cabling (jack not stated) | 6 | L1265 | 6 s idle check, status 0043. | Jack unknown. |
| 69 | 2026-12-06_023736 | `line11-10button-on-tap_message-waiting-from-attendant_on_clear-at-set_on_off` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L1262 / L1268 | Message lamp 8F=1 / 0 (Message key 4D clears it); one signal beep 05; set swapped at 44.7-55.8 s. | From 55.8 s a display set answers (0043): tail is a different set (L1277). |
| 70 | 2026-12-06_024237 | `line10_admin_call-restriction-of-station-11_cycle-three-states_retry` | .csv.txt | data pair | BIS-34D, jack 10 | 65 | L1286 / L1288 | Admin: station 11 restriction cycle on left Intercom: 81 = 3 -> 2 -> 6 -> 3. |  |
| 71 | 2026-12-06_140241 | `line10_admin_system-speed-dial-hash60-star90-101_then-dial-hash60-on-line-A` | .csv.txt | data pair | BIS-34D, jack 10 | 90 | L1361 / L1363 | Admin #60 *90 101 (after a false start with *60), then #60 off hook: nothing sent for any of it. |  |
| 72 | 2026-12-06_140832 | `line10_loudspeaker-page_intercom-6_no-paging-equipment` | .csv.txt | data pair | BIS-34D, jack 10 | 35 | L1382 / L1384 | Intercom + 6: nothing after the 6, 81 stays 3. | One glitch poll at 1.87 s. |
| 73 | 2026-12-06_143850 | `line10_quick-incoming-call-test_line-A` | .csv.txt | data pair | BIS-34D, jack 10 | 40 | L1401 / L1403 | Ring 8F x4, answered on Speakerphone: station 10 back on ring choice 4. |  |
| 74 | 2026-12-06_152611 | `line10_admin_button-free-station-11_star31_star32_star34_retry` | .csv.txt | data pair | BIS-34D, jack 10 | 75 | L1410 / L1412 | Admin: *31 / *32 / *34 for station 11 -> 94 = 8 / 4 / 1. |  |
| 75 | 2026-12-06_153158 | `tap-check_jack11_10button_idle` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 6 | L1436 | 6 s idle check: status 0042, 83=2. |  |
| 76 | 2026-12-06_153237 | `line11-10button-on-tap_button-free-star31_offhook_incoming-call_back-to-star34` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 100 | L1433 / L1439 | Button-free *31 takes effect (83 2->0), off hook: nothing; ring 8F only; back to *34. | NOTES cites it as `153232` (no such file). |
| 77 | 2026-12-06_153709 | `line11-10button-on-tap_receives_voice-announce_signal-beep_group-page-70` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 65 | L1461 / L1463 | Receives a voice announce (18=1), two group pages (18=3), four signal beeps (05). |  |
| 78 | 2026-12-06_153912 | `line11-10button-on-tap_receives-transfer-from-10_answers` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 65 | L1490 / L1492 | Transfer arriving: 83 = 5, then 4 -> 6, alert 97; answered. | NOTES cites it as `153913` (no such file). |
| 79 | 2026-12-06_154242 | `line11-10button-on-tap_dial-codes_hash24-redial_hash23-saved_hash60-speed-dial` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 80 | L1529 / L1531 | Nothing until 49.5 s; then 101, #24, *23 (star, not #), no #60. | MISLABEL/PARTIAL: only #24 of the three codes (L1532-1544). |
| 80 | 2026-12-06_154814 | `line11-10button-on-tap_personal-speed-dial-hash01_hash23-save-and-recall_hash60` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 120 | L1546 / L1548 | P, #01 twice, never *90: nothing stored. By-product: leaving P off hook leaves no line selected. | MISLABEL/FAILED: 'filename describes the plan' (L1549). |
| 81 | 2026-12-06_155053 | `line11-10button-on-tap_personal-speed-dial-hash01_hash23-save-and-recall_hash60_retry` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 120 | L1564 / L1566 | Personal Speed Dial #01 stored and used, #23 save and redial, #60: no control word for any. |  |
| 82 | 2026-12-06_160151 | `line11-10button-on-tap_receives-announced-transfer-from-10_answers` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 65 | L1584 / L1586 | Announced transfer arriving: 18=1 ..., new alert 93 once, then 97 after the sender hangs up. | NOTES cites it as `160152` (no such file). |
| 83 | 2026-12-06_161045 | `line11-10button-on-tap_receives-announced-transfer_second-run_listening-for-alert-93` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 65 | L1608 / L1610 | Announced transfer two and a half times: 93 at the start of each, 97 after. |  |
| 84 | 2026-12-06_162519 | `line11-10button-on-tap_program-auto-answer-star70_toggle_intercom-call-from-10` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 100 | L1624 / L1626 | *70 Auto Answer on button 71: lamp 88 = 1/0; intercom call identical with it on or off. |  |
| 85 | 2026-12-06_162823 | `line11-10button-on-tap_program-call-pickup-button-star85_then-pick-up-call-ringing-at-10` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 80 | L1647 / L1649 | *85 Call Pickup on button 70; pickup of a call ringing at 10: same words as #3. | NOTES cites it as `162824` (no such file). |
| 86 | 2026-12-06_163143 | `line11-10button-on-tap_automatic-line-selection_starstar_B-A_then-restore-A-B-C-D` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 70 | L1674 / L1676 | ** B A (twice), then ** A B C D: selected-line lamp follows the first listed line. |  |
| 87 | 2026-12-06_170827 | `line11-10button-on-tap_dnd-on-at-10_intercom-to-10_transfer-to-10_dnd-off` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 150 | L1780 / L1782 (T3) | DND on at 10: intercom to 10 gets no control word (busy); transfer parked at lamp 8 until DND off. | First test call never showed (L1797). First 2 s 'event' was the lamp scan (L1787). |
| 88 | 2026-12-06_171555 | `line11-10button-on-tap_dnd-on-at-10_transfer-to-10_wait-90s-for-return_dnd-off` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 180 | L1810 / L1812 (T3) | Transfer to DND station returns after 12.5 s with alert 97. | Label 'wait-90s': returned much sooner. 'dnd-off' not described. |
| 89 | 2026-12-06_172359 | `line11-10button-on-tap_dnd-toggle-at-10_plain-transfer-return_dnd-intercom-busy_dnd-transfer-return_dnd-off-delivers` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 240 | L1827 / L1829 (T3) | DND toggle invisible; plain and DND transfer both return ~15.6 s after the last digit; DND off delivers a parked transfer. | Longest capture (240 s, 149 MB csv). |
| 90 | 2026-12-06_173551 | `line11-10button-on-tap_transfer-return-count-star23_transfer-to-10-unanswered_return` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 100 | L1855 / L1861 (T11 run 1; abbreviated name) | Transfer Return *23: return 12.70 s after the last digit. | Cited with `_..._` ellipsis. |
| 91 | 2026-12-06_173829 | `line11-10button-on-tap_transfer-return-count-star21_transfer-to-10-unanswered_return` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L1869 (T11 run 2; abbreviated) | *21: return 0.65 s after the last digit. |  |
| 92 | 2026-12-06_173954 | `line11-10button-on-tap_transfer-return-count-star25_transfer-to-10-unanswered_return` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L1875 (T11 run 3; abbreviated) | *25: return 21.95 s; done on the speakerphone. | Undecodable frames 33.0-33.5 s (L1879). |
| 93 | 2026-12-06_174738 | `line11-10button-on-tap_transfer-return-off-star20_transfer-to-10-unanswered` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 75 | L1887 (T11 run 4; abbreviated) | *20: no return; alert 96 to the sender after ~60 s; sender takes the call back. |  |
| 94 | 2026-12-06_180552 | `line11-10button-on-tap_automatic-hold-release_hold-then-caller-hangs-up-after-20s` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 50 | L1900 / L1902 (T1) | Hold, far end hangs up after 20 s: 83=0, marker back, no alert. |  |
| 95 | 2026-12-06_180912 | `line11-10button-on-tap_voice-announce-disabled_off-hook-on-line-a_intercom-call-from-10` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L1915 / L1917 (T4) | Off hook on Line A with announce disabled, intercom call from 10: 81=4, new alert 0A once. |  |
| 96 | 2026-12-06_181526 | `line11-10button-on-tap_voice-announce-disabled_announced-transfer-from-10` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L1939 / L1948 (T5, corrected) | PLAIN transfer to a set with announce disabled: 97 rings only. | MISLABEL: not an announced transfer (L1941). |
| 97 | 2026-12-06_181731 | `line11-10button-on-tap_speaker-while-on-handset_group-listening_monitor-on-hold` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L1962 / L1964 (T8) | Speaker during a handset call: 18=4, 8E=1; hang up: 18=5 then 4; lift: 18=5, 8E=0. | Ends before the last hang-up. |
| 98 | 2026-12-06_181937 | `line11-10button-on-tap_recall-during-outside-call` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 40 | L1980 / L1982 (T7) | Recall (4E) during a call: no control word; line rings back after hang-up. |  |
| 99 | 2026-12-06_182211 | `line11-10button-on-tap_group-page-70-from-10_answered-by-lifting-handset` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 40 | L1996 / L1998 (T12) | Group page answered by lifting: 18=3->5, 81=6->3, 8E=0, 8A=8->1; twice. | Station 10's busy lamp is 8A here (see L2258). |
| 100 | 2026-12-06_182348 | `line11-10button-on-tap_hookswitch-flicks-during-outside-call_fast_quarter_half_one-second` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 40 | L2011 / L2013 (T19) | On-hook flicks of 50, 200, 450, 2000 ms: 50 ms ignored, >=200 ms ends the call. |  |
| 101 | 2026-12-06_182657 | `line11-10button-on-tap_conference-add-free-line-b-dial-101_hold-conference_retrieve-line-a` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2032 / L2034 (T9) | Conference + free line B, digits, Hold of both legs (7, 3, 8), one button retrieves both. | Hang-up during the hold not done (L2051). |
| 102 | 2026-12-06_182924 | `line11-10button-on-tap_conference-line-b_drop-line-b_conference-again-101_hold_hang-up_lift_line-a` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2054 / L2056 (T9) | Drop of an undialled leg; held conference with handset hung up; a leg released by itself. | No step-by-step account from Chris (L2057). |
| 103 | 2026-12-06_183326 | `line11-10button-on-tap_hold-outside-call-200s_count-hold-reminders` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 200 | L2078 / L2080 (T10) | Hold 190 s: alert 96 at 69.6, 132.5, 195.3 s (every 62.8 s). | Stray burst at 45.18 s (status word in the control slot). |
| 104 | 2026-12-06_185139 | `line11-10button-on-tap_automatic-line-selection-none_lift_incoming-call-lift_restore-A-B-C-D` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 70 | L2096 / L2098 (T13) | ** with no lines: marker stays on A until after the next call, then 83=0, 81=2. | PARTIAL: the idle 'lift' step was skipped (L2104). |
| 105 | 2026-12-06_185503 | `line11-10button-on-tap_outward-restricted_lift_line-a_dial-101_then-incoming-call` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L2116 / L2118 (T6) | Outward restricted: off hook normal, digits get nothing; incoming and intercom unaffected. |  |
| 106 | 2026-12-06_185757 | `line11-10button-on-tap_toll-restricted_lift_dial-101_hang-up_lift_dial-0` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 35 | L2138 / L2140 (T6) | Toll restricted: 1 0 1 and 0: no control word (tones withheld per Chris). |  |
| 107 | 2026-12-06_185941 | `line11-10button-on-tap_toll-restricted_control_lift_dial-5_hang-up_lift_dial-1` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 20 | L2159 / L2161 (T6) | Toll restricted control on the speaker: 5 sent, 1 withheld; identical on the data pair. |  |
| 108 | 2026-12-06_190225 | `line11-10button-on-tap_plug-in-with-tp-at-P_centre_unplug_plug-in-with-tp-at-T_centre` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 40 | L2176 / L2178 (T18) | Unplug (12 bit-15 polls), plug in at P (attach then program mode), unplug, plug in at T (fillers only until centre). | Junk bursts from plug transients. |
| 109 | 2026-12-06_190557 | `line11-10button-on-tap_line-b-removed-from-11_press-line-b_call-on-b-transferred-from-10_hold_hash-star` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 70 | L2200 / L2202 (T2, T17) | Line B removed: its key gets nothing; transferred Line B call = alert 97, no lamp; Hold; #* retrieves. | Marker on Line C unexplained (L2207). Plain transfer (L2221). |
| 110 | 2026-12-06_191715 | `line11-10button-on-tap_line-b-restored_call-on-b_announced-transfer-from-10_control` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2238 / L2240 | Line B back: plain transfer (97), then proper announced transfer (18=1 ..., 93, then 97). | Label says only 'announced-transfer'; holds both. |
| 111 | 2026-12-06_192057 | `line11-10button-on-tap_voice-announce-disabled_transfer-intercom-11-from-10_proper-announced-transfer` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 50 | L2262 / L2264 (T5) | Announced transfer to a set with announce disabled: 81=4, 97 at once, no 93/18=1; then an intercom call (0E). |  |
| 112 | 2026-12-06_192356 | `line11-10button-on-tap_announce-back-on_10-holds-line-a_marker-check_reprogram-selection-A-B-C-D_marker-check` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2297 / L2299 | Announce back on; with A busy the set takes C (B missing from selection); ** entry went wrong (C, D to Delayed Ring); re-entered. | MISLABEL/PARTIAL: second marker check not in capture (L2317-2320). |
| 113 | 2026-12-06_192704 | `line11-10button-on-tap_program-lines-c-and-d-back-to-ring` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 25 | L2321-2325 (inside the 19:23 entry) | Lines D and C stepped D -> 4 -> 6 back to Ring. | No heading of its own. |
| 114 | 2026-12-06_194818 | `line11-10button-on-tap_two-transfers-at-once_line-a-from-10_line-b-from-12` | .csv.txt | data pair | classic 10-button on tap, jack 11 (BIS-10 on 12) | 70 | L2335 / L2337 (T20) | Two transfers at once: newer takes lamp 6, older drops to 4, alert 97 restarts. | Stray burst 58.78 s. |
| 115 | 2026-12-06_195129 | `line11-10button-on-tap_intercom-from-10-answered_second-intercom-from-12_then-announce-from-10-unanswered_second-from-12` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2362 / L2364 | Second intercom call from 12: lamp 82 = 1 / 4; announced over a handset call; 0A when the speaker is busy. |  |
| 116 | 2026-12-06_195524 | `line11-10button-on-tap_on-outside-call_group-page-70-from-12` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 45 | L2397 / L2399 | Group page from 12 while on an outside call: 18=3, 81=4, 8E=1. |  |
| 117 | 2026-12-06_195855 | `line11-10button-on-tap_idle_group-page-70-from-12_group-now-10-11-12` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 30 | L2423 / L2425 | Group page from 12 to idle 11 (no caller lamp); answered and dropped by a 200 ms lift. |  |
| 118 | 2026-12-06_200005 | `line11-10button-on-tap_all-lines-busy_10-holds-a-b-c-and-sits-on-d_11-lifts_presses-line-a` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 60 | L2435 / L2437 (T14) | All four lines busy: no lamp at 2; off hook gets no control word; held line taken by its button. |  |
| 119 | 2026-12-06_200325 | `line11-10button-on-tap_tone-pulse-switch-on-pulse_dial-101_back-to-tone_dial-101` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 55 | L2457 / L2459 (T21) | Pulse then Tone dialling of 101: same key codes, no control word. |  |
| 120 | 2026-12-06_200627 | `line11-10button-on-tap_toll-restricted_switch-at-area-code_dial-1_0_55_20_21` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 55 | L2489 / L2491; corrected L2508-2528 | Toll restricted, five dial tries; switch 6 was UP (Area Code). | Label true only by accident: the switch was not moved for this take (L2510-2513); the L2489 heading is wrong. |
| 121 | 2026-12-06_201757 | `line11-10button-on-tap_toll-restricted_switch-6-down-toll-prefix_dial-1_0_55_20_21` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 50 | L2530 / L2532 | Same five tries with switch 6 DOWN (Toll Prefix). |  |
| 122 | 2026-12-06_202901 | `line11-10button-on-tap_line-selection-none_lift_hang-up_lift_dial-10_restore-A-B-C-D` | .csv.txt | data pair | classic 10-button on tap, jack 11 | 50 | L2564 / L2566 (T13) | No lines selected: 83=0, 81=2 at once; lift = 81=3; dial 10 places an intercom call; restore A B C D. | Stray burst 12.43 s. |
| 123 | 2026-12-06_203146 | `line10-bis34d-on-tap_idle-check-after-recabling` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 5 | L2589-2590 (abbreviated) | EMPTY: control unit was off; 0 V, no polls (257-byte csv). | FAILED/EMPTY. |
| 124 | 2026-12-06_203320 | `line10-bis34d-on-tap_idle-check-after-recabling-and-power-on` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 6 | L2591 (abbreviated) | 6 s idle after power-on: 240 polls, 0043, 83=2. |  |
| 125 | 2026-12-06_203434 | `line10-bis34d-on-tap_admin-by-hash01_select-station-by-dialling-11_star70_fourth-member-13-refused_administer` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 60 | L2595 / L2597 (T16) | Admin entered by #01; station selected by dialling 11; *70 shows 94/95/96 (group 11, 12, 13). | MISLABEL: 'fourth-member-13-refused' did not happen (L2598). |
| 126 | 2026-12-06_203952 | `line10-bis34d-on-tap_admin_star70_add-10-as-fourth-refused_remove-13_add-10_administer_read-back` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 60 | L2617 / L2619 (T15) | Group 70 -> 10, 11, 12 and read back; five presses of a fourth member: no control word. | Administer ignored after other programming keys (L2623). |
| 127 | 2026-12-06_204241 | `line10-bis34d-on-tap_after-power-cycle_admin_star70_read-back-group` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 70 | L2639 / L2641 | Power off 9.77 s; group 70 reads 11, 12, 13 again; 6.6 s before the CU acts after power-on. |  |
| 128 | 2026-12-06_204825 | `line10-bis34d-on-tap_set-line-d-delayed_announce-off_restrict-11-toll_power-cycle_read-back` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 110 | L2662 / L2664 | Line D delayed, announce off, station 11 restricted; power off 14.1 s; all three back to default. | MISLABEL: restriction set was outward, not toll (L2677). |
| 129 | 2026-12-06_205741 | `line10-bis34d_t22_admin-hash60-star90-101_btn10-star66_btn11-star95-hash60_btn12-star90-17-digits_btn13-star90-1-pause-0-stop-1` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 130 | L2743 / L2745 (T22, abbreviated) | #60 *90 101 without Administer; own Auto Dial -> 05/01; *66 dialled onto line A; Send Message to 11 left on. | MISLABEL/FAILED: 'filename describes the plan' (L2745). |
| 130 | 2026-12-06_210216 | `line10-bis34d_t22a_admin_hash60-star90-101_system-speed-dial` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 45 | L2756 / L2758 (T22a) | Admin #60 *90 101: no control word for any key. |  |
| 131 | 2026-12-06_210404 | `line10-bis34d_t22b_program_btn54-star66_btn5d-star95-hash60_btn65-star90-1-pause-0-stop-1_btn66-star90-17-digits` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 100 | L2766 / L2768 (T22b, abbreviated) | Buttons programmed: 54 *66, 5D *95 (no #60), 65 *90 1 Hold 0 Drop 1, 66 *90 + 17 digits: all silent. | MISLABEL: #60 not dialled for 5D (L2769). |
| 132 | 2026-12-06_210659 | `line10-bis34d_t22c_btn5d-star95-hash60_use-speed-dial-button_use-pause-stop-button_intercom-loudspeaker-page-button` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 90 | L2778 / L2780 (T22c, abbreviated) | 5D *95 #60 programmed; 5D does nothing; 65 dials like E3; 66 pressed by mistake; Loudspeaker Page button lamp 93=1. | 17-digit number went out to the PBX for 4 s (L2789). |
| 133 | 2026-12-06_211107 | `line10-bis34d_t22d_dial-hash60-on-hook_speed-dial-button_pause-stop-button-pressed-twice` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 55 | L2802 / L2804 (T22d, abbreviated) | #60 dialled on hook: 18=4, 8E=1, 83=3; 5D nothing; 65 twice (fresh start each time). | 'pressed-twice' is not a press while stopped (L2811). |
| 134 | 2026-12-06_211336 | `line10-bis34d_display-clock-buttons-pressed-left-to-right` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 30 | L2814 / L2816 | Four clock buttons pressed: all 1200 status words 0043. |  |
| 135 | 2026-12-06_211530 | `line10-bis34d_t19_flick-on-ringing-line-a_answer_hold_hang-up_flick-on-held_retrieve` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 65 | L2823 / L2825 (T19, abbreviated) | 100-125 ms off-hook flicks answer and end a ringing call; held line; lamp A for 0.85 s. |  |
| 136 | 2026-12-06_212132 | `line10-bis34d_t7_call-101-on-line-a_line11-bridges_recall-on-line10` | .csv.txt | data pair | BIS-34D on tap, jack 10 (10-button on 11, BIS-10 on 12) | 45 | L2844 / L2846 (T7) | Recall with station 11 bridged (lamp F): no control word; twice. | Corrupt burst 12.33 s. |
| 137 | 2026-12-06_212551 | `line10-bis34d_pins4-5_tones_outside-dial-tone_dtmf-5_intercom-dial-tone` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 35 | L2857 / L2860 (abbreviated) | Outside dial tone 350+440 Hz, DTMF 5 (768.6+1332.2 Hz, 0.85 s), reorder, intercom dial tone 355.1 Hz. |  |
| 138 | 2026-12-06_212819 | `line10-bis34d_pins4-5_tones_intercom-call-11_group-page-70_intercom-call-15-empty-jack` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 45 | L2875 / L2877 | Caller's side: announce beep 651.1 Hz 0.32 s; group page silent; busy tone 488.3 Hz 0.525/0.52 s. |  |
| 139 | 2026-12-06_213658 | `line10-bis34d_pins4-5_tones_intercom-ringback-to-11-announce-off_three-short-dtmf-5` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 40 | L2890 / L2892 (heading says 21:32; name abbreviated) | Intercom ringing tone 434.1 Hz, 1.05 s on per 4.21 s, eight bursts. | MISLABEL: DTMF taps not done (L2893). Heading time 4 min off the file stamp. |
| 140 | 2026-12-06_213847 | `line10-bis34d_pins4-5_tones_redo_intercom-ringback-to-11-announce-off_three-short-dtmf-5` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 40 | L2901 / L2903 (heading says 21:34) | Ringing tone again; three DTMF 5 taps of 80/80/77.5 ms. | Heading time off the file stamp. |
| 141 | 2026-12-06_220146 | `line10-bis34d_pins4-5_tones_all-12-dtmf-keys-on-dead-line-c_speed-dial-hash60` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 40 | L2925 / L2927 (abbreviated) | All twelve DTMF keys on dead line C (table of frequencies). | MISLABEL: '#60' part not reached (L2928). |
| 142 | 2026-12-06_220330 | `line10-bis34d_pins4-5_tones_speed-dial-hash60-dials-101-on-speaker` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 22 | L2962 (bullet, abbreviated) | Nothing useful: #60 did nothing (number lost at power-off). | FAILED. |
| 143 | 2026-12-06_220441 | `line10-bis34d_pins4-5_tones_speed-dial-hash60_then-5-on-line-a_then-5-on-line-c` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 35 | L2966 / L2968 (abbreviated) | #60 twice: stored digits 55-75 ms, ~105 ms per digit; two hand-keyed 5s, both on a dead line. | MISLABEL: neither 5 was on live line A (L2980). |
| 144 | 2026-12-06_220903 | `line10-bis34d_pins4-5_tones_5-on-line-a-with-dial-tone_then-5-on-dead-line-c` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 22 | L2984 / L2986 | 5 on line A (768.5+1332.1) and on line C (771.3+1336.9) in one recording. | tools/dtmf_bursts.py mis-segments this file (see 3). |
| 145 | 2026-12-06_221602 | `mic-laptop_line10-bis34d_outside-ring-line-a_unanswered` | .wav | microphone | laptop mic at BIS-34D, jack 10 (other sets unplugged) | 35.88 | L3002 / L3004 (cited as `2216xx`) | Outside ring x7, clipped (mic input at 1.00). | FAILED for levels (3.4 % of samples at full scale). |
| 146 | 2026-12-06_222242 | `mic-laptop_line10-bis34d_outside-ring_hold-key-chirp-x3_program-reminder-x2` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 61.89 | L3020 (one clause) | Earlier take: three rings and one more event. | SUPERSEDED by 222345; 0.57 % clipped. Not cited by name. |
| 147 | 2026-12-06_222345 | `mic-laptop_redo_line10-bis34d_outside-ring_hold-key-chirp-x3_program-reminder-x2` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 61.95 | L3014 / L3019 | Ring x7 (1.20-1.27 s per 5.12 s), Hold key = clicks only, reminder x2 (0.605 s). | Volume changed mid-take: levels not comparable. 'chirp' in the label turned out to be a click. |
| 148 | 2026-12-06_222723 | `mic-laptop_line12-bis10-only_outside-ring_hold-key-x3_program-reminder-x2` | .wav | microphone | laptop mic at BIS-10, jack 12 (only set plugged in) | 61.89 | L3037 / L3039 | Ring x8 (1.22 s per 5.12 s), Hold clicks, reminder x3 (0.59 s, 10 dB lower). | Label says reminder x2; three in file. |
| 149 | 2026-12-06_223016 | `mic-laptop_line12-bis10_intercom-ring-from-10_then-transfer-ring-from-10` | .wav | microphone | laptop mic at BIS-10, jack 12 | 79.87 | L3051 / L3053 | Intercom ring x4 (steady 758 Hz, 0.60 s), outside ring x2, transfer ring x3 (0.18 + gap + 0.6 s). | Caller 'taken to be' line 10; VAD at 12 not verified on the wire. |
| 150 | 2026-12-06_223345 | `mic-laptop_take1-with-pins4-5_line10-bis34d_hold-click_intercom-ring-from-12_program-reminder_outside-ring_transfer-ring-from-12` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 103.87 | L3068 / L3071 (cited as `2233xx`) | Take 1 mic: Hold click, intercom ring x3, reminder x2, outside ring x2, transfer ring x3. | PAIR with 223345 pins4-5: mic = AD3 + about 3.4 s. |
| 151 | 2026-12-06_223345 | `pins4-5_take1-with-mic_line10-bis34d_hold-click_intercom-ring-from-12_program-reminder_outside-ring_transfer-ring-from-12` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 100 | L3072, L3082 | Take 1 wire: pins 4-5 silent (1.5 mV) through every ring and beep. | PAIR (see mic row). |
| 152 | 2026-12-06_223735 | `mic-laptop-at-line12_sync_line10-calls-12_clap_ringback-on-10_vs_ring-at-12` | .wav | microphone | laptop mic at BIS-10, jack 12 | 51.88 | L3087 / L3089 (cited as `2237xx`) | Sync take mic: click, clap, rings at 12 every 5.11-5.16 s. | PAIR with 223736: mic = AD3 + 2.90 s. |
| 153 | 2026-12-06_223736 | `line10-pins4-5_sync_line10-calls-12_clap_ringback-on-10_vs_ring-at-12` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 46 | L3090 | Sync take wire: caller's ringing tone at 10, 1.055 s per 4.205 s. | PAIR (see mic row). Stamp differs by 1 s from its mic file. |
| 154 | 2026-12-06_224021 | `mic-laptop_take2-with-data-pair_line10-bis34d_hold-click_intercom-ring-from-12_program-reminder_outside-ring_transfer-ring-from-12` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 105.88 | L3104 / L3106 | Take 2 mic. | PAIR with 224021 data: mic = data + 2.87 s (Hold click). |
| 155 | 2026-12-06_224021 | `take2-with-mic_line10-bis34d_hold-click_intercom-ring-from-12_program-reminder_outside-ring_transfer-ring-from-12` | .csv.txt | data pair | BIS-34D, jack 10 | 100 | L3107 | Take 2 data: 0E x3, 83 x2, 8F x2, 97 x3, each matched to its sound. | PAIR. |
| 156 | 2026-12-06_224934 | `mic-laptop_take3-with-data-pair_line10-bis34d-alone_hold-click_signal-beep-own-button_call-waiting_hold-reminder` | .wav | microphone | laptop mic at BIS-34D, jack 10 (line 12 unplugged) | 129.88 | L3135 / L3138 | Take 3 mic. | PAIR with 224935: mic = data + 2.917 s (five key clicks). |
| 157 | 2026-12-06_224935 | `take3-with-mic_line10-bis34d-alone_hold-click_signal-beep-own-button_call-waiting_hold-reminder` | .csv.txt | data pair | BIS-34D, jack 10 | 125 | L3137 | Take 3 data: 05 (own button), 8F, 8B once, new code 92 (hold reminder to an off-hook set). | PAIR. Handset never on hook 16.3-119.3 s, so 'hold-reminder' is the off-hook form. |
| 158 | 2026-12-06_225745 | `mic-laptop_take4-with-data-pair_line10-bis34d-alone_hold-click_answer-line-a_hold_handset-down_hold-reminder-on-hook` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 99.88 | L3163 / L3166 (cited as `2258xx`) | Take 4 mic. | PAIR with 225745 data: mic = data + 2.90 s. NOTES cites the stamp as 2258xx. |
| 159 | 2026-12-06_225745 | `take4-with-mic_line10-bis34d-alone_hold-click_answer-line-a_hold_handset-down_hold-reminder-on-hook` | .csv.txt | data pair | BIS-34D, jack 10 | 95 | L3165 (cited as `2258xx`) | Take 4 data: Hold, on hook 11.746 s, alert 96 once at 73.394 s. | PAIR. First start at 22:57 deleted (L3166). |
| 160 | 2026-12-06_230207 | `mic-laptop_take5-with-data-pair_line10-bis34d_hold-click_program-mode_speaker-x8_all-personalized-rings` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 84.89 | L3207 / L3210 | Take 5 mic: 17 reminder sounds, eight ring patterns. | PAIR with 230208: mic = data + 2.958 s (or 2.88). |
| 161 | 2026-12-06_230208 | `take5-with-mic_line10-bis34d_hold-click_program-mode_speaker-x8_all-personalized-rings` | .csv.txt | data pair | BIS-34D, jack 10 | 80 | L3209 | Take 5 data: Speaker x8 in P: 83, A3, C3, E3, 03, 23, 43, 63, 83. | PAIR. Hold marker fell before the data started. Analysed by a subagent; scratch scripts not kept. |
| 162 | 2026-12-06_230454 | `mic-laptop_take6-with-data-pair_line10-bis34d_hold-click_subdued-intercom-beep-from-12_announce-on_announced-transfer-from-12` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 124.89 | L3181 / L3184 (abbreviated; heading says 23:05) | Take 6 mic. | PAIR with 230454 data: mic = data + 3.00 s (from two 8F rings). |
| 163 | 2026-12-06_230454 | `take6-with-mic_line10-bis34d_hold-click_subdued-intercom-beep-from-12_announce-on_announced-transfer-from-12` | .csv.txt | data pair | BIS-34D, jack 10 | 120 | L3183 (abbreviated) | Take 6 data: 0A once, 83, plain transfer 97, announced transfer 93, then 97. | PAIR. NOTES says no Hold marker; the data has key 63 at 1.200-1.350 s (mic shows no click near 4.2 s). |
| 164 | 2026-12-06_230946 | `mic-laptop_take7-with-data-pair_line10-bis34d_hold-click_signal-beep-on-hook_signal-beep-off-hook_announce-beep-from-12-x2` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 54.87 | L3252 / L3255 (abbreviated; heading says 23:12) | Take 7 mic. | PAIR with 230946 data: mic = data + about 2.85 s (+-0.08). |
| 165 | 2026-12-06_230946 | `take7-with-mic_line10-bis34d_hold-click_signal-beep-on-hook_signal-beep-off-hook_announce-beep-from-12-x2` | .csv.txt | data pair | BIS-34D, jack 10 | 50 | L3254 (abbreviated) | Take 7 data: 05 on hook, 01 off hook, two voice-announce calls from 12. | PAIR. |
| 166 | 2026-12-06_231452 | `mic-laptop_take8-with-data-pair_line10-bis34d_hold-click_announce-beep-from-12-x2_speaker-volume-up` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 39.89 | L3270 / L3273 (abbreviated; heading says 23:18) | Take 8 mic: announce beeps 651 Hz, 0.345 s. | PAIR with 231453: offset not measured (assumed 2.9 +-0.1). |
| 167 | 2026-12-06_231453 | `take8-with-mic_line10-bis34d_hold-click_announce-beep-from-12-x2_speaker-volume-up` | .csv.txt | data pair | BIS-34D, jack 10 | 35 | L3272 (abbreviated) | Take 8 data: two voice-announce calls from 12; call to 12; P entered at 34.2 s (83). | PAIR. No Hold key in the data. The P visit at the end is not in NOTES. |
| 168 | 2026-12-06_232905 | `mic-laptop_take9-with-data-pair_line10-bis34d_hold-click_choose-ring-1_outside-ring-x3` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 64.87 | L3290 / L3292 | Take 9 mic only: reminders in ring 1 (H L L), outside ring = M 0.6 s + H 0.2 s + L 0.45 s. | MISLABEL: 'with-data-pair' but there is NO data file (AD3 not connected). |
| 169 | 2026-12-06_233356 | `mic-laptop_take9b-with-data-pair_line10-bis34d-alone_hold-click_reminder-x2_outside-ring-x3_ring-choice-1` | .wav | microphone | laptop mic at BIS-34D, jack 10 (line 12 unplugged) | 64.9 | L3340 / L3343 (abbreviated) | Take 9b mic. | PAIR with 233356 data: mic = data + 4.40 s (from ring words). |
| 170 | 2026-12-06_233356 | `take9b-with-mic_line10-bis34d-alone_hold-click_reminder-x2_outside-ring-x3_ring-choice-1` | .csv.txt | data pair | BIS-34D, jack 10 | 60 | L3342 | Take 9b data: reminder 0x0023 x2, outside ring 0x002F x3 (ring choice 1 on the wire). | PAIR. Hold marker before the data started. |
| 171 | 2026-12-06_234331 | `mic-laptop_take10-with-data-pair_line10-bis34d_hold-click_line12-answers-line-a-and-transfers-to-10_transfer-ring-x3_ring-choice-1` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 64.87 | L3384 / L3388 (added 23:46) | Take 10 mic: no ring recorded (microphone muted; first sound at 54.5 s). | FAILED (mic). PAIR with 234331 data; no offset possible. |
| 172 | 2026-12-06_234331 | `take10-with-mic_line10-bis34d_hold-click_line12-answers-line-a-and-transfers-to-10_transfer-ring-x3_ring-choice-1` | .csv.txt | data pair | BIS-34D, jack 10 | 60 | L3388 (abbreviated) | Take 10 data: outside ring 2F once, transfer ring 0x0037 x3 (ring choice 1 on a type-17 alert). | PAIR. New alert code 37. |
| 173 | 2026-12-06_234457 | `mic-laptop_take10b-with-data-pair_line10-bis34d_hold-click_line12-answers-line-a-and-transfers-to-10_transfer-ring-x3_ring-choice-1` | .wav | microphone | laptop mic at BIS-34D, jack 10 | 64.87 | L3390 (abbreviated) | Take 10b mic: ring M,H,(M); transfer ring = M 0.30-0.35 s, silence, H 0.2 s, L 0.5 s. | PAIR with 234457 data: mic = data + 2.81 s. |
| 174 | 2026-12-06_234457 | `take10b-with-mic_line10-bis34d_hold-click_line12-answers-line-a-and-transfers-to-10_transfer-ring-x3_ring-choice-1` | .csv.txt | data pair | BIS-34D, jack 10 | 60 | L3389 (abbreviated) | Take 10b data: 2F once, 37 x3 (14.143, 19.267, 24.442 s). | PAIR. Corrupt poll at 59.39 s (capture end). |
| 175 | 2026-12-06_234806 | `line10-bis34d_pins4-5_take11_dtmf-key-5-on-lines-a-b-c-d` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 50 | L3407 / L3409; second entry L3433 (added 23:53) | Take 11: DTMF 5 on lines A, B, C, D (768.5-771.3 + 1332.1-1337.1 Hz); from 33.2 s intercom dial tone then a 434 / 651 Hz alternating error tone. | Arrived during the audit. The error tone at the end is outside the label; one recording, no data pair. |
| 176 | 2026-12-06_235254 | `line10-bis34d_pins4-5_take12_intercom-to-12-with-dnd-on_busy-tone` | .npz.png.wav | audio pair 4-5 | AD3 on pins 4-5, jack 10 (BIS-34D) | 25 | L3453 / L3455 (added 23:53) | Take 12: first intercom call to 12 goes through (announce beep 651 Hz); second, with Do Not Disturb on at 12, gets the 488 Hz busy tone. | Arrived during the audit. Label partly wrong: DND was off for the first call (L3458). |
| 177 | - | `myworkspace` | .dwf3work | other | - |  | none | WaveForms workspace file from 2026-12-04 23:49 (the screenshots' session). | NEVER MENTIONED in any .md. |

### 1.3 Flags

#### 1.3.1 Captures never mentioned in NOTES.md

Only one file has no mention of any kind: `captures/myworkspace.dwf3work` (WaveForms
workspace, 859 KB, 2026-12-04 23:49; no `.md` in the project names it).

Every capture has an entry, but 55 of the 177 stems are never cited by their full
name, so a search for the file name finds nothing: the six with a wrong stamp (1.3.2)
and 49 that are found only by clock time or a fragment:

- by glob: `2026-12-05_234746`, `2026-12-05_234909` (L592, L607 write `2347*`, `2349*`);
- by "xx" placeholder: `221602` (L3004 `2216xx`), `223345` mic (L3071 `2233xx`),
  `223735` (L3089 `2237xx`), `225745` both files (L3165 `2258xx`, wrong minute);
- by `...` ellipsis or cut-off name: `013704`, `013812` (L939-941), `014442` (L953),
  `173551`, `173829`, `173954`, `174738` (L1861-1887), `203146`, `203320` (L2590-2591),
  `205741`, `210404`, `210659`, `211107`, `211530` (L2745-2825), `212551` (L2860),
  `213658` (L2892), `213847` (L2903), `220146` (L2927), `220330` (L2962), `220441`
  (L2968), `223345` pins 4-5 (L3072), `223736` (L3090), both `224021` files
  (L3106-3107), `224934` (L3138), `224935` (L3137), `230207` (L3210), both `230454`
  files (L3183-3184), both `230946` files (L3254-3255), `231452`, `231453`
  (L3272-3273), `233356` mic (L3343), `234331`, `234457` (L3388-3390);
- by one clause only: `222242` ("the 22:22:42 take before it", L3020);
- the three `*_call-only_clip.wav` files (L955, as a glob);
- `192704` has no heading of its own (it is inside the 19:23 entry, L2321-2325).

#### 1.3.2 NOTES.md cites a file name that does not exist

| NOTES line | Name as written | File that exists |
|---|---|---|
| L1194 | `2026-12-06_022903_line10_call-pickup_intercom-hash3-11_while-line-A-rings.*` | `2026-12-06_022902_...` |
| L1213 | `2026-12-06_023043_line10_call-pickup_intercom-first_hash3-11_while-line-A-rings.*` | `2026-12-06_023042_...` |
| L1439 | `2026-12-06_153232_line11-10button-on-tap_button-free-star31_offhook_incoming-call_back-to-star34.*` | `2026-12-06_153237_...` |
| L1492 | `2026-12-06_153913_line11-10button-on-tap_receives-transfer-from-10_answers.*` | `2026-12-06_153912_...` |
| L1586 | `2026-12-06_160152_line11-10button-on-tap_receives-announced-transfer-from-10_answers.*` | `2026-12-06_160151_...` |
| L1649 | `2026-12-06_162824_line11-10button-on-tap_program-call-pickup-button-star85_then-pick-up-call-ringing-at-10.*` | `2026-12-06_162823_...` |
| L3165 | `2026-12-06_2258xx_take4-with-mic_...` | `2026-12-06_225745_take4-with-mic_...` (22:57, not 22:58) |

The rest of each name is right; only the seconds (or minute) differ. Checked by
matching every time-stamped name in NOTES.md against the folder.

Entry headings whose clock time is not the file's time stamp (a search by heading time
misses the file):

| NOTES heading | File stamp |
|---|---|
| L2890 "21:32 audio capture: intercom ringing tone" | `213658` (21:36:58) |
| L2901 "21:34 audio capture: ringing tone again" | `213847` (21:38:47) |
| L3163 "22:58 take 4" | `225745` |
| L3181 "23:05 take 6" | `230454` |
| L3252 "23:12 take 7" | `230946` |
| L3270 "23:18 take 8" | `231452` / `231453` |

(L2987 says the times of "the three entries above" were corrected to the file clock;
that covers 22:01-22:04, not these.) Entries out of time order in the file: 15:43
before 15:42 (L1509/L1529), 19:25 before 19:23 (L2284/L2297), 20:10 before 20:06
(L2481/L2489), take 6 before take 5 (L3181/L3207).

Other references that lead nowhere inside the project: scratch scripts `ring8_*.py`
"not kept" (L3211), the source of the take 5 numbers; `~/Downloads/IMG_7918.jpg`
(L1328; exists, outside the project).

Recordings that NOTES.md says were made and then discarded (no file, by design): a
take killed unwritten at about 01:39 (L942); cancelled first attempts at 00:59 (L825),
01:1x (L859), 02:4x (L1289), 15:2x (L1413); the silent first microphone recording at
22:14 (L2998); the partial microphone file of the first take 4 start (L3166).

#### 1.3.3 File name says something the capture does not hold

"The filename describes the plan" is said outright at L1549 and L2745 and holds for
about a quarter of the files. All cases I found in NOTES.md:

| Capture | Label claims | NOTES.md says | Line |
|---|---|---|---|
| `2026-12-05_003355` | `..._dialpad` | dial pad not pressed | L270 |
| `2026-12-05_222201` | `..._top-buttons_...` | step skipped | L476, L481 |
| `2026-12-05_233244` | `unanswered-return` | station 10 took Line A at 35.97 s; what it did was "not described" | L544-551 |
| `2026-12-05_233922` | `..._restore` | restore step not in the capture | L585 |
| `2026-12-05_234746` | `..._unanswered` | answered at 35.1 s | L603 |
| `2026-12-06_000744` | `program-dnd-star71-on-button-67_dnd-on_...` | wrong buttons (7A, 72); DND never on; the call rang | L668-677 |
| `2026-12-06_001108` | `..._dnd-off` | no second press in the capture | L691 |
| `2026-12-06_001956` | `on-hook-then-off-hook` | off-hook step missing | L733 |
| `2026-12-06_005634` | `then-drop-line-b` | Line A dropped first | L816 |
| `2026-12-06_011212` | `administer-busy-line` | refusal not triggered | L871 |
| `2026-12-06_014442` | `two-calls_...` | one call; "I did it wrong" | L953 |
| `2026-12-06_015741` | speakerphone call steps | the pair stayed silent; steps unconfirmed | L1000-1002 |
| `2026-12-06_020015` | `group-page-from-11_intercom-70` | not a group page: 70 gave busy, Chris dialled 10 | L1013 |
| `2026-12-06_022902` | `call-pickup_...` | not a pickup: the call was answered | L1206 |
| `2026-12-06_023736` | `line11-10button-on-tap_...` | from 55.8 s a display set is on the tap | L1277 |
| `2026-12-06_154242` | `hash24-redial_hash23-saved_hash60-speed-dial` | only `#24`; `*23` typed for `#23`; no `#60` | L1532-1544 |
| `2026-12-06_154814` | `personal-speed-dial-hash01_...` | nothing stored, plan not carried out | L1549-1560 |
| `2026-12-06_181526` | `announced-transfer-from-10` | plain transfer | L1941 |
| `2026-12-06_185139` | `..._lift_...` | idle lift skipped | L2104 |
| `2026-12-06_192356` | `..._marker-check` (second) | not in the capture; first `**` entry went wrong | L2308-2320 |
| `2026-12-06_203434` | `fourth-member-13-refused` | did not happen | L2598 |
| `2026-12-06_204825` | `restrict-11-toll` | one press = outward restricted | L2677 |
| `2026-12-06_205741` | whole T22 plan | not as scripted, no T22 result | L2745-2754 |
| `2026-12-06_210404` | `btn5d-star95-hash60` | `#60` not dialled | L2769 |
| `2026-12-06_211107` | `pause-stop-button-pressed-twice` | two fresh starts, not a press while stopped | L2810-2812 |
| `2026-12-06_213658` | `three-short-dtmf-5` | taps not done | L2893 |
| `2026-12-06_220146` | `..._speed-dial-hash60` | not reached | L2928 |
| `2026-12-06_220441` | `then-5-on-line-a_then-5-on-line-c` | neither 5 was on a live line A | L2980 |
| `2026-12-06_222723` | `program-reminder-x2` | three reminders | L3047 |
| `2026-12-06_224934/5` (take 3) | `hold-reminder` | handset never on hook, so it is the off-hook form (code 92) | L3142 |
| `2026-12-06_232905` (take 9) | `take9-with-data-pair` | no data file exists | L3293 |
| takes 5, 8, 9b | `hold-click` | no Hold key in the data file | L3213, L3273, L3343 |
| `2026-12-06_235254` (take 12) | `intercom-to-12-with-dnd-on` | DND was off for the first of the two calls | L3458 |
| `2026-12-06_234806` (take 11) | `dtmf-key-5-on-lines-a-b-c-d` | also holds an intercom error tone at 33-36 s | L3433 |

Two labels that look wrong but are right: `2026-12-06_200627 ..._switch-at-area-code`
(the switch was not moved for that take, L2510, but it had been at Area Code all
along, L2524; the heading at L2489 is the wrong part), and
`2026-12-06_013704 ..._CLIPPED-low-range` / `013812 ..._idle-only_no-call-made` (named
after the fact).

One NOTES statement that the capture contradicts (checked): L3185 says of take 6 "no
Hold marker was pressed". `2026-12-06_230454_take6-with-mic_...txt` has status `0063`
(Hold, on hook) from 1.200 to 1.350 s. `tools/mic_events.py` at threshold 0.003 finds
no click near the expected 4.2 s in the microphone file, so the marker is unusable all
the same, but for a different reason than stated.

One early NOTES reading that the capture does not support (checked): L157 says "a new
address 01 also appeared" in `2026-12-04_235323`, and L749 later explains it as "word
`0001`". The `.txt` has no control word with address 01 and no `0001`. Its last line is
a burst cut off by the end of the recording, printed as `C 00010 ... len=5`. The same
artefact in `2026-12-05_235934` prints as `C 0001 ... len=4`, which looks exactly like
alert 01. This looks like the origin of "address 01"; I did not find another candidate.

#### 1.3.4 Failed, empty, aborted or superseded takes

| Capture | State | Line |
|---|---|---|
| `2026-12-06_203146` | empty: control unit was off, 0 polls, 257-byte `.csv` | L2589 |
| `2026-12-06_013704` | clipped (range too low), unusable | L939 |
| `2026-12-06_013812` | idle only, started early | L941 |
| `2026-12-06_014442` (+ clip) | wrong procedure | L953 |
| `2026-12-06_000744` | wrong button, nothing of the plan | L668 |
| `2026-12-06_022902` | not the test intended (useful by-product: failed pickup) | L1206 |
| `2026-12-06_154242` | started late, a third of the plan | L1532 |
| `2026-12-06_154814` | plan not carried out (by-product F8) | L1549 |
| `2026-12-06_181526` | wrong key sequence (by-product: plain transfer to a set with announce off) | L1941 |
| `2026-12-06_205741` | not as scripted | L2745 |
| `2026-12-06_220330` | nothing useful (stored number lost at power-off) | L2962 |
| `2026-12-06_221602` | microphone clipped: 3.4 % of samples at full scale (checked) | L3005 |
| `2026-12-06_222242` | superseded by `222345`; 0.57 % clipped (checked) | L3020 |
| `2026-12-06_232905` | microphone only, AD3 not connected | L3293 |
| `2026-12-06_234331` mic | no ring recorded: microphone muted (checked: first sound at 54.5 s) | L3388 |

All other microphone files show "peak 1.00" too, but only in the first 0.6 s (the
start-up pop that `mic_events.py` skips); `222345` peaks at 0.11.

#### 1.3.5 Simultaneous recordings and their clock offsets

Offset = microphone time minus wire time, as NOTES.md gives it.

| Take | Mic file | Wire file | Wire | Offset | How measured | Line |
|---|---|---|---|---|---|---|
| 1 | `223345` | `223345` | pins 4-5 | about 3.4 s | not stated | L3074 |
| sync | `223735` | `223736` | pins 4-5 | 2.90 s | off-hook click and clap agree to 30 ms | L3092 |
| 2 | `224021` | `224021` | data | 2.87 s (+-15 ms) | Hold key 0.661 s, click 3.524 s | L3110 |
| 3 | `224934` | `224935` | data | 2.917 s | five key clicks, spread 10 ms over 113 s | L3141 |
| 4 | `225745` | `225745` | data | 2.90 s | 8F word against ring onset | L3168 |
| 5 | `230207` | `230208` | data | 2.958 s (or 2.88) | eight Speaker key clicks | L3214 |
| 6 | `230454` | `230454` | data | 3.00 s (+-0.02) | two 8F rings | L3186 |
| 7 | `230946` | `230946` | data | about 2.85 s (+-0.08) | Hold key, click of the pair unknown | L3255 |
| 8 | `231452` | `231453` | data | not measured (2.9 +-0.1 assumed) | - | L3273 |
| 9 | `232905` | none | - | - | - | L3293 |
| 9b | `233356` | `233356` | data | 4.40 s | ring words | L3344 |
| 10 | `234331` | `234331` | data | none (mic muted) | - | L3388 |
| 10b | `234457` | `234457` | data | 2.81 s | not stated | L3390 |

"Take 11" and "take 12" (`234806`, `235254`) are single pins 4-5 recordings; the word
"take" in their names does not mean a pair.

Notes for whoever builds an alignment tool:

- Eight of eleven offsets are 2.8-3.0 s, but 3.4 and 4.4 s occur, so a constant cannot
  be assumed.
- `capture_atl.py` takes the file-name stamp at line 135, before `record()`, which
  opens the device and sleeps 2 s (line 63) before starting. So sample 0 of a wire
  file is at least 2 s later than its name says, and the wall-clock time of sample 0 is
  not stored anywhere. That fits the 2.8-3.0 s if both recordings were launched
  together (my inference; I did not see the launch commands).
- Three different markers were used (key click, clap, alert word against sound). The
  alert-word method leans on the set starting to sound within one poll of an 8F / 0E /
  97 word (L3123); type 03 starts 0.6 s late (L3119).
- Microphone files run about 5.9 s longer than their wire files (for example 105.88 s
  against 100 s).
- The microphone-to-wire pairs before take 2 are against the **audio** pair, where
  there is no key code to align on.

#### 1.3.6 Naming inconsistencies in the folder

- Tapped position is written `jack11_bis34d` (2026-12-05 22:22 to 2026-12-06 01:24),
  no position at all (2026-12-04 and 2026-12-05 00:23-13:41: all jack 10), `line10`
  (2026-12-06 02:20-15:26), `line11-10button-on-tap` (15:32-20:29),
  `line10-bis34d-on-tap` (20:31-20:48), `line10-bis34d` (20:57 on). "line10" means
  station jack 10; it collides with "Line A-D" (outside lines) in the same names.
- The set on jack 11 is "10button" everywhere; by L319 ("it's not a bis10") and the
  dead Line B red lamp (L441, L1679) it is the classic 10-button set.
- Audio files carry the pins either before or after the station
  (`pins7-8_line10_...`, `line10-bis34d_pins4-5_...`, `line10-pins4-5_...`).
- `tap-check` captures (`023529`, `153158`) and idle checks (`203146`, `203320`) use
  different words for the same thing.
- The first two scripted captures are at 1 MS/s, all others at 0.4 MS/s.
- Names are up to 152 characters long.
- 337 of the 358 files and the folder itself are world-writable (`-rw-rw-rw-`,
  `drwxrwxrwx`). I do not know why; possibly deliberate.

#### 1.3.7 Decoder artefacts present in the `.txt` files

Three things in the decoded text look like data and are not. They matter because
`timeline.py` and the alert one-liner in `CLAUDE.md` both trip on them (section 3).

1. **A burst cut off at the end of a recording** is printed as a bit string. If it is
   4 bits long it is indistinguishable from a hex word: `2026-12-05_235934`, last line
   `C 0001  S -  len=4 no-reply` (phantom alert 01).
2. **A missed control burst** makes the set's status word land in the control column:
   `C 0042 2b  S -  no-reply` with a gap of 0.69 ms. Found in `023736` (3 lines),
   `140241`, `153709`, `154814`, `163143`, `183326`, `202901`, `203952`, `234457`; as
   `C 0142` / `C 0143` in `194818` and `212132`. NOTES.md calls these "stray burst"
   (L2081, L2338, L2567, L2620). Note that `0043` is also a genuine alert word (ring
   choice 2 reminder, in `235336` and `230208`); the genuine ones have a status reply.
3. Plug and unplug transients decode as junk frames of odd length (`134154`, `190225`,
   `173954` 33.0-33.5 s).

#### 1.3.8 What the scan of all 123 decoded files shows

For the index (checked by `census.py`, clean 24-bit control words only):

- Alert bytes seen and where (count of words / files): 01 (4/3), 03 (4/2), 05 (16/8),
  0A (3/3: `180912`, `195129`, `230454`), 0E (8/3: `233922`, `192057`, `224021`), 23
  (6/3), 2F (5/3: `233356`, `234331`, `234457`), 37 (6/2: `234331`, `234457`), 43
  (4/2), 63 (4/2), 83 (135/40), 8B (3/3: `005158`, `005634`, `224935`), 8F (68/45), 92
  (1/1: `224935`), 93 (5/4: `160151`, `161045`, `191715`, `230454`), 96 (7/5:
  `235934`, `000351`, `174738`, `183326`, `225745`), 97 (55/18), A3 (12/3), BE (1/1:
  `002832`), C3 (4/2), D6 (9/2: `011535`, `012437`), E3 (4/2). 22 distinct bytes.
- Lamp values seen: 0 1 2 3 4 5 6 7 8 A D F. Never seen: 9, B, C, E. Value A only in
  `005634` and `211530`; F only in `010019` and `212132`; D in seven files.
- Address 18 values: 5 (all), 4 (15 files), 1 (14), 3 (4). Other addresses that
  occur: 19=0 (every data file), 80=0, 90=0, A0=0 (43 files; only ever written 0).
  `14=2` and `14=3` (once each, `194818`, `212132`) are the status-in-control-slot
  artefact. Single polls with bit 15 inside a live session (`023736` x2, `140832`,
  `173954` x2, `212132`) are glitch polls or set swaps, not timeouts.
- Polls with bit 15 after a set stops answering: a run of 12 in `190225` (twice); 10
  decoded in `134154`, where the two polls before them are lost in the unplug
  transient. The power-up words `9000` x12 (`133529`, `222201`) are the same count.
  See row A2 in section 2.

## 2. SCENARIOS.md check

### 2.1 Row by row

"Capture" gives the stamp(s) of the file(s) that show the row; all exist. Stamps
without a date are 2026-12-06. Verdicts: OK = file exists and the NOTES.md entry says
what the row says; the others are explained.

| Row | Evidence as written | Capture(s) | Verdict |
|---|---|---|---|
| A1 | D1 | `2026-12-05_133529` (10.74 s), `2026-12-05_134154`, `2026-12-05_222201`, `2026-12-05_223640`; `190225` | OK. "D1" hides four captures. `190225` shows a different word order on attach (19=0, 18=5 first). |
| A2 | D1 | `2026-12-05_134154` (125.45 s); `190225` | **STALE**: "10 polls with bit 15". `190225` has 12, twice (L2183; checked). The 10 of `134154` follow two polls lost in the transient (checked). |
| A3 | D1 | `2026-12-05_133529`, `2026-12-05_222201` | OK. Power-up with a set attached (0000, pause, 1000, fillers, no 9000; L427, L2645) has no row. |
| A4 | every capture | - | OK |
| A5 | D1 | `2026-12-05_133529`, `2026-12-05_134154`; `190225` | OK |
| B1 | D1 | `2026-12-04_235323` | OK; the capture is from 2026-12-04, which the legend does not define. |
| B2 | 12-06 02:20 | `022000`; `2026-12-04_235829` | OK |
| B3 | 12-06 15:50 | `155053`; `2026-12-05_222201` | OK |
| B4 | 12-06 02:20 | `022000` | OK |
| B5 | D1, 12-06 14:38 | `2026-12-04_235829`, `143850` | OK |
| B6 | 12-05 23:27 | `2026-12-05_232746` | OK. With another ring choice the word is not 8F (2F in `233356`). |
| B7 | 12-05 23:27 | `2026-12-05_232746` | OK |
| B8 | 12-05 23:4x | `2026-12-05_234746` | OK |
| B9 | 12-05 23:4x | `2026-12-05_234909` | OK |
| B10 | 12-06 00:1x | `001108` | **STALE** bracket: intercom and transferred calls to a DND set were captured (`170827`, `171555`, `172359`). |
| B11 | D1 | `2026-12-05_232746` and many | OK; the lamp word comes 200-225 ms after the hook report (L2026), not in the row. |
| B12 | 12-06 15:37 | `153709` | OK |
| B13 | 12-06 00:5x | `005158`, `005634`; `224935` | OK. A second ringing line while on hook (lamp 4, no alert; `194818`) has no row. |
| B14 | 12-06 00:5x | `005158` | OK (sequence is 3, 2, 0) |
| B15 | 12-06 00:0x | `000351` | OK |
| B16 | 12-06 15:32 | `153237` | OK |
| B17 | 12-06 15:32 | `153237` | OK |
| C1 | 12-05 23:3x | `2026-12-05_222909`, `2026-12-05_232746` | OK; **wrong time**: nothing at 23:3x shows Hold (22:29 and 23:27 do). |
| C2 | 12-05 23:3x | `2026-12-05_222201`, `2026-12-05_222909` | OK; wrong time (22:2x). |
| C3 | 12-05 23:3x | `2026-12-05_222909`, `2026-12-05_232746` | OK; wrong time. |
| C4 | 12-05 23:5x | `2026-12-05_235934` | **STALE**: the reminder repeats every 62.8 s (`183326`); an off-hook set gets 92, not 96 (`224935`); first one 58.8-62.6 s after Hold over four captures. |
| C5 | 12-05 23:3x | `2026-12-05_233244`; `003027` | OK |
| C6 | 12-06 15:39 | `153912` | OK |
| C7 | 12-06 15:39 | `153912` | OK |
| C8 | 12-06 00:2x | `003027` (sender), `002638` (target) | **WRONG + STALE**: "lamp 5, then 4->6". In the clean return the sender's lamp stays 8, then 4, 6 (`003027`, checked; same at L1862). The 5 comes from `2026-12-05_233244`, where station 10 had taken the call. "Three ring cycles (16.9 s)" is replaced by T11. |
| C9 | 12-06 16:01, 16:10 | `160151`, `161045`; `191715`, `230454` | OK |
| C10 | 12-06 00:5x | `005634` | OK |
| C11 | 12-06 00:5x | `005634` | OK but garbled: the sequences are 3, 1, 0 and 3, 2, 0. |
| C12 | 12-06 01:0x | `010530` | OK |
| C13 | 12-06 01:0x | `010019` | OK |
| C14 | 12-06 01:0x | `010019` | OK |
| C15 | 12-06 02:30, 16:28 | `023042`, `162823` | OK |
| C16 | 12-06 02:29 | `022902` | OK |
| D1 | D1, 12-06 01:0x | `2026-12-05_222201`, `010530` | OK |
| D2 | 12-06 15:37 | `153709` | OK |
| D3 | 12-06 00:0x | `000351` | OK |
| D4 | 12-06 00:1x | `001956` | OK |
| D5 | 12-05 23:3x | `2026-12-05_233922` | OK |
| D6 | 12-05 23:3x | `2026-12-05_233922` | OK |
| D7 | 12-06 15:37 | `153709` | OK |
| D8 | 12-06 00:1x, 15:37 | `001956`, `153709`; `002434` | OK |
| D9 | 12-06 00:2x | `002434` | OK |
| D10 | 12-06 00:1x | `001556` | OK |
| D11 | Chris, not captured | none | **NO CAPTURE** (still true). `202901` is the nearest. |
| D12 | 12-06 14:08 | `140832` | OK |
| D13 | 12-06 02:33 | `023311` | OK |
| D14 | 12-06 02:37 | `023736` | OK |
| D15 | 12-06 01:0x | `010530` | OK |
| D16 | 12-06 19:51 | `195129` | OK |
| D17 | 12-06 19:55 | `195524` | OK |
| E1 | 12-06 02:23, 15:42 | `022302`, `154242` | OK (whether `#24` redialled in `154242` was left "for Chris to say", L1543) |
| E2 | 12-06 02:23, 15:50 | `022302`, `155053` | OK |
| E3 | 12-06 02:26 | `022613`; `210659`, `211107` | OK |
| E4 | 12-06 14:02, 15:50 | `140241`, `155053` | **INCOMPLETE**: "nothing" holds off hook only. Dialled on hook, `#60` gives 18=4, 8E=1, 83=3 (`211107`, checked). |
| E5 | 12-06 15:50 | `155053` | OK |
| F1 | D1, 12-06 16:28 | `2026-12-05_002323`, `2026-12-05_010130`, `162823` | OK, except 81 is 1 only when voice announce is allowed (0 otherwise: `204825`, L2674). |
| F2 | D1 | `2026-12-05_002323` | OK |
| F3 | 12-05 23:4x, 12-06 02:26 | `2026-12-05_010130`, `022613`, `192704` | OK; **wrong time**: no ring-option press was recorded at 23:4x. |
| F4 | 12-05 23:53 | `2026-12-05_235336`; `230208` | OK. "Later alerts carry the new ring field" is now measured for types 0F and 17 (`233356`, `234331`); D6 does not follow (`012437`). |
| F5 | 12-06 00:0x and later | `000744`, `001108` and later | OK |
| F6 | 12-06 00:1x | `001556` | **INFERENCE presented as measured**: rests on Chris seeing the Privacy button dark plus a reading (L697-704). |
| F7 | 12-06 16:31 | `163143` | OK |
| F8 | 12-06 15:48 | `154814` | OK |
| F9 | 12-06 00:1x, 16:25 | `001108`, `001556`, `162519` | OK |
| F10 | 12-06 00:1x | `001556`, `001956` | OK |
| G1 | 12-06 01:1x | `011212`; `203434` | OK |
| G2 | D1 | `2026-12-05_002323` | OK |
| G3 | 12-06 01:1x | `011212` | OK |
| G4 | 12-06 01:1x | `011212` | OK |
| G5 | 12-06 01:2x | `011535` (01:15), `012437` | OK |
| G6 | 12-06 01:1x | `011212` | **MISLEADING**: with a station selected `*21` only cleared the selection and did not take (L1872). The working procedure (no station selected) was never captured from the attendant set. |
| G7 | 12-06 02:42 | `024237` | OK |
| G8 | Chris 12-06 02:0x, not captured | `203434`, `203952`, `204241` | **STALE**: captured three times. |
| G9 | 12-06 14:02 | `140241`; `210216` | OK |
| G10 | 12-06 15:26 | `152611` | OK |
| G11 | 12-06 15:32 | `153237` | OK |
| G12 | 12-06 15:32 | `153237` | OK |
| G13 | D1 | `2026-12-05_002832` | OK |
| G14 | 12-06 02:42 | `024237` | OK |
| H1 | 12-06 01:3x | `013151`, `013659` | OK |
| H2 | 12-06 01:53, 02:15, 02:17 | `015344`, `021515`, `021733`; `015741` | OK |
| H3 | 12-06 01:3x, 02:00 | `013204`, `013400`, `020015` | OK |
| H4 | 12-06 02:09, 02:12 | `020905`, `021217` | OK |
| H5 | 12-06 02:06 | `020629` | OK |
| H6 | Chris by ear | `212551`, `212819`, `213658`, `213847`, `220146`, `220441`, `220903`, `234806`, `235254` | **STALE**: every tone was measured that evening. |

Count: 90 rows; 74 OK as they stand; 10 stale, wrong, incomplete or misleading (A2,
B10, C4, C8, E4, F6, G6, G8, H6, and C11 for wording); 5 with a wrong or vague time
only (B1, C1, C2, C3, F3); 1 without a capture (D11).

### 2.2 Problems outside the rows

- **Legend (L29)** defines "2026-12-05 = D1 evening, 2026-12-06 = D2". "D2" is never
  used. "D1" is used for 12 rows that rest on captures from three sessions
  (2026-12-04 23:53, 2026-12-05 00:23-01:01, 2026-12-05 13:35-13:41, 2026-12-05
  22:22-23:27). 34 rows give a time like "00:1x" which matches several captures.
  No row names a file.
- **Lamp legend (L19-21)**: "7 and A are split-second transitions". A lasted 0.85 s in
  `211530` as a state of its own (held line selected on hook, L2837).
- **Timing line (L31)**: "replies to a key arrive 25-75 ms after the key". Later
  entries give 175 ms (`#60` on hook, L2805), 200-225 ms (hang-up, L2026), 250 ms
  (Outside Auto Dial, L2785), and delays of 0.85-2 s inside the hold-of-conference
  sequence (L2066).
- **"Alerts used above" (L164-170)** lacks 0A (three captures), 92 (one), the ring
  choice forms (2F, 37, 03-E3), and what `PROTOCOL.md` now says about sounds.
- **T table (L180-205)**: the column heads are "Scenario to capture" and "Why it is
  interesting", but 22 of 24 cells now hold results in column 2 and leftovers in
  column 3. T22 is the other way round (description in column 2, result in column 3).
  T3 says "Partly done" and "Done" in one cell; its column 3 ("count + 2 ring periods:
  test under T11") was refuted by T11 itself (L1865). T4's column 3 ("where the two
  beeps come from") is largely answered by `195129`, `213658` and take 6.
- **"Needs equipment" (L207-211)** still lists "a third and fourth tapped station"; a
  third station (BIS-10 on jack 12, not tapped) has been in use since 19:35 (L2329).
- **"Not captured yet" (L218-238)**:
  - the audio paragraph (L228) is one 20-line sentence that ends "Still to do: ...
    set sounds by microphone" after listing the microphone results; it lacks take 9,
    9b, 10, 10b, 11, 12;
  - L232-233: `#*` was captured (`190557`, on a set with buttons); pause and stop
    partly (`210659`, `211107`);
  - L234-236: "a second intercom call or a page arriving at a busy set from a third
    station" is done (rows D16, D17); "transfer to a ... Do-Not-Disturb station" is
    done (T3); still open: conference with an intercom party, transfer to a busy
    station, pickup of a call ringing only elsewhere, live calls on Lines C and D;
  - L237: "Display traffic to the BIS-34D (none seen)" is settled as far as this 410
    goes (L2705-2721, `211336`).

### 2.3 Duplicates

No two rows in sections A-H describe the same thing. The duplication is between the
rows and the T table, which now holds the newer and better statement of the same
behaviour: T3 / B10; T10 / C4; T11 / C8 and G6; T5 / C9; T12 / D7 and D4; T13 / F7;
T8 / B5; T16 / G1 and G3; T15 / G8; T20 / C6; T6 / G7; T18 / A1 and A5; T19 / B7 and
B11; T21 / B4; T22 / E3, E4, G9, D12. H3 and D2, H5 and D7, H4 and D4 describe one
event each from the audio and the data side (not a fault, but nothing links them).

### 2.4 Behaviours recorded in NOTES.md on 2026-12-06 with no row in sections A-H

Those marked (T) exist only as a cell of the T table.

Lines and calls
- Automatic Hold Release: far end hangs up on a held call: lamp 8 to 0, marker back, no
  alert (T1; `180552`).
- Call on a line the set has no button for: alert only, no lamp at any stage; its own
  key gets no reply; `#*` retrieves (T2, T17; `190557`).
- After a line is removed and given back it is missing from Automatic Line Selection
  until `**` is redone (`192057`, `192356`; L2304-2307).
- All lines busy: no lamp at 2, off hook gets no control word (T14; `200005`). A line
  with nothing plugged in can be seized and held (L2444).
- Second ringing line while on hook: lamp 4, no extra alert, marker moves to it when
  the first is answered elsewhere (`194818`, L2342-2345).
- Recall: key 4E, no control word, also when bridged (T7; `181937`, `212132`).
- Hookswitch rules: 50 ms on hook ignored, 200 ms ends the call; one poll of off hook
  answers or seizes (T19; `182348`, `211530`); lamp A for a held line selected on hook.
- Speaker pressed during a handset call and what the hook switch then does (T8;
  `181731`).
- Restricted station: no control word differs; which digits are withheld in each
  switch position (T6; `185503`, `185757`, `185941`, `200627`, `201757`).
- Pulse dialling: nothing differs on the data pair (T21; `200325`).

Hold, transfer, conference
- Hold reminder repeats every 62.8 s (T10; `183326`); code 92 to an off-hook set
  (`224935`); 96 on hook (`225745`).
- Transfer Return count: return time per count; `*20` gives no return and alert 96 to
  the sender after about 60 s (T11; `173551`, `173829`, `173954`, `174738`).
- Transfer to a Do-Not-Disturb station: parked at lamp 8, returns like any unanswered
  transfer, delivered when DND goes off; DND is invisible on other sets; intercom to a
  DND set gets no control word (T3; `170827`, `171555`, `172359`).
- Plain transfer to a set with announce disabled (`181526`); announced transfer to
  such a set: 81=4 and 97 at once, no 93 (T5; `192057`).
- Two transfers at one set (T20; `194818`).
- Conference with a free line, hold of a conference, hang up while holding, a leg
  clearing by itself (T9; `182657`, `182924`).

Intercom and paging
- Intercom call to an off-hook set with announce disabled: 81=4, alert 0A once (T4;
  `180912`).
- Group page answered by lifting the handset (T12; `182211`).
- Group page from a station the set has no Auto Dial button for: no caller lamp
  (`195855`).
- No lines in the selection: idle 83=0, 81=2; lifting gives 81=3 and digits place an
  intercom call (T13; `185139`, `202901`).
- Own Auto Dial button pressed at the attendant set: alert 05 (01 with the speaker on)
  and 93=8 to itself (`2026-12-05_003355`, `205741`, `224935`, `230946`).
- Loudspeaker Page button (`*66`): lamp 93=1 while Intercom is live (`210659`).
- Auto Answer on: an arriving intercom call is word for word the same (`162519`; only
  the toggle is in F9).

Programming and administration
- Administration entered by `#01`; station selected by dialling its number (T16;
  `203434`).
- Paging group shown and changed (`203434`, `203952`, `204241`); a fourth member
  refused with no control word (T15).
- Administer does nothing once other programming keys have been used in the same visit
  to P (`203952` L2623, `204825` L2671; "[M, twice]"). In no table at all.
- `**` entry: extra presses of a line already entered end the entry mode, later line
  presses step ring options (`192356` L2308; `202901` L2578).
- Button programming `*66`, `*95`, `*90` with pause and stop, 17 digits: all silent;
  `*95 #60` button does nothing (open) (T22; `210404`, `210659`, `211107`).
- A message-sent lamp (94=2) is blanked in P and restored (`210216`, L2762); Auto Dial
  lamp value 3 = busy plus message sent (`212132`, L2847).
- Set plugged in at P or at T (T18; `190225`).

Power, display
- Power-off loses all programming; 6.6 s after power-on before the control unit acts
  on the set (`204241`, `204825`). Chris: a fault of this unit, not to emulate (L2917).
  A row saying so would stop an emulator author copying it.
- BIS-34D clock buttons are not reported; no display traffic (`211336`, L2705).

Audio and sounds (section H has six rows, all from before 02:20)
- Outside dial tone passed through; intercom dial tone 355.1 Hz; announce beep at the
  caller 651.1 Hz 0.32 s; group page gives the caller no tone; busy 488.3 Hz 0.525 /
  0.52 s; ringing tone 434.1 Hz 1.05 s per 4.21 s (`212551`, `212819`, `213658`).
- DTMF: all twelve pairs, hand-keyed and stored-number lengths, pitch differs by line
  (`213847`, `220146`, `220441`, `220903`).
- Rings and beeps never appear on pins 4-5 (`223345`).
- Caller's ringing tone and the called set's ring are not in step (`223735`/`223736`).
- Sound of each alert code and its delay after the word; the subdued forms and their
  levels; the eight personalized rings; the two-halves structure; ring choice on types
  0F and 17 (takes 2 to 10b).
- Intercom error tone: 434 and 651 Hz alternating, 0.26 s each, after Intercom + 5
  (`234806`, one recording, L3433).
- Intercom call to a Do Not Disturb set: the caller gets the ordinary 488 Hz busy tone
  (`235254`, one recording, L3453). Fills the audio side of T3.

### 2.5 True state of T1-T24

| Item | State | Captures | What remains |
|---|---|---|---|
| T1 | done | `180552` | - |
| T2 | done | `190557` | The transfer was a plain one. `#*` shown on a set with buttons, not on a button-free set. Marker on Line C at the start explained later by T17's follow-up. |
| T3 | done | `170827`, `171555`, `172359` | First test call of `170827` never showed (L1797, open). Column 3 of the row is obsolete. |
| T4 | done | `180912`; also `195129`, `230454` | "Two beeps" Chris heard: his answer puts them in the caller's handset (L1933), not confirmed. |
| T5 | done | `192057`, control `191715` | `181526` is the failed first try (plain transfer). |
| T6 | done | `185503`, `185757`, `185941`, `200627`, `201757` | Digits beyond the second not tried. Tones are by Chris's ear, not recorded on pins 4-5. |
| T7 | done | `181937`, `212132` | Flash length needs a scope on the line jack. Whether station 11 hung up or was dropped (L2853). |
| T8 | done | `181731` | - |
| T9 | part done | `182657`, `182924` | Conference after Transfer. Why 3 to 8 takes 0.85 / 1.15 / 2.0 s. (Conference with an intercom party is in "Not captured yet".) |
| T10 | done | `183326`; `224935`, `225745` | First reminder timed from Hold or from the hang-up: four captures give 60.1, 62.05, 58.82 (never hung up) and 62.60 s after Hold; not settled. |
| T11 | done | `173551`, `173829`, `173954`, `174738` | 3 s spread at one setting; the 26 s of `002638`; undecodable frames in `173954`. The count was set at station 10 off the tap ("not captured"). |
| T12 | done | `182211` | - |
| T13 | done | `185139`, `202901` | Why the marker moved late the first time. |
| T14 | done | `200005` | - |
| T15 | part done | `203952`, `204241` | System Reset refusal **deliberately not run** (`*99` wipes programming if not refused). |
| T16 | done | `203434` | `*4n` **deliberately not run** (reassigns lines on every station). |
| T17 | done | `190557`, `192356` | - |
| T18 | done | `190225` | T held with the data pair open. |
| T19 | part done | `182348`, `211530` | Off hook just before a transfer ring arrives. Threshold between 50 and 200 ms. What lamp A looked like (Chris not asked, L2839). |
| T20 | done | `194818` | - |
| T21 | done | `200325` | - (the other switches belong to T6) |
| T22 | part done | `210216`, `210404`, `210659`, `211107` (`205741` failed) | `*95 #60` button does nothing (open). Resume after Stop. Transfer character, flash character, 16-digit limit. PBX call log **deliberately not checked** (L2800). Everything programmed here was lost at the 22:0x power-off (L2962). |
| T23 | not done | - | Its precondition ("find out first whether programming survives removing the cartridge") is overtaken: nothing survives any power-off on this unit (L2691, L2917). |
| T24 | not done | - | Power cuts so far were 6.9-14 s with the BIS-34D attached (`2026-12-05_002832`, `204241`, `204825`), not a brief cut with the classic set. |

Totals: 18 done, 4 part done (T9, T15, T19, T22), 2 not done (T23, T24). Three
sub-items were left out on purpose (T15 reset refusal, T16 `*4n`, T22 PBX log).

## 3. Tools

Interpreters: system `python3` is 3.14.10 with no numpy. `.venv/bin/python` (3.14.10,
project-local, 525 MB) has numpy 2.5.5, matplotlib 3.11.2, faster-whisper 1.2.1.
All runs below were made with `PYTHONDONTWRITEBYTECODE=1`; `transcribe.py` with
`HF_HUB_OFFLINE=1`.

### 3.1 Per tool

| Tool | Lines | Interpreter | Docstring | `--help` | Ran clean on a sample |
|---|---|---|---|---|---|
| `capture_atl.py` | 183 | `python3` | yes | yes (argparse) | `--help` only (hardware) |
| `capture_audio.py` | 110 | `.venv/bin/python` | yes | yes (argparse) | `--help` only (hardware) |
| `decode_atl.py` | 226 | `python3` | yes | yes (argparse) | `--selftest` PASS; real `.csv` with `--ch diff` reproduces the `.txt` exactly |
| `timeline.py` | 27 | `python3` | **no** | **no** (`--help` = FileNotFoundError; no argument = IndexError) | yes, with the faults below |
| `mic_events.py` | 17 | `.venv/bin/python` | **no** | **no** (IndexError) | yes |
| `mic_slots.py` | 48 | `.venv/bin/python` | yes | no (IndexError) | yes |
| `audio_tones.py` | 20 | `.venv/bin/python` | **no** | **no** (IndexError) | yes |
| `dtmf_bursts.py` | 21 | `.venv/bin/python` | **no** | **no** (IndexError) | **wrong output on `220903`**, fine on six others |
| `transcribe.py` | 39 | `.venv/bin/python` | yes | **no**: `--help` loads the model (2 s) and exits silently, code 0 | yes ("7, 8, 9." from `014219` clip, 4 s) |
| `ring_merlin.sh` | 75 | bash | header comment | yes (prints the header) | `--help` only (places calls) |

Also in the folder: `tools/__pycache__/` with two `.pyc` files from 2026-12-04 (stale;
they are in the backup tar as well).

#### capture_atl.py

- Purpose: record pins 1-2 with the AD3 through `libdwf.so` (ctypes), keep the samples
  around each burst as `.csv`, decode with `decode_atl.decode`, write `.txt`.
- Run: `python3 tools/capture_atl.py NAME --seconds N --rate 400000 --quiet`
  (`PROTOCOL.md` section 9). Defaults are `--seconds 2 --rate 1e6`, which nobody uses
  after the first two captures. Re-executes itself with `LD_LIBRARY_PATH` set to the
  Adept libraries.
- Output: `captures/<stamp>_<NAME>.csv` and `.txt`; header line 1 = stamp, name,
  seconds, rate, range, probe pins; line 2 = levels, lost, corrupt.
- Assumptions: probes on pins 1 and 2 against pin 6 (written into the header whatever
  is connected); burst gate at `thr / 2` = 0.4 V differential with 150 us margin;
  decode threshold 0.8 V; range 50 V p-p.
- Rough edges:
  1. The stamp is taken before the device is opened and before a fixed 2 s settle; the
     wall-clock time of sample 0 is not recorded (see 1.3.5).
  2. No field for set, jack, other stations or plan: all of it has to be squeezed into
     NAME, which is why names reach 152 characters and still mislead.
  3. The whole recording is held as two Python lists of floats before anything is
     written; the 240 s take worked, so this is a note, not a fault found.
  4. `PROTOCOL.md` says "150 s is the longest tried"; 180, 200 and 240 s have been
     done since.
  5. Writes a `DebugErc.log` into the current directory through the Adept runtime
     (my inference from the file's content, USB error lines, and its 23:33 time).

#### capture_audio.py

- Purpose: record an analog pair (4-5 or 7-8) with the AD3; uses
  `capture_atl.record`.
- Run: `.venv/bin/python tools/capture_audio.py NAME --seconds N --range 50`.
- Output: `.wav` (difference, **peak-normalised**, 50 kHz 16-bit mono), `.npz`
  (`ch1`, `ch2` float32 volts, `rate`), `.png` (two traces + spectrogram 0-5 kHz).
  Prints DC level, rms and top three frequencies per second to the terminal only;
  that table is not saved.
- Rough edges: default `--range 5` is the one that clipped (`013704`); `CLAUDE.md`
  says to pass `--range 50` every time, so the default is wrong for this bench.
  Absolute level is lost in the `.wav`. The `.npz` carries no record of pins, range,
  lost or corrupt counts; the pins exist only in the file name. Same stamp problem as
  `capture_atl.py`.

#### decode_atl.py

- Purpose: scope CSV to one line per poll; library for `capture_atl.py`.
- Run: `python3 tools/decode_atl.py FILE.csv --ch diff --uniq`. Checked on
  `2026-12-04_234938_bis34d_idle.csv`: output identical to the stored `.txt`.
- **`CLAUDE.md` L45 and NOTES.md L413 say "never run on a real capture". That is out
  of date**: every capture goes through `decode()`, and the command-line path works.
- Rough edges:
  1. Default `--ch 1` is single-ended and gives garbage on these files (every poll
     `111...1 len=64`); `--ch diff` is required and is not the default.
  2. A frame that is not 24 clean bits is printed as a raw bit string in the same
     column as hex words. A 4-bit remnant looks like a hex word (1.3.7 item 1).
  3. A lone burst is always called the control frame; when the control burst is
     missed the status word is shown as `C` (1.3.7 item 2). The 0.69 ms gap to the
     previous line would identify it.
  4. Constants: bit 25 us, gap inside a burst 0.5 bit, control-to-status gap up to 8
     bits, bit-clock warning at 3 %. The self-test uses the patent's 25.3 ms period,
     not the measured 25.00 ms (harmless).

#### timeline.py

- Purpose: decoded `.txt` to one line per status change and per change of a control
  address. Run: `python3 tools/timeline.py FILE [t0 t1]`; `CLAUDE.md` adds
  `| grep -v "=0 (was -)"`.
- Checked on take 9b and five other files. Faults:
  1. **Alert words are treated as lamps.** `0x0023` prints as `C 02=3`, `0x002F` as
     `C 02=F`, 97 as `C 09=7`. The code is split across "address" and "value".
  2. **Repeated alerts are dropped**, because only changes are printed: in take 9b the
     second `0023` and the second and third `002F` do not appear. This is why the
     separate awk one-liner exists. The stop word `0000` is likewise shown only when
     it changes "address 00".
  3. **The recommended grep hides status changes** that share a line with a first
     zero write: in take 9b `2.174  S 0043->0443; C 8A=0 (was -)` (T/P to P) vanishes.
     Anything in the first 2 s (one lamp scan) is at risk.
  4. With `t0 t1` the lines before `t0` are skipped before the state is updated, so
     the window opens with a full scan marked `(was -)`: a lamp that has been 8 for a
     minute prints like a change.
  5. The artefacts of 1.3.7 pass as data: `235934` ends with `C 00=1`; `183326` shows
     `C 04=2` at 45.185 s.
  6. No key names, lamp names or alert names; status is raw hex.
  7. No usage text. The IndexError on a blank last line noted at NOTES.md L3160 "(to
     fix)" is fixed (file changed 22:55; six files ran to the end).

#### The alert one-liner in CLAUDE.md L38

`awk '$4~/^.0[0-9a-f][0-9a-f]$/ && $4!~/^.000$/' FILE`. Works (take 9b: 5 lines, all
real). Also matches the artefacts: `C 0001 ... len=4` in `235934`, `C 0042 2b S -
no-reply` in `183326`. Not a tool, no name, has to be copied from `CLAUDE.md`.

#### mic_events.py

- Purpose: microphone `.wav` to a list of sound events: start, length, rms, peak,
  six strongest spectral lines. Run:
  `.venv/bin/python tools/mic_events.py FILE.wav [threshold]`.
- Fixed numbers: skips the first 0.6 s (start-up pop) and adds it back to the times;
  5 ms windows; threshold 0.004 of full scale (NOTES.md mostly used 0.003); gaps under
  30 ms merged; events under 40 ms dropped; spectrum only for events over 150 ms; lines
  at least 12 Hz apart; rms printed times 1000.
- Rough edges: assumes 16-bit mono without checking. Events longer than 2.73 s are
  analysed on their first 2.73 s only (FFT length fixed at 2^17). Start and end edges
  are paired on the assumption that the file starts quiet; if it starts loud after the
  0.6 s skip every event comes out inverted (same construction as the bug shown in
  `dtmf_bursts.py`; not seen on a microphone file). An event still running at the end
  of the file is dropped. Lengths depend on the threshold: 585 ms at 0.004 and 605 ms
  at 0.003 for the same reminder (checked); NOTES.md L3174 notes the same problem.

#### mic_slots.py

- Purpose: per event, which of three bands is strongest in each 50 ms step, to read
  the personalized-ring slots. Run:
  `.venv/bin/python tools/mic_slots.py FILE.wav [threshold, default 0.0015]`.
- Fixed numbers: L 480-620 Hz, M 690-800 Hz, H 1020-1160 Hz; 50 ms steps; an event
  bridges a single silent step; events under two steps dropped.
- Rough edges: does not skip the start-up pop, so every file begins with a false
  `0.00s  LLLL` line (checked on two files). A steady 758 Hz beep and the warbled ring
  both read `M`; the 651 Hz announce beep falls between bands. Useful only for the
  ring-slot question it was written for.

#### audio_tones.py

- Purpose: `.npz` from `capture_audio.py` to the tones present per 0.1 s window. Run:
  `.venv/bin/python tools/audio_tones.py FILE.npz`.
- Fixed numbers: windows of 0.1 s, so frequencies are multiples of 10 Hz (350, 440,
  770, 1330): **it cannot produce the 355.1 / 434.1 / 488.3 / 651.1 Hz figures in
  NOTES.md**, which came from long FFTs done by hand. Loud = rms over 8 mV; peaks over
  4 mV; four peaks at most; a line is printed only when the two strongest frequencies
  change.
- Rough edges: given a `.wav` it dies with a numpy pickle error instead of a message.
  Off-hook thumps appear as tones at 0-30 Hz.

#### dtmf_bursts.py

- Purpose: `.npz` to every burst in the 650-1700 Hz band with length and the strongest
  low-group and high-group frequency, then a loud / quiet list. Run:
  `.venv/bin/python tools/dtmf_bursts.py FILE.npz`.
- Fixed numbers: brick-wall filter 650-1700 Hz on the whole file; 2.5 ms steps;
  threshold 8 mV; gaps under 15 ms merged; bursts under 20 ms dropped; low peak sought
  in 650-1000 Hz, high in 1150-1700 Hz.
- **Bug (checked)**: edges are paired as (on, off) assuming the recording starts
  quiet. `2026-12-06_220903_...npz` starts with dial tone, the filter rings at sample
  0, the first edge is a falling one and every pair is inverted (the other six files I ran,
  `234806` and `235254` among them, start quiet and come out right): the tool prints the
  gaps (`0.003-1.417`, `1.790-10.912`, `11.363-14.495`, all at 0.0-0.6 mV) and omits
  the two real DTMF bursts (1.417-1.790 and 10.912-11.363 s). The figures in NOTES.md
  L2989-2990 for this file are right, so they were not taken from this output as it
  stands.
- Other rough edges: nothing checks that a burst is DTMF. The 434 Hz ringing tone is
  listed as `low 868.0  high 1302.1` (its harmonics), off-hook thumps and the dial
  tone's tail are listed too (seen in `213847`, `212551`, `220441`). Bursts over 5.2 s
  are analysed on their first 5.2 s. Its second half repeats what `audio_tones.py`
  prints.

#### transcribe.py

- Purpose: local speech-to-text (faster-whisper `small.en`, CPU, int8) for capture
  `.wav` files. Run: `.venv/bin/python tools/transcribe.py FILE.wav [...] [--model X]`.
- Rough edges: any `--option` other than `--model` is silently ignored; the model is
  loaded before the arguments are looked at. Assumes 16-bit mono. NOTES.md records its
  habits: "You" on music or silence (L990), invented sentences (L1050), repeats
  (L1018), unreliable word times (L1107). The model sits in `~/.cache/huggingface`;
  without `HF_HUB_OFFLINE=1` a run may contact the network (not tested).

#### ring_merlin.sh

- Purpose: make the house PBX ring Merlin line jack 141-144 through two ssh hops and
  one Asterisk CLI command. Options `--dry-run`, `--silent`, `--seconds=N` (1-240).
  Prints the time the originate was sent, to the millisecond.
- Rough edges (read only, not run): `--help` prints lines 2-25 and stops in the middle
  of a sentence; the usage line omits `--seconds`; the refusal message names only
  "141, 142, 143, 144 and --dry-run"; the header still says "MusicOnHold default,120"
  as a fixed value. An unanswered call rings 30 s (fixed by Asterisk).

### 3.2 Overlaps

- `audio_tones.py`, the second half of `dtmf_bursts.py` and the per-second table that
  `capture_audio.py` prints all list "what is loud and at which frequency" from the
  same `.npz`, with three different window lengths and thresholds.
- `mic_events.py` and `audio_tones.py` do the same job for two containers (`.wav`
  against `.npz`). `mic_events.py` runs on an AD3 `.wav` too (checked), but the levels
  are then relative to the file's peak.
- `mic_events.py` and `mic_slots.py` each segment a microphone file into events, with
  different thresholds and different treatment of the first 0.6 s, so their start
  times and lengths differ (7.83 s / 585 ms against 7.80 s / 0.65 s for one sound).
- `timeline.py`, the awk one-liner and `decode_atl.report` are three views of one
  `.txt`; none of them shows both lamp changes and every alert word.
- Tools are described in three places that disagree: `CLAUDE.md` layout table
  (L35-45), `PROTOCOL.md` section 9 (L575-581, three entries, stale), NOTES.md
  "## Tools" (L411-413, one entry, stale).

### 3.3 Repeated manual procedures that are not yet a tool

1. **Aligning a microphone file with a wire file.** Done by hand for takes 1-10b with
   three kinds of marker (1.3.5). Twice the marker was missing and the take was
   aligned on ring words or not at all.
2. **Listing alert words** with the awk line; **searching all captures for a code**
   ("grep of `captures/*.txt`", L1937).
3. **Starting a take**: microphone recording, wire capture and a test call at a set
   moment. `CLAUDE.md` L40 gives only the `pw-record` arguments and the input level
   0.30; the launch itself is retyped each time. Failures on record: microphone
   privacy switch off (L2999), input level 1.00 and clipping (L3005), AD3 not
   connected (L3293), microphone muted (L3388), Hold marker pressed before the data
   capture began (takes 5, 8, 9b).
4. **Matching each alert word to its sound** (word time, sound onset, burst lengths,
   level against the 8F ring of the same take): takes 2-10b, by hand or by a subagent
   with throw-away scripts (`ring8_*.py`, L3211).
5. **Exact frequency of a tone burst** by a long FFT, and **cadence** (on time,
   period): L2869-2899; no tool gives better than 10 Hz.
6. **Burst length at a stated definition** (half height against threshold): L3174.
7. **Intervals between events in one capture** ("return 12.70 s after the last
   digit", "62.05 s after Hold"): read off timeline output and subtracted by hand in
   T10, T11, T19 and elsewhere.
8. **Naming keys and lamps**: status byte to key (48 = "1", 63 = Hold) and address to
   lamp (83 = Line A) are looked up from `PROTOCOL.md` for every entry.
9. **Census across captures** (which addresses, values or codes ever occur): L2705,
   one-off.
10. **Tap check after re-cabling**: a 5-6 s capture, then reading off the idle status
    (0042 / 0043) and lamps (`023529`, `153158`, `203146`, `203320`).
11. **Reading the bench state back** after a power cycle (program mode and
    administration lamps): done at 20:34-20:48; needed after every re-cabling
    (`CLAUDE.md` L83-89).
12. **Cutting a clip** out of a recording for listening (`*_call-only_clip.wav`).
13. **Mapping the test call's send time** (printed by `ring_merlin.sh`) to capture
    time: written into NOTES.md by hand for about 40 captures.

## 4. Proposals

### (a) Captures index

**File**: `captures/INDEX.md`, one pipe-table row per capture ID, sorted by ID, one
physical line per row so that a script can parse it and `grep 2026-12-06_1809`
returns the whole row. (A `.tsv` would parse more easily; `.md` matches the rest of
the project and is what an agent opens first. Either works if the one-line rule is
kept.) The table in 1.2 can be the first version: it already has every row.

**Columns**

| Column | Filled by | Content |
|---|---|---|
| `id` | script | `YYYY-MM-DD_HHMMSS`; for a microphone file started in the same second, the same id with kind `mic` |
| `kind` | script | `data`, `audio45`, `audio78`, `mic`, `clip`, `screenshot`, `other` |
| `files` | script | extensions present |
| `label` | script | the rest of the file name, verbatim, never edited |
| `seconds` | script | from the header |
| `polls`, `lost/corrupt`, `junk frames` | script | data files only |
| `idle status` | script | 0043 = BIS-34D, 0042 = any other set |
| `alert codes` | script | bytes present with counts, artefacts excluded |
| `tap` | hand | station jack and set on the tap, one vocabulary: `st10 BIS-34D`, `st11 classic-10`, `st12 BIS-10` |
| `others` | hand | sets plugged in directly |
| `take` | hand | group id for files recorded together (`take3`), with the clock offset and how it was measured |
| `holds` | hand | what is really in it, one sentence, from the NOTES.md entry |
| `label ok` | hand | `yes`, `partly`, `no` |
| `quality` | hand | `good`, `partial`, `failed`, `empty`, `superseded by <id>` |
| `notes` | hand | NOTES.md heading text (dated heading, not a line number: line numbers move) |
| `scenarios` | hand | SCENARIOS.md row ids it is evidence for |

**Keeping it current**

1. A checker, `tools/capture_index.py --check`: lists files in `captures/` with no
   row, rows with no file, and script columns that disagree with the file. Run at the
   start and end of each session. A second mode fills the script columns of new rows
   and leaves the hand columns as `TODO`.
2. Rule for `CLAUDE.md`: a capture is finished when it has a NOTES.md entry **and** an
   index row with no `TODO`; the row is written in the same edit as the entry.
3. Better: `capture_atl.py` and `capture_audio.py` take `--tap`, `--others`, `--take`
   and append the row themselves, so the script columns can never be missing.

**Rename or annotate?** Annotate only. Reasons:

- NOTES.md cites the present names about 150 times, six of them already wrong by a
  second; a rename multiplies that problem.
- The name is inside the files: line 1 of every `.txt` and `.csv`, the title of every
  `.png`.
- SCENARIOS.md and the T rows cite by clock time, which a rename of the label would
  not break but a rename of the stamp would.
- The misleading part is the label, and an index column corrects it without touching
  evidence. Treat the stamp as the capture's identity and the label as "the plan as
  typed at the time".

Two small corrections worth making in NOTES.md instead: the seven wrong stamps
(1.3.2), and for each abbreviated cite the full stamp. For the future, shorter labels:
the plan belongs in the index row, not in a 150-character name.

If physical tidying is wanted, moving is safer than renaming: for example
`captures/failed/` is tempting, but it breaks every `captures/<name>` path in
NOTES.md. I would leave the folder flat and let `quality` carry it. The 5.6 GB of
`.csv` could go to `captures/raw/` or be compressed, since no tool reads them after
the `.txt` is written (only `decode_atl.py` on request); that also changes cited
paths (`.../name.*`), so decide it once and state it in `CLAUDE.md`.

### (b) tools/README.md outline

1. **Which Python**: `python3` for `capture_atl.py`, `decode_atl.py`, `timeline.py`;
   `.venv/bin/python` for everything that needs numpy. One line on how the `.venv` was
   made.
2. **Safety**: the three tools that touch hardware or place calls, the AD3 hookup
   (pin 3 rule), WaveForms must be closed, Chris's approval for test calls and its
   limits.
3. **Recording**: `capture_atl.py`, `capture_audio.py`, the microphone command, the
   usual options (`--rate 400000 --quiet`, `--range 50`), what each file holds, the
   stamp-is-not-sample-0 caveat.
4. **Looking at a data capture**: the `.txt` line format, the three artefacts
   (1.3.7), `timeline.py`, alert listing.
5. **Looking at audio**: `.npz` against `.wav` (volts against normalised), which tool
   for tones, DTMF, speech.
6. **Looking at a microphone file**: events, ring slots, what the numbers mean (rms
   scale, thresholds).
7. **A take with microphone and wire together**: the procedure, the marker, how the
   offset is found.
8. **Thresholds and assumptions** in one table (the numbers from 3.1).
9. **Known limits**.

Docstring and command-line help needed: `timeline.py`, `mic_events.py`,
`audio_tones.py`, `dtmf_bursts.py` (none has either); `mic_slots.py` and
`transcribe.py` (docstring but no `--help`, no check of the arguments). All six
should print usage and exit non-zero when given no file.

Fix before anyone relies on them:

- `dtmf_bursts.py` edge pairing (wrong output on `220903`); same construction in
  `mic_events.py`.
- `timeline.py`: print alert words as alerts and print every one; apply the time
  window after tracking state; replace the grep recipe with an option that hides
  only the first scan's zero writes; ignore non-24-bit frames and lone status words.
- `decode_atl.py`: make `diff` the default channel; print non-24-bit frames in a form
  that cannot be read as hex.
- `capture_audio.py`: default `--range 50`; save the printed statistics; store pins,
  range and start time in the `.npz`.
- `capture_atl.py`: store the wall-clock time of sample 0.
- `ring_merlin.sh`: help text and refusal message.

Merges worth considering:

- `timeline.py` + the awk line into one tool with `--alerts` and `--names` (keys,
  lamps and alert codes from one table that `PROTOCOL.md` also uses).
- `audio_tones.py` + `dtmf_bursts.py` + a long-FFT option into one "tones" tool for
  `.npz`, sharing one event detector with `mic_events.py` (which would then accept
  both containers).
- `mic_slots.py` as an option of `mic_events.py` (same segmentation, extra column).
- New: an alignment tool (key code in the data file against click in the microphone
  file, reporting offset and spread), and a take launcher that starts both
  recordings, checks the microphone is live before starting, and logs wall-clock
  times. The launcher drives hardware and places calls, so it needs Chris's say-so.

### (c) SCENARIOS.md restructured

Principles: one schema for every row; every row names capture ids; results live in
rows, backlog lives in a backlog; anything not to be emulated is marked.

1. **Purpose and how to pass a row** (the present L1-11, unchanged).
2. **Legend**: lamp values, 18 values, addresses, alert codes with their sound (or a
   pointer to the `PROTOCOL.md` table; one copy only), the evidence tags, timing
   rules. Drop "D1 / D2"; evidence is always capture ids.
3. **Row schema**: `id | scenario | setting it depends on | view | sent to the set |
   seen and heard | timing | evidence (capture ids) | status | open points`.
   Status is one of: measured, measured once, Chris by ear, inferred, documented only.
   "Seen and heard" is new: lamp appearance and the sound, which the emulators have to
   reproduce and which now exist for most alerts.
4. Sections (present letters kept where possible so old references still resolve):
   - A Link, start-up, power (add: attach at P and T, power-up with a set attached,
     the 12-poll timeout)
   - B Outside lines (add: all lines busy, line without a button, second ringing line
     on hook, hookswitch rules, Recall, restriction, pulse)
   - C Hold (reminder cadence, off-hook form, automatic release)
   - D Transfer (plain, announced, return per count, `*20`, to DND, to announce-off,
     two at once) - split from the present C
   - E Conference, Drop, bridging, Privacy
   - F Intercom, announce, page, signal, messages (present D)
   - G Dialling memories (present E; on-hook use; buttons from T22)
   - H Programming at the set (present F; `**` rules)
   - I Administration (present G; `#01`, paging groups, silent refusal, Administer
     ignored)
   - J Audio pairs and tones (present H plus the 21:25-22:09 measurements)
   - K Set sounds per alert code (takes 1-10b)
   - L **Not to emulate**: faults and accidents of this bench unit (memory lost at
     power-off; dead Line B lamp; gateway behaviour such as the flash ring-back and
     the 800 ms loop cut)
5. **Backlog**, three lists: to capture with the bench as it is (open parts of T9,
   T15, T18, T19, T22, T23, T24, D11, and the still-open lines of "Not captured
   yet"); deliberately not run, with the reason; needs equipment.
6. **T-number map**: `T1 -> rows ...`, because NOTES.md headings cite T numbers
   (L1780-2844). Keep the numbers; move the content.
7. **Changes** (dated one-liners), so a stale row can be told from a fresh one.

Renumbering breaks references in NOTES.md (C4, D3, E3 are cited at L1892, L2405,
L2421, L2786) and in `CLAUDE.md` / `PROTOCOL.md`. Either keep the present ids for the
present rows and give new rows new ids, or add an "old id" column.

### (d) Layout points that make facts hard to find for an agent starting cold

1. **No index of captures**; the only route from a capture to its meaning is a text
   search of a 3529-line log, and for 55 captures the full name is not in the log.
2. **`captures/` holds 5.6 GB of `.csv` next to 15 MB of `.txt`** in one flat folder
   of 358 long names. A content search of `captures/` without a `*.txt` filter reads
   gigabytes. Say so in `CLAUDE.md` whatever else is decided.
3. **The first twelve captures have no heading.** They are nested bullets inside
   "## Bench (per Chris, 2026-11-24)" (L61-360), a section that also holds the
   multimeter measurements, the manuals, the button layout and the AD3 limits. The
   dated-heading pattern starts at L415.
4. **The evening of 2026-12-06 hangs under one heading**: everything from 20:57 to
   23:46 is a `###` under "## 2026-12-06 20:55 display question" (L2705), including
   two research-agent reports on microcontrollers (L3312, L3356) between take 9 and
   take 9b.
5. **Heading times** are sometimes the file stamp, sometimes the time of writing
   (1.3.2), and four entries are out of order.
6. **Three vocabularies for the tapped position** (jack / line / station) in file
   names and in NOTES.md, with "line 10" against "Line A".
7. **Tools are documented in three places** that disagree (3.2), and four of the ten
   have no usage text.
8. **`CLAUDE.md` statements that no longer hold** (for the other auditor, noted
   because they misdirect a cold reader): L45 `decode_atl.py` "never run on a real
   capture"; L82 "settings ... left that way are listed at the end of NOTES.md for
   2026-12-06" (the last such list is at L1703, for 16:40, and L2699 declares every
   earlier list void; the end of the file is a "Next session" plan dated
   2026-12-05); L61 "12 alert codes measured" (22 distinct bytes in the captures);
   L44 `captures/` described as "screenshots, burst-window CSVs and decoded `.txt`"
   (no mention of audio, microphone, clips).
9. **Stray files**: `DebugErc.log` in the project root (311 lines of Adept USB error
   records, rewritten at every capture, mentioned nowhere);
   `captures/myworkspace.dwf3work`; `tools/__pycache__/`; `manuals/incoming/` holds
   the User's Guide that half the log cites (the name suggests an inbox);
   `manuals/s25.txt` is the text of `manuals/system25-ref.pdf` under another name.
10. **SCENARIOS.md cites times, NOTES.md cites names, PROTOCOL.md cites dates**: three
    keys for one capture. The capture id (stamp) should be the one key everywhere.
11. **Bench state has no home.** It is spread over "Bench state" bullets in about
    fifteen entries and three end-of-session lists, all void after each power-off. A
    short `BENCH.md` (cabling, which set on which jack, switch positions, what is
    programmed, time of the last power cycle) rewritten at each change would replace
    them.

## 5. Not verified

- The "really holds" column is NOTES.md condensed; apart from the checks named above I
  did not replay the captures.
- Section 2 verdicts compare SCENARIOS.md with NOTES.md, not with `PROTOCOL.md` or the
  manuals.
- The inference that `DebugErc.log` comes from the Adept runtime and that the
  2.8-3.0 s offsets are the capture tool's start-up delay.
- Whether `ring_merlin.sh` still works (not run).
- Takes 10, 10b, 11 and 12: read from the new NOTES.md entries, the alert scan and one
  run of `dtmf_bursts.py` each on 11 and 12; nothing more.

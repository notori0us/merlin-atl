# Lab log 2026-12-04b: first night, 2026-12-04 23:33 to 2026-12-05 01:01 (first captures, CRC, buttons, lamps)

- Covers: 2026-12-04 23:33 to 2026-12-05 01:01. The dated bullets of the section "Bench
  (per Chris, 2026-11-24)": three WaveForms screenshots, the CRC solution, and the first
  scripted captures with the BIS-34D on jack 10 (idle, line buttons, handset and
  speakerphone, T/P and Administer, System Reset and power cycle, button sweep, bottom row
  and dial pad, intercom call from a second set, ring-option lamps), with the notes on
  manuals, button layout and the Admin switch written between them. These entries are
  bullets, not headings; `INDEX.md` lists each one by its leading words.
- Split from NOTES.md lines 61-360 on 2026-12-07, text unchanged. Old line N of NOTES.md
  is line N - 11 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- 23:53 bullet, "A new address 01 also appeared in this capture": `2026-12-06a` 00:24
  reads this as an alert word `0001`. Checked on 2026-12-07 for the index: the decoded
  file `2026-12-04_235323` holds no control word with address 01 and no word `0001`; its
  last line is a burst cut off by the end of the recording, printed as `C 00010 ...
  len=5`.
- 23:58 bullet, lamp 93 ("Outside Auto Dial", "seems to page"): corrected in the bullet
  "BUTTON LAYOUT vs ADDRESSES" of this file. 93 is Intercom Auto Dial 10, the attendant
  set's own busy lamp.
- 23:58 bullet, "Lamp value looks like a 2-bit mask": incomplete. Values 8 (00:49 bullet),
  4, 6, D (01:01 bullet), 5, 7 (`2026-12-05b` 22:22, 22:29), A (`2026-12-06a` 00:56,
  `2026-12-06e` 21:15) and F (`2026-12-06a` 01:00) follow.
- 23:49 bullet, "Not yet known: what 8E, 8F, 00, 18, 19 address": 8E is the Speakerphone
  lamp (23:58 bullet), 8F the Message lamp (`2026-12-06a` 02:35-02:37), 00 carries the
  alert codes (`2026-12-05b` 23:39), 18 is the speaker control (`2026-12-06b` 15:37,
  `2026-12-06c` 18:17). Address 19 is still unknown.
- Alert notation: the 00:23, 00:28, 00:33, "RING COMMAND CANDIDATE" and 01:01 bullets
  write alerts as "address 08 value 3", "address 0B value E", "address 00 = 5". From
  `2026-12-05b` 23:39 on they are read as 8-bit alert codes in words `0x00XY`: 83 program
  reminder, BE two-beep confirmation, 05 signal beep (`2026-12-06a` 00:19, 00:24).
- 00:28 bullet, "about 3 s of filler-only polls before the lamp scan resumes" after
  power-up: `2026-12-06d` 20:42 measured about 6.6 s before the control unit acted on the
  set. Both are measurements and are not reconciled.
- 00:33 bullet, "Guess ... HFAI 4E, Microphone 4D": wrong. 00:40 bullet: Recall = 4E,
  Message = 4D, HFAI and Microphone are not reported to the control unit; measured again
  at `2026-12-05a` 13:35.
- "ADMIN/NORMAL SWITCH" bullet (a reading of the manual's drawing, "not yet tried on the
  hardware"): confirmed on the unit at `2026-12-06d` 20:15 and 20:17 (switch 1 down =
  Admin; switch 6 = Toll Prefix / Area Code).
- "no analog (CO) lines are connected": Line A is on the gateway from `2026-12-05b` 23:27,
  Line B from `2026-12-06a` 00:51.

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L61-360, unchanged -->
- FIRST CAPTURE 2026-12-04 23:33 (`captures/2026-12-04_jack10_no-set_idle-poll_30ms-div.png`,
  WaveForms screenshot, 410 powered, jack 10, NO set attached, ch1 = pin 1, ch2 = pin 2,
  both against pin 6): both conductors idle at about 1.7 V; a burst every ~25 ms
  (12 bursts in 300 ms), i.e. the 410 polls an empty jack at the patent's ~25.3 ms
  period. Bursts swing from about 1.1 V to above 2.5 V (top of screen, clipped in the
  display). Sampled at only 54.6 kHz, so no bit detail; the two channels overlap at
  this zoom. Not yet seen: one burst zoomed in, or any reply from a set.
- SECOND CAPTURE 2026-12-04 23:39 (`captures/2026-12-04_jack10_no-set_one-poll_100us-div.png`,
  single shot, 14.286 MS/s, same hookup, NO set attached). One control frame from the 410:
  - Burst lasts 600 us (from -175 us to +425 us on screen) = 24 bit cells of 25 us =
    40 kb/s. Matches US 4,454,383.
  - Levels: idle both wires ~1.7 V; driven high ~3.2 V, driven low ~1.45 V; the two
    wires are always opposite during the burst (patent: idle 2.4, driven 3.1 / 1.7).
    After the burst the line relaxes to idle over roughly 50 us. No reply follows
    (nothing attached).
  - Bit pattern READ BY EYE from the screenshot edges (to be redone from exported CSV
    with tools/decode_atl.py). Call state A = pin 2 high / pin 1 low, B = the reverse:
    A x7, B, A x9, B, A, B B, A x3. With A=0, B=1, first bit first:
    00000001 00000000 01011000 = data 0x0100, check 0x58. Polarity and bit order are
    NOT yet established; the inverse reading is FE FF A7.
  - Each cell holds one level with no mid-cell transition, so the line code looks like
    plain NRZ on a differential pair with a third (idle) state, not Manchester.
- THIRD CAPTURE 2026-12-04 23:44 (`captures/2026-12-04_jack10_set-attached_poll-and-reply_200us-div.png`,
  single shot, 7.69 MS/s, same hookup; set attached on the far side of the tap = BIS-34D, per Chris). Two 24-bit bursts back to back:
  - Idle level is now ~2.35 V on both wires (was 1.7 V with nothing attached); patent
    says 2.4 V. So the set's termination/bias raises the idle level.
  - Burst 1: -75 us to +528 us (603 us). Gap ~92 us at idle (patent: 75 us turnaround;
    by-eye figure). Burst 2: +620 us to +1223 us (603 us). Burst 2 has slightly larger
    swing (about 3.15 / 1.55 V) than burst 1 (about 3.05 / 1.6 V), consistent with two
    different drivers. Inference from the patent's order: burst 1 = control frame from
    the 410, burst 2 = status reply from the set.
  - READ BY EYE (A = pin 2 high = 0, first bit first):
    burst 1: 00010001 00000000 10100011 = data 0x1100, check 0xA3
    burst 2: 00000000 01000011 10110000 = data 0x0043, check 0xB0
- CHECK FIELD SOLVED (2026-12-04, from the three by-eye frames; confirm on CSV data):
  check = CRC-8, polynomial 0x9B (x^8+x^7+x^4+x^3+x+1), init 0xFF, final XOR 0xFF,
  no reflection, over the 16 data bits taken first-bit-first as MSB. Fits all of:
  0x0100->0x58 (410, empty jack), 0x1100->0xA3 (410, set attached), 0x0043->0xB0
  (set reply), AND the handoff's independent patent example 0x0005->0x14. Same
  algorithm in both directions. Found by brute force over all CRC-8 polynomials,
  reflections, frame bit order, polarity and check-first/last; only other fits were
  the all-bits-inverted reading (equivalent by linearity, so polarity is not proven by
  the CRC) and a reversed-frame reading with polynomials 0x22/0xB3, which the handoff
  example does not support. That the handoff example fits with A=0 unchanged is weak
  evidence that "pin 2 high = 0" matches the patents' convention.
- Per Chris 2026-12-04 (during these captures): no analog (CO) lines are connected
  to the 410 at the moment. Not needed for set signalling work; matters later when
  mapping line-button LED states.
- Tools 2026-12-04: `tools/decode_atl.py` now knows the CRC (flags `C-crc!` / `S-crc!`)
  and takes burst-only CSVs; `tools/capture_atl.py NAME` records both channels over
  the SDK, saves burst windows + decode into `captures/`. WaveForms must release the
  device first.
- FIRST SCRIPTED CAPTURE 2026-12-04 23:49 (`captures/2026-12-04_234938_bis34d_idle.csv/.txt`,
  3 s at 1 MS/s via tools/capture_atl.py; BIS-34D on jack 10, untouched, no CO lines):
  - 120 polls, period exactly 25.00 ms (patent says 25.3). Every poll got a reply.
  - CRC CONFIRMED on real data: 240 frames, 48 distinct control values, zero CRC
    failures. The by-eye readings (0x1100/A3, 0x0043/B0) were right.
  - Status (set -> 410) is constant at idle: 0043.
  - Control (410 -> set) alternates: every other poll is a filler X100, and the polls
    between carry one "addressed" word each, format (inference) [bit 12][bits 11-4 =
    address][bits 3-0 = value]. Addresses seen, in scan order: A1..AC, 91..9C, then
    8A 88 86 84 82 89 87 85 83 81, 8E, 8F, 00, 18, 19, then again from A1. That is
    12 + 12 + 10 = 34 addresses in the 8x/9x/Ax groups = the 34 buttons of this set
    (inference: per-button LED refresh). All values 0 except 83 -> 2 and 18 -> 5.
    One full scan = 39 words = about 1.95 s.
  - Bit 12 (0x1000) of EVERY control word, filler included, flips every 20 polls =
    500 ms, a 1 Hz square wave. Inference: a flash/wink phase clock for the LEDs.
    This corrects the earlier guess that 0x1000 meant "set present" (the empty-jack
    frame 0x0100 and the attached frame 0x1100 just caught different halves).
  - Per Chris (same moment): the Line 1 button's RED light is lit (reported as lit,
    steady/blinking not stated). So address 83 = the Line 1 button and value 2 = red
    on (first address->button and value->lamp mapping; one data point).
  - 23:52, after Chris pressed Line 2 (`captures/2026-12-04_235254_bis34d_idle-after-line2-press.*`,
    press itself not recorded): value 2 has moved from address 83 to address 85; 83 is
    back to 0; 18 still 5; status still 0043; no CRC failures. So address 85 = Line 2
    button, and the "value 2 follows the red light" reading holds for a second button
    (Chris has not yet confirmed the red light visibly moved). Guess from the scan
    order ...89 87 85 83 81: Line 3 = 87, Line 4 = 89 (untested).
  - 23:53 BUTTON PRESSES (`captures/2026-12-04_235323_bis34d_press-line1-2-3-4.*`, 90 s at
    400 kS/s; Chris pressed line buttons, handset down). 3601 polls, zero CRC failures
    (the last burst is cut off by the end of the recording; ignore it). Timeline:
      4.03 s  status 0078 for 175 ms -> 83 goes 0, 85 goes 2
      9.25 s  status 0079 for 125 ms -> 85 goes 0, 87 goes 2
     14.58 s  status 007A for 125 ms -> 87 goes 0, 89 goes 2
     19.28 s  status 0079 for 150 ms -> 89 goes 0, 87 goes 2
     24.35 s  status 0078 for 150 ms -> 87 goes 0, 85 goes 2
     29.60 s  status 0068 for 150 ms -> 85 goes 0, 83 goes 2
    MAPPING (measured; button names assume Chris pressed L2, L3, L4, L3, L2, L1 in
    that order, which the lamp addresses support):
      button    status while held   lamp address
      Line 1    0068                83
      Line 2    0078                85
      Line 3    0079                87
      Line 4    007A                89
    Idle status = 0043. The set reports the button only while it is held (level, not
    event). The 410 answers 50 ms (2 polls) after the press first appears, with two
    out-of-scan words: old lamp -> 0, then new lamp -> 2, 25 ms apart. A new address
    01 also appeared in this capture (value/context not yet looked at).
  - 23:58 HANDSET + SPEAKERPHONE (`captures/2026-12-04_235829_bis34d_handset-lift-and-hangup.*`,
    40 s at 400 kS/s, 1600 polls, zero CRC failures; Chris lifted/replaced the handset
    and "did speakerphone for a moment"). Timeline:
      0.70 s  status 0043 -> 0143 (stays)   -> 93 goes 1, 83 goes 2 -> 3
      6.30 s  status 0143 -> 0043           -> 93 goes 0, 83 goes 3 -> 2
     11.19 s  status 004C for 225 ms        -> 18 goes 5 -> 4, 93 goes 1, 8E goes 1, 83 goes 3
     16.49 s  status 004C for 150 ms        -> 18 goes 4 -> 5, 8E goes 0, 93 goes 0, 83 goes 2
    Reading (measured values, inferred meanings):
      * status bit 8 (0x0100) = handset off hook, held as long as it is lifted; the low
        byte stays 43 (no button).
      * Speakerphone button code = 4C; address 8E = its lamp (1 = on).
      * Lamp value looks like a 2-bit mask: 1 = green, 2 = red, 3 = both. Line 1 (83)
        goes 2 -> 3 when the set goes off hook by handset or speaker. To be confirmed
        by Chris's eyes.
        CONFIRMED by Chris: with the handset up, Line 1 showed red and green together.
      * Address 93 goes 1 whenever the set is off hook (either way). Chris confirms
        another button did light up; he is not sure what it is; the manual lists that
        button's default initial assignment as "Outside Auto Dial" (per Chris, 2026-12-05;
        button position not yet recorded, and why an auto-dial button would light on
        off-hook is unexplained). Chris then found that pressing that
        button "seems to page", so it is probably programmed as a page / voice-announce
        button on this 410 rather than the manual's default (inference).
      * Address 18 is not a lamp: 5 at idle and with the handset up, 4 while the
        speakerphone is on. Inference: an audio-path/speaker control register.
  - Not yet known: what 8E, 8F, 00, 18, 19 address; what value 2 at 83 and 5 at 18
    mean; whether the empty jack gets the same scan.
- MANUALS ADDED 2026-12-05 (from Chris's Downloads; both PDFs have a text layer, so
  `pdftotext -layout` was enough, no OCR): `manuals/merlin-206-410-820-fp2-admin-manual.pdf/.txt`
  (Administration Manual, Models 206/410/820 with Feature Package 2, 42 pp) and
  `manuals/merlin-410-820-service-manual.pdf/.txt` (Service and Maintenance Manual
  518-600-012IS, Feb 1985, 177 pp). Diagrams are images and are not in the .txt.
- BUTTON LAYOUT vs ADDRESSES (admin manual pp. 19-22 + captures; inference that fits
  every data point so far). Jack 10 is the administrator/attendant terminal, and ITS
  default layout differs from other sets: the two right-hand columns are Intercom Auto
  Dial 10-19 and 20-29 (top = 19 / 29), then Saved Number / Last Number rows at the
  bottom. Left block is 2 columns x 5: col 1 top to bottom Line D, C, B, A, Intercom;
  col 2 Line H/Privacy, G, F, E, Intercom.
  * 81-8A = left block, numbered from the bottom, odd = column 1: 81 Intercom, 83 Line A,
    85 Line B, 87 Line C, 89 Line D (matches the measured Line 1-4 = 83/85/87/89);
    even = column 2 (82, 84 ... 8A; untested).
  * 91-9C = a 12-button column from the bottom: 91, 92 = the two bottom feature
    buttons, 93 = Intercom Auto Dial 10, ... 9C = Intercom Auto Dial 19 (untested
    beyond 93).
  * So the mystery lamp 93 is Intercom Auto Dial 10 = this set's own busy lamp: green
    while station 10 is off hook. Pressing it voice-announces to station 10, which is
    what Chris heard as "seems to page". Chris read "Outside Auto Dial" from the
    diagram for ordinary sets (terminals 11-29), not the attendant diagram. The 410
    therefore looks like it is on factory defaults already (inference).
- SYSTEM RESET procedure (admin manual p. 27, verbatim order): control unit Admin/Normal
  -> Admin; at the jack-10 set slide T/P to P; touch Administer (Send Message), the
  lower right button on a 34-button set; control unit switch back to Normal; dial *99
  (two beeps = worked; single low ring = system in use, retry); power the control unit
  off then on; T/P back to centre. Erases all programming and speed dials.
- ADMIN/NORMAL SWITCH on a 410 (2026-12-05). Chris's 410 has no switch labelled
  Admin/Normal, only "Ringing Yes/No". Service manual p. 7: the option switches are
  printed "Ringing" for standard features; Feature Package 2 ships a stick-on label
  "Admin/Normal - Toll Prefix/Area Code" that goes over it (missing on this unit).
  Admin manual p. 5 (PDF page 6) pictures the Model 410 with that label: the row of ten
  small switches above the voice terminal jacks is in two banks of five; the left
  bank is marked Normal (top) / Admin (bottom), the right bank Area Code (top) /
  Toll Prefix (bottom), with corner marks at the LEFT end of each bank. Reading
  (inference from the drawing, not stated in the text): the leftmost switch of the
  left bank is Admin/Normal, down = Admin. Not yet tried on the hardware. The manual
  says the switch may be left on Admin permanently without harm.
- T/P SWITCH + ADMINISTER 2026-12-05 00:23 (`captures/2026-12-05_002323_bis34d_tp-switch-and-administer_admin-off-then-on.*`,
  120 s, 4801 polls, zero CRC failures). Chris's stated plan: Admin switch off: T/P to
  P, press Administer; T/P back; Admin switch on (he confirmed the switch was found);
  T/P to P; press Administer. Chris has FP2 confirmed. Timeline:
     4.21 s  status 0043 -> 0443 (stays)  -> first-seen addresses 80, 90, A0 (value 0),
             then 81 -> 1, 83 -> 4 -> 6, 85/87/89 -> 6, address 08 = 3
     7.18 s  status 047C for 400 ms, again at 10.63 s for 125 ms -> NO reaction from 410
    11.58 s  status -> 0043 -> 85/87/89 -> 0, 83 -> 2, 81 -> 0
    26.33 s  status -> 0443 -> 81 -> 1, 83/85/87/89 -> 6
    30.35 s  status 047C for 200 ms -> 81 -> 3, A1 -> 2, 83/85/87/89 -> 4 then 0, 81 -> 2
    39.28 s  status -> 0043 -> A1 -> 0, 83 -> 2, 81 -> 0
  Reading (measured values, inferred meanings):
  * status bit 10 (0x0400) = T/P switch in the P position, a level like the hook bit.
  * Administer (Send Message), lower right button: code 7C, lamp address A1 (2 = red,
    matching the manual's "red light comes on"). A1 = bottom of the right-hand column,
    which supports "addresses count from the bottom of each column".
  * With the Admin switch off the 410 ignores Administer; with it on, it enters
    administration mode. Moving the Admin switch itself produces no traffic to the set.
  * New lamp values 4 and 6 appear on the line buttons in programming mode, so bit 2
    (0x4) of the lamp value means something beyond red/green (flash? not yet known;
    what the lamps looked like was not reported).
  * New addresses 80, 90, A0 (one per lamp group, value 0) are sent once when P is
    entered, and 08 = 3 once. Meaning unknown.
- SYSTEM RESET (*99) + POWER CYCLE 2026-12-05 00:28 (`captures/2026-12-05_002832_bis34d_system-reset-star99-and-power-cycle.*`,
  120 s, 4501 polls, zero CRC failures). Chris heard the two-beep confirmation, so the
  410 is now on initial feature assignments. Timeline:
     3.26 s  T/P to P (0443); 5.89 s Administer (047C) -> admin mode, A1 = 2 as before
    19.04 s  status 0443 -> 0543 (off-hook bit set; held until 27.89 s)
    20.86 s  status 054B for 175 ms; 21.69 s and 22.36 s status 055A (175, 200 ms)
    23.14 s  two filler words 1000 (not the usual x100), then at 23.19 s control word
             00BE (address 0B, value E), then a rapid resend of lamp words
    33.89 s  last poll before power-off; the line is silent for 6.86 s
    40.75 s  one poll 0000 (answered 0443 by the set), 0.68 s silence, then 1000 and
             about 3 s of filler-only polls before the lamp scan resumes
    45.92 s  T/P to centre (0043) -> 83 -> 2, A1 -> 0, 81 -> 0
    66.37 s  handset lifted for 1.5 s (0143) -> 93 -> 1, 83 -> 3, as before the reset
  Reading (measured values, inferred meanings):
  * Dial pad codes: * = 4B, 9 = 5A (from dialling *99).
  * Address 0B value E arrives at the moment of the two-beep signal: 0B is a
    tone/alert command to the set (first sighting; one data point).
  * The set powers from the 410 (-48 V pair), yet it answered the very first poll
    after power-up, so it comes up faster than the 410.
  * Behaviour after the reset is the same as before it (93 lights on off-hook), so the
    410 was already on defaults, as the manual's attendant layout suggested.
  * Bits 8 and 10 combine: 0543 = off hook + T/P at P + no button.
    Chris confirms he lifted the handset to dial *99, so bit 8 = handset off hook.
- BUTTON SWEEP 2026-12-05 00:33 (`captures/2026-12-05_003355_bis34d_button-sweep_lamp-buttons_dark-buttons_dialpad.*`,
  150 s, 6001 polls, zero CRC failures; the dial pad was NOT pressed despite the
  filename). Chris's order: lamp buttons column by column from the left, each top to
  bottom; handset lifted briefly as a marker (seen at 50.3-51.3 s); then gray buttons;
  after a pause Conference, Drop, Transfer, Hold again. 46 presses detected.
  BIS-34D BUTTON CODES (status low byte while held), top to bottom; lamp address in
  brackets, * = lamp address confirmed by a lamp change in some capture, others follow
  the "count from the bottom of the column" rule:
    col 1 (left block):  7A [89*] Line D, 79 [87*] Line C, 78 [85*] Line B,
                         68 [83*] Line A, 69 [81*] Intercom
    col 2 (left block):  72 [8A*] (default Privacy/Line H; pressing it set 8A = 1),
                         71 [88], 70 [86], 60 [84], 61 [82*] second Intercom
    col 3 (12 buttons):  67 [9C], 5F [9B], 57 [9A], 56 [99], 5E [98], 66 [97], 65 [96],
                         5D [95], 55 [94], 54 [93*] Intercom Auto Dial 10, 5C [92], 64 [91]
    col 4 (12 buttons):  7F [AC], 77 [AB], 6F [AA], 6E [A9], 76 [A8], 7E [A7], 7D [A6],
                         75 [A5], 6D [A4], 6C [A3], 74 [A2], 7C [A1*] Administer/Send Message
  Gray (no lamp) buttons: Conference 6A, Drop 6B, Transfer 62, Hold 63 (labels from the
  final four presses, which Chris gave in order). Speakerphone 4C (pressed twice).
  UNRESOLVED bottom row: Chris reports Recall, Message, HFAI (x2), Microphone,
  Speakerphone (x2) = 7 presses, but only 4E, 4D, 4C, 4C were seen. Guess from the
  adjacent codes: HFAI 4E, Microphone 4D, and Recall/Message produced no code; needs a
  slow re-run of that row.
  Other observations: pressing 54 (own Intercom Auto Dial) briefly sent address 00 = 5
  and lamp 93 = 8, so lamp bit 3 (0x8) exists too; pressing 72 left lamp 8A = 1 (still
  on at the end of the capture: Privacy is probably switched ON now); most Auto Dial
  buttons drew no reaction from the 410 with the handset down.
  Still unmapped: dial pad except * = 4B and 9 = 5A.
- BOTTOM ROW + DIAL PAD 2026-12-05 00:40 (`captures/2026-12-05_004032_bis34d_bottom-row-and-dialpad.*`,
  90 s, 3600 polls, zero CRC failures). Requested order: Privacy (if lit), Recall,
  Message, HFAI x2, Microphone, Speakerphone x2, pause, dial pad 1-9 * 0 #. Seen:
     2.80 s 72 -> lamp 8A 1 -> 0 (Privacy off again)
     8.12 s 4E (held 1.4 s), 11.60 s 4D (held 1.1 s): no reaction from the 410
    13-24 s nothing at all on the wire
    24.62 s and 27.42 s 4C: speakerphone on, then off, as before
    38.65 s on: 48 50 58 49 51 59 4A 52 5A 4B 53 5B = keys 1 2 3 4 5 6 7 8 9 * 0 #
  Reading: by order and the 3 s spacing, Recall = 4E and Message = 4D, and the three
  presses of HFAI, HFAI, Microphone fall in the silent 13-24 s window, i.e. those two
  buttons are not reported to the 410 (inference; Chris has not yet said what he saw
  or whether he pressed them). Same pattern as the earlier sweep (4E, 4D, gap, 4C, 4C).
  Dial pad code = 0x48 + 8*(column-1) + (row-1).
- 2026-12-05: wrote `PROTOCOL.md`, the distilled reference of everything above. Keep
  it in step with this log when something new is measured.
- RING COMMAND CANDIDATE (2026-12-05, re-reading the 00:23 and 00:28 captures): control
  word address 08 value 3 is sent at 5.10 s and 10.23 s (5.1 s apart) while T/P = P,
  once more at 26.70 s after the second switch to P, and not after Administer is
  pressed. Admin manual p. 30: "The voice terminal rings every 5 seconds to remind you
  it is in program mode." So 08 = alerter/ring command (inference; needs Chris's ears).
  Ways to capture real ringing: BIS-10 on jack 11 calling intercom 10; or a CO line
  from the Grandstream (ext 141-144) into line jack A.
- INTERCOM CALL FROM THE SECOND SET 2026-12-05 00:49 (`captures/2026-12-05_004954_bis34d_intercom-call-from-10button-set.*`,
  60 s, 2400 polls, zero CRC failures). Second set = the ORIGINAL 10-button set (Chris:
  "it's not a bis10"), on another station jack; the lamp data says station 11. Tap is
  still on the BIS-34D at jack 10. What the 34D's wire showed:
     5.43-6.26 s  lamp 94 = 1 then 0; 8.88 s 94 = 1 again
     8.91 s       83: 2 -> 3 -> 1, 85: 0 -> 2;  9.78 s 83 -> 0, 85 -> 0, 83 -> 2
    11.88 s       18: 5 -> 1, 81: 0 -> 4 -> 6, 8E = 1, 94: 1 -> 8, 83: 2 -> 0
    15.96 s       18: 1 -> 5, 94: 8 -> 0, 81: 6 -> 2 -> 0, 8E = 0, 83 -> 2
    17.98 s       status 0143 (34D handset up) -> 93 = 1, 83 = 3
    18.66 s       status 0161 (button 61, second Intercom) -> 83 -> 0, 82 -> 1 -> 3
    19.36, 20.56 s status 0148 twice (dial pad 1, 1); 22.51 s handset down, lamps restored
    26.68-27.21 s lamp 94 = 1 then 0
  Reading (inference from the lamp words; Chris's account of what he did is pending):
  * Lamp 94 = Intercom Auto Dial 11 = busy lamp of the other set: green whenever that
    set is off hook. Second confirmed address in that column (93 = station 10).
  * When the other set took Line A, our Line A lamp went to 1 (green only = in use
    elsewhere) and our red "selected line" marker moved to Line B (85 = 2).
  * 11.88-15.96 s is the incoming intercom call from station 11: NO ring or tone
    command (no address 08 or 0B); instead audio control 18 = 1 and the Speakerphone
    lamp on, i.e. the call was voice-announced through the 34D's speaker. Intercom
    lamp 81 shows 4 then 6, and the caller's Auto Dial lamp 94 shows 8: these are the
    still-undecoded lamp bits 2 and 3 in a known situation (incoming intercom call).
  * Address 18 values so far: 5 normal, 4 speakerphone on, 1 voice-announce incoming.
  * Per Chris afterwards: lamps "looked flashing on the receiver, solid on the caller".
    So on the receiving 34D the lamps carrying values 4/6 and 8 were flashing, which
    makes lamp bits 2 and 3 flash modifiers (which lamp, which colour and which flash
    rate belongs to 4 vs 8 was not distinguished; the caller's set is not on the tap).
    Chris, a moment later: the rapid flash was on the Intercom Auto Dial 11 button when
    the call came from 11. That lamp (94) carried value 8, so 8 = rapid flash; Chris
    then confirmed the flash was GREEN. He also agrees the right-hand columns on this set are Intercom Auto
    Dial 10, 11, ... and that pressing one pages (voice-announces to) that station.
  * Then the 34D called station 11 back: handset, Intercom (61), 1, 1.
- LAMP VALUES 4, 6, D 2026-12-05 01:01 (`captures/2026-12-05_010130_bis34d_program-mode_line-a-ring-option-cycle.*`,
  60 s, 2400 polls, zero CRC failures). Program mode (T/P = P, no Administer), Line A
  pressed three times to step its ring option (admin manual p. 28: red on = Ring, red
  flash = Delayed Ring, red off = No Ring). Lamp 83 went 6 -> D -> 4 -> 6, one step per
  press (status 0468 each time); the other line lamps stayed at 6. Chris's eyes: at
  the start all four lines "red with slow flashing green"; then "a slow flashing red";
  then "no red"; then back to the start. So:
    6 = red steady + green slow flash    D = red slow flash (+ green slow flash, assumed)
    4 = green slow flash, red off
  The reminder ring 08 = 3 is in this capture too, about every 5 s while in P.
  Line A's ring option was returned to Ring (lamp back to 6 before leaving P).

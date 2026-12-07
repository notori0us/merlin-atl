# Hand-over from agent B (PROTOCOL.md, SOUNDS.md), 2026-12-07

## Files written, and sizes before and after the owner's "simplify" steer

| File | Original | First version | After the steer |
|---|---|---|---|
| `~/workspace/merlin-atl/PROTOCOL.md` | 587 lines, 44.7 kB (orig/PROTOCOL.md) | 543 lines, 36.1 kB | **370 lines, 23.3 kB** |
| `~/workspace/merlin-atl/SOUNDS.md` | 218 lines, 23.8 kB (orig/ALERT-SOUNDS.md) + sound tables of orig/PROTOCOL.md + about 700 log lines | 650 lines, 54.3 kB | **411 lines, 27.6 kB** |

Nothing else was touched. First versions are kept for comparison in
`/tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/agentB/v1/`
(scratch scripts `census.py`, `powerup.py` one level up).

Shape after the steer. PROTOCOL.md: a one-paragraph summary, then each section opens
with a **Rule** and continues with tables (sections: 1 conventions, 2 physical layer,
3 link layer with one port life-cycle table, 4 control word, 5 status word).
SOUNDS.md: sections 1-4 are rules and summary tables (set sounds, control-unit tones,
DTMF, not yet measured); the knowledge bank is R1-R7 at the end (per-code
measurements, manual quotes, other documentary facts, sources, recording method and
clock offsets, recordings by capture id, DTMF per key).

Citations: captures by timestamp id; BEHAVIOUR.md by section letter A-H. Section
numbers other documents may cite: PROTOCOL 3.3 life cycle, 3.4 top bits, 4.1 address
map and scan, 4.2 lamp values, 4.3 address 18, 4.4 alert words, 5.1 debounce, 5.2 key
codes, 5.3 local to the set; SOUNDS 1 set sounds, 2 tones, 3 DTMF, R6 recordings.

## Checks run against the decoded captures (124 `.txt` files, analysis only)

1. CRC recomputed over all 722,380 decoded frames: no mismatch.
2. 368 alert words; every one preceded one poll earlier by 0x0000 / 0x1000. Codes:
   01 03 05 0A 0E 23 2F 37 43 63 83 8B 8F 92 93 96 97 A3 BE C3 D6 E3.
3. Lamp values sent: 0-8, A, D, F; never 9, B, C, E. Lamp addresses never non-zero:
   84, 91, 92, A2-AC. Address 18: 5, 4, 1, 3 only. 19: always 0.
4. Status low bytes: 42, 43 and the key codes; never 44-47, 4F, 73, 7B. Bit 9 never.
5. Dial pad 3 = 58, 4 = 49, 7 = 4A confirmed (`2026-12-05_004032`, `2026-12-07_000014`).
6. `tools/dtmf_bursts.py` re-run on `2026-12-06_220146` and `234806`: tables reproduce.

## Findings that differ from NOTES / the audits (agents C and D did not have these)

A. **X-10 is settled by the capture.** `2026-12-05_002832`: 0x0000 at 40.745 s, first
   non-filler word at 47.195 s = 6.45 s, not "about 3 s". The three captures with a
   set give 6.45, 6.48, 6.69 s. PROTOCOL 3.3 states both the old reading and the
   capture. OPEN.md O-22 should be reworded.
B. New [M1]: `2026-12-06_204825` power-up was 0x0000, 1.662 s pause, 0x0000 again (the
   other four: 0.65-0.68 s, then 0x1000). For OPEN.md.
C. **X-9 (ten or twelve).** Both given side by side. From the raw files: in the 12-05
   unplug three poll slots before the ten decoded flagged words are lost in the
   transient; in both 12-06 unplugs and at power-up into an empty jack the run is
   twelve, and the flagged word is the unanswered word itself repeated with bit 15.
   The old "closing sequence" `8E=0, 8F=0, 00=0` is just the next three scan words
   (12-06: `8A 88 86`, `A8 A9 AA`), followed by `19=0`, `18=5`.
D. **Lamp scan pass = 2.200 s** (39 words in 44 slots of 50 ms; 14 passes in
   `2026-12-06_211336`), not 1.95 s. SCENARIOS / BEHAVIOUR / CLAUDE.md may say 1.95 s.
E. **G16 / part of O-47 settled:** the reminder keeps its 5.125 s grid through Speaker
   presses; each press adds one word 75-100 ms after the key.
F. **O-50 first half settled:** every alert word is preceded by 0x0000.
G. New [M1]: the two scan passes of `2026-12-06_153158` have a filler where the 0x0000
   word belongs.
H. Bit 14 / 15 sightings with valid CRC, for OPEN.md (PROTOCOL 3.4 has them without
   line numbers): `2026-12-06_140832` line 77 (C 8a80 / S 4043); `173954` line 1330
   (9100 / 4042), lines 1339-1340 (undecodable control, S c042), line 1341 (d920 /
   4042); `212132` line 500 (9100 / 4143); `023736` lines 1142-1143 (S c043 mis-slotted,
   then 8100 / 4043). Five of five bit-15 control words drew status bit 14.

## Rule 4 hypotheses

One-line pointers only: PROTOCOL 3.4 (retransmission flags) and 4.4 rule 5 (ring data
word), SOUNDS 1.1 rule 7. SOUNDS rule 7 also quotes the patent's physical figures [D]
(cycle, prefix, suffix, tones, 20 Hz) in one sentence, no bit decode. OPEN.md has to
carry audit sections 0.1 and 0.2 in full.

## Tags

Lamp values D and F: "[M] wire, [M1] look" (wire sightings are several; Chris's
visual description is single). Nothing was upgraded.

## orig/PROTOCOL.md: paragraphs not kept, and their home

| orig lines | Paragraph | Should be in |
|---|---|---|
| L1-13 (bench description) | which sets, which jacks | BENCH.md |
| L36-37 (parts) | General Purpose Adapter report | OPEN.md |
| L122-143, L174-192 | sound tables, PPP slot text, long-ring text | SOUNDS.md 1.1-1.3, R1 (done) |
| L315-319 | select another line; handset up / down | BEHAVIOUR B |
| L320-321 | Speakerphone key (wire rule kept, 4.3) | BEHAVIOUR B / H |
| L322-324 | another set off hook; marker moves | BEHAVIOUR B |
| L325-327 | incoming voice-announced intercom call | BEHAVIOUR D |
| L328-334 | ordinary station at jack 11 | BEHAVIOUR A or B |
| L335-340 | incoming outside call (X-23: lamp leads the ring by 0.25-0.97 s) | BEHAVIOUR B |
| L341-345 | transfer on a live call | BEHAVIOUR C |
| L346-356 | Delayed Ring, No Ring, Line Request | BEHAVIOUR B |
| L357-362 | intercom call to an off-hook set | BEHAVIOUR D |
| L363-365 | programming a feature onto a button | BEHAVIOUR F |
| L366-372 | Auto Dial `*6`, Manual Signaling | BEHAVIOUR D / E |
| L373-374 | answering an announce by lifting the handset | BEHAVIOUR D |
| L375-382 | Do Not Disturb | BEHAVIOUR D (C for transfers) |
| L383-387 | call waiting; switching lines without Hold | BEHAVIOUR B |
| L388-392 | Conference and Drop | BEHAVIOUR C |
| L393-396 | bridging and Privacy | BEHAVIOUR B |
| L397-398 | hanging up (X-11: 200-225 ms) | BEHAVIOUR B; debounce kept in 5.1 |
| L399-402 | invalid intercom calls | BEHAVIOUR D (tones: SOUNDS 2) |
| L403-404 | Transfer, Conference, Drop while idle | BEHAVIOUR C |
| L405-414 | administration mode (X-13) | BEHAVIOUR G |
| L415-425 | Hold, Automatic Hold Release, no free line | BEHAVIOUR C |
| L426-438 | Privacy toggle; announce versus ring; program-mode entry | BEHAVIOUR B / D / F / G |
| L439-442 | System Reset; power cycle ("about 3 s" is wrong, see A) | BEHAVIOUR G / A; wire part in 3.3 |
| L444-458 | dialling out; redials; Outside Auto Dial | BEHAVIOUR B / E |
| L459-472 | Call Pickup; Send Message | BEHAVIOUR D / G |
| L473-482 | call restriction | BEHAVIOUR G |
| L483-489 | power-off loses programming; Chris's decision | BEHAVIOUR G, BENCH.md, DESIGN.md |
| L490-506 | speed dial (X-16); loudspeaker paging; button-free | BEHAVIOUR E / D / G |
| L507-530 | receiving announce, page, transfer; Auto Answer; line selection order | BEHAVIOUR D / C / F |
| L532-562 | section 7 "Not known yet" | OPEN.md (display, audio pairs, CO lines: closed) |
| L564-573 | section 8 "What an emulator needs" | DESIGN.md |
| L575-587 | section 9 tools, manuals, scope hookup | BENCH.md, tools/README.md, SOURCES.md |

## Dropped in the simplification pass (first version to final)

From PROTOCOL.md, as narration or as belonging elsewhere:

- The per-capture start-up table (now one life-cycle table; exact figures in A above).
- Line numbers of the bit-14/15 sightings (H above, for OPEN.md).
- The "lamp addresses by set model" subsection (folded into 4.1 and the key table).
- Long "where used" lists per lamp value (kept to the main uses; BEHAVIOUR B, C, F, G
  must carry the sequences such as Hold 3, 7, 3, 1, 8 and Transfer 3, 7, 5, 8).
- Patent side notes (typos in US 4,454,383, comparator offsets), idle-noise figures,
  the per-pin capture lists, the 1.4 s long key press, "how the pad was first read".
- The General Purpose Adapter sentence (OPEN.md) and the closing "where the rest is".

From SOUNDS.md, own material: Chris's by-ear quotes and the order in which things were
found (notes/), detector details, the spread figures of each clock offset, the "used
for" column of the recordings table, the retraction stories (only the withdrawn DTMF
rule is still named), the faint 7.8-8.4 kHz pickup tone on pins 7-8, the patent
comparison table (now one sentence).

From orig/ALERT-SOUNDS.md, dropped as superseded or no longer useful:

- Its "measured" columns and row notes (replaced by SOUNDS 1.2, 2 and R1).
- The trigger and "sets / packages" columns of Table 1 (triggers are BEHAVIOUR; the
  package is kept only where it matters, e.g. personalized ring = FP2).
- The twelve-item capture checklist with its capture ids: eleven items are done. What
  is still unrecorded is SOUNDS section 4. captures/INDEX.md and BEHAVIOUR.md need
  the capture ids per alert (they were also in the old checklist).
- Table 2 rows where the documents say nothing; the "how to set" column and the rows
  Auto Answer, Intercom Auto Dial, Call Pickup, Group Paging zones, Night service of
  the features table (procedures belong to BEHAVIOUR F / G).
- Cross-reference material: the Merlin Plus card (MP) and the System 25 quotes
  (abbreviated alerting, priority ring, cadence numbers); one warning line is kept.
- The list of unreachable URLs except the UG1 scan, the "same document" note, and the
  three unverified leads to online recordings.

If any of this should survive verbatim, the simplest way is to keep the old
ALERT-SOUNDS.md under `notes/` as the 2026-12-05 research snapshot.

## Could not verify

- Take 5 slot analysis (L / H / M, 50.11 ms period, slot levels) is the log's
  subagent analysis, not re-derived. Microphone levels and burst lengths as logged.
- Key-relative times on audio-pair recordings (e.g. busy tone 0.53 s after the last
  digit) come from the log.
- Pause 1.65 s: the log says "three times"; I see two dialling runs and wrote "the
  same two" recordings.
- Patent figures of US 4,454,383 and US 4,560,837 are from the handoff and the notes;
  US 4,477,697 figures I read in `patents/US4477697A.txt`.

## Decisions for the coordinator

1. **Chris's own number is in the inputs.** orig/NOTES.md L3484, L3509-3510 and L3534
   spell the stored number (digits, key codes, DTMF pairs), and the decoded capture
   `2026-12-07_000014` holds its key codes. A verbatim split into `notes/` carries
   them. My files do not contain it. Decide whether the notes split redacts them.
2. Findings A-H change what OPEN.md, BEHAVIOUR.md and CLAUDE.md should say.
3. `ALERT-SOUNDS.md` is superseded by SOUNDS.md: remove or archive it, and change its
   row in CLAUDE.md.
4. PROTOCOL.md no longer has behaviour, open questions or emulator needs; CLAUDE.md's
   "Read first" text ("section 6 of PROTOCOL.md", "open questions") is stale.

# done-D.md: hand-over of agent D (PLAN, OPEN, DESIGN, BENCH, SOURCES)

Written 2026-12-07; rewritten after the owner's "simpler, not just adding" steer.
All five files are in ~/workspace/merlin-atl. No other file was touched, no
hardware tool was run, no network was used.

## Sizes before and after the trim

| File | Before | After | Opens with |
|---|---|---|---|
| PLAN.md | 131 lines, 9.3 KB | 89 lines, 6.1 KB | goal, phase table (one page), then the progress log |
| OPEN.md | 253 lines, 31.9 KB | 227 lines, 20.4 KB | short version: what waits for Chris, the two hypotheses, cheapest bench items; then one line per item |
| DESIGN.md | 363 lines, 31.5 KB | 191 lines, 14.1 KB | short version: what is to be built, the decisions, the rule before driving a set |
| BENCH.md | 435 lines, 32.8 KB | 219 lines, 14.3 KB | section 1 rules, section 2 state when last touched; tables below |
| SOURCES.md | 309 lines, 25.8 KB | 195 lines, 15.0 KB | short version: what no document gives, what was read how; tables below |
| Total | 131.3 KB | 69.9 KB | |

## What was cut, and where it lives now

- DESIGN: the fifty audit facts D1-D50 restated as one-liners are gone; a 14-row
  "Traps for an implementer" table links to the owning sections. The chronology of
  the "which first" discussions and the pin-level detail of the ESP32-C3 evaluation
  are cut; the log entries of 2026-12-06 (notes file g) hold them.
- BENCH: command lines, ring_merlin.sh behaviour and the alignment recipe are no
  longer repeated (home: `tools/README.md` sections 2 and 6); pin-role and level table
  (home: `PROTOCOL.md` "Physical layer"); gateway behaviours (home: `BEHAVIOUR.md`
  "Not to emulate"); switch functions (home: `BEHAVIOUR.md` part 3, K); the tap
  history table became two lines (per capture: `captures/INDEX.md`). The old awk alert
  filter is dropped because `tools/README.md` 6.2 says it is superseded.
- SOURCES: the patent-against-bench table (home: `PROTOCOL.md` "Physical layer" and
  "Link layer"), the ring-patent summary (home: `SOUNDS.md` section 1; hypothesis in
  OPEN A-1), URLs of the online-only documents (home: `SOUNDS.md` R4). The page and
  line pointers were kept as the lookup bank, merged into one table.
- OPEN: every item is one table row; the measured detail that the rows used to repeat
  is in the owning document or the log. The A-1 decode table and the A-2 frame table
  were kept because OPEN is their only home.
- PLAN: phase cells shortened; decided / recommended as two paragraphs; "Waiting for
  Chris" as one paragraph of ids.

## New since the first hand-over

- "Micro Merlin" future idea (Chris 2026-12-07, in the session), in his words: PLAN
  (below the phases), DESIGN section 1 (roles table, coordinator's reading marked
  [I]), OPEN D-19. Not a phase.
- OPEN B-27: I checked `2026-12-05_002832*.txt`. The 0x0000 at power-up is at 40.745 s
  and the first lamp words at 47.195 s: 6.45 s, as PROTOCOL "Port life cycle" now
  says. The log's 3.7 s is not in the file. B-27 and D-16 say so; the unplug counts
  (ten decoded or twelve) are still given both ways (B-28). `BEHAVIOUR.md` section 5
  still says "3 s or 6.5 s".
- BENCH rule 9: power off before touching the cartridge (from audit O-70).

## Section names other documents can cite

- BENCH: 1 Rules, 2 State when last touched, 3 Equipment, 4 Jacks (with the option
  switches), 5 Hookups, 6 Test calls, 7 Recording, 8 Cheat sheet, 9 Known faults
  (F1-F10).
- DESIGN: 1 Roles, 2 Decisions, 3 Requirements (S1-S12, C1-C12, simulator), 4 Traps,
  5 Hardware evaluations, 6 Measure before a PCB, 7 Which emulator first, 8 Before
  driving a set.
- SOURCES: 1 In the folder, 2 Where to look, 3 From the patents, 4 Display research,
  5 Not in the folder, 6 Second-hand, 7 Status of the frozen handoff.
- OPEN: ids B-1..B-41, H-1..H-12, A-1..A-13 (with A-4b), D-1..D-19, closed C-1..C-17.
  No other document cites an id yet (grep), so the numbering is free of conflicts.

My links into the other documents follow their headings as of 2026-12-07 about 01:00:
PROTOCOL "Conventions", "Physical layer", "Link layer", "Check field", "Port life
cycle", "Top bits", "Control word", "Lamp values", "Address 18, loudspeaker control",
"Alert words", "Status word", "Never reported: local to the set"; BEHAVIOUR "The
model", R1-R11, part 3 letters A-K, "Not to emulate"; SOUNDS sections 1-3, R1-R5;
tools/README.md sections 2 and 6.

## For the coordinator to decide or fix

1. `tools/README.md` 6.3 cites "BENCH.md, section 7.4": it is now section 7, paragraph
   "Combined take". Its "sections 1 and 6" are still right.
2. `CLAUDE.md` says BENCH holds "recording commands": the commands now live only in
   `tools/README.md`; BENCH section 7 is the bench-side checklist.
3. `CLAUDE.md` gives "laptop on battery while the scope is connected" and "wait for
   Chris's go" as bench rules with BENCH section 1 as the full list. I found no source
   for either as a rule in the snapshot (the log only records that the laptop was on
   battery for the first AD3 connection), so BENCH does not state them. Give a source,
   or drop them from CLAUDE.md, or tell me to add them as Chris's rules.
4. PLAN phase 4 says "In progress 2026-12-07": flip it when the reorganisation ends.
5. Chris's own number: the split log (takes 13-15) spells out its digits as key codes
   and decoded DTMF. My files do not contain it. Redact or not is yours.
6. Not in the snapshot, attributed to "the session" and worth confirming with Chris:
   "keep the start-up sequence" (DESIGN section 2), "let's not do that right now"
   (PLAN, DESIGN, OPEN D-2), Do Not Disturb at line 12 switched off (BENCH section 2
   marks it [?]; OPEN D-12).
7. The two hypotheses (A-1, A-2) are stated in full only in OPEN; D-11 is the decision.

## My own additions (unchanged from the first hand-over; check them)

- BENCH section 2: line 10 is on ring choice 4 [M] from `2026-12-07_000014` (reminder
  code 83), although the log's last word was ring 1 at 23:44; an unrecorded power-off
  between 23:45 and 23:52 cannot be excluded [I].
- OPEN B-9: a likely explanation [I] for lamp 93 = 1 in take 14.
- OPEN A-1: the row for code 37, added after the audit; it fits.
- OPEN A-2: the seven flag-bit lines re-checked in the four capture files.
- SOURCES section 4: the S25 display passages describe the attendant console's
  display module, not the display set.

## Doubts

- Cheat-sheet page numbers are those the log collected; some rows have "UG" or "-".
- Every part number and price in DESIGN section 5 is unverified agent research.
- Whether a Type II cartridge is fitted is [?] (sold "with paging and music on hold";
  Chris lists paging gear and music on hold as not available).

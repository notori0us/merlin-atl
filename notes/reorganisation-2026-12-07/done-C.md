# done-C.md: hand-over from agent C (behaviour and scenarios)

## Files written (all in ~/workspace/merlin-atl)

| File | Lines | Bytes | What it is |
|---|---|---|---|
| `BEHAVIOUR.md` | 374 | 24 491 | The understanding: model, eleven general rules (R1-R11), then one table per feature letter with only what each feature adds, its tag, its SCENARIOS rows and its bank section |
| `BEHAVIOUR-SEQUENCES.md` | 1465 | 85 829 | The knowledge bank: word-by-word sequences, timings, captures, caveats. Sections 0, A-M, numbered (C.6 etc.); the numbers are what the other two files point at |
| `SCENARIOS.md` | 333 | 42 128 | Acceptance list, 160 rows in one six-column schema, T1-T24 record, "Not to emulate" rows N1-N7 |

Before / after (owner's steer on size): the first version of BEHAVIOUR.md was one file of
1465 lines / 85.7 KB. It is now 374 lines / 24.5 KB, and the old text became the bank
unchanged except for its header. SCENARIOS.md was 238 lines / 25.8 KB with 90 rows; it is
333 lines / 42.1 KB with 160 rows (average row 197 characters, one line each); the
"Not captured yet" and "Needs equipment" lists left the file.

A copy of the first long version is at
`/tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/agentC/BEHAVIOUR-long-v1.md`.

## What is not as asked

- **The bank is not yet "tables per capture".** It is the previous detailed text, by
  section: prose and bullets with tables where the content was enumerable (hold reminder,
  Transfer Return, restrictions, hook switch, failed intercom calls, programming codes).
  Nothing measured was dropped. Converting every sequence into per-capture tables is a
  further pass I did not do.
- Section 0 of the bank overlaps the rules R1-R11 of BEHAVIOUR.md (the bank has the
  evidence, the short file the rule). Some duplication remains there.
- SCENARIOS.md grew, because 70 rows were added. Only five long cells were shortened.

## Conventions I adopted (please confirm or change)

- [M] = shown in two or more cited captures; [M1] = one capture. I never turned [I], [D]
  or [?] into [M]. "+ear" in SCENARIOS status = part of the row rests on Chris's report.
- SCENARIOS "Section" column = section of BEHAVIOUR-SEQUENCES.md. The same letter in
  BEHAVIOUR.md part 3 has the rule.
- Not-to-emulate rows are N1-N7 (not M1-M7, which would collide with the tag M1). The
  bank's sections for them are L and M.
- References to other agents' files are by topic, not section number: `PROTOCOL.md` (lamp
  value table, lamp address map, address 18, alert code table, status word), `SOUNDS.md`
  ("alert NN", "announce beep", "control-unit tones", "DTMF", "intercom ringing tone",
  "personalized rings"), `BENCH.md`, `OPEN.md`, `captures/INDEX.md`, `notes/INDEX.md`
  ("notes 2026-12-06 18:33" = a dated heading). All those files exist now; I did not
  check each topic name against their final headings.

## Rows corrected in SCENARIOS.md (each checked in the decoded capture)

A2 (twelve flagged polls in `2026-12-06_190225`, ten in `2026-12-05_134154`), B10, C4
(reminder repeats: 96 at 69.6, 132.5, 195.3 s in `2026-12-06_183326`; off-hook form 92),
C8 (sender's lamp stays 8, then 4, 6, alert 97; no 5), C11 (3,1,0 for a conference leg,
3,2,0 for the only line), E4 (off hook only; on hook is new row E6), F1 (`81=1` only when
announcements are allowed), F6 (now tagged inference), G6 (`*2n` with a station selected
clears the selection and does not take), G8, H6. Evidence ids corrected for B1, C1, C2,
C3, F3. Every "D1 / 00:1x" style reference became a capture id; all ids were checked to
exist in captures/. D11 is the only row without a capture.

## Read from decoded captures for this work, not in the lab log (agent B, agent D: please note)

1. `80=0`, `90=0`, `A0=0` are sent on leaving P as well as on entering it (about 75 to
   150 ms after the switch moves), and at attach; not on Administer
   (`2026-12-05_002323`, `2026-12-06_163143`, `2026-12-06_204825`).
2. Start-up wait (audit X-10): decoded `2026-12-05_002832` shows fillers only until 6.45 s
   after power-on, against the log's "about 3 s"; `2026-12-06_204241` 6.6 s,
   `2026-12-06_204825` 6.8 s. Both figures are given, not reconciled. `2026-12-06_204825`
   started with 0x0000 three times and no 0x1000.
3. Personalized-ring reminder (audit G16): the reminder keeps its own 5.125 s schedule
   from entry into P; a Speaker press adds one immediate word and does not reset it. The
   "3.2 s later" of 2026-12-05 was the phase of that schedule (`2026-12-05_235336`,
   `2026-12-06_230208`).
4. `93=1` on the attendant's lift is the ordinary busy lamp of station 10 on its own Auto
   Dial 10 button: absent after the button was reprogrammed `*66` (`2026-12-06_211530`),
   back after the next power-off (`2026-12-06_224935`, `2026-12-07_000014`). Tagged [I].
5. Lamp value A a second time as a lasting state (`2026-12-07_000014`).
6. Take 14 (`2026-12-07_000014`): after leaving P during a speaker call the lamps are
   those of a held call (`83=8`, then A, then 3 on lift); the log says the call "was ended
   by the switch". I give the words as [M1] and the meaning as [?].
7. Transfer Return in `2026-12-06_003027`: 18.4 s after the last digit (16.9 s after the
   hang-up), which widens the spread at count 3 to 12.7 to 18.4 s.
8. Lamp-to-first-ring offset ranges from -25 ms to +0.97 s over ten captures; the log's
   "25 ms later" came from one.
9. Alert words 83 and D6 are also preceded by 0x0000 (checked).

## Two measurements kept side by side (brief rule 4)

X-9: ten flagged polls and twelve, with captures. X-10: about 3 s (log) and 6.45 to 6.8 s
(decoded captures). The two audit hypotheses appear only as one-line pointers to OPEN.md.

## Could not be verified or placed

- "A page that can reach nobody gets busy tone": only Chris's remark of 2026-12-06 02:00;
  tagged [I], not recorded.
- Auto Dial with Intercom selected (D11) and the factory Auto Dial buttons announcing at
  the attendant set: Chris's word only.
- The working `*2n` entry was made off the tap; its silence is inferred from `*23` with
  no station selected.
- The second press after a stop character (E8) exists on audio only; the key press is
  inferred from a click.
- Whether a paging-group change survives leaving P without Administer: untested.
- Audit claims I left out for lack of support: none dropped outright; where an audit
  figure differed from the capture I used the capture.

## For OPEN.md (agent D): items moved out of SCENARIOS.md "Not captured yet" and the T table

Audio still to record: refusal ring D6 by microphone; tones on pins 7-8; the membrane
sets' sounds. Equipment not on the bench: Hands-Free Unit, Headset Adapter, General
Purpose / Multipurpose Adapter, paging gear, music on hold, extra alert, power-failure
transfer, 5-button set, Models 206 / 820, other cartridges. Codes and features: `*76`
Touch-Tone Enable, `##`, `*92` restriction override, `*73` / `*74` on buttons, flash and
Transfer characters in stored numbers, the 16-digit limit, the second press after a stop
on the data pair, the `*95` + `#60` button that does nothing, `#*` on a button-free set,
`*32` seen from the set, Line Request cancel, Auto Answer with a Hands-Free Unit, live
calls on Lines C and D. Call cases: conference with an intercom party, Conference after
Transfer, transfer to a busy station, what the Do Not Disturb set and a joining or
blocked station are sent, pickup of a call ringing only elsewhere, off hook just before a
transfer ring. Timing: hang-up threshold between 50 and 200 ms, what starts the hold
reminder timer, Transfer Return spread and the 26 s of `2026-12-06_002638`, conference
hold wait 0.85 to 2 s, first-ring offset (system cadence?), start-up wait, flash length,
link timing tolerances, T held with the data pair open. Oddities: first test call of
`2026-12-06_170827` never shown, `8A=1` for one second on leaving administration
(`2026-12-06_011212`), marker moved late in `2026-12-06_185139`, Auto Dial 10 lamp at
line 11 moving between 86, 8A and 9B, early end of `**` entry in `2026-12-06_192356`,
third and later digits under toll restriction, look of lamp values 7 and A, values 9, B,
C, E. Not done: T23, T24. Deliberately not run: System Reset refusal, `*4n`, PBX call log.

## For the coordinator to decide

1. Whether the bank should get the further pass into per-capture tables.
2. CLAUDE.md's layout table needs a line for `BEHAVIOUR-SEQUENCES.md` and a new
   description of `SCENARIOS.md` (160 rows; authority is now BEHAVIOUR + captures).
3. Whether items 1, 2, 3 and 6 above should go into the lab log as dated findings (I may
   not edit NOTES); items 2 and 6 contradict log wording.

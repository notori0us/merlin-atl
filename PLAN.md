# PLAN.md: the plan and where we are on it

Goal: understand the link between classic AT&T Merlin sets and their control unit well
enough to build a **set emulator** (answers a real control unit) and a **"mini Merlin"
control unit** (powers and polls real sets, lamps, rings, tones, calls). Software
models first, hardware later; long term the mini Merlin is a custom PCB from an online
assembly service (Chris, 2026-12-06). Done means: every row of `SCENARIOS.md` behaves
on the emulators as on the real 410, on the wire, on the lamps and by ear.

Ids like B-11 and D-2 are items in `OPEN.md`. Emulator detail: `DESIGN.md`. Bench and
its rules: `BENCH.md`. Dated evidence: `notes/`.

## Phases (status 2026-12-07)

| # | Phase | Status | Done means | Evidence, or what is missing |
|---|---|---|---|---|
| 0 | Research handoff | Done 2026-11-25 | sources searched, link patent found | `HANDOFF-2026-11-25.md`; `SOURCES.md` |
| 1 | Tap, capture, decode the link | Done 2026-12-05 | pinout, tools, CRC, both word layouts, four set models | `PROTOCOL.md`; `tools/` |
| 2 | Passive capture of behaviour (scenarios A-H, gaps T1-T24) | Essentially done 2026-12-06 | every feature the bench can exercise is captured and is an acceptance row | `BEHAVIOUR.md`, `SCENARIOS.md`, `captures/INDEX.md`. Left: T23, T24 (D-9, D-15); parts of T9, T15, T19, T22 (B-3, B-4, B-6, B-7, B-8); small items in `OPEN.md` B |
| 3 | Sounds: alert codes, tones, DTMF | Done 2026-12-07 00:04, less two sounds | each code matched to its sound; tones and twelve DTMF pairs measured | `SOUNDS.md`. Missing: codes D6 and BE (B-11) |
| 4 | Knowledge reorganisation | Done 2026-12-07 | one subject per document, one home per fact, one open list | `CLAUDE.md` index |
| 5 | Listen-only decoder on a microcontroller | Not started | a board beside a real set tracks every poll and lamp as the captures do; transmits nothing | `DESIGN.md`; H-7 |
| 6 | Minimal fake control unit drives one real set | **Not now** (Chris 2026-12-06) | one set shows every lamp value and sounds every alert on command | needs the written plan and Chris's agreement: D-2, H-6 |
| 7 | Fake set answers the real 410 | Not started | the 410 treats it as a set for hours without a flagged poll | `DESIGN.md` |
| 8 | Call logic, tones, audio in the fake control unit | Not started | every `SCENARIOS.md` row passes | `SCENARIOS.md` |
| 9 | Custom PCB | Not started | assembled board replaces the breadboard | "measure before a PCB" list in `DESIGN.md` closed first |

Beside the phases, software only, can start after phase 4:

- **Visual set simulator** that replays captures (shape agreed with Chris 2026-12-06
  17:10). Phase 6 compares a real set with it; phase 8 tests call logic against it.
- **Re-synthesis of the sounds** from the recordings (Chris 2026-12-06 22:23), A-6:
  done 2026-12-07 as `tools/synth_sounds.py` with examples in `sounds/` (recipe:
  `SOUNDS.md` R8), checked numerically only. Left: Chris listens to them beside a real
  set (D-21); the sounder's timbre (B-33); D6 and BE are predictions until recorded
  (B-11).

Future idea, noted only, not a phase (Chris, 2026-12-07, said in the session): "mini
merlin is interesting, but micro merlin (SIP phone to a single merlin line, simplified
feature set) is interesting, just note for future." Reading [I]: the one-port case of
the fake control unit, registering one set as one SIP extension; it would follow
phase 6 and needs no switching between sets. `DESIGN.md` section 1; D-19.

## Decided, and only recommended

Decided by Chris: the goal, two emulators, software first, `SCENARIOS.md` as the
acceptance test, the PCB as the long-term form, the simulator; the emulators do not
copy this unit's loss of programming at power-off; nothing drives a set, goes into an
"Other" jack or is bridged without a written plan he has agreed to; no `*99`, no
`*4n`; not driving a set for now.

Only recommended by the assistant (no commitment, no dates): the order of phases 5 to
9, starting phase 5 on the board Chris owns, a Pico-class board for the control unit,
the line interface sketch. The hardware advice is agent research from documentation.

## Next

1. Phase 4 is done; keep the documents current by the rules in `CLAUDE.md`.
2. Next bench session: read the bench state off the lamps (D-12); then the refusal
   ring by microphone (B-11), the Auto Dial stop question (B-8), the intercom error
   tone on the data pair (B-10).
3. Simulator: replay every capture, which also proof-reads `SCENARIOS.md` (A-5).
4. Analysis without the bench: hypothesis A-1; what the census and the timing study of
   2026-12-07 left open (A-3, A-16 to A-18).
5. Write the plan for driving a set (H-6) so phase 6 can be decided on paper.

Waiting for Chris: order of phases 5 to 9 (D-1); whether and when to drive a set
(D-2); buying hardware (D-3); pulling the cartridge and the brief power cut (D-9,
D-15); the cartridge battery (D-10); whether the two hypotheses enter the reference
(D-11); the bench state (D-12); who heard which beeps (B-30); opening a set (D-18).

## Progress log

Newest last; append one line per session or milestone.

- 2026-11-24: control unit delivered.
- 2026-11-25: research handoff written. Phase 0 done.
- 2026-11-29: working copy moved to lyra; all sets arrived; Feature Package 2 confirmed.
- 2026-12-04: tap built; pinout measured; first captures; CRC solved; capture tools.
- 2026-12-05: `PROTOCOL.md` written; key codes, lamp addresses, program and
  administration modes; four set models. Phase 1 done. Evening: first outside call,
  ring words, hold, transfer, ring options.
- 2026-12-06 00:03-02:45: alerts, Do Not Disturb, conference, administration, audio
  pairs identified, dialling memories, messages.
- 2026-12-06 14:02-16:40: speed dial, button-free operation, receiving side of calls;
  `SCENARIOS.md` written.
- 2026-12-06 17:00-21:21: gap list T1-T24, then T1 to T22; third station; option
  switches; power-off memory loss found and declared a fault.
- 2026-12-06 21:25-22:09: control unit's tones and all DTMF pairs on pins 4-5.
- 2026-12-06 22:16-23:44: microphone takes 1 to 10b: every alert sound, the eight
  personalized rings. Two hardware evaluations by a research agent.
- 2026-12-06 23:48 to 2026-12-07 00:04: takes 11 to 15: DTMF on all four lines,
  intercom error tone, Do Not Disturb busy tone, Auto Dial pause and stop.
- 2026-12-07: knowledge reorganisation (phase 4) done: one subject per document, log
  split into `notes/`, capture index, tool fixes. Snapshot copied to sagitta.
- 2026-12-07 01:10: tidy-up, no bench work: `BEHAVIOUR-SEQUENCES.md` rewritten as tables
  (A-14); raw captures compressed to `.csv.zst`, 5.74 GB to 0.79 GB (A-15).
- 2026-12-07 02:00: two offline analyses, no bench work: flag-bit census (A-4b closed, A-2
  stays [I]) and timing study (A-4 closed, A-3 narrowed: alerts ride a 1.025 s tick).
  Reports in `notes/analysis-2026-12-07/`; three read-only tools added.
- 2026-12-07 03:00: offline sound analysis, no bench work, nothing played aloud: ringer
  pitches and on/off keying, tone and DTMF dividers measured; software synthesiser and
  `sounds/` (A-6, A-7 closed; A-1 stays [I]). Report in `notes/analysis-2026-12-07/`.

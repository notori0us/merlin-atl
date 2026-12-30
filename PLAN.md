# PLAN.md: the plan and where we are on it

Goal: understand the link between classic AT&T Merlin sets and their control unit well
enough to build a **set emulator** (answers a real control unit) and a **"mini Merlin"
control unit** (powers and polls real sets, lamps, rings, tones, calls). Software
models first, hardware later; long term the mini Merlin is a custom PCB from an online
assembly service (Chris, 2026-12-06). Done means: every row of `SCENARIOS.md` behaves
on the emulators as on the real 410, on the wire, on the lamps and by ear.

Direction (Chris, 2026-12-07 19:25, D-22): re-creating the 410 comes first, with SIP
standing in for the outside lines (no real line circuits). Merlin sets as SIP phones
for daily use are a second project, parked.

What the project is for in the end (Chris, 2026-12-07 22:48), in his order:

1. faithful emulation with software (corrected by Chris at 22:55 from "in"): the
   logic lives in software, and it drives real sets once we know we are right;
2. the ability to iterate quickly;
3. comprehensive documentation and archival of the protocol, verified by being able
   to re-create it.

So the order is: prove the model against the captures in software first, then drive
real hardware. Driving a set still needs the written plan and Chris's agreement (D-2).

Hence audio is switched in software (D-23, fully digital), and the 410's internals
are not traced nor its ROMs dumped. Enhancing the mini 410 beyond the original is a
later question.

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
  Built 2026-12-08 as `emu/`, together with a first slice of the control-unit logic
  of phase 8 in software (`emu/README.md`): on-screen sets, a control unit core, the
  word log, and a harness that replays the captures against the core.
- **Re-synthesis of the sounds** from the recordings (Chris 2026-12-06 22:23), A-6:
  done 2026-12-07 as `tools/synth_sounds.py` with examples in `sounds/` (recipe:
  `SOUNDS.md` R8), checked numerically only. Left: Chris listens to them beside a real
  set (D-21); the sounder's timbre (B-33); D6 and BE are predictions until recorded
  (B-11).

Future idea, noted only, not a phase (Chris, 2026-12-07, said in the session): "mini
merlin is interesting, but micro merlin (SIP phone to a single merlin line, simplified
feature set) is interesting, just note for future." Reading [I]: the one-port case of
the fake control unit, registering one set as one SIP extension; it would follow
phase 6 and needs no switching between sets. `DESIGN.md` section 1; D-19. Parked
behind the 410 emulation since 2026-12-07 19:25 (D-22).

## Decided, and only recommended

Decided by Chris: the goal, two emulators, software first, `SCENARIOS.md` as the
acceptance test, the PCB as the long-term form, the simulator; the emulators do not
copy this unit's loss of programming at power-off; nothing drives a set, goes into an
"Other" jack or is bridged without a written plan he has agreed to; no `*99`, no
`*4n`; not driving a set for now; the 410 emulation before the SIP phone, with SIP for
the outside lines (2026-12-07, D-22).

Only recommended by the assistant (no commitment, no dates): the order of phases 5 to
9, starting phase 5 on the board Chris owns, a Pico-class board for the control unit,
the line interface sketch. The hardware advice is agent research from documentation.

## Next

1. Phase 4 is done; keep the documents current by the rules in `CLAUDE.md`.
2. Passive bench work is wrapped up as of 2026-12-07 22:30 (Chris wanted it closed).
   Small leftovers if the bench is up anyway: the BIS-34D's peak current at full
   volume, a slow-motion clip for lamp value 7 (B-16), audio pair impedance (B-20,
   needs a written hookup), B-8, B-10.
3. Emulators (`emu/`): Chris tries them (D-24); then the features the replay shows
   wrong, and the scan's timing (A-21). The replay of every capture is running (77
   of 126 the same on 2026-12-08); the 49 that differ and the proof-read of
   `SCENARIOS.md` are still to do (A-5).
4. Analysis without the bench: hypothesis A-1; what the census and the timing study of
   2026-12-07 left open (A-3, A-16 to A-18).
5. Write the plan for driving a set (H-6) so phase 6 can be decided on paper.
6. Audio switching is decided (D-23, 2026-12-07 22:48: fully digital). Write the
   hookup for the audio-pair measurement (B-20), which the port front end needs.
7. Chris wants the remaining measuring wrapped up soon (2026-12-07): one last bench
   session, proposed in `notes/2026-12-07b`, not yet agreed item by item.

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
- 2026-12-07 19:25: direction decided, no bench work: the 410 emulation first, SIP for
  the outside lines, the SIP-phone project parked (D-22); audio switching opened as a
  decision (D-23). `notes/2026-12-07b`.
- 2026-12-07 19:55-22:30: last passive session (`notes/2026-12-07c`). Meter: set-side
  resistances (300 ohm termination), supply voltage and current of all three models,
  feed about 23 ohm. Captures: hold reminder is per station on a 5.234 s beat (B-26,
  A-16); refusal ring D6 recorded and as predicted (A-1); lamp looks and flash rates
  from two videos, slow flash tied to the phase bit; movement test puts the flag
  bits on the breadboard tap (B-42). Five document disagreements settled against the
  captures. Reference documents updated.
- 2026-12-07 22:48: audio switching decided (D-23): fully digital; the project's three
  end goals stated by Chris and put at the top of this file. `notes/2026-12-07c`.
- 2026-12-07 23:30: next move decided by Chris: build the software emulators (on-screen
  sets and a control unit core that exchange only the real words). Brief for a fresh
  session: `EMULATOR-PLAN.md`. Agent drafts: `DRIVE-AD3-DRAFT.md` (not agreed),
  `faceplates/` (unreviewed).
- 2026-12-08: software emulators built, no bench work (`emu/`): control unit core in
  polls, set model, browser screen with one tab per station, word log in the capture
  format, replay harness. First slice: link life cycle, lines, hold with reminder,
  speakerphone, ringing options, program mode, station lamps. 35 unit tests; replay
  the same as the 410 on 45 of 126 captures (`emu/REPLAY-SCORE.md`). Opened A-21 to
  A-23 and D-24.
- 2026-12-08, second sitting: the emulators cover the rest of the behaviour documents
  (intercom, announce, paging, signalling, messages, transfer with return, conference,
  drop, bridging, Privacy, Line Request, Call Pickup, feature buttons, dialling
  memories, line selection order, administration, restrictions); control-unit tones
  and the self-test ring on screen; programming kept across power-cycle and, with
  `--state`, across restarts. 65 unit tests; replay the same on 77 of 126 captures.
  New tool `tools/scan_gaps.py` (A-21). No bench work.
- 2026-12-08 evening (`notes/2026-12-08a`): music-on-hold input works from a laptop
  headphone output (heard by a held caller; the cartridge is aftermarket). B-20 for the
  conversation pair: dry pair, bias from the set, about 190 ohm into the 410 and 730 ohm
  into the BIS-34D at 350 and 440 Hz. Chris agreed to driving a set and set the MVP: two
  sets, audio, one SIP line. Order of work: scope-drive test, one breadboard port on a
  Pico without audio, then a two-port PCB. New tools `atl_frames.py` (offline, checked)
  and `drive_atl.py` (loopback only, not yet run on the device).
- 2026-12-09 (on sagitta, no bench work): products stated by Chris (ten-port mini 410
  with SIP lines; a one or two port console adapter for a BIS-34D, no display at first).
  Bench goals set and the driven-set bench redesigned as `BENCH-V2.md` with its shopping
  list `BENCH-V2-PARTS.md`: the AD3 scope-drive step dropped, first polls at the normal
  level, new receiver and feed, firmware in stages with ten-slot timing; every step
  checked by Gemini 4 Neon (`notes/2026-12-09a`). Nothing ordered. Repository published
  to a private GitHub remote. The phases table and "Next" above are not yet revised.
- 2026-12-30 (on sagitta, no bench work): repository made public at Chris's word. History
  rewritten first: manuals, `backups/` and saved patent pages removed from every commit,
  host addresses replaced, the house phone network section moved to `CLAUDE.local.md`.
  The earlier history is kept in the private repository `notori0us/merlin-atl-archive`.

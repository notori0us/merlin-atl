# merlin-atl

Reverse-engineering the signalling between classic AT&T Merlin "ATL" voice terminals and
the control unit (analog voice, digital signalling on a separate control pair), on
Chris's bench. Goal: a set emulator and a "mini Merlin" control unit, long term as a
custom PCB. "Merlin" here always means this, not Asuswrt-Merlin.

This folder on lyra is the working copy and the authority. It is a git repository
(since 2026-12-07) for the documents, tools and decoded captures. The remote is
`git@github.com:notori0us/merlin-atl.git`, **public since 2026-12-30**. The history was
rewritten that day for publication: the manuals, the `backups/` archives and the saved
patent pages were taken out of every commit and host addresses were replaced, so a
clone made before then must be re-cloned or reset to `origin/main` (commit IDs in notes
written before 2026-12-30 are the old ones). The raw captures and audio are too big for
git (`.gitignore`) and exist only in the folder on lyra and in the copy on sagitta.
Commit when Chris asks or at the end of a session's write-up; push to the remote with it.

**The repository is public: nothing private goes into a tracked file.** No addresses,
host logins, phone numbers or house network detail (those live in `CLAUDE.local.md`,
which git ignores), and no copyrighted manuals or scans of them (`manuals/` is ignored).

## Read first

1. `PLAN.md`: the goal, the phases, where we are, what is next, what waits for Chris.
2. `PROTOCOL.md` then `BEHAVIOUR.md`: the wire, then what the control unit does with it.
3. `BENCH.md` sections 1 and 2 before touching the bench: rules and current state.

## Where to find it

One subject per document; each fact has one home and the others link to it.

| You want | Go to |
|---|---|
| Plan, progress, next steps | `PLAN.md` |
| The software emulators: how to run them, what is modelled, what is chosen, replay results | `emu/README.md`; scoreboard `emu/REPLAY-SCORE.md` |
| The brief the emulators were built from (2026-12-07) | `EMULATOR-PLAN.md` |
| **The driven-set bench as planned now** (2026-12-09): the two products, bench goals, circuit, sittings and rungs, firmware plan, what the bench hands to the PCB; its shopping list; the outside checks by Gemini 4 Neon | `BENCH-V2.md`; `BENCH-V2-PARTS.md`; `notes/2026-12-09a_bench-v2_neon-checks.md` |
| **The bench port as a board instead of a breadboard** (draft 7 of 2026-12-10, owner's direction; drafts 1, 2, 4, 5, 6 and 7 reviewed by an agent and by Gemini 4 Neon (draft 7: both without a finding that blocks an order), opened by the owner in KiCad; **parts and boards ordered 2026-12-11**, nothing built; six Pico pins moved in draft 4): nets, changes against `BENCH-V2.md`, the generated KiCad schematic and board, the reviews; a reading and building guide; the parts checked at Mouser | `BENCH-PCB.md`; `BENCH-PCB-GUIDE.md`; `pcb/bench-port/` (`PARTS-MOUSER.md`); `notes/2026-12-10a_bench-pcb-draft1_reviews.md`, `2026-12-10b`, `2026-12-10c`, `2026-12-10d`, `2026-12-10e`, `2026-12-10f`, `2026-12-10g`, `2026-12-10h`, `2026-12-10i`, `2026-12-11a` |
| Agent drafts, unreviewed: driving a set from the AD3 (dropped as a step on 2026-12-09, `BENCH-V2.md` section 3; `tools/drive_atl.py` with it); faceplate pictures | `DRIVE-AD3-DRAFT.md`; `faceplates/` (pictures only, no README was written; not in git) |
| The first draft of the breadboard station port (agent draft of 2026-12-08, replaced by `BENCH-V2.md` where the two differ; its send-level arithmetic and old fault table are still the reference), its review and its parts list (replaced by `BENCH-V2-PARTS.md`) | `BENCH-PORT-DRAFT.md`; `notes/2026-12-08b_bench-port-draft_review.md`; `BENCH-PORT-PARTS.md` (section 0 is the order) |
| Pins, levels, frame, CRC, start-up, lamp addresses and values, address 18, alert codes, key codes | `PROTOCOL.md` |
| What the 410 does: the model, rules R1-R11, each feature in a few lines | `BEHAVIOUR.md` |
| Word-by-word sequences and timings behind a behaviour (the knowledge bank) | `BEHAVIOUR-SEQUENCES.md`, same section letters |
| What a ring, tone or DTMF digit sounds like; how sounds were recorded | `SOUNDS.md` |
| Acceptance list for the emulators: one row per behaviour with its capture | `SCENARIOS.md` |
| Anything open: questions, ideas, hypotheses, decisions for Chris (the only such list) | `OPEN.md` |
| Emulator roles, requirements, decisions, hardware evaluations, what to measure before a PCB | `DESIGN.md` |
| Equipment, jacks, hookups, safety rules, test calls, procedures cheat sheet, state when last touched | `BENCH.md` |
| Manuals and patents: what each holds, page pointers, patent facts, handoff status | `SOURCES.md` |
| What happened on a given day; the evidence behind a claim | `notes/INDEX.md`, then the session file |
| What a capture really holds | `captures/INDEX.md` (keyed by timestamp id, e.g. `2026-12-06_233356`) |
| How to run or trust a tool; recording command lines and recipes | `tools/README.md` |
| The research as it arrived on 2026-11-25 | `HANDOFF-2026-11-25.md` (frozen, never edit; its status table is in `SOURCES.md`) |
| How the 2026-12-07 reorganisation was done; the audits | `notes/reorganisation-2026-12-07/` |
| Offline analyses of the captures (flag-bit census, timing study, sound synthesis): method, tables, raw checks | `notes/analysis-2026-12-07/` |

Folders: `captures/` (decoded `.txt`, raw `.csv.zst`, audio `.wav`/`.npz`/`.png`, microphone
`.wav`), `tools/`, `notes/`, `manuals/` (`incoming/` = downloads, untrusted; local only, not in
git), `patents/` (text and figures; the saved `.html` pages are local only), `backups/`
(document and tool archives from before the reorganisation; local only), `sounds/`
(synthesised examples, never evidence), `emu/` (the software emulators), `.venv/`
(project Python with numpy, matplotlib, faster-whisper).

## State in ten lines (2026-12-07)

- Every pin of the station jack has a measured job; the link layer, both word layouts,
  all key codes and lamp addresses are decoded and CRC-checked on 722,380 frames.
- The 410's behaviour is captured for every feature the bench can exercise (160
  scenario rows); the set is a dumb terminal, all logic lives in the control unit.
- Every alert code the 410 sends has been matched to its sound by microphone; the
  410's tones and all twelve DTMF pairs are measured.
- Passive capture is finished (last session 2026-12-07 evening: supply current, lamp
  looks and flash rates, the hold-reminder beat, the refusal ring). What is left needs
  driving a set (lamp codes 7, 9, B, C, E; timing and level tolerances) or a decision
  by Chris.
- Direction (Chris, 2026-12-07): emulate the 410 first, SIP for the outside lines;
  Merlin sets as SIP phones are parked. Audio is switched fully in
  software, a codec per station port (D-23, decided 2026-12-07). End goals: `PLAN.md`.
- Products (Chris, 2026-12-09): a ten-port mini 410 with SIP outside lines over one
  Ethernet port, and a one or two port console adapter that drives a BIS-34D as a
  smart-home console (no display in the first version). The bench that serves both is
  designed in `BENCH-V2.md`: one breadboard station port on a Pico 2 W. Nothing is
  ordered beyond the two Picos, nothing is agreed as a hookup, and the documents that
  predate it (`PLAN.md` phases, `DESIGN.md`, `BENCH.md` rule 2, `OPEN.md` D-1 to D-3)
  have not been brought in line yet.
- No hardware has been built yet. Software: a sound synthesiser
  (`tools/synth_sounds.py`) and, since 2026-12-08, the emulators in `emu/`: a control
  unit core and on-screen sets that exchange only the real words, and a harness that
  replays the captures against the core. They cover what the behaviour documents
  describe (lines, hold, intercom, paging, transfer, conference, feature buttons,
  administration); no audio, no SIP. Choices and replay results: `emu/README.md`.

## Rules for working here

- **Provenance on every claim**: [M] measured (two or more captures), [M1] measured
  once, [I] inference, [D] documentation (cite manual and page, or patent), [?] unknown.
  Never upgrade a tag without new evidence. Bench facts come from Chris or a capture.
- **No finding without a raw-capture check and a same-settings control**; untested =
  hypothesis and goes to `OPEN.md`.
- **Simpler as we learn more**: reference documents state the rule once and stay short;
  tedious detail goes into the banks (`BEHAVIOUR-SEQUENCES.md`, the reference tables of
  `SOUNDS.md`, `captures/INDEX.md`). Do not grow a reference document by appending.
- **Log, then distil**: every bench session writes dated entries in `notes/` (append
  only; old entries are never edited, corrections are new entries), then updates the
  one document that owns the fact, `captures/INDEX.md` (`python3
  tools/captures_index.py --check`), `OPEN.md`, `BENCH.md` section 2 and the progress
  log in `PLAN.md`.
- Captures go in `captures/` with date, time and stimulus in the name; names are never
  changed afterwards (the index says what a file really holds).
- **Bench safety** (`BENCH.md` section 1 has the full list): never a signal lead on pin
  3 (-48 V); laptop on battery while the scope is connected; one recording at a time;
  wait for Chris's "go". **Nothing is connected to drive a set, plugged into an "Other"
  jack or bridged until a written plan exists and Chris has agreed.** No System Reset
  (`*99`) or `*4n`. Power off before touching a cartridge.
- **Calls**: test calls only to 141-144 with `tools/ring_merlin.sh`; 101/102 are the
  internal testers; Chris's own number only for bench tests he asks for; never anyone
  else's number.
- **Not to emulate**: this 410 loses all programming at power-off (aged Feature Package
  2 battery). Assume factory defaults after any power-off and read the state off the
  lamps.
- Scope: classic Merlin 206/410/820/Plus and ATL sets. MLX (Legend) and 4400 (Magix)
  are different protocols and out of scope.

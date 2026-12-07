# Common brief for the reorganisation of ~/workspace/merlin-atl

The project reverse-engineers the AT&T Merlin (ATL) set <-> control unit protocol on a
bench, aiming at a set emulator and a "mini Merlin" control unit. After ten days its
knowledge is spread over NOTES.md (dated lab log, about 3,700 lines), PROTOCOL.md,
SCENARIOS.md, ALERT-SOUNDS.md and CLAUDE.md. The owner (Chris) asked for it to be
reorganised; "how our knowledge and tools are organized is important". Several agents
work in parallel, each owning different output files.

## Inputs (read-only)
- FROZEN SNAPSHOT of the documents and tools as they were when this work began:
  /tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/reorg/orig/
  Read the old documents THERE, not in the project folder (other agents are rewriting
  the project copies while you work).
- Two audit reports in /tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/reorg/ :
  audit-knowledge.md (gaps G1-G93, contradictions X-1..X-72, open items O-1..O-72,
  design facts D1-D54, proposed outline section 5, migration checklist 5.5) and
  audit-captures-tools.md (capture inventory, SCENARIOS check, tools review, proposals).
  They are your map. Their NOTES.md line numbers hold up to L3383 of orig/NOTES.md.
  Everything in orig/NOTES.md from L3384 to the heading "## Next session (agreed with
  Chris 2026-12-05)" was written during or after the audits and is NOT covered by them
  (takes 9-15 of 2026-12-06/07: long-ring structure and codes 2F / 37, hardware
  options, DTMF per line, the intercom error tone, Do Not Disturb busy tone, Auto Dial
  pause/stop). Read that range yourself and include what belongs in your documents.
- The audits are model output: where an audit and NOTES.md disagree, NOTES.md and the
  capture files win. Spot-check anything surprising in the decoded captures
  (captures/*.txt; do not open the multi-GB .csv files).

## Target structure (one subject per document)
CLAUDE.md (index + rules + where-to-find table; written last by the coordinator),
PROTOCOL.md (the wire only), BEHAVIOUR.md (what the control unit does, by feature, in
the A-H lettering of SCENARIOS.md), SOUNDS.md (everything audible; absorbs
ALERT-SOUNDS.md), SCENARIOS.md (acceptance list), OPEN.md (the one list of open
questions, ideas, decisions), DESIGN.md (emulators, decisions, hardware evaluations),
BENCH.md (the physical bench and procedures), SOURCES.md (manuals and patents),
notes/ (the dated log split by session + INDEX.md), captures/INDEX.md,
tools/README.md. HANDOFF-2026-11-25.md is frozen: never edit it.
Details of what each owns: audit-knowledge.md section 5.2.

## Rules
1. Write ONLY the files assigned to you. Do not edit, move, rename or delete any other
   file (no capture file, no other document, not NOTES.md, not ALERT-SOUNDS.md, not
   CLAUDE.md). The coordinator removes superseded files afterwards.
2. Provenance on every claim, as the project already does: [M] measured (with date),
   [M1] measured once, [I] inference, [D] documentation (cite manual + page or patent),
   [?] unknown. Never upgrade a tag. A later correction in NOTES.md overrides an earlier
   entry; carry the corrected reading and, where it matters, say what was retracted.
3. Invent nothing. Every fact must come from the snapshot documents, a decoded capture
   or a manual in manuals/. If you cannot find support for something an audit says,
   leave it out and list it in your report.
4. Two audit findings are HYPOTHESES until verified and must be written as such ([I],
   in OPEN.md and at most a one-line pointer elsewhere): (a) the alert code matching the
   ring data word of US 4,477,697 bit for bit; (b) the "glitch" frames with valid CRC
   and bits 14/15 set being the link patent's retransmission scheme. Where two
   measurements differ (X-9 ten or twelve polls, X-10 3.7 s or 6.6 s) give both with
   their captures, do not pick one.
5. Design decisions by Chris to carry: the loss of all programming at power-off is the
   aged Feature Package 2 battery of this unit, NOT behaviour to emulate; nothing may
   be connected to drive a set, plugged into the "Other" jack or bridged until a written
   plan exists and Chris has agreed; System Reset *99 and *4n are not to be run; never
   put a signal lead on pin 3; test calls only to 141-144 via tools/ring_merlin.sh,
   101/102 are the internal testers; no calls to other people's numbers. Do not write
   Chris's own phone number anywhere (take 13-15 notes mention he offered it: refer to
   it as "Chris's own number").
6. Cross-reference instead of duplicating: each fact has one home; other documents
   link to it (`PROTOCOL.md` section name, `notes/<file>` + heading, capture timestamp).
   Captures are cited by their timestamp id (e.g. `2026-12-06_233356`), which
   captures/INDEX.md resolves.
7. Plain, complete sentences; tables for anything enumerable; sets are "line 10
   (BIS-34D)", "line 11 (10-button)", "line 12 (BIS-10)". No em dashes. Wrap at about
   90 columns. Write for an agent or engineer starting cold who will build an emulator
   from these documents.
8. No network, no sudo, no hardware: never run tools/capture_atl.py,
   tools/capture_audio.py or tools/ring_merlin.sh. Analysis tools on existing files
   are fine.
9. Final message: under 25 lines: files written with line counts, what you could not
   place or verify, anything the coordinator must decide. Also write a fuller
   hand-over (what moved where, omissions, doubts) to
   /tmp/claude-1000/-home-chris-workspace/201cc357-540c-496f-8041-29099faf2ebf/scratchpad/reorg/done-<your-letter>.md

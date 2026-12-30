# merlin-atl

Reverse-engineering the signalling between classic AT&T Merlin "ATL" voice terminals
(the 206/410/820 key systems of the 1980s) and their control unit: analog voice on one
pair, digital signalling on a separate control pair. The goal is a set emulator and a
small "mini Merlin" control unit.

Where to start:

- `PLAN.md`: the goal, the phases and where the work stands.
- `PROTOCOL.md`: the wire protocol as measured.
- `BEHAVIOUR.md`: what the control unit does with it.
- `captures/INDEX.md`: the decoded captures the findings rest on.
- `SOURCES.md`: manuals and patents used (the manuals themselves are not in this
  repository).
- `pcb/bench-port/`: the bench board (KiCad).

The raw captures and audio are too large for git and are not here. `CLAUDE.md` holds
the working rules for the AI assistant used on this project.

## License

MIT, see `LICENSE`. It covers the project's own work: documents, tools, captures, the
emulator and the board design. The patent texts and figures under `patents/` are copies
of public patent documents and are not covered by it.

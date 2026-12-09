# 2026-12-07b, evening: direction decided, 410 emulation first

Not a bench session: a conversation with Chris about what to build. Nothing was
connected, captured or played. Append-only like the rest of the log.

## 2026-12-07 19:25 Direction decided: emulate the 410 first, SIP for the outside lines

How the question arose. A research agent, asked to speculate on how a 410 could be
emulated, recommended reaching a multi-port control unit through a one-set SIP version
(the "micro Merlin" of D-19). Chris: "I also agree that SIP first then expand later is
correct, but ya know, we can't just sleepwalk into these decision. they are major and
permanent". The assistant then separated what is permanent (anything frozen in a PCB:
how audio is switched, power and grounding) from what is not (build order, SIP against
real line circuits if a line is an interface in the software).

Chris named the fork: "I think there's two projects and we have to fork and decide
which is important. Re-creating the 410 and equivelants, or making merlin handsets
suitable for daily use as a sip phone as part of a wider network."

Decision (Chris): "I think we should focus first on pure emulation (so SIP just for
outside lines) unless the merlin set as a sip phone is the best way to understand the
protocol". Asked whether to record it as decided: "yes, record it".

The condition, as answered by the assistant [I]: the SIP phone is not the better way
to understand the protocol. What is still unknown on the wire (unseen lamp values, bits
14 and 15, tolerances, what a set minimally needs) is answered by driving one set from
a home-made control unit, a step both projects share; a SIP phone would send only words
that are already understood, and has no reference to be checked against, whereas the
emulation has the 160 rows of `SCENARIOS.md`.

What the decision is:

- First project: re-create the 410 (the "mini Merlin" control unit of `PLAN.md`), with
  SIP standing in for the outside lines. No real line circuits.
- Parked, not dropped: Merlin sets as SIP phones for daily use on a wider network (the
  micro Merlin, D-19).
- Not decided by this: when to drive a set (D-2, still "not now"), any purchase (D-3),
  the order of the remaining phases (D-1), and how audio is switched inside the box
  (new, D-23).

What follows from it [I]:

- The line-side scope work (H-1: flash length, ring detection, loop-current cut) is not
  needed for this project. What Recall and pulse dialling mean on a SIP line has to be
  designed later.
- The slow timers (B-25, B-26) and several ports stay in scope: intercom, paging and
  transfer are the point of a 410.
- Open for a deliberate decision by Chris (D-23): a fully digital audio core (a codec
  on every station pair, mixing in software) against an analog station side (pairs
  bridged as the real 410 does) digitised only at the SIP lines. Not yet weighed;
  B-20 (impedance and bias of the audio pairs) feeds it.

Chris on the remaining measurements: "It sounds like there is still stuff we should go
measure, I'm fine to do that, but I want to wrap that up soon." Proposed last bench
session, not yet agreed item by item: resistances of an unplugged set on pins 1-2, 1-6,
2-6; B-20; B-22 (needs a written hookup first); B-26 (two holds in one capture); lamp
looks by phone video (B-16, B-17); the refusal ring D6 (B-11).

Documents changed: `OPEN.md` (short version, D-1, D-19, H-1, new D-22 and D-23),
`PLAN.md` (goal, micro Merlin paragraph, decided, next, waiting, progress log),
`DESIGN.md` (short version, roles, decisions), `notes/INDEX.md`.

## 2026-12-07 19:50 Five document disagreements checked against the captures (not bench work)

A research agent's design review had listed five places where documents disagree. A
second agent checked each against raw samples or decoded files (read-only; its scripts
were scratch and are not kept). Chris: apply the corrections. Spot-checked by the
assistant: 6.450 s in `2026-12-05_002832`, and the first `80=0` of `2026-12-06_204241`
at 19400.605 ms; the rest stands on the agent's report.

- Plug and unplug transient. Not an instant: `2026-12-06_190225`, plug-in, pins step
  from 1.76 V to -5.56 (pin 1) / -7.70 V (pin 2) at 6.75103 s, sit at -4.5 / -4.9 V for
  69.6 ms with polls riding on it, step back at 6.82067 s with one sample at +4.69 /
  +4.87 V. `2026-12-05_134154`, unplug, about -3.5 V from 125.4037 s, then -5.2 / -4.6 V
  to at least 125.455 s. Five other events (`190225` at 0.18, 15.10, 18.58 s; plug-ins
  in `133529`, `134154`, `222201`, `223640`) stay within 0.6 to 3.3 V. Range 50 Vpp, no
  clipping; edges inside one 2.5 us sample. [M1 each]
- `2026-12-06_023736`: header maxima +10.58 / +10.82 V are not in the raw file (it keeps
  only samples where the pins differ by more than 0.4 V); they fall in the 28.4 to
  55.8 s gap with no polls, the tap off the control unit. [M1, header only]
- Start-up, first 0x0000 to first lamp word (`80=0`): 6.450 s (`002832`), 6.525 s
  (`204241`), 6.736 s (`204825`). [M] The "6.69 s" of `PROTOCOL.md` was the second
  `19=0`. With no set, `19=0` at +4.950 s (`133529`, `222201`).
- Idle level. No set 1.66 to 1.76 V, both pins within 10 mV; with a set 2.10 to 2.40 V,
  rising within about 1 s of plug-in. [M] Patent: both receivers' resistor networks
  set it. [D] Unknown: each side's source impedance; the 1.7 V is read through the
  scope's 1 Mohm and may be loaded. [I]
- Set receiver. All 15 weak frames re-read: weakest cell 0.65 to 0.79 V, normal reply
  after 90 to 97.5 us; in `203952` at 17168.730 ms all 24 cells are 0.79-0.87 V, in
  `212132` at 12329.570 ms all are 0.69-0.98 V. [M] Lower bound `173954` at 33398.085
  and 33423.082 ms [M1]. Levels are at the tap. After the `212132` frame the next
  control word was 0x9100 although the set answered: "answered normally" is the set's
  side only.
- Supply. -48 V is one meter reading, jack 10, no set (2026-12-04): [M1], not [M].
  `manuals/s25.txt` L13246: the System 25 ATL line pack feeds -24 V. Two systems, no
  conflict. [D]
- Noted, not acted on: a capture header's "ch1 median" can be wrong (`023736`: 1.73 V
  against an idle of 2.40 V).

Documents changed: `PROTOCOL.md` (pin 3 tag, receiver row, transient, start-up row),
`DESIGN.md` (bias, transients, -48 V rows), `BEHAVIOUR.md` (power-up row),
`BEHAVIOUR-SEQUENCES.md` (three start-up cells), `BENCH.md` (rule 1 tag),
`captures/INDEX.md` (`023736`), `OPEN.md` (H-2).

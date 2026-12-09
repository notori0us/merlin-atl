# DESIGN.md: the emulators

**Short version (2026-12-07).** Nothing is built: no circuit, and no code except a
software sound synthesiser (`tools/synth_sounds.py`, numerically checked only).

- To build: a fake set that answers a real control unit, and a fake control unit
  ("mini Merlin") that runs real sets; software models of both first, hardware later,
  long term a custom PCB (Chris, 2026-12-06). A visual set simulator that replays
  captures comes with the software models.
- Acceptance: every row of `SCENARIOS.md`.
- Do not copy this bench: the loss of programming at power-off is a fault of this
  unit (Chris, 2026-12-06 21:40); the rest of the list is `BEHAVIOUR.md`, "Not to
  emulate".
- Nothing is connected that drives a set until a written plan exists and Chris has
  agreed (section 8). Chris on driving a set, 2026-12-06: "let's not do that right now".
- The hardware advice in section 5 is a research agent's reading of datasheets, not
  tried on anything.
- Direction (Chris, 2026-12-07, `OPEN.md` D-22): the fake control unit comes first,
  with SIP for the outside lines and no real line circuits; the SIP-phone project is
  parked. Audio is switched in software, a codec on every
  station port (D-23, decided 2026-12-07 22:48). Order of the phases within that: not
  decided (`PLAN.md`; D-1).

This file states requirements and links to the facts: `PROTOCOL.md` (the wire),
`BEHAVIOUR.md` (the control unit), `SOUNDS.md` (everything audible). Section names in
quotes are sections of `PROTOCOL.md` unless another file is named. Tags: [M] measured,
[I] inference, [D] documentation, [?] unknown, **[agent research]** = concluded from
documentation on 2026-12-06, unchecked.

## 1. Roles

| Role | What it is | State |
|---|---|---|
| Fake set | answers a real 410's polls as a voice terminal: reports hook, switches, keys; obeys lamp, audio and alert words | not started |
| Fake control unit ("mini Merlin") | powers and polls real sets, drives lamps and alerts, makes tones and DTMF, switches audio, handles calls | not started |
| Listen-only decoder | the receiver half of a fake set beside a real set on the real 410; transmits nothing | not started; proposed first hardware step [agent research] |
| Visual set simulator | software; one face per set model; shows lamps, address 18 and the sounding alert from a stream of control words (a decoded capture, later the fake control unit), and produces status words from clicks. Chris wants it checked against a real set fed the same stream | shape agreed with Chris 2026-12-06 17:10; not started |
| "Micro Merlin" | future idea, noted only (Chris, 2026-12-07, in the session): "micro merlin (SIP phone to a single merlin line, simplified feature set)". Reading [I]: a one-port control unit for a single set that registers it as one SIP extension (lamps, ring, dial pad, hook, a few line appearances, audio through a codec and the network); the single-port case of the fake control unit, with no switching between sets and no intercom | not a phase (`OPEN.md` D-19); parked behind the 410 emulation, 2026-12-07 (D-22) |

## 2. Decisions

| Date | Decision | By |
|---|---|---|
| 2026-12-06 00:30 | Enumerate the system's features as scenarios, to check a re-created control unit (became `SCENARIOS.md`) | Chris |
| 2026-12-06 02:00 | Two emulators; software models first, tested against each other and the captures; hardware later | Chris |
| 2026-12-06 16:40 | Nothing is connected to a set until how it is powered and driven is written down and agreed | recorded with Chris |
| 2026-12-06 17:10 | A visual set simulator, one face per set model | Chris |
| 2026-12-06 21:40 | **Do not emulate the loss of programming at power-off**; a healthy system keeps it, and so must the emulator | Chris |
| 2026-12-06 | Keep the control unit's start-up sequence in the emulator ("Link layer") | from the reorganisation brief, not in the log: confirm with Chris |
| 2026-12-06 | Long term a custom PCB from an online assembly service | Chris |
| 2026-12-06 | Driving a real set: not now | Chris, in the session (not in the log) |
| 2026-12-07 19:25 | The 410 emulation comes first, with SIP for the outside lines (no real line circuits); Merlin sets as SIP phones are a second project, parked (`OPEN.md` D-22) | Chris |
| 2026-12-07 22:48 | Audio is fully digital: a codec on every station's conversation and paging pair, all switching, mixing and tones in software; no analogue switch matrix (`OPEN.md` D-23). Reasons: faithful emulation in software, quick iteration, no tracing of the 410's internals | Chris, `notes/2026-12-07c` |

Not decided: the order of the phases, any
purchase, any date (D-1, D-3).

## 3. Requirements

Fake set:

| # | Must | Facts |
|---|---|---|
| S1 | Drive and receive on pins 1-2 with three states, referenced to pin 6; release the pair outside its own frame; never touch pin 3 | "Physical layer" |
| S2 | Receive the 24-bit control frame (no start bit), check the CRC, ignore a bad frame | "Link layer" |
| S3 | Reply about 90 us after the frame with a status frame, to every valid poll from the first one on | "Link layer" |
| S4 | Status word: hook, T/P at P, T/P at T, one key code held while the key is down, the model's idle code otherwise | "Status word", "Key codes" |
| S5 | Scripted input with human timing (keys 75 to 225 ms, hook as levels) | "Status word" 5.1; `BEHAVIOUR.md` R9 |
| S6 | Track lamp words for the model's buttons and show each value; no memory needed across a missed word (the scan repeats) | "Control word" 4.1, 4.2 |
| S7 | Generate the lamp cadences itself from static value codes; rates and looks measured 2026-12-07 (`PROTOCOL.md` 4.2): slow flash 1 s in step with the phase bit, rapid flash 100 ms, wink 0.4 s | "Lamp values" |
| S8 | Obey address 18 | "Address 18, loudspeaker control" |
| S9 | One alert word = one sound figure; the set repeats nothing by itself; codes 05 and 01 sound until the stop word | "Alert words"; `SOUNDS.md` section 1 |
| S10 | Two sound outputs with separate volumes: ringer for alerts, loudspeaker for the paging pair. The ringer is one output pin toggled every 660, 464 or 928 us and gated on and off (a timer with 4 us resolution) | `SOUNDS.md` 1.1; recipe R8 |
| S11 | Local functions that are never reported may be left out; the simulator shows them as local | "Never reported: local to the set" |
| S12 | Audio: conversation pair 4-5, paging pair 7-8 | "Physical layer"; `SOUNDS.md` |

Fake control unit:

| # | Must | Facts |
|---|---|---|
| C1 | Supply -48 V on pin 3 against pin 6, per port | "Physical layer"; section 8 |
| C2 | Poll every 25.00 ms per port whether or not a set answers | "Link layer" |
| C3 | Word stream: fillers on alternate polls, the phase bit, the 39-word lamp scan in order | "Control word" |
| C4 | Start-up, attach (also at P or T), the flagged polls when a set stops answering | "Port life cycle" |
| C5 | React to a key within about two polls, one word per poll | `BEHAVIOUR.md` R1 |
| C6 | Every lamp sequence of every feature, per station, including what other stations see | `BEHAVIOUR.md` parts 2 and 3 |
| C7 | Alert timing: it makes the repetition (rings every 5.125 s), the once-only alerts, the reminder and return timers | `BEHAVIOUR.md` R6, R10 |
| C8 | Keep all memory and logic (the set is a dumb terminal), and keep it through a power cut | `BEHAVIOUR.md` "The model", "Not to emulate" |
| C9 | Generate the control unit's tones and DTMF: four square waves from one clock (1 MHz / 256, dividers 11, 9, 8, 6) through one RC low-pass, on a 263 ms cadence unit that is not the poll clock; DTMF as two sines from integer dividers | `SOUNDS.md` sections 2, 3; recipe R8 |
| C10 | Switch audio: conversation pair, paging pair, conference | `BEHAVIOUR.md` H |
| C11 | Outside-line side: seize, detect ringing and disconnect, flash, pulse or tone, withhold DTMF for restricted stations | `BEHAVIOUR.md` B, I, K |
| C12 | Tolerate real sets: T/P overshoot through T, a chattering P contact, 75 ms keys | "Status word" 5.1; `BENCH.md` F3, F6 |

Simulator: take a stream of control words and show one set model's lamps, address 18
and alert with the capture time; produce status words from clicks; play or name each
sound (`tools/synth_sounds.py` renders any alert code, tone or digit; `SOUNDS.md` R8);
replay every capture and flag any word it cannot interpret,
which is also the proof-read of `SCENARIOS.md` (`OPEN.md` A-5); skip the decoder
artefacts listed in `tools/README.md`.

## 4. Traps for an implementer

Facts that are easy to get wrong. Each is stated once, in the place named.

| Trap | Where |
|---|---|
| The poll period is 25.00 ms, not the patent's 25.3 | "Link layer" |
| Start-up, attach (also at P or T) and unplug each have their own word sequence; an unplug showed twelve flagged polls, ten decoded in one capture | "Port life cycle"; `OPEN.md` B-27, B-28 |
| Frames with bits 14 or 15 set exist with valid CRCs; their meaning is a hypothesis | "Top bits"; `OPEN.md` A-2 |
| Keys are levels, not events; all four set models get the same scan, only the idle code differs | "Status word" |
| Hang-up is debounced, pick-up is not; the threshold is unknown | `BEHAVIOUR.md` R9; `OPEN.md` H-4 |
| An alert word is a one-shot; the control unit makes every repetition; the ring choice sits in bits 7-5 of some types only | "Alert words" |
| The caller's ringing tone and the called set's ring run on separate timers | `SOUNDS.md` section 2 |
| Restriction is the withholding of DTMF after the line is seized | `BEHAVIOUR.md` I |
| Most keys draw no reply at all; programming and administration are silent | `BEHAVIOUR.md` R2 |
| The red marker moves by rule | `BEHAVIOUR.md` R4 |
| Two intercom appearances per set; a second intercom caller is never refused | `BEHAVIOUR.md` R8, D |
| A line removed from a station and restored is skipped by line selection | `BEHAVIOUR.md` G |
| The 0.8 s Automatic Hold Release and the outside dial tone belong to the gateway | `BEHAVIOUR.md` "Not to emulate" |
| Capacity [D]: fourteen units on a 410's supply, 1000 ft runs | `SOURCES.md` section 2 |

## 5. Hardware evaluations of 2026-12-06 [agent research]

Two reports from documentation (ESP32-C3 datasheet v2.5, board schematic V1.0, ESP-IDF
v5.3), made at Chris's request; full text in the log, 2026-12-06 night, "ESP32-C3-
DevKitM-1 v1.0 evaluation" and "hardware options". Nothing was tried on hardware, and
every part number, stock status and price is unverified.

| Question | Finding |
|---|---|
| Can the owned ESP32-C3-DevKitM-1 v1.0 send and receive the frames? | Yes by RMT, bit-exact. UART cannot (no start or stop bits). 8 free GPIOs, no DAC |
| Can it meet the 90 us reply? | Only by timing from the first edge of the control frame with an interrupt and a status word encoded in advance; interrupt latency has no documented bound and is worse with Wi-Fi on |
| Verdict for the owned board | Fake set: workable with the radio off, lamps and keys through expanders. Control unit: marginal, one hardware-timed port |
| First step | Listen-only decoder on the owned board: drives nothing |
| "Do we need a Pico?" | Not for the fake set. For the control unit a Pico-class board is the right buy: RP2040 has 8 PIO state machines, RP2350 has 12, about one port each with the timing in hardware |
| Ranking for the control unit | 1 Pico 2 W or Pico W; 2 plain Pico; 3 RP2040 for the lines plus an ESP32 module for the network; 4 ESP32-S3-DevKitC-1; 5 the owned C3 |
| Line interface sketch | No ready-made transceiver fits (an RS-485 driver does not match the levels or the idle state). Two buffered rails at the driven levels, an analog switch between them (74HC4053 suggested, unchecked) with inhibit as the idle state, a comparator or fail-safe receiver with about 1 k series resistors; 3 GPIOs per port |
| Supply | Isolated 48 V, positive to pin 6, fused per port |
| Audio | Analog switches or a crosspoint; rings and tones by PWM and filter or an I2S amplifier. Since measured (2026-12-07, `SOUNDS.md` R8): rings and tones need only timer-toggled pins (4 us steps for the ringer) and one RC stage; only DTMF needs sines |
| Main risk | The real units' tolerance for reply delay and levels is unmeasured (`OPEN.md` H-2) |

The levels the sketch aims at, and the patent's own transmitter and receiver, are in
"Physical layer".

## 6. Measure before a PCB

| To measure | Needed for | Open item |
|---|---|---|
| Reply-delay window a 410 accepts | fake set timing | H-2 |
| Poll-period tolerance of a set | control unit timing | H-2 |
| Level and common-mode tolerance on pins 1-2; who supplies the idle bias | driver rails, receiver, bias network | H-2 |
| Behaviour on a CRC error, both directions | error handling | H-3 |
| The BIS-34D's peak at full speaker and ringer volume (all three models otherwise measured 2026-12-07, `PROTOCOL.md` 2.3: 15 to 22 mA idle, up to 70 mA) | supply and fuse per port | B-22 |
| Audio pairs: bias, impedance, levels | audio front end | B-20 |
| What a set needs to work at all | first driven test | H-12 |
| On / off split of the rapid flash; the wink of value 5; value 7 (slow-motion video or a driven set) | simulator, fake set | B-17 |
| The sounder's timbre and drive waveform | a fake set that sounds like a real one | B-33 |
| Hook and key thresholds of the 410 | fake set input | H-4 |

The H items need a device that drives the pair, so the written plan comes first; the
B items need a meter or a camera.

## 7. Which emulator first

Not decided. The order discussed on 2026-12-06 17:10 was: finish passive capture;
simulator with the driver design on paper; drive one real set beside the simulator;
control-unit logic against simulator and scenarios; mini Merlin on real sets. The
assistant's later recommendation is the phase order in `PLAN.md`.

| First step | For | Against, or condition |
|---|---|---|
| Simulator and software models | no bench needed; every capture can be replayed today | answers no electrical question [I] |
| Listen-only decoder | drives nothing; the owned board is enough [agent research] | needs the receiver half of the line interface; its hookup still gets written down [I] |
| Fake control unit on one real set | settles unseen lamp values, alert codes, address 19, tolerances | needs a 48 V supply, a driver, the written plan and Chris's agreement |
| Fake set on the real 410 | the owned board is workable with the radio off [agent research] | the 410's tolerance for a late reply is unmeasured |

## 8. Before driving a set

Rule: nothing that drives a set or the data pair, nothing in an "Other" jack, nothing
bridged, until a written plan exists and Chris has agreed (`BENCH.md` rule 2). That
plan is `OPEN.md` H-6 and does not exist yet. The options and test ladder talked
through with Chris on 2026-12-06 were not logged and must be written afresh.

What a set needs from a control unit, as far as known (2026-12-05): 48 V on pins 3
and 6, a poll every 25 ms, fillers on alternate polls, the phase bit, the lamp scan,
lamp updates on key reports. Whether it needs all of these is unmeasured
(`OPEN.md` H-12).

| Hazard or unknown | What is known |
|---|---|
| -48 V on pin 3 | a wiring slip puts 48 V on a logic pin. System 25 feeds the same family of sets from -24 V (`manuals/s25.txt`, ATL Line ZTN79) [D], so a first power-up at 24 V is plausible [I] |
| Set supply current | BIS-34D: 22 mA idle, 26 off hook, 31 speakerphone, 66-70 mA in self-test; the 410 feeds it from -48.2 V through about 23 ohm [M] (`PROTOCOL.md` 2.3). 10-button and BIS-10: 15 mA idle, at most 33 and 37 mA [M1]. Peaks depend on speaker and ringer volume; the BIS-34D's at full volume is still to read |
| Driver levels | the measured levels are known; a set's tolerance for others is not |
| Idle bias and termination | both ends supply the bias by design, through their receivers' resistor networks, and the patent has 300 ohm at each end [D]; the 410 alone gives 1.66-1.76 V (read through the scope's 1 Mohm, so perhaps loaded [I]), with a set 2.1-2.4 V [M]; the source impedance of each side is unmeasured [?] |
| Timing | tolerances unmeasured; the patent says a set's receiver is off for 10 ms after its reply [D] |
| Transients | one plug-in and one unplug held both data pins near -5 V for 50 to 70 ms (extremes -7.7 V and +4.9 V); +10.8 V once during a re-cabling; other events showed nothing [M1 each] (`PROTOCOL.md` 2.1) |
| Unknown commands | unseen lamp values, addresses and alert codes have unknown effects on a real set; a sweep (`OPEN.md` H-5) sends exactly those |
| "Other" jack | no pinout anywhere (`OPEN.md` B-35) |

Deferred variant (Chris: "not next session"): leave the 410 powering the set and
drive only its data pair from the AD3's outputs. The same rule applies.

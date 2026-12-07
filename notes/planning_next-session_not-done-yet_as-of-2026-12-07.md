# Lab log, planning sections: "Next session" and "Not done yet" as they stood on 2026-12-07 00:07

- Covers: Not a session. The last two sections of NOTES.md: "Next session (agreed with
  Chris 2026-12-05)", written on 2026-12-05 and amended up to 2026-12-06 02:00, and "Not
  done yet". Kept as a dated snapshot; most of it is overtaken. The live list of open
  questions is `../OPEN.md`; plans for the emulators are in `../DESIGN.md`.
- Split from NOTES.md lines 3546-3605 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 3505 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- "Passive only ... No driving of the line yet" is still the rule (`2026-12-06b` 16:40:
  nothing gets connected to a set until a plan is written down and Chris has agreed to
  it).
- Item 4 (hold, transfer, conference with a real call up): done, `2026-12-05b` 22:29 to
  23:59, `2026-12-06a` 00:26 to 00:56, `2026-12-06c` 18:26 and 18:29.
- Item 6 (display traffic on the BIS-34D): done, `2026-12-06e` 20:55, 21:00 and 21:13. No
  display traffic was found; the clock is local to the set.
- "the scenario list below": there is no list below. It became `SCENARIOS.md`
  (`2026-12-06b` 16:40).
- "Programming/administration functions not yet captured": captured since are `*70` Auto
  Answer (`2026-12-06b` 16:25), `*85` (`2026-12-06b` 16:28), `*66` and `*95`
  (`2026-12-06e` 21:04 to 21:11; the `*95` button does nothing), `*90` (`2026-12-06a`
  02:26), `#01` (`2026-12-06d` 20:34), `*31` / `*32` / `*34` (`2026-12-06b` 15:26, 15:32),
  call restrictions (`2026-12-06a` 02:42, `2026-12-06c` 18:55 to 18:59, `2026-12-06d`
  20:06, 20:17), group paging `*70` (`2026-12-06d` 20:34 to 20:42), System Speed Dial
  `#60` with `*90` (`2026-12-06b` 14:02, `2026-12-06e` 21:02, 21:11). Still not captured:
  `*73` / `*74`, `*76`, `*92`, and `*4n`, which is not to be run.
- "Candidate captures next": all done. Unanswered transfer returning to the sender
  (`2026-12-06a` 00:26, 00:30), Delayed Ring / No Ring on a live call (`2026-12-05b`
  23:47, 23:49), Do Not Disturb (`2026-12-06a` 00:11, `2026-12-06c` 17:08 to 17:23), Call
  Pickup (`2026-12-06a` 02:30), two calls at once (`2026-12-06a` 00:51).
- "Not done yet", "Pinout verification, first capture, check-field solve": all three are
  done (`2026-11-24`, `2026-12-04b`). The IEEE paper and the figures of the other five
  patents are still open.

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L3546-3605, unchanged -->
## Next session (agreed with Chris 2026-12-05)

Passive only: keep capturing and document the protocol properly. No driving of the
line yet. Candidate captures, most useful first:

1. (Done 2026-12-05 23:27: `08=F` every 5.125 s, line lamp 6.) Was: outside call
   ringing: 410 line jack A back on its Grandstream port, dial 141 from a
   house phone (internal call). Shows the ring command and line-lamp flashing together.
2. (Done 2026-12-05 01:01: 4 = green slow flash, 6 = that plus red steady, D = red slow
   flash. See the capture entry.)
3. (Done: Chris confirmed 2026-12-05 that the set rings every 5 s in program mode, so
   address 08 = ring/alerter command, value 3 = the reminder ring.)
4. Hold, transfer, conference with a real call up (hold flash, wink patterns).
5. (Done 2026-12-05: all three captured; identical on the wire, idle `0042`.) Was: put
   the original 10-button set, the BIS-10 and the 34-button non-display set on the tap: do they answer polls differently, and does the 410 scan them differently?
6. Look for display traffic on the BIS-34D (what makes the display show anything?).
7. (Done 2026-12-05 13:35: T = status bit 11, no reaction from the 410.)

Open todo (Chris, 2026-12-06 02:00): build two emulators. (1) A 410 emulator: a
control unit that polls real sets, drives their lamps and alerts, and handles calls
(the "mini Merlin"). (2) A handset emulator: something that answers a real 410's polls
as a voice terminal would. Software models of both first (they can be tested against
each other and against the decoded captures in `captures/*.txt`), hardware later.
PROTOCOL.md section 8 lists what an emulator needs; the scenario list below is its
acceptance test.

Open todo (Chris, 2026-12-06 00:30, "a note for later"): write a full enumeration of
the system's features as scenarios / use cases (who does what, what every involved set
shows, sounds and sends), so a re-created control unit can be checked against it for
faithful behaviour. Sources: the admin manual's feature tables, the User's Guide cited
in `ALERT-SOUNDS.md`, and section 6 of PROTOCOL.md, which already holds the measured
sequences for the scenarios captured so far.

Programming/administration functions not yet captured (asked by Chris 2026-12-06
01:20; codes from the admin manual's Feature Programming Chart and administration
pages [D]): `*70` Auto Answer-Intercom, `*73`/`*74` Last/Saved Number Redial, `*76`
Touch-Tone Enable, `*85` Call Pickup, `*66` Loudspeaker Paging, `*90` Outside Auto Dial,
`*95` System Speed Dial; administration `#01`, `*4n` square operation, `*31`/`*32`/`*34`
button-free operation (manual: green light flashes rapidly / slowly / steady), call
restrictions, group paging `*70`-`*79`, System Speed Dial `#60`-`#99` with `*90`/`*92`.
Captured: line ring options, Voice Announcement Disable, personalized ring, `*71`,
`*72`, `*6nn`, Administer, line add/remove, `*2n`, `*99`, refusal ring. Pattern so far:
the set only sends key codes; the 410 answers only when a lamp has something to show.

Open todo (Chris, 2026-12-05 late): enumerate every ring and tone a classic Merlin set
can make (from the manuals and online), then capture each one's alert code and, later,
a sound recording of each (our own, or collected online). Enumeration started in
`ALERT-SOUNDS.md` (research agent, 2026-12-05); the alert code table is in PROTOCOL.md
section 4. Candidate captures next: unanswered transfer returning to sender, Delayed
Ring / No Ring on a live call, Do Not Disturb, Call Pickup, two calls at once.

Deferred idea (Chris: not next session): use the AD3's outputs to drive the phone's
control pair directly (410 keeps powering the set through pins 3/6, pins 1-2 broken at
the breadboard) to sweep lamp values, tone values and unknown addresses.

## Not done yet
- IEEE paper (Xplore 1146227) — paywalled.
- Figures of the other five patents (text is in `patents/*.txt`, URLs listed at the
  end of each file).
- Pinout verification, first capture, check-field solve.

# Lab log 2026-12-05a: afternoon, 13:35 to 13:41 (classic 10-button set and BIS-10 on jack 10)

- Covers: 2026-12-05 13:35 to 13:41. Two captures on jack 10: the classic 10-button set
  (power-up with no set attached, plug-in, buttons, T/P at P and at T) and the BIS-10
  (plug-in, buttons, T/P, unplug).
- Split from NOTES.md lines 415-460 on 2026-12-07, text unchanged. Old line N of NOTES.md
  is line N - 391 of this file. Files are referred to by the part of their name before the
  first underscore (`2026-12-06c`), entries by the time in their heading. Index of all
  files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- 13:41, after the unplug "`9100` x2, `8100` x8 (fillers with bit 15)", ten polls:
  `2026-12-06c` 19:02 counts twelve polls with bit 15 set. Both are measurements; neither
  entry withdraws the other.
- 13:35, power-up with no set (`0000`, `1000`, `9000` x12, then fillers): for power-up
  with a set attached compare `2026-12-04b` (00:28 bullet) and `2026-12-06d` 20:42, which
  give different waiting times before the first lamp words.
- "Privacy is on at station 10" is bench state; all such state is void after any power-off
  of the control unit (`2026-12-06d` 20:48).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L415-460, unchanged -->
## 2026-12-05 13:35 capture: classic 10-button on jack 10 (plug-in, buttons, T/P)

`captures/2026-12-05_133529_classic10_plug-in_handset_buttons_dialpad_tp-switch.*`,
150 s, 5936 polls, no CRC failures. Stimulus per Chris: set plugged in after start,
handset, ten lamp buttons (left column top-down, then right), fixed buttons in the order
Conference, Drop, Transfer, Hold, Message, Recall, Speaker, Speaker (done twice), dial
pad, T/P to P then T.

- 0-1 s: line silent (both pins ~0 V). 0.99 s `0000`; 1.64 s `1000`; 1.66-1.94 s twelve
  polls of `9000` (CRC 9a, valid); then fillers. 5.94 s `19=0`, `18=5`. No lamp scan
  while no set answers. Chris confirmed he powered the 410 on at t=0, so this is
  the power-up sequence (yesterday's power-cycle capture showed `0000`, pause, `1000`;
  checked: no `9000` there, the BIS-34D was attached and answered `0000` and `1000`).
- 10.74 s: first reply, status `0042` (BIS-34D idles at `0043`). 50 ms later `80=0`,
  `90=0`, `A0=0`, `00=0`, then `93=0`, `83=2`, then the full 39-word scan, identical
  list to the BIS-34D.
- Handset: `0142`; `93=1`, `83=3`. Same as BIS-34D.
- Lamp buttons: 7A 79 78 68 69 (lamps 89 87 85 83 81 take the red marker in turn), then
  72 (Privacy, `8A=1`), 71, 70, 60 (no reaction), 61 (`82=2`).
- Fixed: 6A 6B 62 63 4D 4E 4C 4C. So Message = 4D, Recall = 4E (was inferred, now
  measured). Speaker: `18=4`, `93=1`, `8E=1`, line lamp 3, reversed on second press.
- Dial pad: same twelve codes as the BIS-34D.
- P: `0442`, same program-mode sequence (`80/90/A0=0`, `81=1`, lines 6, `08=3`).
  After leaving P the line lamps stayed at 6 for about 2 s before being resent.
- T: `0842` (bit 11). No control traffic in response. Chris: at T the set rings
  continuously and flashes all its lamps, so the self-test is local to the set.
- Bench: this classic 10-button set has a dead red lamp on Line B (Chris, seen at T).
- Privacy lamp `8A` was 1 at the end of the capture: Privacy is on at station 10.

## 2026-12-05 13:41 capture: BIS-10 on jack 10 (plug-in, buttons, T/P, unplug)

`captures/2026-12-05_134154_bis10_plug-in_handset_buttons_tp-switch.*`, 150 s, 6000
polls, no CRC failures on clean frames. 410 left on. Chris's fixed-button order:
Conference, Drop, Transfer, Hold, Message, Recall, HFAI, Microphone x2, Speakerphone x2.

- 0-12.8 s, no set: fillers only (plus plug-in noise decoded as junk).
- 12.86 s first reply `0042` (same idle code as the classic 10-button). Then `80/90/A0=0`
  and the scan, as before.
- All button, dial-pad, handset, Speakerphone codes and reactions identical to the
  classic 10-button. Nothing on the wire for HFAI or Microphone (48.5-51 s).
- P at 67.9 s: `0442` but the bit chatters for seconds (worn switch contact on this
  set?); the 410 still entered program mode. T at 79.7 s: `0842`.
- 125.45 s: replies stop (set unplugged, pins spiked to about -5.5 V for an instant,
  inside the scope's limits). 410 then sent `9100` x2, `8100` x8 (fillers with bit 15),
  then `8E=0`, `8F=0`, `00=0`, `19=0`, `18=5`, then fillers only.


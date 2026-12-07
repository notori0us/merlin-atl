# Lab log 2026-12-06d: evening, 19:35 to 20:48 (three stations; T20, T14, T21, T6, T13, T16, T15; option switches; programming lost at power-off)

- Covers: 2026-12-06 19:35 to 20:48. Continues `2026-12-06c`. From 19:35 a BIS-10 on jack
  12. Tap on line 11 (classic 10-button set) until 20:29; from 20:32 tap on line 10
  (BIS-34D), with the control unit switched off and on at each re-cabling.
- Split from NOTES.md lines 2327-2704 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 2294 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- The 20:10 entry stands before the 20:06 capture. 20:10, "one position per station jack
  ... has not been established": established at 20:15 (manual drawing) and 20:17 (test).
- 20:06: heading and file name say the switch was moved to Area Code. It was not moved
  (20:15); it had been at Area Code all along. The data stand; they are the "Switch 6 up"
  column of the table at 20:17.
- 19:55, "group 70 was set to 10, 11, 13 on 2026-12-05" (the change was made at
  `2026-12-06a` 02:06) and "Why the earlier change did not hold is unknown": 20:42 and
  20:48 show that this unit loses all programming at every power-off. Cause as given by
  Chris: `2026-12-06e` 21:40.
- 20:42, "about 6.6 s after power-on before the control unit acts on the set at all":
  `2026-12-04b` (00:28 bullet) has "about 3 s of filler-only polls" after a 6.86 s
  power-off. Both are measurements and are not reconciled.
- 20:42, "The manuals' statement on memory retention has not been looked up": 20:48 (none
  found in three manuals) and `2026-12-06e` 21:40 (Chris: aged battery on the Feature
  Package 2 cartridge; design decision that the emulators must not copy the loss).
- 20:48, "Current state: factory defaults, apart from anything done after 20:48": later
  power cuts are recorded at `2026-12-06e` 22:01 and 22:04, and at `2026-12-06f` 22:40.

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L2327-2704, unchanged -->
## 2026-12-06 19:35 bench change: third station

Chris: "I can get a third station, it's now at 12. A BIS-10." So: jack 10 = BIS-34D
(direct), jack 11 = 10-button on the tap, jack 12 = BIS-10 (direct). Not available:
Hands-Free Unit, headset adapter, General Purpose Adapter, paging gear, music on hold,
extra alert, 5-button set (Chris). Station 12's line assignment and programming have
not been looked at.

## 2026-12-06 19:48 capture: two transfers to one set at once (T20), three stations

`captures/2026-12-06_194818_line11-10button-on-tap_two-transfers-at-once_line-a-from-10_line-b-from-12.*`,
70 s, no lost or corrupt polls (one stray burst at 58.78 s). Tap on line 11
(10-button); line 10 = BIS-34D, line 12 = BIS-10. Calls to 141 at 19:48:24.1 and 142
at 19:48:26.7. Station 12 has Lines A and B (it answered Line B).

- 1.83 s Line A rings: `83=6`, alert `8F` (2.01, 7.11, 12.23 s). 4.31 s Line B rings
  as well: `85=4` (second ringing line: green slow flash, no red marker, no extra
  alert).
- 8.26 s line 10 answers A: `86=1`, `83=3,1`, `85=6` (marker moves to the ringing B).
- 13.61 s line 12 answers B: `85=3,1`, `87=2`. No lamp on line 11 shows station 12.
- 22.53 s line 10 presses Transfer (`83=5`). 23.53 s first transfer arrives: alert
  `97`, `83=4`, `87=0`, `83=6`. `97` again at 28.63 s. 26.36 s line 10 hangs up.
- 28.83 s line 12 presses Transfer (`85=5`). 29.61 s second transfer arrives: `85=4`,
  `83=4`, `85=6`: **the newer transfer takes the red marker and the older one drops
  to 4**. Alert `97` at 29.71 s, only 1.07 s after the previous one, then 34.78 and
  39.93 s: the ring cadence restarts when the second transfer lands.
- 44.03 s line 11 lifts, no button: `85=3`. It gets Line B, the newer transfer.
- 50.58 s hangs up: `85=2,0`, `83=6`; alert `97` at 51.31 and 56.43 s. Line A, still
  waiting, becomes the marked ringing line and the ring restarts.
- 56.96 s lifts: `83=3` (Line A). 60.0 s hangs up. Chris: "it worked, then went B, A".
- Line A waited 33 s as a transfer at line 11 without any word marking a return to
  line 10. Chris, asked afterwards: yes, line 10 rang back during that wait. So the
  return happened and, as at 00:26, nothing on the target's wire marks it; the call
  then rings at both sets and either can take it. [M: Chris]

## 2026-12-06 19:51 capture: a second intercom call to a set already on one (three stations): the second Intercom lamp (82)

`captures/2026-12-06_195129_line11-10button-on-tap_intercom-from-10-answered_second-intercom-from-12_then-announce-from-10-unanswered_second-from-12.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button); line 10 = BIS-34D, line
12 = BIS-10. No outside calls.

Part 1, line 11 talking to line 10 by handset:
- 2.31 s announce from 10: `18=1`, `81=4`, `8E=1`, `86=8`, `83=0`, `81=6`. 6.04 s line
  11 lifts: `18=5`, `81=3`, `8E=0`, `86=1`.
- 15.96 s line 12 off hook (`83=1`). 17.66 s line 12 presses Intercom: `83=0`,
  **`82=1`**. 18.74 s (after `11`): `18=1`, `82=4`, `8E=1`. No alert word.
- Chris: line 12 heard "one beep, then open", "and it did open too": line 11's speaker
  carried line 12 while its handset was on the call with line 10.
- 34.36 s line 12 hangs up: `18=5`, `82=0`, `8E=0`. 37.16 s line 11 hangs up.

Part 2, line 11 on hook with line 10's announce open:
- 43.19 s announce from 10: `18=1`, `81=4`, `8E=1`, `86=8`, `83=0`, `81=6`.
- 45.74 s line 12 off hook (`83=1`), 47.24 s Intercom: `83=0`, `82=1`. 47.81 s:
  `82=4`, then alert **`0A`** once at 48.14 s; `0000` at 53.24 s. No change of 18.
- Chris: line 12 heard "not a busy signal, but a 'dialing' beep gap beep gap".

Readings:
- Address 82 is the lamp of the second Intercom button (key `61`), already in
  `PROTOCOL.md` section 5; Chris confirmed that is the lamp that lit on the 10-button
  set. (I first wrote that 82 had never been seen lit; that was wrong, I had not
  checked the table.) New here is its use: 1 when a third station takes the intercom
  while this set's first Intercom lamp (81) is occupied, 4 when that station calls
  this set. So each set has two intercom appearances and a second intercom call
  lands on the second one. [M]
- A second intercom caller is never refused: if the called set's speaker is free it
  is announced (even with the handset busy on another intercom call); if the speaker
  is already carrying an announce, the set gets the subdued beep 0A and the caller
  hears ringing. [M], one run each.
- Second sighting of 0A, again sent once.

## 2026-12-06 19:55 capture: group page (70) from line 12 reaching line 11 while it is on an outside call

`captures/2026-12-06_195524_line11-10button-on-tap_on-outside-call_group-page-70-from-12.*`,
45 s, no lost or corrupt polls. Tap on line 11 (10-button). Call to 141 at 19:55:30.3.

- 3.24 s call (`83=6`, `8F`), 3.71 s answered by handset (`83=3`).
- 8.94 s line 12 off hook (`85=1`), 10.96 s to Intercom (`85=0`).
- 11.86 s page arrives: `18=3`, `81=4`, `8E=1`. No alert word; Line A stays 3 and
  selected; 81 stays at 4 (it goes on to 6 only when the set is idle, as in D3).
- 29.6-31.6 s line 10 off hook and on again (`86=1`, `85=1`, then 0).
- 32.69 s page ends: `18=5`, `81=0`, `8E=0`. 36.09 s line 11 hangs up.
- Chris: "looks like 7, 0 only called 11": nothing at line 10, although group 70 was
  set to 10, 11, 13 on 2026-12-05. Not explained. [?]
  Chris, asked: line 10 was "completely silent"; "probably it wasn't in the group".
  Group 70's membership to be read off in administration (green Auto Dial lamps).
  20:00 Chris, in administration (`*70`): the group was 11, 12, 13, i.e. the factory
  default, not the 10, 11, 13 noted on 2026-12-05. So line 10 was simply not a
  member; mystery solved. Why the earlier change did not hold is unknown. The System
  Reset `*99` was on 12-05 00:28, before that change, so it is not the cause. The
  manual's last step, "Touch Administer when finished with that group", may have
  been skipped then; untested. [?]
  Chris: "I'm sure it was just my error from last time, don't overthink it". Closed.
  Chris then set group 70 to **10, 11, 12** (bench state from now on).
- Result: a group page to a set that is on a handset call opens its speaker exactly
  as a voice announce does (D3), with 18 = 3 in place of 1. [M]

## 2026-12-06 19:58 capture: check of paging group 70 = 10, 11, 12; page from line 12 to idle line 11

`captures/2026-12-06_195855_line11-10button-on-tap_idle_group-page-70-from-12_group-now-10-11-12.*`,
30 s, no lost or corrupt polls. Tap on line 11 (10-button).

- 4.56 s page arrives: `18=3`, `81=4`, `8E=1`, `83=0`, `81=6`. No alert, and no
  caller lamp (this set has no Auto Dial 12 button). Chris: "both l10 l11 speaker".
  So the group membership holds.
- 9.61 s line 11 lifted for 200 ms: `18=5`, `81=3`, `8E=0`, then `81=2,0`, `83=2`:
  answered and dropped.
- 22.23 s a second page, same five words.

## 2026-12-06 20:00 capture: every line busy, then off hook (T14)

`captures/2026-12-06_200005_line11-10button-on-tap_all-lines-busy_10-holds-a-b-c-and-sits-on-d_11-lifts_presses-line-a.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button). No outside calls; line 10
(BIS-34D) seized and held Lines A, B, C and stayed on D. Lines C and D have nothing
plugged into their jacks.

- 6.19 s line 10 on A: `86=1`, `83=3,1`, `85=2`. 8.69 s Hold: `83=5`.
- 12.16 s on B: `85=3,1`, `87=2`. 12.89 s Hold: `85=5`.
- 13.91 s on C: `87=3,1`, `89=2`. 15.66 s Hold: `87=5`. A dead line can be held.
- 16.61 s on D: `89=3`, `89=1`. From here **no lamp carries the red marker**: lines
  at 5, 5, 5, 1 and nothing at 2 (Intercom 81 stays 0). [M]
- 29.84 s line 11 lifts the handset: **no control word**. Chris: "I heard nothing
  actually, so when they are full it doesn't actually select a line". 35.76 s hangs
  up: no control word.
- 40.69 s lifts again (nothing), 41.41 s Line A (`68`): `83=1`, `83=3`: line 11 takes
  the call line 10 was holding. 47.26 s hangs up: `83=2` (Line A is now free and gets
  the marker).
- 51.2-57.7 s line 10 clears D, B and C.
- Result: with no free line the idle set has no selected line at all, and going off
  hook is not answered by anything. It does not fall back to Intercom. [M]

## 2026-12-06 20:03 capture: Tone/Pulse switch on Pulse, then back on Tone (T21, first part)

`captures/2026-12-06_200325_line11-10button-on-tap_tone-pulse-switch-on-pulse_dial-101_back-to-tone_dial-101.*`,
55 s, no lost or corrupt polls. Tap on line 11 (10-button). Switch moved on the
control unit with the power on.

- Pulse: 4.16 s lifted (`83=3`), `1 0 1` at 5.81-6.96 s, 16.43 s hang up. No control
  word for the digits or during the out-pulsing.
- Tone: 20.56 s lifted (`83=3`), `1 0 1` at 21.93-22.81 s, 28.18 s hang up. No control
  word either.
- Chris: "heard DTMF on the line for tone, and clicky pulses for pulse"; asked: the
  pulse-dialled call did reach the three test tones, so the GXW4216 accepts loop
  pulses on these ports.
- Result: the dialling method is invisible on the data pair. The set reports the
  same key codes and receives nothing in both modes; the control unit turns keys into
  tones or loop pulses on the line side. [M] Switch left on Tone.
- Chris: "it connected fine cos our ATA" (the gateway decodes loop pulses).
- The "Ringing" / "Outward Calls" switches of the gap list are not extra switches:
  the Service Manual (control unit description, item 4) says the same option
  switches carry a Ringing label with standard features, an Outward Calls label with
  Feature Package 1, and the Admin/Normal - Toll Prefix/Area Code label with Feature
  Package 2. [D] So nothing is left of T21 on this unit; the Area Code position
  belongs to T6.

## 2026-12-06 20:10 control unit option switches, as found (Chris)

"the switches are all set to UP on the 410, except the first (10)". So the 410 has a
row of option switches, one position per station jack starting at 10, and only the
first is down. Which of them is Admin/Normal and which is Toll Prefix / Area Code, and
which direction is which, has not been established on this unit; the Feature Package 2
label that names them was not mentioned. [?]

## 2026-12-06 20:06 capture: toll-restricted station, switch moved to (what Chris took as) Area Code

`captures/2026-12-06_200627_line11-10button-on-tap_toll-restricted_switch-at-area-code_dial-1_0_55_20_21.*`,
55 s, no lost or corrupt polls. Tap on line 11 (10-button). Station 11 toll
restricted again; Toll Prefix / Area Code switch moved (Chris: "set").

- Five tries, each lift / digits / hang up: `1` (2.81 s), `0` (6.28 s), `5 5`
  (9.78, 10.28 s), `2 0` (13.76, 14.18 s), `2 1` (17.71, 18.23 s). No control word for
  any digit; only `83=3` / `83=2` on each lift and hang-up.
- Chris: "Any 5 did DTMF. Any 1 or 0 did not"; asked about `2 0` and `2 1`: "2 toned,
  then 0/1 silent".
- So in this switch position: first digit 1 or 0 withheld; first digit 2 or 5 sent;
  a 0 or 1 as the **second** digit withheld. Chris: "think old area codes are 513 206":
  before 1995 every area code had 0 or 1 as its middle digit [background knowledge,
  not from the manuals], which is what an "expect the area code alone" rule would test.
- Missing control: `2 0` and `2 1` were never dialled with the switch in the other
  position, so the second-digit block is not yet tied to the switch. A first digit 1
  or 0 is blocked in both positions as far as tested.

## 2026-12-06 20:15 which option switch is which (Administration Manual p. 5 drawing), and a correction

Chris: "I didn't change anything about the toll prefix this entire session" and "I
don't have the label stickers". So the 20:06 capture was NOT taken with the switch
moved; its filename and heading say "switch at area code" only because my step asked
for it. The switch was wherever it has been all along.

Administration Manual p. 5, drawing "Control Unit Model 410" [D, my reading of the
drawing]: above the voice terminal jacks 10-14 there are two blocks of five slide
switches. Callout 3 (Admin/Normal) points at the left block, labelled "Normal" above
and "Admin" below, the label bracket sitting at the block's left-most switch. Callout
4 (Toll Prefix / Area Code) points at the right block, labelled "Area Code" above and
"Toll Prefix" below, bracket at that block's left-most switch. So, counting from the
left: switch 1 = Admin (down) / Normal (up); switch 6 = Toll Prefix (down) / Area Code
(up). The other eight have no Feature Package 2 function in the drawing.

Chris 20:10: all switches up except the first. Read against the drawing: switch 6 is
up = **Area Code**, and has been for every restriction capture today (18:57, 18:59,
20:06). That agrees with what was heard at 20:06 (a 0 or 1 as second digit withheld).
Chris 20:18: "down for enter admin", which agrees with the drawing. So switch 1 was
sitting at Admin at 20:10 (the manual allows leaving it there). [M: Chris]

## 2026-12-06 20:17 capture: toll-restricted station with switch 6 DOWN (Toll Prefix): the control

`captures/2026-12-06_201757_line11-10button-on-tap_toll-restricted_switch-6-down-toll-prefix_dial-1_0_55_20_21.*`,
50 s, no lost or corrupt polls. Tap on line 11 (10-button), station 11 toll
restricted. Chris pushed the switch above jack 15 down; nothing else changed since
20:06.

- Same five tries as 20:06: `1` (2.95 s), `0` (6.50 s), `5 5` (10.38, 10.93 s), `2 0`
  (14.35, 14.95 s), `2 1` (18.20, 18.72 s). No control word for any digit.
- Chris: "1 -> no sound, 0 -> no sound, 5, 5 -> two sound, 2, 0 -> two sound, 2, 1 ->
  two sound".

Both positions, same station, same digits, eleven minutes apart [M: key codes from
the captures, tones from Chris]:

| Dialled | Switch 6 up (Area Code), 20:06 | Switch 6 down (Toll Prefix), 20:17 |
|---|---|---|
| `1` | withheld | withheld |
| `0` | withheld | withheld |
| `5 5` | sent, sent | sent, sent |
| `2 0` | sent, withheld | sent, sent |
| `2 1` | sent, withheld | sent, sent |

- So the sixth option switch (above jack 15) is the Toll Prefix / Area Code switch,
  up = Area Code, down = Toll Prefix, as the p. 5 drawing shows. [M]
- Toll restriction rule, Toll Prefix: withhold when the first digit is 1 or 0.
  Area Code: the same, and also withhold a 0 or 1 in second place. [M] for the
  digits tried; third and later digits not tried.
- None of it reaches the set: the data pair is identical in all cases.
- Bench state after 20:22 (Chris: "I left admin down since we use it a lot, and yeah
  it's back"): switch 1 stays DOWN (Admin) on purpose; switch 6 back UP (Area Code);
  station 11 unrestricted again by his report; checked by ear at 20:24 (lift, `1`:
  "tone"), no capture.

## 2026-12-06 20:29 capture: no lines in the selection, off hook with Intercom selected (T13, rest)

`captures/2026-12-06_202901_line11-10button-on-tap_line-selection-none_lift_hang-up_lift_dial-10_restore-A-B-C-D.*`,
50 s, no lost or corrupt polls (one stray burst at 12.43 s). Tap on line 11
(10-button). T/P already at P when the recording began.

- 3.3-4.6 s `* *`, 5.68 s centre: `83=0`, `81=2` at once. This time the marker moved
  to Intercom on leaving program mode; at 18:51 it stayed on Line A until the next
  call had ended. The difference is not explained. [?]
- 7.26 s lifted: `81=3`. 9.93 s hung up: `81=2`.
- 18.61 s lifted: `81=3`. `1 0` (19.78, 20.11 s): no control word. Chris: "intercom
  was red. 1,0 did speaker page with announce #10": with Intercom selected, lifting
  and dialling places an announced intercom call with no Intercom press. 23.71 s hung
  up: `81=2`.
- 35.35 s P, `* *`, Line A, B, C, D once each (38.85-41.18 s): no control words.
  Then Line D three more times: `89=D`, `89=4`, `89=6`, a full ring-option cycle, so
  Line D ends on Ring as before. (Once the four entries are in, further line presses
  are ring-option presses again.)
- 45.98 s centre: `81=0`, `83=2`. 48.28 s lifted: `83=3`. Order A B C D is back.

## 2026-12-06 20:32 bench change: tap moved to line 10; control unit power-cycled

Chris moved the tap to jack 10 with the BIS-34D on it; 10-button straight into jack
11, BIS-10 straight into jack 12. He switches the control unit off while moving
cords ("I turned off the thing when I move stuff around"), so the 410 was power-
cycled at about 20:32. A first check capture taken while it was off shows 0 V and no
polls (`captures/2026-12-06_203146_...`). Second check, power on
(`captures/2026-12-06_203320_...`, 6 s): 240 polls, idle status `0043` (BIS-34D),
`83=2`, `18=5`. Whether today's programming survived the power cycle has not been
checked item by item.

## 2026-12-06 20:34 capture: administration entered by `#01`; station selected by dialling; group 70 read back

`captures/2026-12-06_203434_line10-bis34d-on-tap_admin-by-hash01_select-station-by-dialling-11_star70_fourth-member-13-refused_administer.*`,
60 s, no lost or corrupt polls. Tap on line 10 (BIS-34D). Switch 1 at Admin. The
filename's "fourth member refused" did not happen: no Auto Dial button was pressed.

- 2.75 s P: `81=1`, lines 6, alert `83`.
- `# 0 1` (`5b 53 48`, 4.72-6.25 s): on the `1`: `81=3`, `A1=2`, lines 4 then 0,
  `81=2`. Exactly the words the Administer button gives, the A1 lamp included. [M]
- `1 1` (10.95, 11.80 s): on the second digit `94=1`, `83/85/87/89=1`, `81=3`:
  station 11 selected, the same as touching Auto Dial 11. [M]
- `* 7 0` (`4b 4a 53`, 17.1-18.1 s): on the `0`: `81=2`, `94=0`, lines 0; then
  `94=1`, `95=1`, `96=1`: group 70 = stations **11, 12, 13**. Chris: "the group
  contained 11 12 13 so I guess that's the default".
- 34.92 s Administer (`7c`): `94/95/96=0`. 37.62 s centre: `A1=0`, `83=2`, `81=0`.
- 42.2-58.8 s a second pass with the Administer button: same words; `*70` again shows
  94, 95, 96.
- The group was set to 10, 11, 12 at 20:00 and confirmed by a page at 19:58-20:00
  (both speakers). The control unit was switched off and on at about 20:32. It now
  reads the factory default. Whether the power cycle is what reverted it: to be
  tested directly (set, read back, power-cycle, read back).

## 2026-12-06 20:39 capture: group 70 changed to 10, 11, 12 and read back; fourth member refused (T15, part)

`captures/2026-12-06_203952_line10-bis34d-on-tap_admin_star70_add-10-as-fourth-refused_remove-13_add-10_administer_read-back.*`,
60 s, no lost or corrupt polls (stray bursts at 17.17 and 24.67 s). Tap on line 10
(BIS-34D). Switch 1 at Admin.

- 0.37 s P. `* 7 0`, then keys `74` and `7c` (3.0-5.2 s) before administration had
  been entered: no control word for any, and the `7c` (Administer) did not enter
  administration. 7.47 s centre, 8.39 s P.
- 10.09 s Administer: `81=3`, `A1=2`, lines 4 then 0. `* 7 0` (11.07-11.62 s):
  `81=2`, then `94=1`, `95=1`, `96=1` (11, 12, 13).
- 17.39 s Auto Dial 13 (`65`): `96=0`. 17.92 s Auto Dial 10 (`54`): `93=1`.
- 22.07 s Administer: `94/95/93=0`. 23.14 s centre: `A1=0`, `83=2`.
- Read-back: 31.44 s P, 34.27 s Administer, `* 7 0` (36.0-36.6 s): `94=1`, `93=1`,
  `95=1`: group 70 = **10, 11, 12**. [M]
- 38.59-39.77 s Auto Dial 13 (`65`) pressed five times with the group full: **no
  control word at all**. Chris: "the refusal makes no other thing other than the
  normal handset 'you pressed a button' beep. it just doesn't do anything." So a
  fourth paging-group member is refused silently: no lamp, no alert (unlike the D6
  refusal ring for a line in use). [M]
- 41.77 s centre without a closing Administer: `93/94/95=0`, `83=2`, `A1=0`.

## 2026-12-06 20:42 capture: power cycle, then group 70 read back: the change is gone

`captures/2026-12-06_204241_line10-bis34d-on-tap_after-power-cycle_admin_star70_read-back-group.*`,
70 s, no corrupt polls; 2386 polls because the control unit was off for part of it.
Tap on line 10 (BIS-34D).

- Power off: last poll 3.111 s. Power on: `0000` at 12.876 s (off for 9.77 s), `1000`
  at 13.549 s, then fillers only. The set answers `0043` from the first poll.
- 15.53 s T/P to P, but the first lamp words come only at 19.48 s (`81=1`, lines 6,
  alert `83` at 20.10 s): about 6.6 s after power-on before the control unit acts on
  the set at all. [M]
- 23.10 s Administer (`A1=2` ...). `* 7 0` (24.15-24.65 s): `94=1`, `95=1`, `96=1`:
  group 70 = **11, 12, 13**. Three minutes earlier, before the power cycle, the same
  read-back gave 10, 11, 12 (20:39). So this paging-group change did not survive
  9.8 s without power. [M]
- 28.83 s Auto Dial 10 with the group full: no control word (the silent refusal
  again). 29.28 s Auto Dial 13: `96=0`. 30.28 s Auto Dial 10: `93=1`. 31.85 s Auto
  Dial 10: `93=0`. 32.23 s Auto Dial 13: `96=1`. 33.55 s Administer: lamps 0.
  34.80 s centre. Group 70 left at 11, 12, 13.
- Open: which other settings are lost at power-off (station programming, restriction,
  ring options, speed dials, Transfer Return). The manuals' statement on memory
  retention has not been looked up yet.

## 2026-12-06 20:48 capture: three settings set, power cycle, read back: all three gone

`captures/2026-12-06_204825_line10-bis34d-on-tap_set-line-d-delayed_announce-off_restrict-11-toll_power-cycle_read-back.*`,
110 s, no corrupt polls (3763 polls; control unit off for 14.1 s). Tap on line 10
(BIS-34D). Switch 1 at Admin.

Set:
- 2.22 s P: `81=1`, lines 6. 5.56 s Line D (`7a`): `89=D` (Delayed Ring).
- 11.34 s Intercom (`69`): `81=0` (Voice Announcement Disable on).
- 14.46 s Administer (`7c`), 17.01 s Auto Dial 11, Administer twice more: **no
  control word**. Administration was not entered. Same as at 20:39: Administer does
  nothing once other programming keys have been used in that visit to P. [M, twice]
- 27.81 s centre, 28.46 s P: lamps come back with `89=D` and 81 still 0 (both
  settings held). 30.96 s Administer: `81=2`, `A1=2`, lines 4 then 0.
- 37.26 s Auto Dial 11: `94=1`, lines 1, `81=3` (station 11 unrestricted). 41.56 s
  Restrict (`69`) once: `81=2`. By the lamp code that is green off = outward
  restricted (the plan said toll; one press was made). 43.54 s centre.

Power: last poll 50.51 s, back at 64.62 s (off 14.1 s).

Read back:
- 68.14 s P; lamps at 71.44 s: `81=1` (announce allowed again), all four lines `6`
  (Line D back on Ring).
- 79.36 s Administer: `81=3`, `A1=2`. 80.63 s Auto Dial 11: `94=1`, lines 1, `81=3`:
  station 11 unrestricted again.
- 83.3-84.9 s Auto Dial 12, 10, 11 pressed in turn: the selection lamp moves 94 ->
  95 -> 93 -> 94. 91.96 s centre.
- Chris: "we saw the same reset of all those".

**Result: this control unit keeps nothing through a power-off.** Lost in direct
tests: a paging group (20:42), a line's ring option, Voice Announcement Disable, a
station's call restriction (20:48). Four settings of four kinds, none survived 10-14 s
without power; everything came back at the factory default. Not individually tested:
speed dials, programmed buttons, Transfer Return count, line assignments, selection
order, personalized ring. No statement on memory retention found in the three manuals
(quick search). [M]

Consequence for the log: Chris switches the 410 off when he moves cords, so every
"bench state" list written before a re-cabling is void. Known power cycles today:
about 20:32 (tap to line 10), 20:42, 20:48. Earlier ones were not recorded as such;
any "setting vanished" puzzle in this log should first be checked against a re-cabling.
Current state: factory defaults, apart from anything done after 20:48.


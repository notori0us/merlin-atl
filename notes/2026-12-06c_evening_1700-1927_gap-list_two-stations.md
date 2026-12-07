# Lab log 2026-12-06c: evening, 17:00 to 19:27 (manual gap check; T1 to T13 and T17 to T19 with two stations)

- Covers: 2026-12-06 17:00 to 19:27. The manual gap check that produced the list T1-T24,
  the emulator phasing discussion, then the T items that need two stations. Tap on line 11
  (classic 10-button set), line 10 (BIS-34D) plugged in directly, Lines A and B on the
  gateway. Continues in `2026-12-06d`.
- Split from NOTES.md lines 1721-2326 on 2026-12-07, text unchanged. Old line N of
  NOTES.md is line N - 1674 of this file. Files are referred to by the part of their name
  before the first underscore (`2026-12-06c`), entries by the time in their heading. Index
  of all files and entries: `INDEX.md`.

Corrections that apply to this file (the text below is never edited; where a later entry
disagrees, the later entry wins):

- 17:08, "one write to every address" read as an event: it is the ordinary lamp scan;
  corrected in place ("Corrected 17:30"). The 17:15 reading that Do Not Disturb halves the
  return time is corrected in place in the same way.
- 17:23, "the return comes at count + 2 ring periods" [I]: withdrawn at 17:35 ("looks
  wrong"). The count was 3 all afternoon; the `*21` of the night before did not take.
- 18:09, which set heard "BEEP.... BEEEP" is left open [?]. Not formally closed; later
  entries point to the caller's own ringing tone: 19:20 (Chris at line 10: "beep beeep,
  basically intercom ringing"), `2026-12-06d` 19:51 (the caller heard "beep gap beep gap"
  when 0A was sent) and `2026-12-06e` 21:32 (434 Hz ringing tone on the caller's pins
  4-5).
- 18:15: heading and file name say "announced transfer"; it was a plain transfer
  (correction at the top of the entry). The same slip at 19:05 is corrected in place. The
  announced transfer is done properly at 19:17 and 19:20.
- 18:33, reminder "about 59.85 s after the hang-up" [I, two points]: `2026-12-06f` 22:58
  (take 4) gives 61.65 s after the hang-up and 62.60 s after Hold; 22:49 (take 3) gives
  58.82 s after Hold with the set off hook. No reference point gives a constant delay.
- 18:51 (T13) is partly done; the rest is at `2026-12-06d` 20:29, where the marker moved
  at once. The difference is not explained.
- 18:57 and 18:59, position of the Toll Prefix / Area Code switch "not read off", "not yet
  reported": `2026-12-06d` 20:10, 20:15 and 20:17. The switch was up (Area Code) for these
  captures.
- 19:05, marker on Line C "Not explained": explained at 19:23 (a line removed and given
  back is missing from the selection list) [M]. 19:17, busy lamp of line 10 on 86 against
  8A: still open.
- The 19:25 entry stands before the 19:23 capture. The 19:23 entry also holds capture
  `2026-12-06_192704` (19:27), which has no heading of its own.
- 17:35 gives its four file names shortened with `_..._`. They are `2026-12-06_173551`,
  `2026-12-06_173829`, `2026-12-06_173954`, `2026-12-06_174738`.
- "Bench state" lines (17:35, 18:59, 19:05, 19:20): void after the power-offs from 20:32
  on (`2026-12-06d` 20:48).

<!-- END OF SPLIT HEADER: the lines below are NOTES.md L1721-2326, unchanged -->
## 2026-12-06 17:00 manual gap check by four agents (Chris's request)

One read-only agent per manual, each comparing it with `SCENARIOS.md`. Results merged
into `SCENARIOS.md` ("Manual gap check": 24 testable items T1-T24, an equipment list,
five rows reworded). All of it is the agents' reading [D], not bench fact; I have not
re-read each quoted passage. Where to check (L = line in the .txt):

- User's Guide (`manuals/incoming/...users-guide.txt`): Recall p. 8 L247-253;
  conference variants p. 7 L214-242; Speaker with handset p. 9 L269-277; Line Request
  cancel p. 5 L160-162; DND p. 15 L453-455; hold reminder "rings periodically" p. 6
  L188-190; General Purpose Adapter with a Basic/Join switch p. 22 L654-664 (read this
  for the "Other" jack question).
- Administration Manual: Automatic Hold Release p. 9 L385-390; hold reminder "Beeps
  every minute" L392-394; transfer without a line button p. 33 L1905-1915; DND lamp
  p. 30 L1773-1776; `*20` p. 25 L1452-1457; `#01` p. 17 L879-881; paging group limit
  p. 25 L1436-1439; reset refusal p. 27 L1569-1573; "Outward Calls switches" p. 36
  L2090-2091; quick reference p. 40 L2310-2311 contradicts p. 25 on paging-group lamps.
- Installation Guide (`manuals/incoming/...installation-guide.txt`): no pinout at all;
  "Ringing" switches p. 6 L251-254; Tone/Pulse L243-250; set rings if plugged in at
  T or P p. 15 L564-565; Standard Features without a cartridge p. 19 L703-705, p. 22
  L797-813 ("three short rings", Intercom-Ring / Intercom-Voice buttons); a set beyond
  1000 ft or a deluxe set with an accessory needs its own supply p. 20 L751-753;
  control unit 40 W p. 6 L240.
- Service Manual: no pin functions, only wire colours (plug 700A8, CIB 2860
  L3300-3308; jack 103A L1481-1488); max run 1000 ft (CIB 3006 L5583); power budget
  "Model 410 supports up to fourteen units" (CIB 2866 L3650-3660); T position is
  spring-loaded (CIB 2853 L2836-2840) and its failure causes include wiring and the
  control unit (L1470-1531, L2279-2291); button-free 5-button set "only transferred
  and intercom calls ring" (L1070-1075); two simultaneous transfers (L1744-1757);
  Type II cartridge terminals (CIB 2871 L4016-4080); volume slider also sets button
  clicks (L2761-2763); Admin switch may stay on Admin (L359-361).
- General Purpose Adapter, User's Guide p. 22 (read by me, L654-664): devices need
  Touch-Tone lines; "When you use one of the telephone or data devices to place a
  call, the General Purpose Adapter switch should be in Basic position. If you want to
  join or record a call in progress, slide the switch to the Join position." So in
  Join the device shares the set's own call. That fits a device bridged onto the
  set's conversation path at least as well as my earlier guess that the adapter uses
  pins 7-8 for a separate call; the guess stays unproven [?]. (The correspondent's box
  has Voice/Data switches, i.e. the older Manual Multipurpose Adapter, which may differ.)
- Phasing discussed with Chris: (1) finish passive capture using T1-T24, (2) design
  the set driver on paper (power, levels), (3) drive one real set: lamps and rings,
  (4) software emulators against `SCENARIOS.md`, (5) mini Merlin. Chris is "open to
  how we should phase it"; nothing decided.
- Chris (17:10): wants "an internal simulator that when we drive actions we see each
  of the 3 types of handsets light up", verified "100% ... same with the real handset
  at the same time", so that iteration gets much faster. Agreed shape: a visual set
  simulator (one face per set model on the bench: 10-button, 34-button, 34-button
  deluxe/BIS) that takes the same stream of control words a real set gets and shows
  every lamp with its flash pattern, the Speakerphone/Message lamps, the audio control
  state and which alert is sounding, and that produces status words when its buttons,
  hook switch and T/P switch are clicked. Sources of truth for it: `PROTOCOL.md` lamp
  and alert tables, the decoded captures (`captures/*.txt` can be replayed through it
  today, no bench needed), and later the driven real set next to it fed the identical
  stream. Revised order: (1) finish passive capture (T1-T24); (2) build the simulator
  and replay every capture through it, alongside the driver design on paper; (3) drive
  one real set and the simulator from the same stream until they agree on every lamp
  code and alert; (4) control-unit logic tested against the simulator and
  `SCENARIOS.md`; (5) mini Merlin on real sets. Not started; no code written.

## 2026-12-06 17:08 capture: Do Not Disturb at station 10 seen from station 11 (T3)

`captures/2026-12-06_170827_line11-10button-on-tap_dnd-on-at-10_intercom-to-10_transfer-to-10_dnd-off.*`,
150 s, no lost or corrupt polls. Tap on line 11 (10-button, idle status `42`). Before
the recording: `*71` on a spare button of line 10 (BIS-34D), and Auto Dial 10 (`*610`)
put back on a right-column button of line 11.

- 0.17-2.12 s: one write to every address, 50 ms apart, in the order 8E 8F 00 18 19
  A1-AC 91-9C 8A 88 86 84 82 89 87 85 83 81. This is the ordinary continuous lamp
  scan (every other poll, about 175 words per 10 s in every capture); it showed up
  here only because I ran the timeline script without the filter I had used before.
  Not an event. (Corrected 17:30.)
- 18.0 s and 37.3 s: two intercom calls to 10 (off hook, `69`, `48 53`). Chris: busy
  signal. No control word at all after the digits: the busy tone is audio only. [M]
- No Auto Dial lamp on line 11 changed while Do Not Disturb was on at 10 (86, 88, 8A
  all 0). So Do Not Disturb is not shown on other sets' Auto Dial lamps, if it was
  switched on inside the recording (the busy signal says it was on by 18 s). [M]
- The first test call (17:09:07.9, about 39 s) never showed on line 11: no `83=6`, no
  alert. Line 11 was off hook on Intercom at that moment. Not explained. [?]
- 81.5 s second call: `83=6`, alert `8F`. 83.4 s answered. 88.2 s Transfer (`62`):
  `83=7,5,8`; dial 10; 91.5 s hang up: `85=2`, Line A stays at 8.
- 91.5-103.2 s: nothing. No ring-back to line 11, no alert, Line A at 8 throughout.
- 103.19 s `8A=1`, `83=1`; 105.2 s `8A=0`, `83=0`. Chris: switching Do Not Disturb off
  at 10 "caused transfer call to start". So the transfer was parked, not refused, and
  was delivered when Do Not Disturb ended. 8A going to 1 with Line A says the Auto
  Dial 10 lamp is on button 72 (lamp 8A) now, not button 70. [I]
- Open: the User's Guide says a transfer to a Do Not Disturb set returns to the sender.
  Do Not Disturb was on for only 12 s after the transfer, so the return timer may not
  have run out. Needs a repeat with Do Not Disturb left on for a minute or more.

## 2026-12-06 17:15 capture: transfer to a Do Not Disturb station, left alone until it returns (T3)

`captures/2026-12-06_171555_line11-10button-on-tap_dnd-on-at-10_transfer-to-10_wait-90s-for-return_dnd-off.*`,
180 s, no lost or corrupt polls. Tap on line 11 (10-button).

- 0.03-2.18 s: the ordinary lamp scan (see the correction in the 17:08 entry).
- 13.66 s call: `83=6`, alert `8F`. 15.4 s answered. Transfer + `10` at 16.5 s and
  again at 20.9 s (`62`, `48`, `53` twice; no control word answered the second
  Transfer). 23.60 s hang up: `85=2`, Line A stays at 8.
- 36.13 s, 12.5 s after the hang-up: `83=4`, `85=0`, `83=6`, then alert `97` at 36.58,
  41.70, 46.83 s (5.125 s apart). The call came back by itself with the ordinary
  transfer ring. Chris: "after a bit we got the 'hey it still didn't pick up'". [M]
- 51.7 s answered (`83=3`), 54.0 s hung up.
- Corrected 17:30: I first read this as Do Not Disturb halving the return time
  (00:26 gave about 26 s). The 17:23 capture shows an ordinary transfer returning just
  as fast today, so Do Not Disturb does not shorten it; see that entry.

## 2026-12-06 17:23 capture: one long run: DND toggle, plain transfer return, DND intercom, DND transfer return, DND off delivers

`captures/2026-12-06_172359_line11-10button-on-tap_dnd-toggle-at-10_plain-transfer-return_dnd-intercom-busy_dnd-transfer-return_dnd-off-delivers.*`,
240 s, no lost or corrupt polls. Tap on line 11 (10-button). Calls at 17:24:29.6,
17:25:49.4, 17:26:49.0. Chris: "all done" (no remarks).

- A, 10-20 s: Do Not Disturb toggled on and off at station 10: no change of any kind
  on line 11's wire. [M]
- B, plain transfer: call 28.29 s (`8F`), answered 30.9 s, Transfer 32.56 s
  (`83=7,5,8`), last digit 34.41 s, hang up 35.79 s (`85=2`). Return 50.16 s: alert
  `97`, `83=4`, `85=0`, `83=6`. Answered 52.1 s. Return = 15.75 s after the last
  digit, 14.4 s after the hang-up.
- C, Do Not Disturb on at 10: intercom call 63.4-68.4 s (`69`, `48 53`): no control
  word after the digits (busy tone, as at 17:08). Call 107.99 s, answered 112.4 s,
  Transfer 117.48 s, last digit 118.26 s, hang up 122.48 s. Return 133.83 s (`83=4`,
  `85=0`, `83=6`, alert `97` at 134.33 s). Return = 15.57 s after the last digit.
- D: call 167.7 s, Transfer 171.7 s, last digit 172.63 s, hang up 173.18 s. 179.31 s
  `8A=1`, `83=1` (station 10 has the call: Do Not Disturb was switched off and the
  parked transfer was delivered); 180.6 s `8A=0`, `83=0`.
- Result: the return comes about 15.6 s after the last dialled digit, three ring
  periods of 5.125 s, whether or not the target is on Do Not Disturb. The timer runs
  from the dialling, not from the sender's hang-up (the hang-up gaps differ: 14.4,
  11.35 s). The 17:15 figure fits (14.2 s from the second dialling). [M]
- The 00:26 return took five ring periods (about 26 s). After that capture `*21` was
  entered in administration (01:xx entry, "on the `1`, `81=2`"). Reading: the Transfer
  Return count is now 1 where it was 3, and the return comes at count + 2 ring
  periods. [I], two data points; T11 (set `*23`, time it again) would test it.

## 2026-12-06 17:35 Transfer Return count tests (T11), tap on line 11 (10-button)

Count set each time at line 10 by: Admin switch, P, Administer, code, centre, Normal
(admin manual pp. 17, 25), with no station selected. One call, Transfer, `10` once,
hang up, target left to ring.

- Run 1, `*23`: `captures/2026-12-06_173551_..._transfer-return-count-star23_...`.
  Last digit 15.865 s, hang up 17.2 s, return 28.565 s (`83=4`, `85=0`, `83=6`, alert
  `97` at 28.71 and 33.86 s). Return 12.70 s after the last digit. Chris: three rings
  heard at line 10. [M]
  This is close to the 14.2-15.75 s of the earlier runs today, so the count was
  probably already 3 then, and my "count + 2 ring periods" guess looks wrong. The 26 s
  of 00:26 is unexplained again. [?]

- Run 2, `*21`: `captures/2026-12-06_173829_..._transfer-return-count-star21_...`.
  Last digit 6.649 s; `83=4` at 7.298 s, 0.65 s later and before the hang-up (7.35 s);
  `83=6`, alert `97` at 7.90, 13.02, 18.15 s. Chris: "it basically started ringing
  back immediately maybe 1 ring". So the count works, `*21` last night did not take
  (a station was selected then), and the count was 3 all afternoon. [M]

- Run 3, `*25`: `captures/2026-12-06_173954_..._transfer-return-count-star25_...`.
  Answered and hung up with the Speakerphone button this time (`4c`, `18=4`, `8E=1`).
  Last digit 9.624 s, return 31.573 s (`83=4`, `85=0`, `83=6`, alert `97` at 32.07,
  37.20 s): 21.95 s after the last digit. Chris: five rings at line 10. [M]
  33.0-33.5 s: several undecodable control frames and status words with top bits set
  (`4042`, `c042`), 2402 bursts for 2401 polls. Not looked into. [?]
- So far: count 1 -> 0.65 s, count 3 -> 12.7 s (14.2, 15.6, 15.75 s in the earlier
  runs), count 5 -> 21.95 s. About one 5.125 s ring period per count, with a spread of
  3 s at one setting. Rings heard at the target equal the count (3 and 5). A fixed
  system ring cadence that the first ring has to wait for would give such a spread;
  untested. [?] The 26 s of 00:26 does not fit count 3 and stays unexplained.

- Run 4, `*20` (off): `captures/2026-12-06_174738_..._transfer-return-off-star20_...`.
  Transfer 8.40 s (`83=7,5,8`), last digit 9.20 s, hang up 9.80 s. Nothing at all on
  line 11 until 67.2 s: no return, Line A at 8 for 58 s. [M]
  67.2-67.8 s line 11 lifted and hung up (got Line B, `85=3`). 69.63 s alert `96`
  once: 61.1 s after the Transfer press, 60.4 s after the last digit. Same code and
  near the same delay as the hold reminder (C4: 60.1 s after Hold), so with the return
  off the sender gets the hold reminder for the transferred call. [M] for the code
  and timing, [I] for calling it the hold reminder.
  73.5 s line 11 pressed Line A (`68`): `83=1`, then `83=3`: the sender took the call
  back by its line button. Chris: line 10 rang "like 10+ times": it keeps
  ringing for as long as the sender leaves it.
- Bench state: Transfer Return set back to `*23` by Chris at about 17:55 (his report; not captured).

## 2026-12-06 18:05 capture: Automatic Hold Release (T1)

`captures/2026-12-06_180552_line11-10button-on-tap_automatic-hold-release_hold-then-caller-hangs-up-after-20s.*`,
50 s, no lost or corrupt polls. Tap on line 11 (10-button). Call by
`ring_merlin.sh 141 --seconds=20` (new option, first real use; it worked).

- 4.0 s call (`83=6`, alert `8F`). 6.10 s answered (`83=3`). 8.20 s Hold (`63`):
  `83=7,3,1,8`. 9.35 s hang up: `85=2`.
- Chris: "flashing fast on the 11, solid w/ blinks on 10".
- 26.92 s, with nobody touching anything: `83=0`, `85=0`, `83=2`. No alert word. Chris:
  "oh, it went away". The far end hung up 20 s after the answer (about 26.1 s), so the
  release came about 0.8 s after that, which matches the gateway's 800 ms loop-current
  cut. The 410 does detect that cut. [M] for the words; the 0.8 s link is [I] (answer
  time at the gateway not measured).

## 2026-12-06 18:09 capture: intercom call to a set that is on a call, Voice Announcement Disable on (T4)

`captures/2026-12-06_180912_line11-10button-on-tap_voice-announce-disabled_off-hook-on-line-a_intercom-call-from-10.*`,
45 s, no lost or corrupt polls. Tap on line 11 (10-button), Voice Announcement Disable
set there beforehand (P, Intercom green off, centre; Chris, not captured).

- 3.4 s call (`83=6`, `8F`), 4.67 s answered (`83=3`).
- 7.0 s `8A=1`, `85=1` (line 10 off hook, first on Line B), 9.7 s `85=0` (line 10 to
  Intercom). 10.82 s `81=4` (Intercom lamp green slow flash; the red marker stays on
  Line A).
- 11.271 s `0000`, 11.296 s `000A`: **a new alert code, 0A**, sent once. It is 0E with
  bit 2 of the type cleared, the value predicted from the pairs 8F/8B, 05/01, 97/93.
  16.395 s `0000`, 5.1 s later, where the next 0E would fall when on hook: no second
  0A. No change of address 18.
- 30.2 s line 10 hangs up: `8A=0`, `81=0`. 30.5 s line 11 hangs up.
- Chris: "it just flashed green on the intercom light, and I got just BEEP.... BEEEP as
  it was 'dialing' the intercom". Which set the two beeps were heard at is not yet
  clear; the wire shows one alert word. [?]
  Chris, asked: "it was the normal intercom announce beep sound but played over the
  headset on 10 which makes sense from our previous knowledge". As written that puts
  the beeps in line 10's handset (the caller); whether he meant the busy set (line 11)
  is not confirmed, and two beeps against one alert word is still open. [?]
- 0A is absent from every earlier capture (grep of `captures/*.txt`).

## 2026-12-06 18:15 capture: announced transfer to a set with Voice Announcement Disable (T5)

**CORRECTION 19:20: this was not an announced transfer.** My steps said Transfer, dial
`11`, stay on. The User's Guide (p. 6) gives Transfer, **Intercom**, intercom code for
an announced transfer; without Intercom it is a plain transfer. Chris pointed this out
at 19:18 ("It won't let me stay on the line unless I press transfer and then
intercom"). So the capture below shows a plain transfer to a set with Voice
Announcement Disable on, which says nothing about announcing. T5 is NOT done.

`captures/2026-12-06_181526_line11-10button-on-tap_voice-announce-disabled_announced-transfer-from-10.*`,
45 s, no lost or corrupt polls. Tap on line 11 (10-button), Voice Announcement Disable
still on there.

- 3.35 s call (`83=6`, `8F`). 7.37 s line 10 answers: `8A=1`, `83=3,1`, `85=2`.
- 10.35 s line 10 presses Transfer: `83=5`. 11.32 s (dialling done): `83=4`, `85=0`,
  `83=6`; alert `97` at 11.97, 17.10, 22.27 s, each preceded by `0000`.
- No `93`, no `18=1`, no `8E`, no flashing Auto Dial lamp: none of the announce
  sequence of the 16:xx capture (same sets, same cabling, announce allowed). The
  transfer arrives as plain transfer rings, as the User's Guide says. [M]
- 21.1 s line 10 hangs up (`8A=0`); nothing else changes at line 11. 25.8 s line 11
  answers (`83=3`), 30.5 s hangs up.
- Chris: "nothing heard on handset. 11 sounded normal I could hear the music?"

## 2026-12-06 18:17 capture: Speaker pressed during a handset call (T8: Group Listening, Monitor-on-Hold)

`captures/2026-12-06_181731_line11-10button-on-tap_speaker-while-on-handset_group-listening_monitor-on-hold.*`,
45 s, no lost or corrupt polls. Tap on line 11 (10-button). Chris's reports per step
in quotes.

- 3.1 s call, 5.12 s handset lifted (`83=3`), music in the handset ("ok").
- 8.70 s Speaker (`4c`) while off hook: `18=4`, `8E=1`. Music from "both".
- 18.15 s handset hung up: `18=5`, then `18=4` 25 ms later; `8E` stays 1, line lamp
  unchanged. "still playing".
- 30.95 s handset lifted: `18=5`, `8E=0`, sent by the control unit without a Speaker
  press. "on the handset only".
- 40.10 s Speaker again: `18=4`, `8E=1`. "both". The recording ended at 45 s, before
  the last hang-up.
- Result: no new value of address 18. 18 = 4 is "speaker on" whether or not the
  handset is lifted; with the handset off hook both play. [M] Reading: 18 switches
  only the speaker; the handset path follows the hook switch inside the set. [I]

## 2026-12-06 18:19 capture: Recall during an outside call (T7, first half)

`captures/2026-12-06_181937_line11-10button-on-tap_recall-during-outside-call.*`, 40 s,
no lost or corrupt polls. Tap on line 11 (10-button).

- 3.3 s call, 4.67 s answered (`83=3`).
- 10.645-10.820 s Recall (`4e`, held 175 ms): **no control word of any kind** in
  reply; line lamp stays 3, 18 stays 5. [M] Chris: "a dial tone".
- 17.12 s hang up (`83=2`). 19.97 s `83=6`, alert `8F` at 20.69 s: the line rings
  again. 22.7 s answered; Chris: "I got a callback and the hold music was there".
  29.8 s hung up.
- Reading (Chris and I agree, not checked at the gateway): the Merlin sent a
  switchhook flash on Line A, the GXW4216 took it as hold + second dial tone, and
  rang back with the held call after the hang-up. [I] The length of the flash is not
  visible on the data pair; it would need a scope on the line jack. [?]

## 2026-12-06 18:22 capture: group page answered by lifting the handset (T12)

`captures/2026-12-06_182211_line11-10button-on-tap_group-page-70-from-10_answered-by-lifting-handset.*`,
40 s, no lost or corrupt polls. Tap on line 11 (10-button); Voice Announcement Disable
turned off there beforehand (Chris, not captured). Done twice in the recording.

- 7.05 s line 10 off hook (`8A=1`, Line A lamps as it selects), 8.7 s to Intercom.
- 10.25 s page arrives: `18=3`, `81=4`, `8E=1`, `8A=8`, `83=0`, `81=6`. No alert word.
- 15.22 s line 11 lifts the handset: `18=5`, `81=3`, `8E=0`, `8A=1`, all within
  175 ms. Chris: "line 11 speaker went quiet yes". From here it is an ordinary
  intercom call (Intercom lamp 3, caller's Auto Dial lamp 1).
- 20.52 s line 11 hangs up: `81=2`, `81=0`, `83=2`. 23.35 s line 10 hangs up (`8A=0`).
- 27.9-34.1 s the same again: page 30.07 s, answered 31.10 s, same words in the same
  order.

## 2026-12-06 18:23 capture: hookswitch flicks during an outside call (T19, first part)

`captures/2026-12-06_182348_line11-10button-on-tap_hookswitch-flicks-during-outside-call_fast_quarter_half_one-second.*`,
40 s, no lost or corrupt polls. Tap on line 11 (10-button). Call answered 4.11 s.

| On hook (status `0042`) | Length | Control unit's reply |
|---|---|---|
| 7.511-7.561 s | 50 ms (2 polls) | none; line lamp stays 3 |
| 10.986-11.186 s | 200 ms | `83=2` at 11.186 s, then `83=3` at 11.311 s after the set is off hook again |
| 15.986-16.436 s | 450 ms | `83=2` at 16.211 s (225 ms after going on hook); `83=3` at 16.586 s |
| 18.736-20.736 s | 2.0 s | `83=2` at 18.936 s (200 ms); `83=3` at 20.886 s |
| 22.286 s to end | - | `83=2` at 22.486 s (200 ms) |

- Chris: "quick the music still played, then anything longer switched it fully away".
- Result: an on-hook report lasting 50 ms is ignored; one lasting 200 ms ends the
  call. The lamp word follows 200-225 ms after the hook report in every case, so the
  threshold lies above 50 ms and at or below 200 ms. [M] Whether those 200 ms are a
  debounce timer or ordinary processing delay is not separated. [?]
- After each drop the set, off hook again, is put back on Line A (`83=3`) 125-150 ms
  after the off-hook report: a fresh seizure.

## 2026-12-06 18:26 capture: conference by adding a free line, conference on hold (T9, first part)

`captures/2026-12-06_182657_line11-10button-on-tap_conference-add-free-line-b-dial-101_hold-conference_retrieve-line-a.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button). Call on Line A answered
4.42 s (`83=3`).

- 9.57 s Conference (`6a`): no control word.
- 11.32 s Line B (`78`): `85=2`, then `85=3`; Line A stays 3. Both lamps now at 3.
  Chris: dial tone and music together.
- 17.5-19.5 s digits `1 # 0 1` (`48 5b 53 48`), then 22.1-23.1 s `1 0 1`: no control
  word for any digit. Chris: tones and music together.
- 27.87 s Hold (`63`), handset left off hook: `83=7`, `85=7`, `83=3`, `85=3`, `83=1`
  within 175 ms; 2.0 s later `85=8`, `83=8`. Chris: "holding held both".
- 33.82 s Line A (`68`): `85=1`, `83=1`, `83=3`, `85=3`. Chris: pressing just A
  "brought back the whole conference".
- 36.6 s Line B pressed while in the conference: nothing.
- 37.87 s Hold again: the same five words, then `85=8`, `83=8` after 1.15 s (2.0 s the
  first time; the delay is not constant). 40.0 s Line A: same four words back.
- 42.9 s hang up: `83=1`, `83=0`, `85=1`, `83=2`, `85=0`.
- Not done as written: the handset was not hung up during the hold, so "hold, hang
  up, come back" for a conference is still uncaptured.

## 2026-12-06 18:29 capture: Drop of a conference leg; conference held, handset hung up (T9, second part)

`captures/2026-12-06_182924_line11-10button-on-tap_conference-line-b_drop-line-b_conference-again-101_hold_hang-up_lift_line-a.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button). Chris gave no step-by-step
account ("it did what we expected"); the readings below are from the capture alone.

- 4.88 s answered on Line A (`83=3`). 10.2 s Conference: nothing. 11.73 s Line B:
  `85=2`, `85=3`.
- 15.36 s Drop (`6b`): nothing. 16.61 s Line B: `85=1`, `85=0`. The undialled leg is
  released; Line A stays 3.
- 19.8 s Conference, 20.63 s Line B: `85=2`, `85=3`. 22.6-24.0 s `1 0 1`.
- 26.23 s Hold: `83=7`, `85=7`, `83=3`, `85=3`, `83=1`; 0.85 s later `85=8`, `83=8`.
  (Gap 2.0 and 1.15 s at 18:26: three different values.)
- 28.63 s hang up: `87=2`. The selection moves to Line C, the first idle line; A and B
  stay at 8.
- 33.21 s handset lifted: `87=3` (on Line C, which has nothing plugged into its jack).
- 35.06 s `85=0` with no key pressed: Line B's held leg released by itself, 11 s after
  `101` was dialled. Reading: the test number ended its call and Automatic Hold
  Release cleared that leg of the held conference. [I]
- 36.33 s Line A: `87=2`, `87=0`, `83=1`, `83=3`. Line A alone comes back.
- 43.9 s hang up (`83=2`); a 100 ms lift at 44.5 s gave `83=3` then `83=2`.
- Chris afterwards, shown this reading: "yup you got it, no noise" (silence on Line C
  at the lift) "and then it finished yeah".

## 2026-12-06 18:33 capture: outside call held for 190 s, hold reminders counted (T10)

`captures/2026-12-06_183326_line11-10button-on-tap_hold-outside-call-200s_count-hold-reminders.*`,
200 s, no lost or corrupt polls (one stray burst at 45.18 s decoded as a status word
in the control slot; 8001 polls against 8000 bursts; not looked into [?]). Tap on line
11 (10-button).

- 6.09 s answered. 7.586 s Hold (`63`): `83=7,3,1,8`. 9.761 s hang up: `85=2`.
- Alert `96` at 69.633, 132.480 and 195.277 s. Nothing else was sent in between.
- First reminder: 62.05 s after the Hold press, 59.87 s after the hang-up. Gaps
  between reminders: 62.85 s and 62.80 s. [M]
- Compare run 4 of T11 (17:47): `96` came 59.83 s after that hang-up (61.1 s after the
  Transfer press). Two cases agree on "about 59.85 s after the hang-up" better than
  on a time from the key press; two points only. [I]
- Chris, during the run: no reminder at first, then "just got one ... a single little
  ring, maybe 1nce a minute".
- So the reminder repeats, every 62.8 s, not every 60 s.

## 2026-12-06 18:51 capture: Automatic Line Selection with no lines (T13)

`captures/2026-12-06_185139_line11-10button-on-tap_automatic-line-selection-none_lift_incoming-call-lift_restore-A-B-C-D.*`,
70 s, no lost or corrupt polls. Tap on line 11 (10-button). T/P was already at P when
the recording began.

- 3.0-3.9 s `* *` (`4b 4b`), no line button. 5.89 s centre: lamps restored with
  `83=2`, `81=0`: the idle red marker is still on Line A.
- 9.84 s P again, 12.5-13.6 s `* *`, 14.04 s centre: `83=2`, `81=0` again. The handset
  was not lifted here (step 4 of the plan was skipped).
- 28.07 s outside call (`83=6`, alert `8F`). 29.69 s handset lifted, no button:
  `83=3`. Chris: "got music without having to press a line button". A ringing line is
  answered by lifting even with no lines in the selection. [M]
- 33.89 s hang up: `83=2`, then `83=0`, `81=2`. Idle state is now "Intercom
  selected": red on the Intercom lamp, no line lamp at 2. [M] The new setting showed
  on the lamps only after that call ended, not when program mode was left.
- 40.77 s P, `* *`, Line A, B, C, D (`68 78 79 7a`), 47.72 s centre: `81=0`, `83=2`.
  Order restored to A B C D.
- Not captured: lifting the handset while idle in the `81=2` state.

## 2026-12-06 18:55 capture: outward-restricted station tries to dial out (T6, first part)

`captures/2026-12-06_185503_line11-10button-on-tap_outward-restricted_lift_line-a_dial-101_then-incoming-call.*`,
45 s, no lost or corrupt polls. Tap on line 11 (10-button). Station 11 set to "no
outside calls" at line 10 beforehand (Chris: "set"; not captured).

- 0.82 s handset lifted: `83=3`, exactly as on an unrestricted set.
- 7.19 s Line A (`68`): nothing. `1 0 1` three times (8.2-14.4 s): nothing. Chris:
  "wasn't able to dial on line A at all".
- 15.07 s hang up (`83=2`); a 775 ms lift at 15.8 s (`83=3`, `83=2`).
- 23.09 s outside call (`83=6`, alert `8F`), 26.52 s answered (`83=3`); Chris: "I got
  the music on 11". 36.77 s hung up.
- 37.39 s lifted again (`83=3`), digits `1 2 3 4 5`: nothing. 41.32 s Intercom (`69`):
  `83=2`, `83=0`, `81=1`, `81=3`; `1 0` dialled; 44.39 s hang up. Intercom still works.
- Result: the restriction produces **no control word at all**: no refusal alert, no
  lamp change. On the data pair a restricted set is indistinguishable from an
  unrestricted one; the block is entirely on the line or audio side. [M] What the
  handset carried on Line A (dial tone, silence, something else) not yet reported.
  Chris, asked: "I heard dialtone, but then I wasn't able to dial, like the buttons
  simply did nothing (no DTMF)". So the line is seized and connected; the control
  unit just does not generate the tones. [M: Chris]

## 2026-12-06 18:57 capture: toll-restricted station dials `101` and `0` (T6, second part)

`captures/2026-12-06_185757_line11-10button-on-tap_toll-restricted_lift_dial-101_hang-up_lift_dial-0.*`,
35 s, no lost or corrupt polls. Tap on line 11 (10-button). Station 11 set to toll
restricted at line 10 beforehand (Chris: "SET"; not captured).

- 4.53 s lifted (`83=3`). `1` at 7.75 s, `0` at 9.60 s, `1` at 10.05 s: no control
  word. 11.30 s hang up. 12.65 s lifted, `0` at 13.58 s: no control word. 17.90 s
  hang up.
- Chris: "dialtone, but not able to dial 1, 01, 0 ... no DTMF".
- As with outward restriction, nothing on the data pair marks the refusal. [M]
- What the manuals say about how a toll call is recognised [D]: the control unit's
  Toll Prefix / Area Code switch "sets the system to expect a prefix '1' or '0' before
  the area code on long-distance calls, or just the area code alone" (Service Manual,
  control unit description; Administration Manual p. 16 and item 4 of the switch
  list). Blocking of a first digit 1 and a first digit 0 fits the Toll Prefix
  position. The position of the switch on this 410 has not been read off. [?]
- Missing control: no digit 2-9 was tried as a first digit, so this capture does not
  yet show that toll restriction lets a local number through, i.e. that it differs
  from outward restriction.

## 2026-12-06 18:59 capture: toll restriction control: first digit 5 against first digit 1

`captures/2026-12-06_185941_line11-10button-on-tap_toll-restricted_control_lift_dial-5_hang-up_lift_dial-1.*`,
20 s, no lost or corrupt polls. Tap on line 11 (10-button), still toll restricted.
Done on the speaker (Speakerphone button `4c`: `18=4`, `8E=1`, `83=3`), not the handset.

- 2.29 s Speaker on. `5` (`51`) at 4.34 s: no control word. 6.94 s Speaker off.
- 8.59 s Speaker on. `1` (`48`) at 9.69 s: no control word. 10.99 s Speaker off.
- Chris: "no beep for 1, yes beep for 5 (DTMF beep I mean)".
- Result: toll restriction lets a first digit 5 out and withholds a first digit 1 (and
  0, 18:57). It is selective, so it differs from outward restriction, and the rule
  matches the Toll Prefix position of the switch. The two cases are identical on the
  data pair: the decision never reaches the set. [M: key codes from the capture, tones
  from Chris]
- Switch position and label on the control unit: asked, not yet reported.
- Bench state: station 11 set back to unrestricted by Chris at about 19:02 (his "go"; not captured).

## 2026-12-06 19:02 capture: set plugged in with T/P at P, then with T/P at T (T18)

`captures/2026-12-06_190225_line11-10button-on-tap_plug-in-with-tp-at-P_centre_unplug_plug-in-with-tp-at-T_centre.*`,
40 s; the plug transients decode as a few junk bursts (1607 polls, 1604 bursts kept).
Tap on line 11 (10-button). The set was already unplugged about 0.2 s into the
recording. Chris: "everything was as expected, just worked" (no per-step report).

- Unplugged (0.2 s and again 15.10 s): twelve polls with bit 15 set (`89c0`/`99c0`
  the first time: the flag rides on whatever word was due; `8100`/`9100` the second),
  a few last scan words, `19=0`, `18=5`, then fillers only. As already known.
- Plugged in at P: first reply 7.003 s, status `0442`. From 7.10 s: `19=0`, `18=5`,
  `80=0`, `90=0`, `A0=0`, then straight into the program-mode picture: `81=1`,
  `83=6`, `85=6`, `84=0`, `82=0`, `89=6`, `87=6`, `00=0`, alert `83` at 7.65 s, then
  the full scan. So a set that attaches in P gets the normal attach sequence followed
  at once by program mode, reminder ring included. [M]
- 12.80 s centre: `83=2`, line lamps 0, `81=0` (normal exit from program mode).
- Plugged in at T: first reply 18.578 s, status `0842`. For the 5.8 s the switch
  stayed at T the control unit sent **only fillers** (120 x `0100`, 120 x `1100`): no
  attach sequence, no lamp word. [M] The lamp and ring test therefore runs inside the
  set even on a set the control unit has not initialised.
- 24.38 s centre (`0042`): 50 ms later `80=0`, `90=0`, `A0=0`, the lamps, `00=0`,
  `18=5`, `19=0`, then the scan. The attach sequence is held back until the set leaves
  T. [M]

## 2026-12-06 19:05 capture: Line B removed from station 11; its button; a Line B call transferred in, held, retrieved with `#*` (T2, T17)

`captures/2026-12-06_190557_line11-10button-on-tap_line-b-removed-from-11_press-line-b_call-on-b-transferred-from-10_hold_hash-star.*`,
70 s, no lost or corrupt polls. Tap on line 11 (10-button). Line B taken off station
11 in administration beforehand (Chris: "set"; not captured). Call to 142 at
19:06:14.9.

- Idle at the start: `87=2`. The red marker is on **Line C**, not Line A, although
  Line A is idle and still assigned (it works below). Not explained; the selection
  order was A B C D at 18:51. [?]
- 2.82 s lifted: `87=3`. Line B (`78`) at 4.47 and 4.99 s: **no control word**.
  Chris: "it chirps but can't select B". No alert word went with the chirp, so where
  the chirp comes from is open. [?]
- 5.64 s Line A: `87=2,0`, `83=1,3`. 6.49 s Line B: nothing. 7.47 s Line C: `83=2,0`,
  `87=1,3`. 7.89 s Line B: nothing. 9.72 s hang up: `87=2`.
- Line B rings (about 17 s) and is answered at line 10: nothing for the ringing
  (Chris: "no ringing or lights"); `8A=1` at 29.09 s when line 10 goes off hook.
  Address 85 is never written with anything but 0 in the whole capture.
- 31.87 s `87=0`, 32.57 s alert `97` once: the transfer arrives as a transfer ring
  with the idle marker removed and **no lamp lit anywhere**. No announce sequence
  (no `93`, no `18=1`), although Voice Announcement Disable is off at 11.
  CORRECTION 19:20: my steps had line 10 press Transfer and dial `11` with no
  Intercom press, which is a plain transfer (User's Guide p. 6), so no announce
  sequence was to be expected. Nothing unexplained here.
- 36.57 s line 11 lifts: no control word. 44.07 s Hold (`63`): no control word.
  45.82 s hang up: `87=2`.
- 48.54 s lifted: `87=3`. 51.29 s Line A: `83=1,3`. 55.17 s `#` (`5b`), 56.14 s `*`
  (`4b`): `83=2`, `83=0` on the `*`. Chris: "# * brought it back". The retrieved call
  again has no lamp. 60.07 s hang up: `87=2`.
- Result: a call on a line the set has no button for is invisible on the lamps for
  its whole life: ring, talk, hold, retrieve. The only words are the alert and the
  moving of the red marker off and back onto the idle line. [M]
- Chris, asked: the chirp is "the chirp you get from pressing any button, handset
  thing": the set's own key-press sound, not an alert from the control unit. And: "it's
  default to C right now probably from our programming somehow. It did select C when I
  lifted handset." So the marker on Line C is real; its cause is still open. [?]
- Bench state: Line B given back to station 11 by Chris at about 19:15 (his "set"; not captured).

## 2026-12-06 19:17 capture: Line B back on station 11; plain transfer, then a proper announced transfer, both from line 10

`captures/2026-12-06_191715_line11-10button-on-tap_line-b-restored_call-on-b_announced-transfer-from-10_control.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button). Call to 142 at 19:17:26.1.
My written steps were wrong again (no Intercom press); Chris corrected the procedure
himself during the run: "It won't let me stay on the line unless I press transfer and
then intercom", "transfer just dumps it".

- Idle: `83=2`. The red marker is back on Line A (it was on Line C at 19:05, while
  Line B was removed). 8.25 s call on Line B: `85=4`, `83=0`, `85=6`, alert `8F`.
- 10.18 s line 10 answers: `86=1`, `85=3,1`, `83=2`.
- First attempt, Transfer + `11` (plain): 14.45 s `85=5`; 15.65 s `85=4`, `83=0`,
  `85=6`; alert `97` at 16.28 and 21.40 s. 23.9-25.2 s line 10 takes the call back
  (`85=3,1`, `83=2`).
- Second attempt, Transfer, Intercom, `11` (User's Guide p. 6): 28.15 s `85=5`;
  36.45 s `18=1`, `81=4`, `8E=1`, `86=8`, `83=0`, `81=6`, `85=4`, `81=4`, alert `93`
  at 36.80 s; `85=6` at 37.98 s. 41.03 s line 10 hangs up: `18=5`, `86=0`, `81=0`,
  `8E=0`; alert `97` at 41.93 and 47.05 s. 49.30 s line 11 answers (`85=3`).
- So with the right keys the announce sequence is exactly that of 16:01/16:10. The
  missing announce at 19:05 and the whole of "T5" at 18:15 were my wrong steps.
- Open: line 10's busy lamp on this set is **86** here and was 86 at 16:01-16:28, but
  it was **8A** in the captures from 17:08 to 19:05. I do not know what moved it
  there and back; the marker on Line C at 19:05 is similarly unexplained. [?]

## 2026-12-06 19:20 capture: announced transfer (Transfer, Intercom, 11) to a set with Voice Announcement Disable (T5, done properly)

`captures/2026-12-06_192057_line11-10button-on-tap_voice-announce-disabled_transfer-intercom-11-from-10_proper-announced-transfer.*`,
50 s, no lost or corrupt polls. Tap on line 11 (10-button), Voice Announcement Disable
on (Chris: "set"). Procedure from the User's Guide p. 6. Call to 141 at 19:21:03.8.

- 3.22 s call (`83=6`, `8F`). 8.17 s line 10 answers: `86=1`, `83=3,1`, `87=2`. The
  red marker goes to **Line C**, skipping Line B (at 18:15 it went to Line B). [?]
- 10.30 s Transfer at line 10: `83=5`.
- 12.49 s (Intercom + `11` done): `81=4`, `87=0`, `81=6`, `83=4`, `81=4`, `83=6`;
  alert `97` at 13.32, 18.49, 23.67, 28.79 s. No `93`, no `18=1`, no `8E`, no rapid
  flash on the Auto Dial lamp. [M]
- Chris at line 10: "I hear beep beeep, basically intercom ringing".
- 30.19 s line 10 hangs up: `86=0`, `81=0`; Line A stays 6. 31.77 s line 11 answers
  (`83=3`), 34.6 s hangs up.
- Result, against the 19:17 control (same keys, announce allowed): with Voice
  Announcement Disable the announce attempt becomes transfer rings at once, plus the
  Intercom lamp at 4 for as long as the sender stays on. The User's Guide wording
  ("as transfer rings") holds. [M]
- 47.0-49.5 s line 10 makes an ordinary intercom call to 11: `81=4,6`, alert `0E`.
- Bench state: Voice Announcement Disable is ON at station 11.

## 2026-12-06 19:25 todo from Chris: record the tones on the audio pairs

During T5 Chris heard "beep beeep, basically intercom ringing" in line 10's handset and
said: "we should probably record and isolate those on the other pins, one day, for our
project". Added to `SCENARIOS.md` under "Not captured yet": one audio capture per
call-progress tone on pins 4-5 (and 7-8 for the announce beep), with frequency, level
and cadence, because the mini Merlin has to generate all of them.

Also open from 19:20: with Line A busy the red marker on line 11 now moves to Line C
where it moved to Line B at 18:15. Line B was removed from station 11 and given back
in between. Guess, untested: removing a line drops it from the station's Automatic
Line Selection list and giving it back does not re-add it. [?]

## 2026-12-06 19:23 capture: line selection after Line B was removed and restored; reprogrammed

`captures/2026-12-06_192356_line11-10button-on-tap_announce-back-on_10-holds-line-a_marker-check_reprogram-selection-A-B-C-D_marker-check.*`,
60 s, no lost or corrupt polls. Tap on line 11 (10-button).

- 2.98 s P, 6.38 s Intercom (`69`): `81=1` (voice announce allowed again), 13.83 s
  centre.
- 18.16 s line 10 takes Line A: `86=1`, `83=3,1`, `87=2`. 25.31 s line 11 lifts:
  `87=3`. Chris: "step 3 - C". So with A busy the set got Line C, skipping the idle
  Line B: Line B was missing from the selection list after being removed and given
  back in administration. [M]
- 34.71 s P, `* *` (36.9-38.0 s), Line A (39.78 s), Line B **three times** (40.41,
  40.76, 41.41 s): no control word for any. Then Line C (41.98 s): `87=D`; Line D
  (42.46 s): `89=D`. Those two presses were taken as ring-option presses, not as
  selection entries: Lines C and D went to Delayed Ring. Why the entry mode had ended
  by then is open (the repeated Line B press is the obvious suspect). [?]
- 43.9 s centre (through T for 175 ms), 44.86 s P again; lamps come back with
  `87=D`, `89=D`. `* *` (48.4-49.1 s), A, B, C, D once each (50.06-52.68 s): no
  control words. 53.53 s centre.
- 55.18 s Line B pressed on hook: `83=0`, `85=2` (marker moved by the key press);
  several more presses, no further change. The recording ended at 60 s, before the
  second check with line 10 on Line A.
- Chris: "7 - B": after the reprogramming, with A busy, line 11 gets Line B. Not in
  the capture.
- Lines C and D were left on Delayed Ring by this; put back at 19:27:
  `captures/2026-12-06_192704_line11-10button-on-tap_program-lines-c-and-d-back-to-ring.*`
  (25 s): in P, Line D twice `89=D -> 4 -> 6`, Line C twice `87=D -> 4 -> 6`; all four
  line lamps at 6 before the switch went back to centre at 7.9 s. Confirms the cycle
  Ring (6) -> Delayed (D) -> No Ring (4) -> Ring. [M]


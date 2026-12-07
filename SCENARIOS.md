# SCENARIOS.md: the acceptance list for the emulators

Purpose (Chris, 2026-12-06): "a full enumeration of the features via scenario/use case
... so that we're able to know if we faithfully re-create the merlin base". Each row is
one thing a user does and what a real Merlin 410 with Feature Package 2 then sends to a
set. A control-unit emulator passes a row when a real set shows and sounds the same; a set
emulator passes when a real 410 behaves the same toward it.

This file is the checklist, one line per case. The rules behind the rows are in
`BEHAVIOUR.md`; the full word-by-word sequence, timings and caveats of each row are in the
section of `BEHAVIOUR-SEQUENCES.md` that the row names. If a row and the capture disagree,
the capture wins: fix the row.

## How to read a row

Every table has the same six columns:

| Column | Content |
|---|---|
| Id | Stable identifier. Rows that existed before 2026-12-07 keep their id; new rows continue the numbering of their section. Old notes that cite "C4" or "E3" still resolve. |
| What the user does | The stimulus, and in brackets the set whose data pair shows the result: [att] the attendant set on line 10, [sta] an ordinary station, [any] the same from either, or a role such as [target]. |
| Expected | Control words in the order seen, then what is seen and heard. `83=3` = lamp address 83 gets value 3; `alert NN` = the word 0x00NN, always preceded by 0x0000; `18=n` = audio control. "Nothing" = no control word beyond the idle lamp scan. |
| Evidence | Capture timestamp ids; `captures/INDEX.md` resolves them to files. |
| Section | The section of `BEHAVIOUR-SEQUENCES.md` with the full sequence. The chapter of the same letter in `BEHAVIOUR.md` (part 3) gives the rule; 0.x sections belong to its rules R1 to R11. |
| Status | M = measured in two or more captures; M1 = measured once; "+ear" = part of the row rests on what Chris saw or heard; I = inferred; "no capture" = known from Chris or a manual only. |

Legend, by pointer (one copy of each table exists, in `PROTOCOL.md`):

- Lamp values (0 off, 1 green, 2 red, 3 both, 4 green slow flash, 5 green wink, 6 red +
  green slow flash, 8 green rapid flash, D red slow flash, F red/green alternating; 7 and
  A are transition values, A also a state of its own in C28): lamp value table.
- Lamp addresses in the examples: 83 / 85 / 87 / 89 = Lines A to D, 81 and 82 = the two
  Intercom buttons, 8E = Speakerphone lamp, 8F = Message lamp, A1 = Administer, 93 = the
  attendant's own busy lamp, 94 / 95 / 96 = the attendant's Auto Dial 11 / 12 / 13 lamps;
  "caller lamp" = the Auto Dial lamp for the other station, whatever button it is on.
- Alert codes and what they sound like: alert code table in `PROTOCOL.md`, sounds in
  `SOUNDS.md`. Ring-type alerts are written here with the factory ring choice (8F, 97,
  83); with another choice the top three bits differ (B28, C30, F4).
- Timing an emulator should match: `BEHAVIOUR.md` rules R1 (reply timing) and R10
  (timers).

## A. Link and start-up

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| A1 | Plugs a set in [any] | Within 50 ms of the first reply: `80=0`, `90=0`, `A0=0`, 0x0000, the selected-line lamp, `18=5`, `19=0`; then the full 39-word lamp scan, repeated | `2026-12-05_133529`, `2026-12-05_134154`, `2026-12-05_222201`, `2026-12-05_223640`, `2026-12-06_190225` | A.2 | M |
| A2 | Unplugs a set [any] | Not-answered flag (bit 15) on the next twelve words (ten in one capture, two polls lost); then `19=0`, `18=5`, fillers only | `2026-12-06_190225`, `2026-12-05_134154` | A.3 | M |
| A3 | Switches the control unit on, no set answering | 0x0000, 0.65 s pause, 0x1000, twelve 0x9000, fillers; `19=0`, `18=5` once about 5 s later; no lamp scan | `2026-12-05_133529`, `2026-12-05_222201` | A.1 | M |
| A4 | Nothing (idle) [any] | Lamp scan; selected-line lamp = 2; `18=5` | every capture | A.4 | M |
| A5 | Holds T/P at T [any] | Nothing sent; status bit 11 while held. All lamps flash and the set rings continuously (the set's own test) | `2026-12-05_133529`, `2026-12-05_134154`, `2026-12-06_190225` | A.5 | M +ear |
| A6 | Switches the control unit on with a set attached | 0x0000, 0.67 s pause, 0x1000, fillers, no 0x9000; first lamp words 6.5 to 6.8 s after power-on (the log says about 3 s for one capture) | `2026-12-05_002832`, `2026-12-06_204241`, `2026-12-06_204825` | A.1 | M, timing open |
| A7 | Plugs a set in with T/P at P [sta] | A1, followed at once by the program-mode picture and alert 83 | `2026-12-06_190225` | A.2 | M1 |
| A8 | Plugs a set in with T/P at T [sta] | Fillers only while the switch is at T; A1 starts 50 ms after it leaves T | `2026-12-06_190225` | A.2 | M1 |

## B. Outside lines

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| B1 | Presses another line button, on hook [any] | Old line lamp 0, new line lamp 2, 50 ms after the key | `2026-12-04_235323` | B.1 | M |
| B2 | Lifts the handset on the selected line [att] | `93=1`, line lamp 2 -> 3; hanging up reverses both | `2026-12-04_235829`, `2026-12-06_022000` | B.2 | M |
| B3 | Lifts the handset on the selected line [sta] | Line lamp 2 -> 3 only (no own busy lamp) | `2026-12-05_222201`, `2026-12-06_155053` | B.2 | M |
| B4 | Dials digits on an outside line [any] | Nothing. The set sends key codes; the user hears the line's dial tone and the DTMF the control unit makes | `2026-12-06_022000` | B.3 | M +ear |
| B5 | Presses Speaker on hook; presses it again [any] | `18=4`, `8E=1`, line lamp 2 -> 3 ([att] also `93=1`); second press reverses | `2026-12-04_235829`, `2026-12-05_133529`, `2026-12-06_185941` | B.4 | M |
| B6 | Outside call arrives on a Ring line [any] | Line lamp 2 -> 6; alert 8F every 5.125 s, the first on the next 1.025 s tick, from 25 ms before to 1.000 s after the lamp word | `2026-12-05_232746`, `2026-12-05_233244`, `2026-12-06_143850` | B.5 | M |
| B7 | Answers it by lifting [any] | Line lamp 6 -> 3; the alerts stop | `2026-12-05_232746` | B.5 | M |
| B8 | Outside call arrives on a Delayed Ring line [sta] | Lamp 6 for one poll, then 4, marker to the next line; 8.9 s later lamp 6 again, alert 8F from 9.6 s after arrival | `2026-12-05_234746` | B.6 | M1 |
| B9 | Outside call arrives on a No Ring line [sta] | Lamp 6 for one poll, then 4, marker moves; no alert; lamp 0 and marker back when the caller gives up | `2026-12-05_234909` | B.6 | M1 |
| B10 | Switches Do Not Disturb on; an outside call arrives [sta] | Do Not Disturb button lamp = 1; the call is handled as B9. (Intercom calls and transfers to such a set: D21, C21) | `2026-12-06_001108` | B.6 | M1 |
| B11 | Hangs up on a live call [any] | Line lamp 3 -> 2, 200 to 225 ms after the on-hook report | `2026-12-05_232746`, `2026-12-06_010019`, `2026-12-06_182348` | B.2, J | M |
| B12 | Another station takes this set's selected line [sta] | Its Auto Dial lamp = 1; line lamp 2 -> 3 -> 1; next line lamp = 2; reversed when the line is freed | `2026-12-06_153709`, `2026-12-05_222201` | B.7 | M |
| B13 | A second outside call arrives while off hook (call waiting) [any] | New line lamp = 4; alert 8B once, 0.125 to 0.6 s later; nothing more while off hook | `2026-12-06_005158`, `2026-12-06_005634`, `2026-12-06_224935` | B.9 | M |
| B14 | Presses another line button during a call, without Hold [any] | Current line lamp 3 -> 2 -> 0 (released); the other line 1 -> 3 | `2026-12-06_005158`, `2026-12-06_190557` | B.8 | M |
| B15 | Presses a busy line's button, on hook (Line Request) [sta] | Lamp 1 -> 3; when the line frees: alert 96 once, lamp 2 | `2026-12-06_000351` | B.10 | M1 +ear |
| B16 | Button-free set: lifts and hangs up [sta] | Nothing | `2026-12-06_153237` | B.14 | M1 |
| B17 | Button-free set (`*31`): an outside call arrives; answers it [sta] | Alert 8F only; nothing on answering. Line lamps stay dark | `2026-12-06_153237` | B.14 | M1 |
| B18 | Presses Speaker during a handset call; hangs the handset up; lifts it again [sta] | `18=4`, `8E=1` (both play); on hang-up `18=5` then `18=4`, the call stays on the speaker; on lifting `18=5`, `8E=0` with no key | `2026-12-06_181731` | B.4 | M1 +ear |
| B19 | A call arrives on a line that is not the selected one; a second line rings while one already rings [sta] | Non-selected line: that lamp 4, old marker lamp 0, that lamp 6. Second ringing line: lamp 4, no extra alert; it becomes 6 when the first is answered elsewhere | `2026-12-06_191715`, `2026-12-06_194818` | B.5 | M1 |
| B20 | Lifts the handset while every line is busy elsewhere [sta] | No lamp at 2 beforehand; no control word on the lift or the hang-up; silence. A held line can still be taken by its button (5 -> 1 -> 3) | `2026-12-06_200005` | B.12 | M1 +ear |
| B21 | Seizes, dials on and holds a line with nothing plugged into its jack [any] | Same words as a live line (lamp 3; 5 elsewhere when held); silence in place of dial tone, DTMF still heard | `2026-12-06_182924`, `2026-12-06_200005`, `2026-12-06_220146` | B.11 | M |
| B22 | Presses the button of a line removed from this station; that line rings [sta] | Nothing for the key; that lamp is never written; nothing for the ringing | `2026-12-06_190557` | B.13 | M1 |
| B23 | Receives a transfer on a line it has no button for; answers, holds, retrieves with `#*` [sta] | Marker lamp 0, alert 97, no lamp lit anywhere; nothing for lift or Hold; marker back on hang-up; `#*` retrieves (the seized line is released on the `*`) | `2026-12-06_190557` | B.13 | M1 +ear |
| B24 | Presses Recall during an outside call, alone and with a second set bridged [any] | Nothing: line lamp stays 3 (or F), `18` stays 5. The flash goes to the line only | `2026-12-06_181937`, `2026-12-06_212132` | B.15 | M |
| B25 | Empties the line selection list (`**`, no line); lifts; dials a station; a line rings [sta] | Idle `83=0`, `81=2`; lift `81=3`; digits place an intercom call with no Intercom press; a ringing line is still answered by lifting | `2026-12-06_185139`, `2026-12-06_202901` | B.16 | M +ear |
| B26 | Presses Intercom while off hook on a live line [any] | Line lamp 3 -> 2 -> 0 (released, no hold), `81=1` then 3 | `2026-12-06_022902`, `2026-12-06_140832` | B.8 | M |
| B27 | Answers a ringing call with the Speaker key [any] | `18=4`, `8E=1`, line lamp 6 -> 3 | `2026-12-06_143850`, `2026-12-06_173954` | B.4 | M |
| B28 | Outside call arrives at a station whose personalized ring is 1 [att] | As B6 with alert 2F in place of 8F | `2026-12-06_233356`, `2026-12-06_234457` | B.5, 0.5 | M |

## C. Hold, transfer, conference, bridging, pickup

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| C1 | Presses Hold on a live call [holder] | Line lamp 3 -> 7 -> 3 -> 1 -> 8 inside 100 ms; on hang-up the marker moves to the next line | `2026-12-05_222909`, `2026-12-05_232746` | C.1 | M |
| C2 | Another station holds a call [other] | That line's lamp = 5 | `2026-12-05_222201`, `2026-12-05_222909` | C.2 | M +ear |
| C3 | Retrieves a held call by its line button [holder] | Line lamp 8 -> 1 -> 3; others see 1 | `2026-12-05_222909`, `2026-12-05_232746` | C.2 | M |
| C4 | Leaves a call on hold, handset down [holder] | Alert 96, first 60.1 to 62.6 s after Hold (three captures), then every 62.8 s for as long as it is held; no lamp change. Off-hook form: C18 | `2026-12-05_235934`, `2026-12-06_183326`, `2026-12-06_225745` | C.3 | M +ear |
| C5 | Presses Transfer on a live call, dials a station, hangs up [sender] | Line lamp 3 -> 7 -> 5 -> 8; nothing for the digits; lamp stays 8 while the target rings | `2026-12-05_233244`, `2026-12-06_003027` | C.5 | M |
| C6 | A transfer arrives [target] | Line lamp 1 -> 5 (at Transfer), then 4, 6; alert 97 every 5.125 s | `2026-12-06_153912`, `2026-12-06_002638` | C.5 | M |
| C7 | Answers a transfer [target] | Line lamp 6 -> 3 | `2026-12-06_153912` | C.5 | M |
| C8 | Transfer is not answered: it returns [sender] | Lamp stays 8 until the return; then 4, 6 and alert 97 every 5.125 s; the target keeps getting 97. Return time depends on the Transfer Return count: C19 | `2026-12-06_003027`, `2026-12-06_173551` | C.6 | M |
| C9 | An announced transfer arrives (sender: Transfer, Intercom, station) [target] | Line lamp 1 -> 5; then `18=1`, `81=4`, `8E=1`, caller lamp 8, line lamp 4 then 6, alert 93 once; on the sender's hang-up `18=5`, caller lamp 0, `81=0`, `8E=0`, alert 97 | `2026-12-06_160151`, `2026-12-06_161045`, `2026-12-06_191715`, `2026-12-06_230454` | C.7 | M +ear |
| C10 | Presses Conference, then a held line [any] | Nothing for Conference; held line lamp 8 -> A -> 3 (both lines show 3) | `2026-12-06_005634` | C.11 | M1 +ear |
| C11 | Presses Drop, then a line button [any] | Nothing for Drop. A leg of a conference: 3 -> 1 -> 0. The only or last line: 3 -> 2 -> 0 | `2026-12-06_005634`, `2026-12-06_182924` | C.13 | M |
| C12 | Presses Transfer, Conference or Drop while idle [any] | Nothing | `2026-12-06_010530` | C.10 | M1 |
| C13 | Another station joins this set's call [any] | Line lamp 3 -> 6 -> F; F -> 6 -> 3 when it leaves | `2026-12-06_010019`, `2026-12-06_212132` | C.14 | M +ear |
| C14 | Privacy on; another station tries to join [any] | Privacy lamp `8A=1`; the attempt changes nothing here; the other station hears silence | `2026-12-06_010019` | C.14 | M1 +ear |
| C15 | Call Pickup: Intercom, `#3` + station (or a `*85` button + station) [picker] | Intercom on hook: ringing line lamp 6 -> 4, `81=2` (3 off hook); after the last digit `81=3,2,0`, line lamp 4 -> 1 -> 3 | `2026-12-06_023042`, `2026-12-06_162823` | C.15 | M |
| C16 | Call Pickup with nothing ringing [picker] | `81=3,2,0` about 4.2 s after the last digit; the set is left on no line | `2026-12-06_022902` | C.15 | M1 |
| C17 | The far end hangs up while its call is on hold (Automatic Hold Release) [holder] | Line lamp 8 -> 0, marker back on that line, no alert | `2026-12-06_180552` | C.4 | M1 +ear |
| C18 | Leaves a call on hold without hanging up [holder, off hook] | Alert 92 (subdued) in place of 96; 58.8 s after Hold in the capture | `2026-12-06_224935` | C.3 | M1 +ear |
| C19 | Transfer Return count set to 1, 3, 5; transfer left unanswered [sender] | Return (as C8) 0.65 s, 12.7 to 18.4 s, 21.95 s after the last dialled digit; rings heard at the target = the count | `2026-12-06_173829`, `2026-12-06_173551`, `2026-12-06_172359`, `2026-12-06_173954` | C.6 | M +ear |
| C20 | Transfer Return off (`*20`); transfer left unanswered [sender] | No return; alert 96 once about 61 s after Transfer; the line button takes the call back (lamp 1 -> 3); the target rings on | `2026-12-06_174738` | C.6 | M1 +ear |
| C21 | Transfers to a station that has Do Not Disturb on [sender] | Lamp stays 8; delivered if Do Not Disturb goes off; otherwise returns as C8 after the same time | `2026-12-06_170827`, `2026-12-06_171555`, `2026-12-06_172359` | C.8 | M +ear |
| C22 | A plain transfer arrives at a set with Voice Announcement Disable [target] | As C6 | `2026-12-06_181526` | C.8 | M1 |
| C23 | An announced transfer arrives at a set with Voice Announcement Disable [target] | `81=4`, marker lamp 0, `81=6`, line lamp 4, `81=4`, line lamp 6; alert 97 at once and every 5.1 to 5.2 s; no 93, no `18=1`, no `8E`; 81 stays 4 while the sender is on | `2026-12-06_192057`, control `2026-12-06_191715` | C.8 | M1 +ear |
| C24 | Two transfers arrive one after the other [target] | The newer takes the marker (6), the older drops to 4; alert 97 restarts on each arrival; a lift answers the newer; afterwards the older becomes 6 and rings again | `2026-12-06_194818` | C.9 | M1 |
| C25 | A transfer returns to its sender while it rings here [target] | Nothing marks it; alert 97 goes on; both sets ring | `2026-12-06_002638`, `2026-12-06_194818` | C.6 | M +ear |
| C26 | Presses Conference, then a free line, and dials [any] | Nothing for Conference; that line lamp 2 then 3 (both lines at 3); digits silent | `2026-12-06_182657`, `2026-12-06_182924` | C.11 | M +ear |
| C27 | Presses Hold on a two-line conference; retrieves; or hangs up while holding [any] | `83=7`, `85=7`, `83=3`, `85=3`, `83=1`; then the lamp scan brings `85=8`, `83=8` (0.85 to 1.875 s after `83=1` in three presses). One line button brings both back. On hang-up both stay 8 | `2026-12-06_182657`, `2026-12-06_182924` | C.12 | M +ear |
| C28 | Presses a held line's button with the handset down, then lifts [holder] | Selected-line lamp 0, held line lamp A (stays A until the lift), then A -> 3 | `2026-12-06_211530`, `2026-12-07_000014` | C.2 | M, look of A unknown |
| C29 | Switches Privacy off while another station is waiting on the line [any] | That station is let in at once: line lamp 3 -> 6 -> F | `2026-12-06_010019` | C.14 | M1 |
| C30 | A transfer arrives at a station whose personalized ring is 1 [target] | As C6 with alert 37 in place of 97 | `2026-12-06_234331`, `2026-12-06_234457` | C.5, 0.5 | M |

## D. Intercom, paging, signalling, messages

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| D1 | Places an intercom call [caller] | Intercom pressed off hook: `81=1` then 3. Pressed on hook: `81=2`, then 3 on lifting. Nothing for the digits; beep, ringing, busy and error tones are audio (H9) | `2026-12-05_222201`, `2026-12-06_010530`, `2026-12-06_023042` | D.1 | M |
| D2 | A voice-announced intercom call arrives, set idle [called] | `18=1`, `81=4`, `8E=1`, caller lamp 8, selected-line lamp 0, `81=6`; no alert. End: `18=5`, caller lamp 0, `81=2` then 0, `8E=0`, line lamp 2 | `2026-12-06_153709`, `2026-12-05_004954` | D.2 | M |
| D3 | The same while the set is off hook on a line [called] | `18=1`, `81=4` (stays), `8E=1`, caller lamp 8; the line stays selected | `2026-12-06_000351` | D.2 | M1 +ear |
| D4 | Answers an announce by lifting the handset [called] | `18=5`, `81=3`, `8E=0`, caller lamp 8 -> 1 | `2026-12-06_001956`, `2026-12-06_195129` | D.2 | M |
| D5 | An intercom call arrives, Voice Announcement Disable on, set idle [called] | `81=4`, selected-line lamp 0, `81=6`; alert 0E every 5.125 s; no `18` change; caller lamp stays 1. Answer: `81=3` | `2026-12-05_233922`, `2026-12-06_224021` | D.3 | M +ear |
| D6 | Toggles Voice Announcement Disable (P, Intercom) [any] | `81` = 0 / 1 | `2026-12-05_233922`, `2026-12-06_192356`, `2026-12-06_204825` | F.4 | M |
| D7 | A group page arrives (Intercom + 70 to 79), set idle [called] | As D2 with `18=3`; no beep | `2026-12-06_153709`, `2026-12-06_195855` | D.5 | M +ear |
| D8 | Another station signals this set (its Auto Dial button, not on Intercom); set on hook [target] | Alert 05 for as long as the button is held, then 0x0000; the sender's Auto Dial lamp = 8 meanwhile | `2026-12-06_001956`, `2026-12-06_002434`, `2026-12-06_153709` | D.7 | M +ear |
| D9 | The same while this set is off hook [target] | Alert 01 ... 0x0000 (quieter) | `2026-12-06_002434` | D.7 | M1 +ear |
| D10 | Signals another station [sender] | Nothing | `2026-12-06_001556` | D.7 | M1 |
| D11 | Presses an Auto Dial button with Intercom selected [caller] | As D1 (the button places the intercom call) | none (Chris, 2026-12-06 00:15) | D.9 | no capture |
| D12 | Loudspeaker page by code (Intercom + 6), no paging equipment [caller] | Nothing after the 6; `81` stays 3 | `2026-12-06_140832` | D.6 | M1 |
| D13 | Sends a message to a station (Send Message, its Auto Dial button) [att] | Nothing for Send Message; target's Auto Dial lamp = 2 (3 if it is also busy); 0 when cleared from either end | `2026-12-06_023311`, `2026-12-06_212132` | D.10 | M |
| D14 | A message arrives; presses Message to clear it [target] | `8F=1`; Message key (4D) -> `8F=0`; no alert | `2026-12-06_023736` | D.10 | M1 +ear |
| D15 | Dials an invalid intercom number, or its own number [caller] | Nothing beyond `81=1`, 3 (error tone and busy tone are audio) | `2026-12-06_010530` | D.8 | M1 +ear |
| D16 | A second intercom call arrives while the first Intercom lamp is occupied [called] | `82=4`. Speaker free: `18=1`, `8E=1` (announced). Speaker carrying an announce: alert 0A once; the caller hears ringing | `2026-12-06_195129` | D.4 | M1 +ear |
| D17 | A group page arrives while on a handset call [called] | `18=3`, `81=4` (stays), `8E=1`; line stays selected; no alert. End: `18=5`, `81=0`, `8E=0` | `2026-12-06_195524` | D.5 | M1 |
| D18 | An intercom call arrives, Voice Announcement Disable on, set off hook on a line [called] | `81=4` (stays); alert 0A once; a lone 0x0000 5.1 s later; no `18` change | `2026-12-06_180912`, `2026-12-06_230454` | D.3 | M |
| D19 | Answers a group page by lifting the handset [called] | `18=5`, `81=3`, `8E=0`, pager's lamp 8 -> 1; an ordinary intercom call from then on | `2026-12-06_182211` | D.5 | M +ear |
| D20 | A page or announce arrives from a station this set has no Auto Dial button for [called] | As D7 or D2 without a caller lamp | `2026-12-06_195855`, `2026-12-06_195129` | D.5, 0.6 | M |
| D21 | Calls a station that has Do Not Disturb on [caller] | Nothing after the digits; ordinary busy tone. No lamp on any set shows Do Not Disturb | `2026-12-06_170827`, `2026-12-06_172359`, `2026-12-06_235254` | D.8 | M (words), M1 (tone) |
| D22 | Presses its own Auto Dial 10 button [att] | Signals itself: alert 05 and `93=8` while held; 01 with the handset lifted or the speaker on | `2026-12-05_003355`, `2026-12-06_224935`, `2026-12-06_230946` | D.7 | M |
| D23 | Presses a Loudspeaker Page button (`*66`) [caller] | Intercom only selected: nothing. Intercom live: the button's lamp = 1 until the call ends; no `18` change, no alert | `2026-12-06_210659` | D.6 | M1 +ear |
| D24 | Auto Answer on (no Hands-Free Unit); an announce arrives [called] | Word for word as D2 | `2026-12-06_162519` | D.2 | M1 |

## E. Dialling memories

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| E1 | Last Number Redial (button, or `#24`) [any] | Nothing; the number is heard being dialled | `2026-12-06_022302`, `2026-12-06_154242` | E.1 | M +ear |
| E2 | Saved Number: save and redial (button, or `#23`) [any] | Nothing | `2026-12-06_022302`, `2026-12-06_155053` | E.1 | M +ear |
| E3 | Presses an Outside Auto Dial button on hook; then lifts the handset [att] | `18=4`, `8E=1`, line lamp 2 -> 3 (`93=1` when 93 is the busy lamp); on lifting `18=5`, `8E=0` | `2026-12-06_022613`, `2026-12-06_210659`, `2026-12-06_211107` | E.2 | M +ear |
| E4 | Dials System Speed Dial `#60`-`#99` off hook on a line [any] | Nothing. (Dialled on hook: E6) | `2026-12-06_140241`, `2026-12-06_155053` | E.3 | M +ear |
| E5 | Dials Personal Speed Dial `#01`-`#22` (5- and 10-button sets) [sta] | Nothing | `2026-12-06_155053` | E.4 | M1 +ear |
| E6 | Dials `#60` on hook [att] | 175 ms after the third key: `18=4`, `8E=1`, line lamp 3; the number is dialled on the speaker | `2026-12-06_211107` | E.3 | M1 +ear |
| E7 | Presses an Outside Auto Dial button whose number holds a pause and a stop [att] | As E3; nothing for pause or stop. On the line: digits about 65 ms on / 43 ms off from 3.3 s after seizing, pause 1.65 s, sending halts at the stop with the line up | `2026-12-06_210659`, `2026-12-07_000014`; audio `2026-12-06_235655`, `2026-12-07_000407` | E.2 | M |
| E8 | Presses the same button again after the stop [att] | The remaining digits follow about 0.1 s later on the same call | audio `2026-12-07_000407` | E.2 | M1, key press not captured on the data pair |

## F. Programming at a set (T/P at P)

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| F1 | Moves T/P to P [any] | `80=0`, `90=0`, `A0=0`; `81=1` if voice announcements are allowed (left at 0 if not); line lamps show their ring option (6 Ring, D Delayed, 4 No Ring); alert 83 every 5.125 s | `2026-12-05_002323`, `2026-12-05_010130`, `2026-12-06_162823`, `2026-12-06_204825` | F.1 | M |
| F2 | Moves T/P back to centre [any] | `80=0`, `90=0`, `A0=0`; selected-line lamp 2, other line lamps 0, `81=0`; the reminder stops | `2026-12-05_002323`, `2026-12-06_204825` | F.1 | M |
| F3 | Presses a line button in P [any] | That line lamp 6 -> D -> 4 -> 6, one step per press | `2026-12-05_010130`, `2026-12-06_022613`, `2026-12-06_192704` | F.2 | M +ear |
| F4 | Presses Speaker in P [any] | An extra reminder word at once with the next ring choice: 83 -> A3 -> C3 -> E3 -> 03 -> 23 -> 43 -> 63 -> 83; later ring alerts carry the new choice (B28, C30) | `2026-12-05_235336`, `2026-12-06_230208` | F.3 | M +ear |
| F5 | Programs a feature on a button (button, `*NN` ...) [any] | Nothing | `2026-12-06_000744`, `2026-12-06_001108` and every later programming capture | F.5 | M |
| F6 | Programs a feature that is already on another button [any] | Nothing; the old button loses the feature (its lamp no longer follows) | `2026-12-06_001556` | F.5 | I, from Chris's observation |
| F7 | `**` + line buttons: line selection order [sta] | Nothing; on leaving P the selected-line lamp is on the first line listed | `2026-12-06_163143` | F.7 | M1 +ear |
| F8 | Leaves P while off hook [sta] | Selected-line lamp 0 until on hook | `2026-12-06_154814` | F.1 | M1 |
| F9 | Presses a toggling feature button (Privacy, Do Not Disturb, Auto Answer) [any] | That button's lamp 1 / 0 | `2026-12-06_001108`, `2026-12-06_001556`, `2026-12-06_162519` | F.6 | M |
| F10 | Has an Auto Dial button for a station (`*6` + n) [any] | Its lamp follows that station: 1 busy, 8 while it calls or signals in | `2026-12-06_001556`, `2026-12-06_001956` | 0.6, D.9 | M |
| F11 | Enters and leaves P while a feature lamp is lit [any] | The lamp is written 0 about 2 s after entry and restored 0.7 to 0.9 s after leaving | `2026-12-06_162823`, `2026-12-06_210216` | F.1 | M |
| F12 | During `**` entry: enters four lines, then presses a line again [sta] | Nothing for the four entries; later line presses step the ring option again | `2026-12-06_202901` | F.7 | M1 |
| F13 | Lets T/P overshoot through T on the way back from P [any] | Nothing: status bit 11 for 75 to 500 ms is ignored | `2026-12-06_022613`, `2026-12-06_163143`, `2026-12-06_192356` | F.1 | M |
| F14 | Programs an Auto Dial number with Hold (pause), Drop (stop), or 17 digits [att] | Nothing for any key | `2026-12-06_210404`, `2026-12-07_000014` | F.5, E.2 | M |

## G. Administration (attendant set, option switch 1 at Admin, T/P at P)

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| G1 | Presses Administer as the first key [att] | `81=3`, `A1=2`, line lamps 4 then 0, `81=2`; the reminder stops | `2026-12-05_002323`, `2026-12-06_011212`, `2026-12-06_203434` | G.1 | M |
| G2 | Presses Administer with switch 1 at Normal [att] | Nothing | `2026-12-05_002323` | G.1 | M1 |
| G3 | Selects a station by its Auto Dial button [att] | That lamp = 1, lamps of its lines = 1, `81` = its restriction (3 = none) | `2026-12-06_011212`, `2026-12-06_024237` | G.2 | M |
| G4 | Presses a line button (toggles the line for that station) [att] | That line lamp 1 -> 0 -> 1 | `2026-12-06_011212`, `2026-12-06_011535` | G.3 | M |
| G5 | The same while the station is using that line [att] | Alert D6 once per press, no lamp change | `2026-12-06_011535`, `2026-12-06_012437` | G.3 | M +ear |
| G6 | Dials `*2n` (Transfer Return count) [att] | With no station selected (the working way): nothing. With a station selected: the selection is cleared (station lamp 0, line lamps 0, `81=2`) and the count does not change | `2026-12-06_011212`; effect of a working entry: C19 | G.4 | M1 |
| G7 | Steps a station's call restriction with the first Intercom button [att] | `81` = 3 (none) -> 2 (no outside calls) -> 6 (toll) -> 3 | `2026-12-06_024237`, `2026-12-06_204825` | G.5 | M |
| G8 | Dials `*70`-`*79` and changes a paging group [att] | Selection cleared; members' Auto Dial lamps = 1; a member's button removes it (0), another adds it (1); Administer closes the group (lamps 0) | `2026-12-06_203434`, `2026-12-06_203952`, `2026-12-06_204241` | G.7 | M |
| G9 | Stores a System Speed Dial number: `#60`, `*90` + number [att] | Nothing | `2026-12-06_140241`, `2026-12-06_210216` | G.8 | M |
| G10 | Dials `*31` / `*32` / `*34` for the selected station (button-free) [att] | That station's lamp = 8 / 4 / 1 | `2026-12-06_152611` | G.6 | M1 |
| G11 | Button-free operation takes effect / is removed [sta] | Selected-line lamp 2 -> 0 / 0 -> 2 | `2026-12-06_153237` | B.14 | M1 |
| G12 | The attendant is in administration mode [sta] | Its Auto Dial lamp = 1 (busy) | `2026-12-06_153237` | G.1 | M1 |
| G13 | System Reset `*99` [att] | Alert BE (two beeps), lamps resent. Not to be run again (Chris) | `2026-12-05_002832` | G.9 | M1 +ear |
| G14 | Moves T/P back to centre [att] | `A1=0`, station lamp 0, line lamps and 81 restored | `2026-12-06_024237`, `2026-12-06_152611` | G.10 | M |
| G15 | Dials `#01` in place of Administer [att] | The words of G1, on the `1` | `2026-12-06_203434` | G.1 | M1 |
| G16 | Selects a station by dialling its number [att] | The words of G3, on the second digit | `2026-12-06_203434` | G.2 | M1 |
| G17 | Adds a fourth member to a paging group [att] | Nothing: refused with no lamp and no alert | `2026-12-06_203952`, `2026-12-06_204241` | G.7 | M +ear |
| G18 | Presses Administer after other keys in the same visit to P [att] | Nothing; administration is not entered | `2026-12-06_203952`, `2026-12-06_204825` | G.1 | M |
| G19 | Removes a line from a station and gives it back [sta] | The line works again but is skipped by Automatic Line Selection until `**` is programmed again | `2026-12-06_192057`, `2026-12-06_192356` | G.3 | M +ear |
| G20 | Selects a station that is busy [att] | As G3; allowed, no alert | `2026-12-06_011535` | G.2 | M1 |

## H. Audio (pins 4-5 and 7-8)

Audio captures have no decoded text; their ids resolve to `.wav` / `.npz` files.

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| H1 | Nothing (idle) | Pins 4-5 and 7-8 quiet (1 to 2 mV) | `2026-12-06_013151`, `2026-12-06_013659` | H | M1 each |
| H2 | Is on a call, handset or speakerphone | Pins 4-5: both directions; pins 7-8 quiet | `2026-12-06_015344`, `2026-12-06_021515`, `2026-12-06_021733`, `2026-12-06_015741` | H | M |
| H3 | Receives a voice announce | Pins 7-8: the announce beep (0.32 s), then the caller's speech | `2026-12-06_013204`, `2026-12-06_013400`, `2026-12-06_020015` | H, D.2 | M |
| H4 | Replies hands-free to an announce | Pins 7-8, only with the set's Microphone button on (the set decides; nothing on the data pair) | `2026-12-06_020905`, `2026-12-06_021217` | H | M +ear |
| H5 | Receives a group page | Pins 7-8: speech, no beep | `2026-12-06_020629` | H, D.5 | M1 |
| H6 | Dials on an outside line | Pins 4-5: the line's dial tone until the first digit, then the control unit's DTMF for as long as each key is held, also on a line with nothing plugged in | `2026-12-06_212551`, `2026-12-06_213847`, `2026-12-06_220146`, `2026-12-06_220903`, `2026-12-06_234806` | B.3; `SOUNDS.md` | M |
| H7 | Any alert sounds at the set (ring, beep, reminder) | Nothing on pins 4-5; the set's ringer makes it | `2026-12-06_223345` | H | M1 |
| H8 | Uses a stored number (speed dial, Auto Dial) | Pins 4-5: digits about 65 ms on, 40 to 45 ms off | `2026-12-06_220441`, `2026-12-06_235655`, `2026-12-07_000407` | E.2; `SOUNDS.md` | M |
| H9 | Places intercom calls [caller] | Pins 4-5: intercom dial tone to the first digit, no DTMF; then announce beep and open path, ringing tone, busy tone, error tone, or nothing (group page) | `2026-12-06_212551`, `2026-12-06_212819`, `2026-12-06_213658`, `2026-12-06_213847`, `2026-12-06_234806`, `2026-12-06_235254` | D.1, D.8; `SOUNDS.md` | M (error tone, Do Not Disturb busy: M1) |
| H10 | Calls a set that rings (Voice Announcement Disable) [both ends] | The caller's ringing tone (1.05 s per 4.21 s) and the called set's beeps (every 5.125 s) start within 0.4 s of each other and then drift apart | `2026-12-06_223735`, `2026-12-06_223736` | D.3 | M1 |
| H11 | Hears an announce beep and an intercom ring at a BIS-34D | The announce beep comes from the speakerphone loudspeaker at the speakerphone volume; alert sounds come from the ringer at the ringer volume, also while off hook | `2026-12-06_230946`, `2026-12-06_231453`, `2026-12-06_230454` | H | M +ear |

What each alert code must sound like (for a set emulator's sounder) is not listed row by
row here: `SOUNDS.md` has one entry per code with its recording.

## I. Call restrictions (at the restricted station)

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| I1 | Outward-restricted station lifts and dials [sta] | Line lamp 3 as usual, dial tone; nothing for the digits; no DTMF for any digit | `2026-12-06_185503` | I | M1 +ear |
| I2 | Toll-restricted station dials, option switch 6 up (Area Code) [sta] | Same words as unrestricted. No DTMF for a first digit 1 or 0, nor for a 0 or 1 in second place; 5 and 2 are sent | `2026-12-06_185757`, `2026-12-06_185941`, `2026-12-06_200627` | I | M +ear |
| I3 | The same with option switch 6 down (Toll Prefix) [sta] | No DTMF for a first digit 1 or 0 only | `2026-12-06_201757` | I | M1 +ear |
| I4 | A restricted station receives an outside call; makes an intercom call [sta] | As B6 / B7 and D1: unaffected | `2026-12-06_185503` | I | M1 +ear |

## J. Hook switch

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| J1 | Flicks the hook switch for 50 ms during a call [sta] | Nothing; the call continues | `2026-12-06_182348` | J | M1 +ear |
| J2 | Hangs up for 200 ms or longer during a call, then lifts again [sta] | Line lamp 3 -> 2, 200 to 225 ms after the on-hook report (call ended); lamp 3 again 125 to 150 ms after the new lift (fresh seizure) | `2026-12-06_182348` | J | M +ear |
| J3 | Lifts for 100 to 125 ms while a call rings [att] | Lamp 6 -> 3, then 3 -> 2: answered and ended; ringing stops | `2026-12-06_211530` | J | M +ear |
| J4 | Lifts for 25 to 75 ms while idle [att] | The selected line is seized and released: lamp 2 -> 3 -> 2 | `2026-12-06_211530` | J | M |
| J5 | Flicks off hook with a call on hold and the handset down [att] | Only the next idle line is seized and released; the held line stays at 8 | `2026-12-06_211530` | J, C.2 | M |

## K. Switches on the control unit

| Id | What the user does | Expected | Evidence | Section | Status |
|---|---|---|---|---|---|
| K1 | Sets the Tone/Pulse switch to Pulse and dials [sta] | Same key codes, nothing sent to the set; loop pulses in place of DTMF on the line | `2026-12-06_200325` | K.3 | M1 +ear |

Option switch 1 (Admin/Normal) is covered by G1 and G2, option switch 6 (Toll Prefix /
Area Code) by I2 and I3.

## N. Not to emulate

Faults and surroundings of this particular bench. An emulator that copies them is wrong.
Details: `BEHAVIOUR.md` part 4 and `BEHAVIOUR-SEQUENCES.md` sections L and M.

| Id | What is seen on the bench | Why not | Evidence | Section |
|---|---|---|---|---|
| N1 | After any power-off the control unit comes back with factory programming (paging group, ring option, Voice Announcement Disable, restriction, speed dials, button programming all lost) | Aged memory battery on this Feature Package 2 cartridge (Chris, 2026-12-06 21:40). A healthy system keeps its programming | `2026-12-06_204241`, `2026-12-06_204825` | L |
| N2 | Automatic Hold Release comes 0.8 s after the caller hangs up | The 0.8 s is the gateway's loop-current cut. Emulate "release on the line's disconnect signal" | `2026-12-06_180552` | C.4 |
| N3 | Recall gives a second dial tone, and the call rings back after hang-up | The house PBX gateway treats the flash as hold | `2026-12-06_181937` | B.15 |
| N4 | 350 + 440 Hz dial tone, 480 + 620 Hz reorder, hold music on outside lines | Made by the house PBX and passed through | `2026-12-06_212551` | M |
| N5 | A pulse-dialled call completes | The gateway accepts loop pulses | `2026-12-06_200325` | K.3 |
| N6 | Line B's red lamp on the 10-button set never lights; the BIS-10's P contact chatters | Faults of those sets | `2026-12-06_163143`, `2026-12-05_134154` | M |
| N7 | Single polls with bits 14 or 15 set in the middle of a session; control frames sent weak on pin 1; plug-in junk | The flagged words are on the wire with valid check bytes (meaning: `OPEN.md` A-2); the weak frames may be a fault of this bench (`OPEN.md` B-42). No check byte fails in any capture | `2026-12-06_173954`, `2026-12-06_212132` | M |

Start-up after power-on (A3, A6) is real behaviour and is to be emulated; only the memory
loss is not.

## Record of the manual gap check (T1-T24)

On 2026-12-06 four agents read the manuals against this file and produced 24 testable
items. Most were run the same evening. The results now live in the rows above; this table
only records what was done, because the lab log's headings cite the T numbers.

| T | Subject | State | Rows | Captures | What remains |
|---|---|---|---|---|---|
| T1 | Automatic Hold Release | done | C17 | `2026-12-06_180552` | - |
| T2 | Transfer on a line without a button; Hold; `#*` | done | B23 | `2026-12-06_190557` | `#*` on a button-free set |
| T3 | Do Not Disturb seen from others | done | C21, D21 | `2026-12-06_170827`, `2026-12-06_171555`, `2026-12-06_172359`, audio `2026-12-06_235254` | one test call that never showed (`2026-12-06_170827`); what the Do Not Disturb set itself is sent |
| T4 | Intercom call to an off-hook set with Voice Announcement Disable | done | D18 | `2026-12-06_180912`, `2026-12-06_195129`, `2026-12-06_230454` | - |
| T5 | Announced transfer to a set with Voice Announcement Disable | done | C23, C22 | `2026-12-06_192057`, control `2026-12-06_191715`; `2026-12-06_181526` was a plain transfer by mistake | - |
| T6 | Restricted station dials out | done | I1-I4 | `2026-12-06_185503`, `2026-12-06_185757`, `2026-12-06_185941`, `2026-12-06_200627`, `2026-12-06_201757` | digits beyond the second; tones were by ear only |
| T7 | Recall during a call | done | B24 | `2026-12-06_181937`, `2026-12-06_212132` | length of the flash (needs a scope on the line jack) |
| T8 | Speaker pressed while on the handset | done | B18 | `2026-12-06_181731` | - |
| T9 | Conference variants | part done | C26, C27, C11 | `2026-12-06_182657`, `2026-12-06_182924` | Conference after Transfer; conference with an intercom party |
| T10 | Hold for more than three minutes | done | C4, C18 | `2026-12-06_183326`, `2026-12-06_224935`, `2026-12-06_225745` | what starts the reminder timer |
| T11 | Transfer Return counts | done | C19, C20, G6 | `2026-12-06_173551`, `2026-12-06_173829`, `2026-12-06_173954`, `2026-12-06_174738` | spread at one count; the count entry itself was made off the tap |
| T12 | Group page answered by lifting | done | D19 | `2026-12-06_182211` | - |
| T13 | Line selection with no lines | done | B25 | `2026-12-06_185139`, `2026-12-06_202901` | why the marker moved late the first time |
| T14 | All lines busy, then off hook | done | B20 | `2026-12-06_200005` | - |
| T15 | Refusals in administration | part done | G17, G18 | `2026-12-06_203952`, `2026-12-06_204241` | System Reset refusal: deliberately not run (`*99` erases everything if it is not refused) |
| T16 | Administration without the Administer button | done | G15, G16 | `2026-12-06_203434` | `*4n`: deliberately not run (reassigns lines on every station) |
| T17 | Line removed from a station | done | B22, G19 | `2026-12-06_190557`, `2026-12-06_192356` | - |
| T18 | Set plugged in with T/P at P or T | done | A7, A8 | `2026-12-06_190225` | T held with the data pair open |
| T19 | Hook-switch flicks | part done | J1-J5, C28 | `2026-12-06_182348`, `2026-12-06_211530` | off hook just before a transfer ring; threshold between 50 and 200 ms; what lamp value A looks like |
| T20 | Two transfers to one set | done | C24 | `2026-12-06_194818` | - |
| T21 | Tone/Pulse switch; "Ringing" / "Outward Calls" switches | done | K1 | `2026-12-06_200325` | - (the other switches are the option switches of T6) |
| T22 | Loudspeaker Page button, System Speed Dial button, 17-digit number, pause and stop | part done | D23, E6, E7, E8, F14 | `2026-12-06_210216`, `2026-12-06_210404`, `2026-12-06_210659`, `2026-12-06_211107`, `2026-12-07_000014`, audio `2026-12-06_235655`, `2026-12-07_000407` (`2026-12-06_205741` failed) | the `*95` + `#60` button does nothing; the second press after a stop on the data pair; Transfer and flash characters; the 16-digit limit; PBX call log deliberately not checked |
| T23 | Control unit without the Feature Package cartridge | not done | - | - | its precondition (does programming survive?) is overtaken by N1 |
| T24 | Brief power cut with the classic 10-button set attached | not done | - | - | power cuts so far were 7 to 14 s with the BIS-34D attached |

Totals: 18 done, 4 part done, 2 not done; three sub-items deliberately not run (T15 reset
refusal, T16 `*4n`, T22 PBX log).

## Not captured yet

Moved to `OPEN.md` on 2026-12-07, together with the "what remains" column above, the list
of equipment that is not on the bench, and the audio still to record. Row D11 is the only
row in this file that has no capture.

## Changes

- 2026-12-06 16:40: file created from `PROTOCOL.md` section 6 and the lab log.
- 2026-12-06 17:00: manual gap check added (T1-T24); results written into the T table
  during the evening.
- 2026-12-07 (reorganisation): one row schema; every row names capture ids and a
  section of `BEHAVIOUR-SEQUENCES.md`. Rows corrected against the decoded captures: A2
  (twelve flagged polls, not only ten), B10 (bracket obsolete), C4 (the reminder repeats;
  off-hook form
  92), C8 (the sender's lamp stays 8, it does not pass through 5; "three ring cycles"
  replaced by the count), C11 (sequences 3, 1, 0 and 3, 2, 0), E4 (off hook only; on hook
  is E6), F1 (81 is 1 only when announcements are allowed), F6 (marked as inference), G6
  (a `*2n` with a station selected does not take), G8 (captured three times), H6
  (measured). Evidence corrected for B1, C1, C2, C3, F3. Rows added: A6-A8, B18-B28,
  C17-C30, D18-D24, E6-E8, F11-F14, G15-G20, H7-H11, I1-I4, J1-J5, K1, N1-N7. The T table
  became a record; "Not captured yet" moved to `OPEN.md`.

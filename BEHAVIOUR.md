# BEHAVIOUR.md: how the Merlin 410 control unit behaves

What a Merlin 410 with Feature Package 2 sends to a voice terminal, and when. Part 1 is the
model, part 2 the general rules, stated once. Part 3 lists every feature with only what it
adds to the rules. With `PROTOCOL.md` (the wire) and this file a control-unit emulator can
be written; a set emulator learns from it what a real 410 will do.

Three companions, none of them repeated here:

- `PROTOCOL.md`: frame, control word, lamp addresses, lamp values, address 18, alert
  codes, status word, key codes. `SOUNDS.md`: what every alert and tone sounds like.
- `BEHAVIOUR-SEQUENCES.md`: the knowledge bank, as tables. Word-by-word sequences, every
  timing, every capture and every caveat, one row per case, under the same section
  numbers that the "Seq" columns here name (for example C.6).
- `SCENARIOS.md`: the acceptance list. The "Rows" columns here name its ids.

Notation: `83=3` = lamp address 83 is sent value 3; `83=3,1` = two words in that order;
"alert 8F" = control word 0x008F; `18=4` = audio control; "nothing" = no control word
beyond the lamp scan. Example addresses: 83 / 85 / 87 / 89 = Lines A to D, 81 / 82 = the
two Intercom buttons, 8E = Speakerphone lamp, 8F = Message lamp. "Marker" = the lamp of
the selected line (rule R4). "Station lamp" = the lamp of an Auto Dial button programmed
for another station (rule R7).

Tags: [M] measured in two or more captures, [M1] measured once, [I] inference, [D] from a
manual only, [?] unknown. Open questions are collected in `OPEN.md`.

## 1. The model

The set is a terminal with no memory. It reports three things, as levels: the hook switch,
the T/P switch and the one key that is down. The control unit answers with three things:
lamp words, the audio control word (address 18) and alert words. It sends them only when
something changes; otherwise it sends the lamp scan and fillers. Everything else lives in
the control unit and most of it never appears on the data pair. [M]

State a control-unit emulator has to hold:

| Per | State |
|---|---|
| Line | idle; ringing; in use (by which stations); held (by which station); parked by a transfer (sender, target, time of the last digit) |
| Station | hook, T/P position, mode (normal, program, administration); selected line or Intercom; the two intercom appearances; speaker state; what each button is programmed as; ring option per line (Ring, Delayed Ring, No Ring); personalized ring 0 to 7; Voice Announcement Disable; Do Not Disturb, Privacy, Auto Answer; line selection order; lines assigned; restriction (none, outward, toll); button-free mode; message waiting; last and saved number, personal speed dials, Auto Dial numbers |
| System | Transfer Return count; ten paging groups of at most three stations; System Speed Dial numbers; option switches 1 (Admin) and 6 (Toll Prefix); Tone / Pulse |

## 2. General rules

### R1. Reply timing

One control word per 25 ms poll, in place of a filler. A key that changes a lamp is
answered 25 to 75 ms after it first appears (usually 50 ms); a lift 125 to 175 ms after
the off-hook report; a hang-up 200 to 225 ms after the on-hook report. A sequence of
several words goes out on consecutive polls. [M] Seq 0.2.

### R2. Silence

The control unit answers a key only when a lamp, the speaker or an alert has something to
change. It never sends a word for: dial-pad digits (anywhere, until a digit completes a
code that changes a lamp); the prefix keys Conference, Drop, Send Message and a Call
Pickup button (the action comes with the next key); Transfer, Conference and Drop while
idle; Recall; the Message key with no message waiting; redial and speed-dial codes used
off hook; every key of a programming sequence; a refused or meaningless press. The one
audible refusal is alert D6 in administration. There is no confirmation tone for anything
except System Reset. [M] Seq 0.3.

### R3. How a line is shown

A line lamp shows the state of that line as seen from this station. [M] except where
tagged.

| State of the line, seen from this station | Lamp |
|---|---|
| Idle, not selected | 0 |
| Idle and selected (the marker) | 2 |
| In use here | 3 |
| In use at another station | 1 |
| Ringing here and selected | 6 |
| Ringing here but not selected: a second ringing line, call waiting, Delayed Ring during the delay, No Ring, Do Not Disturb | 4 |
| Held here, or parked here by Transfer | 8 |
| Held, or being transferred, by another station | 5 |
| Held here and selected with the handset down | A (red steady, green rapid flash), for as long as it stays so |
| In use here with another station bridged on | F |
| In use here in a conference | 3 on both lines |

Changes pass through fixed one-poll steps:

| Change | Words |
|---|---|
| Take a line (selected or not) | 2 -> 3, or from 0 / 4 / 5 / 8 through 1 to 3 |
| Release a line | 3 -> 2 (stays selected) or 3 -> 2 -> 0 |
| Hold | 3, 7, 3, 1, 8 |
| Transfer | 3, 7, 5, 8 |
| Conference adds a held line / a free line | 8, A, 3 / 2, 3 |
| Drop a conference leg / the only line | 3, 1, 0 / 3, 2, 0 |
| A call starts ringing on a line that is not selected | 4, old marker 0, 6 |
| A station joins / leaves | 3, 6, F / F, 6, 3 |

In program mode the line lamps show the ring option instead (R11); in administration,
the lines of the selected station (part 3, G).

### R4. The selected line (marker)

Every station has at most one selected line: what a lift will take. [M] Seq 0.4.

- Idle: the first idle line of the station's selection order (factory A, B, C, D).
- A line taken by another station loses the marker to the next idle line and gets it back
  when free. A line button pressed on hook moves it (old lamp 0, new lamp 2); Intercom
  pressed on hook puts it on Intercom (`81=2`).
- A call ringing here takes it (6). Of two ringing calls the newest has it. Delayed Ring,
  No Ring and Do Not Disturb give it back after one poll.
- A station with its own call on hold and the handset down gets the next idle line as
  selected, so a lift never retrieves a held call by itself.
- No idle line: no marker, and a lift then draws no reply at all. Empty selection order:
  the marker is on Intercom.

### R5. Audio control and the Speakerphone lamp

| `18` | `8E` | Meaning | Pair carrying it |
|---|---|---|---|
| 5 | 0 | idle, or call on the handset | 4-5 |
| 4 | 1 | speaker on: call on the speakerphone, or speaker added to a handset call | 4-5 |
| 1 | 1 | voice announcement coming in (beep, then speech) | 7-8 |
| 3 | 1 | group page coming in (speech, no beep) | 7-8 |

Lifting the handset while the speaker is on gives `18=5`, `8E=0` with no key pressed.
Hanging up the handset with the speaker on gives `18=5` and, one poll later, `18=4`: the
call stays on the speaker. The Speaker key pressed on hook seizes the selected line on
the speaker. An announcement or page can arrive during a handset call: the two pairs are
independent. The hands-free reply is gated by the set's own Microphone button and is not
reported. [M] Seq B.4, H.

### R6. Alerts

An alert word makes the set sound one figure (one ring, one beep) and is preceded one poll
earlier by 0x0000. The control unit keeps a free-running tick of 1.025 s (41 polls). The
first alert of a run waits for the next tick (25 ms before to 1.000 s after its lamp
word); the ring repeats on every fifth tick after it (5.125 s) while the condition lasts
and stops by not being sent again. The tick slips late, never back, so gaps run from
5.050 to 5.200 s (mean 5.134 s). A lone 0x0000 on a tick follows a lift and stands where a
once-only subdued ring would have repeated. A set that is off hook, or whose speaker
carries an announcement, gets the subdued form (bit 2 of the type cleared [I]). Ring-type
alerts carry the called station's personalized ring in the top three bits; the codes
below are for the factory ring 4. [M] Seq 0.5.

| Event | Full | Subdued | Repeats | Carries the ring choice |
|---|---|---|---|---|
| Outside call ringing | 8F | 8B | 5.125 s; subdued once | yes [M] |
| Transfer ringing; transfer returned to its sender | 97 | 93 | 5.125 s; subdued once | yes [M] |
| Hold reminder; a requested line is free; reminder to the sender when Transfer Return is off | 96 | 92 | reminder every 62.8 s; the others once | not tested |
| Intercom call ringing (Voice Announcement Disable) | 0E | 0A | 5.125 s; subdued once | no |
| Manual Signaling | 05 | 01 | sounds until the 0x0000 sent when the key is released | no |
| Program-mode reminder | 83 | - | 5.125 s | yes [M] |
| Refusal in administration | D6 | - | once per press | no |
| System Reset confirmed | BE | - | once | no |

### R7. Station lamps

An Auto Dial button for a station doubles as its status lamp: 0 idle; 1 off hook, on the
speaker or in administration; 8 calling, announcing to, paging or signalling this set; 2
message sent (attendant only); 3 busy and message sent [M1]. A set shows nothing for a
station it has no button for. Do Not Disturb, Privacy and restrictions of another station
are never shown. A set that has a button for its own number (the attendant's Auto Dial
10, lamp 93) is sent its own busy state. [M; the last sentence I] Rows B12, F10; Seq
0.6, B.2, B.7.

### R8. Intercom lamps

Lamp 81 is the first intercom appearance, 82 the second (used when 81 is occupied). The
two buttons behave identically.

| State | Lamp |
|---|---|
| Idle | 0 |
| Intercom selected, on hook | 2 |
| Intercom in use here | 3 (taken off hook: 1, then 3) |
| Intercom call coming in, set idle | 4, marker lamp 0, then 6 |
| Intercom call coming in, set busy on a line | 4 (stays) |
| Released | 3, 2, 0 (or 2, 0), then the marker lamp 2 |

The caller's lamp stays 3 whatever becomes of the call: progress is told by tones only
(part 3, H). [M] Seq D.1.

### R9. Hook switch

An off-hook report of a single poll (25 ms) is acted on. An on-hook report is acted on
only if it lasts: 50 ms is ignored, 200 ms ends the call (the threshold between is not
measured [?]). So a 100 ms lift on a ringing call answers it and ends it, and a short lift
when idle seizes and releases the selected line. [M] Seq J.

### R10. Timers

| Timer | Value | Tag |
|---|---|---|
| Ring repeat | 5.125 s = five ticks of 1.025 s (R6) | [M] |
| Delayed Ring | marker back after 8.9 s, first ring 9.6 s after arrival | [M1] |
| Hold reminder | one series per station however many lines it holds; a second Hold does not restart it, retrieving the call and holding again does. First reminder 57.9 to 62.6 s after the first Hold, then every 62.8 s (2513 polls). Not on the tick, not started by the hang-up. All reminder times lie on a 5.234 s grid (209.4 polls) that runs on across holds [M]; emulate as a free-running 5.234 s beat with the reminder on the twelfth beat after Hold and every twelfth after [I] | [M] |
| Transfer Return, count 1 / 3 / 5 | 0.65 s / 12.7 to 18.4 s / 21.95 s after the last dialled digit: about one ring period per count, but its own timer, not on the tick | [M] |
| Hold of a conference, second step | left to the lamp scan: the wait is the scan's distance from those lamps at the Hold key plus 8 to 10 polls, about 0.2 to 2.4 s | [M] |
| Failed Call Pickup | Intercom dropped after 4.2 s | [M1] |
| Intercom ringing tone to the caller | 1.05 s on per 4.21 s, not in step with the 0E words | [M] |
| Stored-number dialling | first digit 3.3 s after an on-hook seizure; 65 ms tone, 43 ms gap; pause 1.65 s | [M] |
| Feature lamps in program mode | blanked 2 s after entry, back 0.7 to 0.9 s after exit | [M] |
| Set stops answering | ten or twelve flagged polls (both measured) | [M] |

### R11. Program mode and administration

- **Entry to program mode** (status bit 10): about 150 ms later `80=0`, `90=0`, `A0=0`;
  `81=1` if voice announcements are allowed, else 0; each line lamp shows its ring option
  (6 Ring, D Delayed Ring, 4 No Ring); alert 83 on the next tick (within 0.9 s), then as R6.
  Feature lamps are blanked.
- **Exit:** the three clear words again, then the normal picture (marker 2, other line
  lamps 0, `81=0`); the reminder stops.
- **In either mode every entry is silent** (R2). Only four kinds of key are answered in
  program mode (part 3, F) and only lamp-changing ones in administration (part 3, G).
  Whether an entry was accepted shows only when the feature is used.
- The switch passing through T (status bit 11) is ignored at all times.

[M] Rows F1, F2, F11, F13; Seq F.1.

## 3. Features: what each adds to the rules

"As R3" and the like mean the rule covers it completely.

### A. Link and start-up

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Power-up, no set | 0x0000, 0.65 s without polls, 0x1000, twelve 0x9000, then fillers; `19=0`, `18=5` once after about 5 s. An empty jack gets no lamp scan | [M] | A3 | A.1 |
| Power-up, set attached | 0x0000, 0.67 s, 0x1000, fillers. First lamp words 6.45, 6.52 and 6.74 s after the 0x0000 in three decoded captures (the log's "about 3 s" for the first was a misreading) | [M] | A6 | A.1 |
| Set starts answering | within 50 ms: `80=0`, `90=0`, `A0=0`, 0x0000, the marker, `18=5`, `19=0`; then the 39-word scan, the same for every set model. At P: R11 follows at once. At T: fillers until T is left | [M], at P / T [M1] | A1, A7, A8 | A.2 |
| Set stops answering | not-answered flag (bit 15) on the next ten or twelve words, a few scan words, `19=0`, `18=5`, fillers | [M] | A2 | A.3 |
| Idle | lamp scan (39 words, repeated), marker at 2, `18=5` | [M] | A4 | A.4 |
| T held | nothing; the lamp and ring test is the set's own | [M] | A5 | A.5 |

### B. Outside lines

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Lift, hang up, select a line | as R3, R4, R7 | [M] | B1-B3, B11 | B.1, B.2 |
| Dialling | silent. The control unit turns each key into DTMF for as long as the key is held (or into loop pulses), and the user hears it; dial tone is the line's own | [M] | B4, H6, K1 | B.3 |
| Speakerphone | as R5 | [M] | B5, B18, B27 | B.4 |
| Incoming call, Ring line | lamp as R3, ring as R6. One alert stream however many lines ring. Caller gives up: lamp 0, marker home | [M] | B6, B7, B19, B28 | B.5 |
| Delayed Ring | 6 for one poll, then 4 and the marker moves on; timer in R10, then as a Ring line | [M1] | B8 | B.6 |
| No Ring; Do Not Disturb | the same start, and no ring ever. Do Not Disturb = No Ring on every line, button lamp 1 | [M1] | B9, B10 | B.6 |
| Call waiting | new line 4, alert 8B once, nothing more while off hook | [M] | B13 | B.9 |
| Another line button, or Intercom, during a call | the current line is released, not held; the new one is taken | [M] | B14, B26 | B.8 |
| Line Request | on hook, button of a line busy elsewhere: marker put on it (1 -> 3). When it frees: alert 96 once, lamp 2 | [M1] | B15 | B.10 |
| Line jack with nothing connected | no difference: the line is not tested | [M] | B21 | B.11 |
| Every line busy | no marker; lift and hang-up draw nothing; no fall-back to Intercom | [M1] | B20 | B.12 |
| Line not assigned to the station | its button and its ringing draw nothing. A transfer on it: marker lamp 0 and alert 97, no lamp for the whole call; `#*` retrieves it from hold | [M1] | B22, B23 | B.13 |
| Button-free station | all line lamps dark, no marker; lift and hang-up silent; an incoming call is alert 8F alone | [M1] | B16, B17, G11 | B.14 |
| Recall | nothing to the set; a flash to the line | [M], flash [I] | B24 | B.15 |
| Empty selection order | idle `81=2`; lift `81=3`; digits place an intercom call; a ringing line is still answered by lifting | [M] | B25 | B.16 |

### C. Hold, transfer, conference, bridging, pickup

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Hold and retrieve | as R3, R4. Holder's line button: 8, 1, 3 (a line seized by the lift is released). Another station's line button: 5, 1, 3 there, 1 at the holder | [M] | C1-C3, C28 | C.1, C.2 |
| Hold reminder | alert 96 (92 if off hook), no lamp change; R10 | [M] | C4, C18 | C.3 |
| Automatic Hold Release | far end disconnects a held call: 8 -> 0, marker home, no alert | [M1] | C17 | C.4 |
| Transfer, sender | Transfer parks the call (3, 7, 5, 8); station digits with no Intercom press; lamp stays 8 while the target rings, 1 when it answers | [M] | C5 | C.5 |
| Transfer, target | 1 -> 5 at Transfer; on the last digit 4, marker 0, 6 and alert 97. Lift answers | [M] | C6, C7, C30 | C.5 |
| Transfer Return | timed from the last digit (R10). At the sender: 4, marker 0, 6, alert 97. The target keeps ringing and nothing marks the return: both ring. Count 0: no return, alert 96 once to the sender after about 61 s | [M] | C8, C19, C20, C25 | C.6 |
| Announced transfer (Transfer, Intercom, station) | at the target a voice announce (D) plus the line: 4, then 6, and alert 93 once. The line, not Intercom, is the selected call. When the sender hangs up the announce closes and 97 rings | [M] | C9 | C.7 |
| Transfer to a set with Voice Announcement Disable | plain: no difference. Announced: rings 97 at once, `81=4` while the sender is on, no announce | [M1] | C22, C23 | C.8 |
| Transfer to a set with Do Not Disturb | not delivered (sender's lamp stays 8); delivered when Do Not Disturb goes off; else returns as usual | [M] | C21 | C.8 |
| Two transfers at one set | the newest takes the marker (6), the older 4; alert 97 restarts on each arrival | [M1] | C24 | C.9 |
| Conference | Conference, then a line button (R3). Hanging up releases both lines | [M] | C10, C26 | C.11 |
| Hold of a conference | both lines 7, 3; first line 1; the scan then brings both 8 (R10). One line button retrieves both | [M] | C27 | C.12 |
| Drop | Drop, then a line button (R3) | [M] | C11, C12 | C.13 |
| Bridging and Privacy | R3. With Privacy on (button lamp 1) nothing changes here and the other station hears silence; switching it off lets a waiting station in | [M], Privacy [M1] | C13, C14, C29 | C.14 |
| Call Pickup | Intercom, `#3` + station (or a pickup button + station): `81=3,2,0` and the ringing line 4, 1, 3. Nothing to pick up: R10 | [M] | C15, C16 | C.15 |

### D. Intercom, paging, signalling, messages

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Placing an intercom call | R8; digits silent and without DTMF | [M] | D1 | D.1 |
| Voice announce arrives (factory state) | `18=1`, `81=4`, `8E=1`, caller's station lamp 8, then R8. No alert: the beep is audio. Lift answers: `18=5`, `81=3`, `8E=0`, caller lamp 1. End: `18=5`, caller lamp 0, R8. Auto Answer without a Hands-Free Unit changes nothing | [M] | D2-D4, D24 | D.2 |
| Intercom call to a set with Voice Announcement Disable | R8 and alert 0E (R6); no `18`, no `8E`, caller lamp stays 1. The caller hears ringing tone | [M] | D5, D18, H10 | D.3 |
| Second intercom call | on 82. Announced if the speaker is free, else alert 0A once. Never refused | [M1] | D16 | D.4 |
| Group page (Intercom + 70 to 79) | as a voice announce with `18=3`; the pager hears nothing. A lift turns it into an intercom call | [M] | D7, D17, D19, D20 | D.5 |
| Loudspeaker page | by code: nothing. By button with Intercom live: the button's lamp 1 until the call ends | [M1] | D12, D23 | D.6 |
| Manual Signaling | a station's Auto Dial button, Intercom not live: the target gets alert 05 (01 off hook) and the presser's station lamp 8 while the key is held; the presser gets nothing | [M] | D8-D10, D22 | D.7 |
| Auto Dial button with Intercom selected | places the intercom call (Chris; not captured) | [M1, Chris] | D11 | D.9 |
| Calls that do not go through | nothing after the digits. Busy tone: Do Not Disturb, empty jack, own number. Error tone: impossible number | [M], tones [M1] | D15, D21 | D.8 |
| Messages | Send Message, then a station's Auto Dial button: that lamp 2 at the attendant, `8F=1` at the station. The station's Message key clears both | [M] | D13, D14 | D.10 |

### E. Dialling memories

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Last Number, Saved Number, speed-dial codes off hook | silent; the control unit dials | [M] | E1, E2, E4, E5 | E.1, E.3, E.4 |
| Outside Auto Dial button, or `#60`-`#99`, on hook | the control unit switches the speaker on and takes the selected line (R5, R3), 175 to 275 ms after the key; then dials (R10) | [M] | E3, E6 | E.2, E.3 |
| Pause and stop in a stored number | no word. Pause: R10. Stop: sending halts, line up; a second press sends the rest | [M], second press [M1] | E7, E8 | E.2 |

### F. Programming at a set

Entry, exit and the reminder are R11. Keys that are answered in program mode:

| Key | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Line button | that line's ring option steps 6 -> D -> 4 -> 6 | [M] | F3 | F.2 |
| Speaker | personalized ring steps 4, 5, 6, 7, 0, 1, 2, 3; one extra reminder word at once with the new choice (83, A3, C3, E3, 03, 23, 43, 63) | [M] | F4 | F.3 |
| Intercom | Voice Announcement Disable toggles: `81=0` / `81=1` | [M] | D6 | F.4 |
| Administer, first key, attendant | administration (G) | [M] | G1 | G.1 |
| Anything else | silent: features onto buttons, speed dials, `**` + line buttons for the selection order (line buttons after `**` do not step the ring option until four are entered) | [M] | F5, F7, F12, F14 | F.5, F.7 |

Outside program mode: Privacy, Do Not Disturb and Auto Answer buttons toggle their own
lamp 1 / 0 within 50 ms [M] (F9; Seq F.6). A feature lives on one button: programming it
onto a second removes it from the first [I] (F6). Leaving P while off hook leaves the
station without a selected line until it hangs up [M1] (F8). The code list is in Seq F.5.

### G. Administration (attendant set)

| Feature | What happens | Tag | Rows | Seq |
|---|---|---|---|---|
| Entry | option switch 1 at Admin, T/P at P, then Administer or `#01` as the first key: `81=3`, `A1=2`, line lamps 4 then 0, `81=2`; the reminder stops. Ignored with the switch at Normal or after any other key. Other stations see the attendant as busy | [M] | G1, G2, G12, G15, G18 | G.1 |
| Select a station | its Auto Dial button or its number: that lamp 1, its lines 1, `81` = its restriction | [M] | G3, G16, G20 | G.2 |
| Line assignment | a line button toggles the line for the station (1 / 0). Refused while the station uses the line: alert D6, no change. A restored line is skipped by line selection until `**` is redone | [M] | G4, G5, G19 | G.3 |
| Restriction | first Intercom button steps `81`: 3 none, 2 outward, 6 toll | [M] | G7 | G.5 |
| Button-free (`*31` / `*32` / `*34`) | station lamp 8 / 4 / 1 | [M1] | G10 | G.6 |
| Transfer Return count (`*2n`) | silent, and only with no station selected; with one selected it clears the selection and does not take | [M1] | G6 | G.4 |
| Paging group (`*7n`) | members' lamps 1; a station button adds or removes; a fourth member is refused silently; Administer closes | [M] | G8, G17 | G.7 |
| System Speed Dial (`#60`-`#99`, `*90`, number) | silent | [M] | G9 | G.8 |
| System Reset (`*99`) | alert BE, lamps resent. Not to be run again | [M1] | G13 | G.9 |
| Exit | `A1=0`, normal picture restored | [M] | G14 | G.10 |

### H. Audio

The switching is R5. The control unit generates for intercom callers a dial tone, a
ringing tone, a busy tone, an error tone and the announce beep, and for outside lines only
DTMF or loop pulses. Alert sounds are made by the set's ringer and are on neither pair.
[M] (rows H1-H11; Seq H; figures in `SOUNDS.md`)

### I. Call restrictions

Nothing on the data pair differs for a restricted station: the line is seized, dial tone
is heard, keys are reported, no refusal is sent. The control unit withholds the DTMF.
Incoming and intercom calls are unaffected. [M] (rows I1-I4; Seq I)

| Restriction | Digits withheld |
|---|---|
| Outward | all |
| Toll, switch 6 down (Toll Prefix) | a first digit 1 or 0 |
| Toll, switch 6 up (Area Code) | a first digit 1 or 0, and a 0 or 1 in second place |

### J. Hook switch

R9. Rows J1-J5; Seq J.

### K. Switches on the control unit

Option switch 1 (down = Admin) lets the attendant enter administration; switch 6 (down =
Toll Prefix) changes the toll rule above; both are read when used, and moving them causes
no traffic. Tone / Pulse changes only what goes to the line. [M], Tone / Pulse [M1] (rows
G2, I2, I3, K1; Seq K)

## 4. Not to emulate

Seen on this bench and not behaviour of a healthy Merlin (Seq L, M; `SCENARIOS.md` N1-N7):

- **All programming is lost at power-off.** Aged memory battery on this cartridge
  (Chris). Design decision: an emulator keeps its programming. [M]
- What the house PBX gateway does: its dial tone and reorder tone, the 0.8 s before
  Automatic Hold Release (emulate "release on the line's disconnect signal"), the second
  dial tone and ring-back after Recall, hold music, pulse dialling being accepted.
- Faults of single sets (a dead lamp, a chattering P contact); weak pin 1 frames [?] (B-42).

## 5. The largest unknowns

Listed in `OPEN.md`; the ones that touch a rule above: what lamp value A looks like; what
times the hold reminder and Transfer Return, and why return times spread at one count;
the hang-up threshold between 50 and 200 ms; whether the 1.025 s tick is one clock or one
per station; the start-up wait (6.5 s in the captures; the log's 3 s was a misreading);
what a joining, a blocked or a Do Not Disturb station is itself sent.

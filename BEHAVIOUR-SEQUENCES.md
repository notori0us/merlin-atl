# BEHAVIOUR-SEQUENCES.md: the sequence bank behind BEHAVIOUR.md

This is the knowledge bank of the behaviour documents: for every feature the control words
in the order they were sent, the timings, the captures that show them, what Chris saw and
heard, and every caveat and unexplained case. Read `BEHAVIOUR.md` first: it states the
rules and names a section of this file (for example "C.6") wherever a detail is wanted.
`SCENARIOS.md` names the same section numbers in its "Section" column. Section numbers
here are stable; add rows to a section, do not renumber.

Since 2026-12-07 the bank is tables: one row per case, with the words, the tag and the
captures. A rule that `BEHAVIOUR.md` states (R1 to R11, the lamp tables, the timer table)
is not stated again here; section 0 holds only the measurements behind those rules.
Sections A to K follow the letters of `SCENARIOS.md`; L and M cover the memory loss at
power-off and the other things that belong to this bench and are not to be emulated.
Everything was measured on one bench (`BENCH.md`): one 410, four set models, two outside
lines on a house PBX gateway.

## How to read this file

- **Columns.** "Case" is the situation or the user's action. "Words and timing" is what
  the control unit sent, in order. "Tag" is the provenance of the row. "Evidence" is the
  captures, by id. A row "Not captured" or "Open" marks a gap; the list of open questions
  is `OPEN.md`.
- **Wire-level definitions live in `PROTOCOL.md`** and are not repeated here: the frame and
  its CRC, the control word (phase bit, filler, lamp scan), the lamp address map, the lamp
  value table (what 0 to F look like), address 18 (audio control), the alert code table,
  the status word and the key codes. What each alert and tone sounds like is in
  `SOUNDS.md`, looked up by alert code or tone name.
- **Notation.** `83=3` means "the control unit sends lamp address 83 the value 3".
  `83=3,1` means two words in that order. "3 -> 1 -> 8" is one lamp going through those
  values. "alert 8F" is the control word 0x008F (the phase bit is ignored). `18=4` is the
  audio control address. "Nothing" or "silent" means that no control word is sent beyond
  the lamp scan that runs all the time. "Marker" is the lamp of the selected line (R4).
- **Lamp addresses used in the examples** (authority: the lamp address map in
  `PROTOCOL.md`): 83, 85, 87, 89 are Lines A, B, C, D; 81 is the first (left) Intercom
  button and 82 the second; 8E is the Speakerphone lamp; 8F the Message lamp; A1 the
  Administer / Send Message button of the attendant set. An Auto Dial lamp has the address
  of whatever button was programmed for that station. In the captures these were: on line
  10, 93 = Auto Dial 10 (the attendant's own busy lamp), 94 = Auto Dial 11, 95 = Auto Dial
  12, 96 = Auto Dial 13 (factory layout); on line 11, the Auto Dial 10 lamp was 86, 9B or
  8A depending on the day's programming.
- **Names.** Station positions are "line 10 (BIS-34D)", "line 11 (10-button)" and "line 12
  (BIS-10)", which is how the sets were plugged in for most of 2026-12-06. Line 10 is the
  attendant position. Where another set was on a position the row says so. Outside lines
  are "Line A" to "Line D" with a capital letter. "Sender" and "target" are the two ends
  of a transfer; "caller" and "called set" the two ends of an intercom call.
- **Provenance tags.** [M] measured in two or more captures, [M1] measured once, [I]
  inference, [D] from a manual (not checked on the bench), [?] unknown or open. A tag
  followed by "Chris" means the observation is his eyes or ears, not the wire.
- **Evidence.** Captures are cited by their timestamp id (for example `2026-12-06_183326`),
  which `captures/INDEX.md` resolves to a file. "notes 2026-12-06 18:33" is the dated
  heading in the lab log, which `notes/INDEX.md` resolves. "Timing study" is the offline
  analysis `notes/analysis-2026-12-07/A-3_timing-study.md`.

## Contents

- 0. The measurements behind the general rules R1 to R11
- A. Link and start-up
- B. Outside lines
- C. Hold, transfer, conference, bridging, pickup
- D. Intercom, paging, signalling, messages
- E. Dialling memories
- F. Programming at a set (T/P switch at P)
- G. Administration (attendant set)
- H. Audio paths: what the control unit switches
- I. Call restrictions
- J. Hook-switch rules
- K. Switches on the control unit
- L. Power-off and memory
- M. Specific to this bench: not to emulate

---

## 0. The measurements behind the general rules

### 0.1 The set is a dumb terminal (the model, `BEHAVIOUR.md` part 1)

| Point | Measurement | Tag | Evidence |
|---|---|---|---|
| What the set reports | levels: hook switch, T/P switch and the one key that is down, for as long as it is down (75 to 225 ms for a normal press, 1.4 s seen) | [M] | every capture |
| What the set keeps | no call state and no settings. Every memory (last number, saved number, speed dials, Auto Dial numbers), every option (ring option per line, personalized ring, Voice Announcement Disable, Do Not Disturb, Privacy, Auto Answer, line selection order), every restriction, the choice of tone or pulse dialling, the Recall flash and Automatic Hold Release live in the control unit, and most of them never show on the data pair at all | [M] | notes 2026-12-06 02:23, 14:02, 15:50, 18:19, 18:55, 20:03 |
| What the set does by itself and never reports | the HFAI and Microphone buttons, the BIS-34D's four clock buttons and its display (a clock only on this system), the volume controls, the key click, the lamp flash rhythms, the lamp and ring self-test at T, the gating of the hands-free microphone | [M] | `PROTOCOL.md`, status word |

### 0.2 Reaction times (R1)

| Event | Reply of the control unit | Tag | Evidence |
|---|---|---|---|
| Key press that changes a lamp | first word 50 ms (2 polls) after the key first appears; 25 and 75 ms also seen | [M] | `2026-12-04_235323`, most captures |
| Several changes at once | one word per poll, 25 ms apart, in place of the fillers | [M] | every capture |
| Handset lifted | lamp word 125 to 175 ms after the off-hook report | [M] | `2026-12-06_153912`, `2026-12-06_182348` |
| Handset hung up | lamp word 200 to 225 ms after the on-hook report (section J) | [M] | `2026-12-06_182348`, `2026-12-06_010019` |
| Last digit of a feature code (`#3` + station, `*31`, `*70` in administration) | 25 to 75 ms after the last key | [M] | `2026-12-06_023042`, `2026-12-06_152611` |
| `#60` dialled on hook | `18=4` 175 ms after the third key goes down | [M1] | `2026-12-06_211107` |
| Outside Auto Dial button on hook | `18=4`, `8E=1`, line lamp 3 within 250 to 275 ms of the press | [M] | `2026-12-06_210659`, `2026-12-07_000014` |

The old rule of thumb "replies arrive 25 to 75 ms after the key" holds for lamp buttons
only. Sequences with built-in waits (hold of a conference, transfer return, reminders) are
in their sections; 0.7 says which.

### 0.3 Silent keys (R2)

The control unit sends no word for any of these. [M], all captures of 2026-12-06; the
pattern is stated in notes 2026-12-06 planning section ("the set only sends key codes; the
410 answers only when a lamp has something to show").

| Keys that draw no word | Limits and exceptions | Section |
|---|---|---|
| Dial-pad digits, on an outside line, on Intercom, in program mode or in administration | until the digit that completes a code, and then only if a lamp changes | B.3, D.1, F.5, G |
| The prefix keys Conference, Drop, Send Message and a button programmed as Call Pickup | the action comes with the key pressed next | C.11, C.13, D.10, C.15 |
| Transfer, Conference, Drop pressed while idle | - | C.10 |
| Message and Recall at any time | the Message key is answered only when a message lamp is on | D.10, B.15 |
| Last Number, Saved Number and every speed-dial code used off hook | used on hook, `#60` to `#99` switch the speaker on | E.1, E.3 |
| Every key of a programming sequence (button, `*` code, stored digits) | - | F.5 |
| A line button for a line the station does not have | - | B.13 |
| An Auto Dial button pressed on hook | the *other* set beeps | D.7 |
| Any press that is refused | one exception: alert D6 | G.3 |

### 0.4 The selected line and the red marker (R4)

The control unit shows the selected line by sending that line's lamp the value 2 (red), or
the red half of 3 (in use here) or 6 (ringing here).

| Case | Words | Tag | Evidence, section |
|---|---|---|---|
| Idle | the marker sits on the first idle line of the station's Automatic Line Selection order (factory order A, B, C, D; programmed with `**`) | [M] | F.7 |
| Another station takes the selected line | `83=3,1` then `85=2`; when the line is free again `83=0`, `85=0`, `83=2` | [M] | `2026-12-06_153709` |
| A call rings at this set | the ringing line takes the marker (lamp 6). If two lines ring, one has the marker (6) and the other shows 4; a newly arrived transfer takes it from an older one | [M] | C.9 |
| Delayed Ring or No Ring line; a call arriving while Do Not Disturb is on | the marker is given away again after one poll | [M] | B.6 |
| Line button pressed on hook | old lamp 0, new lamp 2 | [M] | B.1 |
| Intercom pressed on hook | `81=2` | [M] | D.1 |
| The set's own call held, handset down | the marker moves to the next idle line, so a lift seizes a new line and not the held one | [M] | C.1 |
| Every line busy | nothing carries the marker and a lift gets no reply | [M] | B.12 |
| Empty selection list | the marker sits on Intercom | [M] | B.16 |
| A line removed from the station in administration and given back | not put back into the order until `**` is programmed again | [M] | G.3 |
| On a call | the marker is the line in use (3). In a conference two lines show 3 at once, the only case with the red on two lines | [M1] | C.11 |

### 0.5 Alerts (R6)

The code table and the bit fields are in `PROTOCOL.md`; the sounds are in `SOUNDS.md`.

| Statement of R6 | Measurement behind it | Tag | Evidence |
|---|---|---|---|
| Every alert word is preceded, one poll (25 ms) earlier, by 0x0000 | 368 of 368 alert words (22 codes) in the 124 decoded captures | [M] | stated as a rule in notes 2026-12-06 22:49; recount: timing study, section 7.1 |
| One word gives one figure; the control unit repeats it | sent again every 5.125 s (205 polls) for as long as the condition lasts. Nothing is sent to stop a ring: the words simply cease | [M] | `2026-12-06_224021` |
| All ringing alerts of a capture sit on one tick of 41 polls (1.025 s) | residual against the previous tick observation of the capture inside -2 to +3 polls: ringing alerts 222 of 245, lone zeros 151 of 181; control group, alerts caused by a key at that instant: 3 of 39 (chance 15 %). Alerts of different kinds and separate calls share the phase. One tap, so one clock or one per station is not known [?] | [M] | timing study, section 2.1; for example `2026-12-06_172359`, `2026-12-06_230454` |
| A ring is every fifth tick, counted from the first alert of its run | no free-running 5.125 s grid: of 68 run starts 8 fell on a multiple of five ticks after the previous run. A ring or reminder that begins while another alert's count is running continues that count (0E then 83 in `2026-12-06_224021`; 2F then 37 in `2026-12-06_234457`; 93 then 97 in `2026-12-06_191715`) | [M]; the carry-over [M1] each | timing study, section 2.2 |
| The first alert of a run waits for the next tick | lamp word to alert word: outside ring -0.025 to +1.000 s (54 run starts), transfer ring -0.025 to +0.975 s (20), intercom ring 0E +0.675 to +0.975 s (3), 8B / 93 / 0A +0.125 to +0.925 s (11), program reminder -0.125 to +0.900 s after the first line-lamp word (55). Negative: the tick fell while the lamp words were going out and the alert precedes its lamp word | [M] | timing study, section 3 |
| Repeat gaps: 202 to 208 polls (5.050 to 5.200 s) in 158 gaps | short gaps are the first gap of a run (22 of 23): the first alert goes out 1 to 3 polls after its tick because lamp words go first. Long gaps are the tick slipping late by 1 to 3 polls; it never returns. Mean tick 41.07 polls, mean ring period 5.134 s; slips are twice as frequent while keys or the hook switch are worked at the tapped set. No link to the phase bit or the scan position | [M]; cause (a busy control unit) [I] | timing study, sections 2.3, 2.4 |
| Lone 0x0000 on the tick (no alert follows; not the scan's own) | at the first tick after the set goes off hook, ringing or not (153 of 173 lifts, 5 to 45 polls later); one ring period after a once-only 8B, 93 or 0A, where the repeat would have been; 58 others, most on the tick, cause unknown [?] | [M] | timing study, sections 7.2, 7.3 |
| Lone 0x0000 off the tick | before the lamp words of an arriving transfer, a returning transfer or an intercom ring (21; the alert then follows on the next tick with its own 0x0000); on release of a signalling key (20) | [M] | timing study, section 7.3 |
| The signal-beep codes 05 and 01 are different | the tone lasts until the next 0x0000 word, which the control unit sends when the signalling key is released | [M] | D.7 |
| Full and subdued forms | bit 2 of the type is cleared for a set that is off hook or whose speaker is carrying a voice announcement: 8F / 8B, 97 / 93, 96 / 92, 0E / 0A, 05 / 01. The subdued ring forms 8B, 93 and 0A were each sent once where the full form would have repeated | [M] for the five pairs; the reading of bit 2 is [I] | B.9, C.7, C.3, D.3, D.7 |
| Ring-type alerts carry the called station's personalized ring in the top three bits | captured for the reminder (03 to E3), the outside ring (8F with ring 4, 2F with ring 1) and the transfer ring (97, 37). The intercom beep (0E, 0A), the signal beep (05, 01), the refusal ring D6 and the confirmation BE do not follow it | [M] | `2026-12-06_233356`, `2026-12-06_234331`, `2026-12-06_012437` |

Where each alert is used:

| Alert | Used for | Repeats | Section |
|---|---|---|---|
| 8F (type 0F) | outside call ringing at an idle set | every 5.125 s | B.5 |
| 8B | second outside call while the set is off hook (call waiting) | once | B.9 |
| 97 (type 17) | transferred call ringing; same code when a transfer returns to its sender | every 5.125 s | C.5, C.6 |
| 93 | start of an announced transfer, while the speaker carries the announcement | once | C.7 |
| 96 (type 16) | hold reminder to a set that is on hook; Line Request notice that the line is free; reminder to the sender when Transfer Return is off | reminder about every 62.8 s; the others once | C.3, B.10, C.6 |
| 92 | hold reminder to a set that is off hook | once seen | C.3 |
| 0E | intercom call to an idle set with Voice Announcement Disable | every 5.125 s | D.3 |
| 0A | the same call when the set is off hook or its speaker is busy | once | D.3, D.4 |
| 05 / 01 | Manual Signaling beep, set on hook / off hook | lasts while the key is held | D.7 |
| 83 (type 03) | program-mode reminder | every 5.125 s | F.1 |
| D6 | administration refusal (line in use) | once per refused press | G.3 |
| BE | two-beep confirmation of System Reset | once | G.9 |

### 0.6 Busy lamps and Auto Dial lamps (R7)

A button programmed as Auto Dial for a station (`*6` + station number; the attendant set
has them for 10 to 29 from the factory) doubles as that station's status lamp.

| Value | Meaning | Tag | Evidence |
|---|---|---|---|
| 0 | idle | [M] | `2026-12-06_001556`, `2026-12-06_023311`, `2026-12-06_212132`, `2026-12-06_195855` (all rows) |
| 1 | the station is off hook, on its speaker, or (for the attendant) in administration mode | [M] | |
| 8 | the station is calling, announcing to, paging or signalling this set | [M] | |
| 2 | a message has been sent to it (attendant set only) | [M] | |
| 3 | busy and message sent together | [M1] | |
| nothing | a set shows nothing for a station it has no Auto Dial button for: no lamp marks who is calling. Do Not Disturb, Privacy and restrictions of another station are never shown | [M] | |

In administration the same lamps mean something else (section G).

### 0.7 Timers (R10): where each is measured

The values are in R10 of `BEHAVIOUR.md` and are not repeated; this table says which
section holds the runs behind each one.

| Timer | Section |
|---|---|
| The 1.025 s tick; repeat of ringing alerts (8F, 97, 0E, 83); first alert after the lamp word | 0.5 |
| Delayed Ring | B.6 |
| Hold reminder, first and repeat | C.3 |
| Transfer Return, count 1 / 3 / 5; reminder to the sender when it is off | C.6 |
| Automatic Hold Release (about 0.8 s after the far end hangs up, gateway dependent; [M1], link [I]) | C.4 |
| Hold of a conference, second step | C.12 |
| Failed Call Pickup | C.15 |
| Caller's intercom ringing tone | D.3 |
| Feature lamps blanked in program mode | F.1 |
| Stored-number dialling | E.2 |
| Hang-up acceptance (50 ms ignored, 200 ms accepted; [M1]) | J |
| Set stops answering | A.3 |

---

## A. Link and start-up

The frame, the poll period and the flag bits are defined in `PROTOCOL.md` (link layer).
This section gives the order of events an emulator has to reproduce.

### A.1 Control unit powers up

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| No set answering | one word 0x0000; 0.65 s with no polls; one word 0x1000; twelve polls of 0x9000 (the not-answered flag on 0x1000); then fillers only. About 5 s after the first word, `19=0` and `18=5` are sent once. No lamp scan runs while nobody answers | [M] | `2026-12-05_133529`, `2026-12-05_222201` |
| A set attached and answering | 0x0000 (answered), 0.67 to 0.68 s with no polls, 0x1000, then fillers; no 0x9000 words. A set answers the very first poll, so a set comes up faster than the control unit | [M] | `2026-12-05_002832`, `2026-12-06_204241` |
| The same, one different start | 0x0000 three times (at 0 s, 1.66 s and 1.90 s after power-on, silence between), then fillers | [M1], read from the decoded capture; not in the lab log | `2026-12-06_204825` |
| Time until the first lamp words, 2026-12-06 | 6.52 s and 6.74 s after the 0x0000 (first quoted as 6.6 and 6.8 s), although the T/P switch had been at P for 3 to 4 s by then. In both, `19=0` and `18=5` came first (5.5 and 5.8 s after power-on, sent twice), then the lamps | [M] | `2026-12-06_204241` (6.6 s), `2026-12-06_204825` (6.8 s) |
| The same, 2026-12-05, as the log has it | "about 3 s of filler-only polls before the lamp scan resumes" (3.7 s after power-on); log entry 2026-12-05 00:28 | a misreading: the file reads 6.45 s (next row) | `2026-12-05_002832` |
| The same capture, read again from the decoded text | only fillers from the 0x1000 word until 6.45 s after power-on, which agrees with the 2026-12-06 figures and not with "about 3 s". The set was at P the whole time and the switch went to centre 1.3 s before the first lamp word, so that capture cannot say whether the wait ended by itself | [M1], cause of the wait's end [?] | `2026-12-05_002832` |
| Power-off | polls simply stop. Off times in the captures were 6.9, 9.8 and 14.1 s. What a power-off does to the programming of this unit: section L | [M] | the three power-up captures |

For an emulator: a lamp scan that starts 6.4 to 6.8 s after power-on is
inside what has been seen; a set tolerates fillers for any length of time.

### A.2 A set starts answering (plugged in)

The control unit polls every jack whether or not a set is there.

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| First reply arrives | within 50 ms: `80=0`, `90=0`, `A0=0`, the word 0x0000, then `93=0` and the selected-line lamp `83=2` (as seen on jack 10), `18=5`, `19=0`. Then the ordinary 39-word lamp scan, repeated for as long as the set answers. The same list is sent to every set model; the scan is not tailored to the set | [M] | `2026-12-05_133529` 10-button, `2026-12-05_134154` BIS-10, `2026-12-05_222201` BIS-34D, `2026-12-05_223640` 34-button |
| The same, other order | `19=0`, `18=5` first, then the three clear words | [M1] | `2026-12-06_190225` |
| Plugged in with T/P at P | the same sequence, followed at once by the program-mode picture (`81=1`, line lamps 6) and the reminder alert 83, which came 0.65 s after the first reply | [M1] | `2026-12-06_190225` |
| Plugged in with T/P at T | fillers only for as long as the switch stays at T (5.8 s in the capture: 240 fillers, no lamp word). 50 ms after the switch leaves T the attach sequence is sent. The set's lamp and ring test runs meanwhile without any help from the control unit | [M1] | `2026-12-06_190225` |
| T held with the data pair open | not tested | [?] | - |

### A.3 A set stops answering (unplugged)

After the first missed reply the control unit sets the not-answered flag (bit 15) on its
next words, whatever they are, and then gives up.

| Case | Words | Tag | Evidence |
|---|---|---|---|
| BIS-10 unplugged | ten flagged words (two 0x9100, eight 0x8100). The two polls before them were lost in the unplug transient | [M1] | `2026-12-05_134154`; notes 2026-12-05 13:41 |
| 10-button unplugged, twice | twelve flagged words. The first time the flag rode on a lamp word that was due (0x89C0, then 0x99C0 after the phase bit flipped), the second time on fillers | [M] | `2026-12-06_190225`; notes 2026-12-06 19:02 |
| After the flagged polls | a few more scan words, then `19=0` and `18=5`, then fillers only: no lamp scan for an empty jack | [M] | both |

Both counts are measured; twelve is also the number of 0x9000 words at power-up.

### A.4 Idle

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Idle set | the lamp scan, the selected-line lamp at 2, `18=5`, fillers on every other poll, the phase bit toggling every 20 polls. Nothing else | [M] | every capture |

### A.5 T/P switch at T (test)

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Switch held at T (spring-loaded [D]) | the set reports status bit 11 for as long as it is held. The control unit sends nothing in reply. All lamps flash and the set rings continuously with its default ring (Chris, 2026-12-08; which ring that is was not recorded): the test is local to the set | [M1], Chris for what it looks and sounds like | `2026-12-05_133529`, `2026-12-05_134154` |
| Switch passing through T on its way back from P | often 75 to 500 ms at T; the control unit ignores that too | [M] | F.1 |

---

## B. Outside lines

### B.1 Selecting a line while on hook

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Line button pressed with the handset down | 50 ms after the key appears: old line lamp 0, then new line lamp 2, 25 ms apart | [M] | `2026-12-04_235323`, `2026-12-06_192356` |
| The button of a line that is busy elsewhere | starts a Line Request | - | B.10 |
| The button of a held call | selects that call | - | C.2 |

### B.2 Going off hook and on hook on the selected line

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Lift | the selected line's lamp 2 -> 3, 125 to 175 ms after the off-hook report. The line is seized and the handset gets the line's dial tone | [M] | `2026-12-04_235829`, `2026-12-06_022000`, `2026-12-06_155053` |
| Hang up | 3 -> 2, 200 to 225 ms after the on-hook report | [M] | the same |
| The same at the attendant position (line 10) | the set's own Auto Dial 10 lamp is written as well: `93=1` just before the line lamp on the lift, `93=0` on the hang-up. This is the ordinary busy lamp of station 10 on the button that is Auto Dial 10 by default | [M] for the words, [I] for the reason | `2026-12-06_224935`, `2026-12-07_000014` |
| Line 10 after that button had been reprogrammed (`*66`, 2026-12-06 21:04) | the `93` word was no longer sent; after the next power-off had restored the default it was sent again | [M] | `2026-12-06_211530` (not sent); `2026-12-06_224935`, `2026-12-07_000014` (sent again) |
| An ordinary station | the line lamp only | [M] | `2026-12-05_222201`, `2026-12-06_154242` |

### B.3 Dialling on an outside line

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| A digit is pressed | one key code in the status word for as long as the key is down (150 to 200 ms typical). The control unit sends the set nothing: no word for dial tone, for a digit, for the far end answering | [M] | `2026-12-06_022000` |
| What the user hears | dial tone is the line's own audio passed through. The control unit turns each key into DTMF (or loop pulses, K.3) on the line, and the user hears the DTMF in the handset; the dial tone stops when the first digit starts. The handset hears DTMF even on a line jack with nothing plugged in | [M] | `2026-12-06_212551`, `2026-12-06_220146`; frequencies, levels and lengths in `SOUNDS.md`, DTMF |

An outgoing call is therefore the same lamp sequence as answering: 2 -> 3 and back.

### B.4 Speakerphone

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Speaker key (4C) on hook | `18=4`, `8E=1`, line lamp 2 -> 3 (line 10 also `93=1`, sent second). The line is seized on the speaker | [M] | `2026-12-04_235829`, `2026-12-05_133529`, `2026-12-06_185941` |
| Second press | `18=5`, `8E=0`, line lamp 2 (`93=0`) | [M] | the same |
| Answering with the Speaker key | the same words, the line lamp going 6 -> 3 | [M] | `2026-12-06_143850`, `2026-12-06_173954` |
| Speaker pressed during a handset call | `18=4`, `8E=1`; the line lamp does not change; handset and speaker both play | [M1] | `2026-12-06_181731`; notes 2026-12-06 18:17 |
| Handset then hung up | `18=5` and, one poll later, `18=4`; `8E` stays 1; the call stays up on the speaker | [M1] | `2026-12-06_181731` |
| Handset lifted during a speaker call | `18=5`, `8E=0`, sent by the control unit with no key press; the call is on the handset only | [M] | `2026-12-06_181731`, `2026-12-06_022613`, `2026-12-06_210659` |
| Reading | address 18 switches the speaker only; the handset path follows the hook switch inside the set. No value of 18 other than 5 and 4 appears in any of this | [I] | - |

### B.5 Incoming outside call on a line set to Ring

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Lamp, the line is the set's selected line | 2 -> 6 | [M] | `2026-12-05_232746`, `2026-12-06_191715` |
| Lamp, another line, the selected line idle | that lamp 4, the old selected-line lamp 0, then that lamp 6: the marker moves to the ringing line (`85=4`, `83=0`, `85=6`) | [M] | the same |
| Ring | the word 0x0000, then the outside-ring alert (type 0F with the station's ring choice: 8F for ring 4, 2F for ring 1), repeated every 5.125 s until the call is answered somewhere or the caller gives up. Nothing else is sent: no audio-control change, nothing for the display | [M] | `2026-12-05_235934`, `2026-12-06_233356` |
| First ring against the lamp word | it waits for the next 1.025 s tick (0.5): -0.025 to +1.000 s (the longest in `2026-12-06_181937`). The 2026-12-05 statement "25 ms later" came from one capture | [M] | 54 run starts; timing study, section 3 |
| Caller gives up | line lamp 0 and the marker returns to its idle place (`83=0`, `85=0`, `83=2`) | [M] | `2026-12-05_234909` |
| A second line rings while the first still rings (set on hook) | the second lamp shows 4, no extra alert is sent, one alert stream serves both. When the first is answered at another station the marker moves to the other ringing line (`85=6`) | [M1] | `2026-12-06_194818` |
| Answer | lift (6 -> 3) or Speaker key (B.4). The alerts simply stop; after a lift a lone 0x0000 goes out on the next tick (0.5). A lift answers a ringing line even when the station's selection list is empty (B.16) | [M] | - |

Sounds: `SOUNDS.md`, alert 8F (and the personalized forms).

### B.6 Delayed Ring, No Ring and Do Not Disturb at the called set

The ring option of each line at each station is set in program mode (F.2). What Do Not
Disturb does to intercom calls and transfers is in D.8 and C.8.

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Delayed Ring | the call arrives as lamp 6 for one poll (25 ms), then 4, and the red marker moves to the next line (`85=2`); no alert. 8.9 s later the marker comes back (`85=0`, `83=6`) and the outside-ring alert starts 0.7 s after that, then every 5.125 s: the first ring is 9.6 s after the call appeared, two ring cycles later than on a Ring line. A lift during the delay takes the other line, not the ringing one (as the Administration Manual's troubleshooting table says [D]) | [M1] | `2026-12-05_234746` |
| No Ring | the same first three words (6 for one poll, 4, marker away), then nothing until the caller gives up (`83=0`, `85=0`, `83=2`) or the user presses the line button | [M1] | `2026-12-05_234909` |
| Do Not Disturb on at the called set | a button programmed `*71` toggles it; its lamp shows 1 while it is on (`9C=1` in the capture). An outside call is then handled exactly like No Ring on every line: 6 for one poll, 4, marker moved, no alert for the whole call | [M1] | `2026-12-06_001108` |

### B.7 What an idle set sees of other stations

[M] for all rows (`2026-12-05_004954`, `2026-12-05_222201`, `2026-12-06_153709`).

| The other station | Words at this set |
|---|---|
| Goes off hook | its Auto Dial lamp here = 1, if this set has one |
| Takes the line this set had selected | that line lamp 2 -> 3 -> 1 (green only, in use elsewhere) and the next line in this set's order gets 2. When it lets go: `83=0`, `85=0`, `83=2` |
| Holds a line | that lamp = 5 (C.2) |
| Presses Transfer | also 5 (C.5) |
| Joins this set's call | F (C.14) |

### B.8 Changing lines during a call

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Another line button without Hold | the current line is released, lamp 3 -> 2 -> 0, and the new line is taken, lamp 1 -> 3 (from 8 or 4 or 0 through 1 to 3) | [M] | `2026-12-06_005158`, `2026-12-06_190557` |
| Intercom pressed while off hook on a live line | the line is released with no hold (`83=3,2,0`) and Intercom is taken (`81=1,3`) | [M] | `2026-12-06_022902`, `2026-12-06_140832`, `2026-12-06_185503` |

### B.9 Call waiting: a second outside call while off hook

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Second call arrives | the new line's lamp goes to 4 (the marker stays on the line in use). The subdued ring 8B follows once, 0.125 to 0.6 s later | [M] | `2026-12-06_005158`, `2026-12-06_005634`, `2026-12-06_224935` |
| While the set stays off hook | no further alert for that call: in one capture the lamp stayed at 4 for 32 s without one, until the caller gave up (lamp 0) | [M] | the same |
| Taking it | Hold (first line to 8), then the second line's button (4 -> 1 -> 3) | [M] | the same |

Sound: `SOUNDS.md`, alert 8B.

### B.10 Line Request

| Case | Words | Tag | Evidence |
|---|---|---|---|
| On hook, the button of a line in use at another station (lamp 1) | the old selected-line lamp 0 and the busy line's lamp 1 -> 3: the marker is put on the busy line | [M1] | `2026-12-06_000351` |
| The other station hangs up | 0x0000, alert 96 once, the other station's busy lamp 0, and the line lamp 2: the line is free and selected. Chris: "short lil ring as a notice the line is free" | [M1] | `2026-12-06_000351` |
| Cancelling a request | not captured | [D], User's Guide p. 5 | - |

Sound: `SOUNDS.md`, alert 96.

### B.11 A line jack with nothing connected

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| A line with nothing plugged into its jack | behaves like any other on the data pair: it can be selected and seized (lamp 3, silence in the handset), dialled on (the DTMF is heard), held (lamp 5 elsewhere) and conferenced. The control unit does not test for a live line | [M] | `2026-12-06_182924`, `2026-12-06_200005`, `2026-12-06_220146` |

### B.12 Every line busy

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| All of the station's lines in use or held elsewhere (lamps 5, 5, 5, 1 in the capture) | no lamp is at 2 and the Intercom lamp stays 0: the set has no selected line | [M1] | `2026-12-06_200005` |
| Lift, and hang-up | no control word at all; the handset is silent (Chris). There is no fall-back to Intercom | [M1] | the same |
| A line held elsewhere | can still be taken by its own button after lifting (5 -> 1 -> 3) | [M1] | the same |

### B.13 A line the station has no button for

A line removed from the station in administration (G.3). A call on such a line is
invisible on the lamps for its whole life; the only words are the alert and the marker
leaving and returning. [M1] for all rows (`2026-12-06_190557`).

| Case | Words |
|---|---|
| Its button is pressed | the key code is still reported; the control unit sends nothing, and never writes that lamp with anything but 0. The "chirp" the user hears is the set's own key click |
| A call rings on that line | this set is sent nothing |
| A call on that line is transferred to this set | the idle marker goes off (`87=0`) and the transfer ring (alert 97); **no lamp is lit anywhere**. Lifting, Hold and hanging up draw no control word, except that the marker returns on hang-up |
| The held call is retrieved with `#*` after lifting | the action comes on the `*`, when the line the set had seized meanwhile is released (`83=2,0`). The retrieved call again has no lamp |
| `#*` on a button-free set | not captured [D, User's Guide] |

### B.14 Button-free operation, seen at the set

A station set to button-free operation in administration (`*31` with ringing, `*32`
without, G.6). [M1] for the captured rows (`2026-12-06_153237`, 10-button set).

| Case | Words |
|---|---|
| The setting takes effect | the selected-line lamp goes 2 -> 0, and all line lamps stay dark |
| Off hook and on hook | no control word. The user gets dial tone on lifting (Chris): line choice and connection happen inside the control unit |
| Incoming call (with `*31`) | announced by the outside-ring alert alone; answering draws no word |
| `*34` | puts the selected-line lamp back (0 -> 2) |
| Incoming call at a `*32` set | not captured [?] |
| A button-free 5-button set | "only transferred and intercom calls ring" [D, Service Manual] |

### B.15 Recall

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| Recall (key 4E) during an outside call | no control word of any kind: the line lamp stays 3 and 18 stays 5. The user hears a new dial tone | [M] for the silence | `2026-12-06_181937` |
| The same with a second set bridged on the call | no control word, the lamp stays F; the bridged set was off the call 2.5 to 3 s later (whether it hung up or was dropped is not known) | [M] for the silence | `2026-12-06_212132` |
| What goes to the line | a timed flash; its length would need a scope on the line jack | [I], length [?] | - |
| What followed on the bench (dial tone, the call ringing back after the hang-up) | the gateway's doing | - | section M |

### B.16 An empty Automatic Line Selection list

After `**` with no line button (F.7) the station's idle state is "Intercom selected":
`83=0`, `81=2`.

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Lift | `81=3` and intercom dial tone. Dialling a station number then places an intercom call with no Intercom press (Chris: "1, 0 did speaker page with announce"). Hang up: `81=2` | [M] | `2026-12-06_185139`, `2026-12-06_202901` |
| A line rings | still answered by lifting (`83=6` -> 3) | [M] | the same |
| When the change shows | at once on leaving program mode in `2026-12-06_202901`; in `2026-12-06_185139` the marker stayed on Line A until the next call had ended. Not explained | [?] | both |

---

## C. Hold, transfer, conference, bridging, pickup

### C.1 Hold

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Hold (key 63) while off hook on a line | the line's lamp goes 3 -> 7 -> 3 -> 1 -> 8 inside 100 ms, the first word 75 to 100 ms after the key. It ends on 8 (green rapid flash; Chris: "flashing fast"). The same sequence with and without a live outside call on the line | [M] | `2026-12-05_222909`, `2026-12-05_232746`, `2026-12-06_183326`, `2026-12-06_225745` |
| The holder hangs up | the red marker moves to the next idle line (`85=2`) and the held lamp stays 8 | [M] | the same |
| Hold on a call that has no lamp at this set (B.13) | no word | [M1] | `2026-12-06_190557` |

### C.2 Held calls: other stations, retrieving, lamp value A

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Every other station with that line | its lamp at 5 (green wink: "solid with blinks", Chris) from the moment Hold is pressed | [M] | `2026-12-05_222201`, `2026-12-05_222909`, `2026-12-06_200005` |
| The holder retrieves it after hanging up | lift (the set seizes the next idle line, `85=3`), press the held line's button: the seized line is released (`85` -> 0) and the held line goes 8 -> 1 -> 3 | [M] | `2026-12-05_232746`, `2026-12-06_224935` |
| The holder never hung up | the line button alone gives 8 -> 1 -> 3 | [M] | the same |
| Another station takes it | that station, off hook, presses the line's button: its lamp 5 -> 1 -> 3; the holder's lamp goes 8 -> 1 | [M] | `2026-12-05_222909`, `2026-12-06_200005` |
| The holder presses the held line's button with the handset down | the selected-line lamp goes 0 and the held line's lamp goes to **A** (`85=0`, `83=A`) and stays there (0.85 s and 0.58 s in the two captures) until the handset is lifted, when it goes A -> 3. What A looks like was not asked; "red plus green rapid flash" is a guess | [M] for the words, [?] for the look | `2026-12-06_211530`, `2026-12-07_000014` |
| Lifting without pressing the held line's button | never touches the held call: it seizes the next idle line | [M] | section J |

### C.3 Hold reminder

While a call stays on hold the control unit reminds the holder with the short attention
ring: **alert 96 if the set is on hook, 92 (the subdued form) if it is off hook**, each
preceded by 0x0000 and with no lamp change. It repeats for as long as the call is held;
nothing else is sent in between. [M]

| Capture | Holder's hook state | First reminder after the Hold key | After the hang-up | Code | Repeats seen |
|---|---|---|---|---|---|
| `2026-12-05_235934` | on hook | 60.1 s | 58.9 s | 96 | capture ended |
| `2026-12-06_183326` | on hook | 62.05 s | 59.87 s | 96 | after 62.85 s and 62.80 s |
| `2026-12-06_224935` | off hook (never hung up) | 58.82 s | - | 92 | call retrieved 14 s later |
| `2026-12-06_225745` | on hook | 62.60 s | 61.65 s | 96 | capture ended |

| Finding (timing study, section 4.2) | Tag |
|---|---|
| The timer does not start at the hang-up: the 92 of `2026-12-06_224935` came with the handset off the cradle throughout. From the Hold key the three on-hook cases still spread over 2.4 s | [M1] |
| Reminders are not on the 1.025 s tick (phases 37, 9, 20 in `2026-12-06_183326`), and the repeat (2514 and 2512 polls) is no multiple of the tick, the ring period, the lamp scan or the phase-bit period | [M] |
| Every first reminder is shorter than the repeat, by 0.2 to 4.0 s | [M] |
| What times it is open; a second, slower beat is a hypothesis (`OPEN.md` B-26, A-16) | [?], [I] |

An emulator that sends the first reminder about 60 s after Hold and then one every 62.8 s
is inside the measured range. The manuals say "rings periodically" and "every minute" [D].
Sounds: `SOUNDS.md`, alerts 96 and 92. The same alert 96 goes to the sender of a transfer
when Transfer Return is off (C.6).

### C.4 Automatic Hold Release

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| The far end of a held outside call hangs up | the control unit drops the call by itself: the holder's line lamp goes 8 -> 0 and the red marker returns to that line (`83=0`, `85=0`, `83=2`). No alert | [M1] | `2026-12-06_180552` |
| A held leg of a conference | released the same way (`85=0` with no key pressed) | [M1], reading [I] | `2026-12-06_182924` |
| Delay on the bench | about 0.8 s after the caller hung up, which is the length of the loop-current interruption the gateway sends as its disconnect signal. So the 410 acts on a loop-current cut of 800 ms; the shortest cut it accepts is not known | [I] for the link; the answer time at the gateway was not measured | - |

### C.5 Transfer (plain): both ends

The rule that separates the two kinds of transfer: Transfer + station number = plain
transfer; Transfer, **Intercom**, station number = announced transfer (C.7). [D, User's
Guide p. 6; M, `2026-12-06_191715`, where both were done one after the other]

| End | Case | Words and timing | Tag | Evidence |
|---|---|---|---|---|
| Sender | Transfer (key 62) on a live call | the line lamp goes 3 -> 7 -> 5 -> 8 inside 75 ms, so the call is parked like a held call | [M] | `2026-12-05_233244`, `2026-12-06_003027`, `2026-12-06_171555` |
| Sender | The station number is dialled (no Intercom press) | no word for the digits. The sender cannot stay on the line ("transfer just dumps it", Chris) | [M] | the same |
| Sender | Hangs up | the marker moves to the next idle line and the transferred line stays at 8 while it rings at the target | [M] | the same |
| Sender | The target answers | the sender's lamp for that line goes to 1 | [M] | the same |
| Sender | A second Transfer press while the call is parked | no word | [M] | the same |
| Target | The sender presses Transfer | a set that has the line sees its lamp go 1 -> 5 (0.7 to 1.9 s before the rest) | [M] | `2026-12-06_153912`, `2026-12-06_002638`, `2026-12-06_191715` |
| Target | The last digit is dialled | line lamp 4, the idle marker's lamp 0, line lamp 6 (the transferred call is now this set's selected, ringing line), and the transfer ring: 0x0000, alert 97, then 97 every 5.125 s. The first 97 waits for the next tick (0.5): -0.025 to +0.975 s after the lamp word | [M] | the same |
| Target | Lifts the handset | answers: 6 -> 3 | [M] | the same |
| Target | The sender takes the call back first | the target's lamp goes to 1 and the alerts stop | [M] | the same |
| Target | Ring choice | type 17 carries the target's ring choice: 97 with ring 4, 37 with ring 1 | [M] | `2026-12-06_234331`, `2026-12-06_234457` |

Sound: `SOUNDS.md`, alert 97.

### C.6 An unanswered transfer returns to the sender (Transfer Return)

After a number of rings set in administration (`*21` to `*29`; `*20` = never; factory
value 3 [D]; section G.4) an unanswered transfer also rings back at the sender.

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| At the sender | the lamp has been at 8 since Transfer. On return: line lamp 4, the marker's lamp 0, line lamp 6, and alert 97 on the next tick (0.05 to 0.625 s later), repeated every 5.125 s. It is the same code as the transfer ring. Lift: 6 -> 3 | [M] | the runs below |
| At the target | nothing marks the return. Alert 97 goes on unchanged (seven in a row; the two long gaps after five of 5.125 s, 208 and 206 polls, are ordinary slips of the tick (0.5), not a trace of the return). The call then rings at both sets, out of step with each other (Chris), and either can take it | [M] | `2026-12-06_002638` |
| What the timer runs from | the last dialled digit, not the sender's hang-up. With count 1 the return came before the sender had hung up | [M] | `2026-12-06_173829` |
| Transfer Return off (`*20`) | the call never returns; the target keeps ringing for as long as it is left. The sender gets alert 96 once, 61.225 s after the first poll that shows the Transfer key (61.05 s after `83=8`; 60.4 s after the last digit, 59.8 s after its hang-up), 13 to 14 polls off the tick, which is the hold reminder of C.3 applied to the parked call. The sender takes the call back with its line button (`83=1,3`) | [M1] for the word, [I] for the name | `2026-12-06_174738` |

The runs:

| Count | Capture | Return after the last digit | What was heard |
|---|---|---|---|
| 1 (`*21`) | `2026-12-06_173829` | 0.65 s | "started ringing back immediately, maybe 1 ring" |
| 3 (`*23`) | `2026-12-06_173551` | 12.70 s | three rings at the target |
| 3 (not set that day; see below) | `2026-12-06_171555` | 14.2 s (from the second dialling) | - |
| 3 (same) | `2026-12-06_172359`, plain transfer | 15.75 s | - |
| 3 (same) | `2026-12-06_172359`, target on Do Not Disturb | 15.57 s | - |
| 3 (factory, before any `*2n` was tried) | `2026-12-06_003027` | 18.4 s (16.9 s after the hang-up) | - |
| 5 (`*25`) | `2026-12-06_173954` | 21.95 s | five rings at the target |
| off (`*20`) | `2026-12-06_174738` | no return in 58 s | target rang "10+ times" |

| Reading or caveat | Tag |
|---|---|
| About one 5.125 s ring period per count, and the number of rings heard at the target equals the count (3 and 5) | [M], Chris for the rings |
| At count 3 the delay spreads over several seconds (12.7 to 18.4 s; the 18.4 s is read from the decoded capture for this document). Not explained by the ring timing: the return is not on the sender's tick (one of seven on it) and is not a whole number of ticks or ring periods after the last digit, nor timed from the hang-up; only the alert 97 after it waits for the tick | [M] that it is not; the spread [?] |
| Within one capture the delay repeats (15.70 and 15.55 s from the release of the last digit, `2026-12-06_172359`, one target ringing and one on Do Not Disturb): a timer, not a count of rings sent to the target. Hypothesis of a slower beat: `OPEN.md` A-16 | [M1], [I] |
| Withdrawn: "in `2026-12-06_002638` the timing shift that marks the return came about 26 s after the transfer arrived". The two long gaps are ordinary slips (one of that size in 32 of 158 repeat gaps); nothing in that capture marks the return (timing study, section 4.1) | [I] |
| Withdrawn in the log itself: "the return comes at count + 2 ring periods" (notes 2026-12-06 17:23, withdrawn 17:35) and "Do Not Disturb halves the return time" (17:15, corrected 17:30) | - |
| The `*21` entered on 2026-12-06 01:12 did not take, because a station was selected at the time (G.4); the count was 3 all that afternoon | [M1] |

### C.7 Announced transfer

Sender: Transfer, Intercom, station number, speak, hang up. At the target (voice
announcements allowed), [M] (`2026-12-06_160151`, `2026-12-06_161045`,
`2026-12-06_191715`, `2026-12-06_230454`):

| Step | Event | Words and timing at the target |
|---|---|---|
| 1 | The sender presses Transfer | line lamp 1 -> 5 |
| 2 | The intercom call lands | `18=1`, `81=4`, `8E=1`, the sender's Auto Dial lamp 8, the idle marker's lamp 0, `81=6`, line lamp 4, `81=4`, and 0.4 to 1.5 s later line lamp 6. The transferred **line**, not Intercom, ends up as the selected ringing call, so lifting the handset takes the outside caller (as the manual says [D]) |
| 3 | 0.2 to 0.95 s after the speaker opened | alert 93 (the subdued transfer ring), once. Chris heard "a single ring and a beep, and the ring was quieter": the beep is the announce beep, which is audio on pins 7-8 and has no alert word |
| 4 | The sender hangs up | `18=5`, the sender's lamp 0, `81=0`, `8E=0`, then alert 97 0.3 to 0.9 s later and every 5.125 s. Lift: line lamp 3 |

Sounds: `SOUNDS.md`, alerts 93 and 97, announce beep.

### C.8 Transfers to a set with Voice Announcement Disable, Do Not Disturb, or busy

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Plain transfer to a set with Voice Announcement Disable | exactly C.5 (lamp 5, then 4, 6 and alert 97 rings) | [M1] | `2026-12-06_181526`; the file name says "announced", which it was not: corrected in notes 2026-12-06 18:15 |
| Announced transfer to a set with Voice Announcement Disable | the announce attempt becomes transfer rings at once: `81=4`, the marker's lamp 0, `81=6`, line lamp 4, `81=4`, line lamp 6, then alert 97 every 5.1 to 5.2 s. No 93, no `18=1`, no `8E=1`, no 8 on the sender's Auto Dial lamp. The Intercom lamp stays 4 for as long as the sender stays on; the sender hears intercom ringing tone. When the sender hangs up: its Auto Dial lamp 0, `81=0`; the line stays 6 and keeps ringing | [M1] | `2026-12-06_192057`, with `2026-12-06_191715` as the control with announce allowed |
| Transfer to a station with Do Not Disturb on (seen from the sender) | the line stays at 8 and the target is not rung. If Do Not Disturb is switched off the parked transfer is delivered at that moment (Chris: it "caused transfer call to start"). Otherwise it returns to the sender exactly like an unanswered transfer, with alert 97 after the Transfer Return time (15.57 s against 15.75 s without Do Not Disturb, same run) | [M] | `2026-12-06_170827`, `2026-12-06_171555`, `2026-12-06_172359` |
| What the Do Not Disturb set itself is sent | not captured | [?] | - |
| Transfer to a busy station | not captured | [?] | - |

### C.9 Two transfers ringing at one set

[M1] for all rows (`2026-12-06_194818`).

| Case | Words |
|---|---|
| A second transfer arrives while the first still rings | the newer line takes the red marker (6) and the older drops to 4 (`85=4`, `83=4`, `85=6`). Alert 97 is sent again on each arrival, so the five-tick count restarts (1.07 s, one tick, after the previous 97 in the capture) |
| Lift | answers the newer call |
| That call is hung up | the older line becomes 6 and alert 97 starts again |
| The older call returning to its own sender meanwhile | it did (Chris), with nothing on this set's wire to show it |
| A transferring station the set has no Auto Dial button for | no lamp shows it |

### C.10 Transfer, Conference or Drop pressed while idle

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Transfer, Conference or Drop while idle | the key codes 62, 6A, 6B are reported; the control unit sends nothing | [M1] | `2026-12-06_010530` |

### C.11 Conference

The Conference key (6A) draws no word; the action comes with the line button pressed
next.

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Adding a held line | that line's lamp goes 8 -> A -> 3 (A for one poll). Both lines now show 3 (Chris: "both lamps were solid red and green") | [M1] | `2026-12-06_005634` |
| Adding a free line | that line's lamp goes to 2, then 3; the user hears its dial tone together with the first party; digits dialled on it draw no word | [M] | `2026-12-06_182657`, `2026-12-06_182924` |
| A line button of a line already in the conference, pressed during the conference | nothing | [M1] | - |
| Hanging up on a two-line conference | `83=1`, `83=0`, `85=1`, `83=2`, `85=0`: both lines released | [M1] | `2026-12-06_182657` |
| Conference after Transfer; a conference with an intercom party | not captured | [?] | - |

### C.12 Hold of a conference

[M] (`2026-12-06_182657`, `2026-12-06_182924`).

| Case | Words and timing |
|---|---|
| Hold with two lines in conference | `83=7`, `85=7`, `83=3`, `85=3`, `83=1` inside 175 ms. Nothing more is sent at once: the lamp scan delivers `85=8`, `83=8` when it next reaches those lamps (in scan order between `87=0` and `81=0`, two polls apart). Hold key to `85=8`: 2.175, 1.450 and 1.150 s (1.875, 1.150 and 0.850 s after `83=1`) = the scan's distance from lamp 85 at the key plus 8 to 10 polls; about 0.2 to 2.4 s is possible. Unrelated to the phase bit and the tick (timing study, section 5). Both parties are held |
| One line button | brings the whole conference back: `85=1`, `83=1`, `83=3`, `85=3` |
| The holder hangs up | both legs stay at 8 and the marker moves to the first idle line (`87=2`) |
| The far end of one leg ends its call | that leg clears by itself (`85=0`, Automatic Hold Release) and the other line is then retrieved alone by its button |

### C.13 Drop

Drop (6B) draws no word; the next line button names the leg to drop. [M]
(`2026-12-06_005634`, `2026-12-06_182924`).

| The line named | Words |
|---|---|
| A leg of a two-line conference | that lamp 3 -> 1 -> 0; the other line stays 3 |
| The only line of the call (or the last one left) | 3 -> 2 -> 0 |
| A leg that was added but never dialled on | 3 -> 1 -> 0 as well |

### C.14 Another station joins the call (bridging) and Privacy

| Case | Words | Tag | Evidence |
|---|---|---|---|
| A second station presses the button of a line this set is talking on | this set's line lamp goes 3 -> 6 -> F (red and green alternating about once a second, Chris) and stays F while the other is on. When it leaves: F -> 6 -> 3 | [M] | `2026-12-06_010019` three times, `2026-12-06_212132` twice |
| Privacy on (default button 72 on these sets; a toggle with lamp `8A=1` / 0) | the other station's attempt changes nothing on this set; the lamp stays 3. The blocked station hears silence (Chris) | [M1] | `2026-12-06_010019` |
| Privacy switched off while the other station is still waiting on the line | it is let in at once (`83=6`, `83=F`) | [M1] | `2026-12-06_010019` |
| What the joining or the blocked station is sent | not captured | [?] | - |

### C.15 Call Pickup

`#3` + the number of the ringing station, dialled on Intercom; or a button programmed
`*85` in place of the `#3`.

| Step | Words and timing | Tag | Evidence |
|---|---|---|---|
| 1. Intercom pressed on hook while a line rings here too | the ringing line's lamp 6 -> 4 (still ringing, no longer selected), `81=2`. Lift: `81=3` | [M] | `2026-12-06_023042`, `2026-12-06_162823` |
| 2. `#3` and the station number (or the Call Pickup button, which draws no word and has no lamp of its own, then the number) | 50 to 75 ms after the last digit `81=3,2,0` and the line's lamp 4 -> 1 -> 3, all inside 100 ms. The control unit drops the intercom and connects the call. No alert, nothing special | [M] | the same |
| With nothing to pick up | `81=3,2,0` about 4.2 s after the last digit, and the set is left off hook on no line | [M1] | `2026-12-06_022902` |
| Pickup of a call that rings only elsewhere | not captured: in both captures the call also rang at the picking set | [?] | - |

---

## D. Intercom, paging, signalling, messages

### D.1 Placing an intercom call

[M] (`2026-12-05_222201`, `2026-12-05_233718`, `2026-12-06_023042`, `2026-12-06_212819`).

| Case | Words |
|---|---|
| Intercom (key 69, or the second Intercom button 61) pressed **off hook** | the line lamp is released (3 -> 2 -> 0, or 2 -> 0 if only selected) and `81=1` then `81=3` |
| Pressed **on hook** | `81=2` (Intercom selected), and `81=3` on lifting |
| Empty line selection list | Intercom is already selected and a lift gives `81=3` (B.16) |
| Digits | no word and no DTMF in the caller's ear; the intercom dial tone stops at the first digit |
| What follows for the caller | audio on pins 4-5 from the control unit: the announce beep and an open path, ringing tone, busy tone or error tone (D.2, D.3, D.8; all in `SOUNDS.md`, control-unit tones) |
| The caller's own lamps | do not show the progress of the call: `81` stays 3 until the hang-up (`81=3,2,0` or `81=2,0`, then the selected-line lamp 2) |
| First against second Intercom button | identical traffic at the called set; they do not choose between ringing and voice |

### D.2 A voice-announced intercom call arrives

Whether an intercom call is announced through the speaker or rings is a property of the
**called** set (Voice Announcement Disable, F.4); announcing is the factory state.

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Called set idle | `18=1`, `81=4`, `8E=1`, the caller's Auto Dial lamp 8, the selected-line lamp 0, `81=6`, all inside 125 ms. No alert word: the beep the user hears is audio from the control unit on pins 7-8, about 0.2 s after `18=1`, followed by the caller's voice | [M] | `2026-12-05_004954`, `2026-12-06_153709`, `2026-12-06_231453` |
| The caller hangs up | `18=5`, the caller's lamp 0, `81=2` then 0, `8E=0`, the selected-line lamp 2 | [M] | the same |
| Called set off hook on a line | `18=1`, `81=4` (it stays 4; the red marker stays on the line in use), `8E=1`, the caller's lamp 8. The announcement comes out of the speaker while the handset stays on the outside call | [M1] | `2026-12-06_000351` |
| Answering by lifting the handset | `18=5`, `81=3`, `8E=0`, the caller's lamp 8 -> 1, inside 175 ms. From then on an ordinary handset intercom call. Hanging up: `81=2`, `81=0`, selected-line lamp 2 | [M] | `2026-12-06_001956`, `2026-12-06_195129` |
| Hands-free reply | decided by the set's own Microphone button; nothing on the data pair | - | section H |
| Auto Answer-Intercom on (a button programmed `*70`, toggle with lamp 1 / 0), set without a Hands-Free Unit | an arriving announce is word for word the same with it on or off | [M1] | `2026-12-06_162519` |
| Auto Answer-Intercom with a Hands-Free Unit | untested | [?] | - |

Sound: `SOUNDS.md`, announce beep.

### D.3 Intercom call to a set with Voice Announcement Disable

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Called set idle | `81=4`, the selected-line lamp 0, `81=6`; then 0x0000 and alert 0E on the next tick (0.675 to 0.975 s later), repeated every 5.125 s, each preceded by 0x0000, until the call is answered or abandoned. No change of 18, no Speakerphone lamp, and the caller's Auto Dial lamp stays 1 instead of going to 8. Answer: `81=3` | [M] | `2026-12-05_233922`, `2026-12-06_192057`, `2026-12-06_224021` |
| Called set off hook on a line | `81=4` (stays 4, marker stays on the line), then 0x0000 and alert 0A once, 0.45 s later; a lone 0x0000 follows 5.1 s after that, where the next beep would have been (the same after 8B and 93: 0.5; in `2026-12-06_180912` it coincides with the scan's own 0x0000). No change of 18. When the caller hangs up: `81=0` | [M] | `2026-12-06_180912`, `2026-12-06_230454` |
| What the caller hears | the control unit's intercom ringing tone (1.05 s on in every 4.21 s). It starts within 0.4 s of the first 0E and then runs on its own timer: the caller's tone and the called set's beeps are not in step (4.2 s against 5.1 s) | [M] | `2026-12-06_213658`, `2026-12-06_223736` |
| What the caller hears in the off-hook case | ringing too, not busy (Chris: "beep beeep, basically intercom ringing") | [I] that this was the same tone | notes 2026-12-06 18:09, 19:20, 19:51 |

Sounds: `SOUNDS.md`, alerts 0E and 0A, intercom ringing tone.

### D.4 A second intercom call: the second Intercom appearance

Each set has two intercom appearances, lamps 81 and 82 (keys 69 and 61). A second
intercom caller is never refused. [M1, one run each] (`2026-12-06_195129`). While 81 is
occupied by a call:

| Case | Words |
|---|---|
| A third station takes the intercom | `82=1` |
| It calls this set | `82=4` |
| This set's speaker is free (its handset is on the first intercom call) | the second caller is announced over the speaker: `18=1`, `82=4`, `8E=1`, no alert. The second caller heard "one beep, then open". When that caller hangs up: `18=5`, `82=0`, `8E=0` |
| This set's speaker already carries an announce (first call not yet answered) | `82=4`, then alert 0A once (0.3 s later) and a lone 0x0000 5.1 s later; no change of 18. The second caller hears ringing ("not a busy signal") |
| A caller this set has no Auto Dial button for | no caller lamp appears |

### D.5 Group page (Intercom + 70 to 79)

Paging groups hold at most three stations and are set in administration (G.7).

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Member idle | as a voice announce but with `18=3`: `18=3`, `81=4`, `8E=1`, the pager's Auto Dial lamp 8 (if there is one), the selected-line lamp 0, `81=6`. End: `18=5`, lamp 0, `81=2` then 0, `8E=0`, selected-line lamp 2. No alert and no beep: the page is speech only, on pins 7-8 | [M] | `2026-12-06_153709`, `2026-12-06_195855` |
| Member on a handset call | `18=3`, `81=4` (stays 4), `8E=1`; the line stays selected; no alert. End: `18=5`, `81=0`, `8E=0` | [M1] | `2026-12-06_195524` |
| Answering a page by lifting the handset | `18=5`, `81=3`, `8E=0`, the pager's lamp 8 -> 1, inside 175 ms; from then on an ordinary intercom call between the two | [M], twice | `2026-12-06_182211` |
| A lift of 200 ms | answers and drops it (`18=5`, `81=3`, `8E=0`, `81=2,0`, `83=2`) | [M1] | `2026-12-06_195855` |
| The pager | no tone at all after the dial tone stops, and no word | [M1] | `2026-12-06_212819` |
| A page that can reach nobody | on 2026-12-06 02:00 Intercom + 70 from line 11 "just showed busy" (Chris). Group 70 was then the factory 11, 12, 13 with no sets on 12 and 13, so such a page appears to get busy tone | [I], from Chris's report; not recorded | - |

### D.6 Loudspeaker page (Intercom + 6, or a button programmed `*66`)

| Case | Words | Tag | Evidence |
|---|---|---|---|
| By code | after the 6 the control unit sends nothing; `81` stays 3 until the hang-up. It accepts the page with no paging equipment connected | [M1] | `2026-12-06_140832` |
| By button, Intercom only selected on hook (`81=2`) | nothing | [M1] | `2026-12-06_210659` |
| By button, Intercom live (`81=3`, by handset or by Speaker) | the button's own lamp goes to 1 (`93=1` in the capture), no change of 18, no alert; the lamp goes back to 0 when the call ends | [M1]; Chris saw the lamp | `2026-12-06_210659` |
| What the control unit puts on its paging output | unknown: the bench has no paging equipment | [?] | - |

### D.7 Manual Signaling (the signal beep)

Pressing an Auto Dial button for a station when Intercom is not the selected, live line
signals that station. [M] (`2026-12-06_001956`, `2026-12-06_002434`,
`2026-12-06_153709`, `2026-12-06_224935`, `2026-12-06_230946`; sender's side
`2026-12-06_001556`).

| Case | Words |
|---|---|
| Target on hook | 0x0000, alert 05, then the sender's Auto Dial lamp 8 (if the target has one); on release of the key 0x0000 and the lamp back to its busy state (1 or 0). The beep lasts as long as the key: holds of 75 ms to 2.03 s were captured |
| Target off hook | the same with alert 01 (the subdued beep) |
| Sender | nothing is sent to the pressing set, on hook or off hook |
| The attendant pressing its own Auto Dial 10 button | signals itself: alert 05 and `93=8` while held (01 with its handset lifted or its speaker on) |

Sounds: `SOUNDS.md`, alerts 05 and 01.

### D.8 Intercom calls that do not go through

For all of these the caller's set is sent nothing after the digits; `81` stays 3. The
result is a tone on pins 4-5 (`SOUNDS.md`, control-unit tones).

| Called | The caller hears | Tag | Evidence |
|---|---|---|---|
| A station with Do Not Disturb on | busy tone, the ordinary one | [M1] audio, [M] no word | `2026-12-06_235254`; `2026-12-06_170827`, `2026-12-06_172359` |
| A jack with no set (15) | busy tone, starting 0.53 s after the last digit | [M1] | `2026-12-06_212819` |
| The caller's own number | busy tone (Chris, by ear) | [M1] | `2026-12-06_010530` |
| A number that cannot exist (99; a single 5) | error tone (two tones alternating), at once on the first impossible digit | [M1] | `2026-12-06_010530` (words), `2026-12-06_234806` (tone) |

Do Not Disturb at the called station is not shown on any other set, before or during the
attempt. One outside test call in `2026-12-06_170827` never showed on line 11 while that
set was off hook on Intercom; not explained. [?]

### D.9 Auto Dial buttons for stations

A button programmed `*6` + station number (silent, F.5):

| Case | What happens | Tag |
|---|---|---|
| Its lamp | follows that station (0.6) | [M] |
| Pressed when Intercom is not live | Manual Signaling (D.7) | [M] |
| Pressed with Intercom selected | it places the intercom call (Chris, 2026-12-06 00:15: "intercom has to be active and then it intercoms"). Not captured on the data pair | [M1, Chris] |
| The factory Auto Dial buttons of the attendant set | announce to (page) the station when pressed (Chris, 2026-12-05) | [M1, Chris] |

### D.10 Messages (attendant only)

[M] (`2026-12-06_023311`, `2026-12-06_023736`, `2026-12-06_212132`; notes 2026-12-06
02:33, 02:37).

| End | Case | Words |
|---|---|---|
| Attendant | Send Message (key 7C), then an Auto Dial button | the first key draws no word; the Auto Dial button toggles that station's message light. The attendant's lamp for that button goes to 2 (red) within 50 ms, on hook or off hook; 3 if the station is also busy. It goes back to 0 (or 1) when the message is turned off from either end |
| Attendant | An Auto Dial press without the Send Message prefix | Manual Signaling (D.7) |
| Attendant | In program mode | the message-sent lamp is blanked (F.1) |
| Target | A message is sent | `8F=1` (Message lamp), no alert |
| Target | Message key (4D) | the control unit sends `8F=0` within 50 ms, and the attendant's red lamp clears |
| Target | Message key with no message waiting | nothing |

---

## E. Dialling memories

All dialling memories are in the control unit. Using one is a key code (or a three-key
code) from the set and, off hook, no reply at all; the control unit sends the stored
digits to the line as DTMF, which the user hears.

### E.1 Last Number Redial and Saved Number Redial

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| By button (factory buttons on the attendant set: key 64 with lamp 91, key 5C with lamp 92 [D]) | the set sends the key codes; the control unit sends nothing back and never lights lamp 91 or 92. Chris heard the numbers being dialled | [M] | `2026-12-06_022302`, line 10 |
| By code (`#24` redials the last number; `#23` saves the number just dialled and, on a later call, redials it) | the same: key codes only, no reply | [M] | `2026-12-06_155053`, line 11 |
| `#24` in one more capture | whether it redialled was not reported | [?] | `2026-12-06_154242` |

### E.2 Outside Auto Dial button

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| Programming (in program mode: the button, `*90`, the number) | silent (F.5). Inside the number the Hold key stores a pause and the Drop key a stop [D, User's Guide p. 13]; they are reported as their ordinary key codes 63 and 6B and draw no word | [M] | `2026-12-06_022613`, `2026-12-06_210404`, `2026-12-07_000014` |
| Pressed on hook | the control unit switches the set's speaker on and takes the selected line by itself: `18=4`, `8E=1`, line lamp 2 -> 3 (at line 10 also `93=1` when that lamp is its busy lamp, B.2), within 250 to 275 ms of the press. Lifting the handset then gives `18=5`, `8E=0` | [M] | `2026-12-06_022613`, `2026-12-06_210659`, `2026-12-06_211107`, `2026-12-07_000014` |
| What goes to the line (audio captures, pins 4-5) | the first digit follows 3.3 s after the line is seized; digits are 60 to 70 ms of tone with 42 to 45 ms between (about 105 ms per digit); a pause character lasts 1.65 s (the manual says 1.5 s [D]). At a stop character sending halts and the line stays up | [M], takes 13 and 15 | `2026-12-06_235655`, `2026-12-07_000407` |
| Second press after a stop, about 0.9 s after the last digit before the stop | the control unit sent the remaining digits, starting about 0.1 s after the press, on the same call; the call completed | [M1]; the press itself is inferred from a click on the audio pair [I] | `2026-12-07_000407` |
| Chris pressed the button twice after a wait of about 4 s (the take before) | the line was released for 0.75 s and seized again (new dial tone), and the last four digits went out about 7 s later on the new dial tone, so no call was placed. Whether the control unit abandons a stopped Auto Dial after a few seconds, or the first of those presses started a new call, is open. The second press has not been captured on the data pair (`2026-12-07_000014` holds one press only) | [?] | `2026-12-06_235655` |
| Pause and stop while the number is sent | no control word | [M1] | `2026-12-06_210659` |
| A press after the call was ended with the Speaker key | a fresh start (same three words) | [M1] | `2026-12-06_211107` |
| A 17-digit number | all 17 key codes were reported in programming with no reply, so a refusal, if there is one, is invisible; how many digits were stored is unknown (the manual's limit is 16 [D]) | [?] | `2026-12-06_210404` |
| Other special characters (Recall then Hold = flash, Transfer = switch to Touch-Tone [D]) | not captured | [?] | - |

### E.3 System Speed Dial (`#60` to `#99`)

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| Stored in administration: `#60`, `*90`, number | no word for any of the nine keys, no confirmation (G.8) | [M] | G.8 |
| Used off hook on a line | three key codes, nothing back | [M] | `2026-12-06_140241` line 10, `2026-12-06_155053` line 11 |
| Used on hook | 175 ms after the third key `18=4`, `8E=1`, line lamp 3: the same words as an Outside Auto Dial press. The number is then dialled on the speaker. This is also what proved that the silent entry had been stored | [M1] | `2026-12-06_211107` |
| A button programmed `*95` + `#60` | did nothing when pressed (five presses in two captures, no control word). Cause unknown | [?] | `2026-12-06_210659`, `2026-12-06_211107` |
| `#60 *90 101` dialled in program mode without Administer first | no control word; whether anything is stored that way is untested | [?] | `2026-12-06_205741` |

### E.4 Personal Speed Dial (`#01` to `#22`, 5- and 10-button sets [D])

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| Programmed in program mode (the code, `*90`, the number) and used by dialling the code off hook | no control word in reply to any key, while programming or using. Chris: "seemed to" work | [M1] | `2026-12-06_155053` |

---

## F. Programming at a set (T/P switch at P)

### F.1 Entering and leaving program mode

[M] (`2026-12-05_002323`, `2026-12-05_010130`, `2026-12-06_162823`, `2026-12-06_210216`,
`2026-12-06_204825`; the three clear words on leaving are read from the decoded captures
for this document).

| Phase | Words and timing |
|---|---|
| Entering | the set reports status bit 10 for as long as the switch is at P. About 150 ms later `80=0`, `90=0`, `A0=0`, then the program-mode picture (next three rows) |
| Picture: Intercom lamp | `81=1` if voice announcements are allowed at this station, otherwise 81 is left at 0 (F.4) |
| Picture: line lamps | each shows that line's ring option: 6 Ring, D Delayed Ring, 4 No Ring (a lamp is sometimes written 4 and then 6) |
| Picture: reminder | 0x0000 and alert 83 (type 03 with the station's ring choice), first on the next tick (-0.125 to +0.900 s against the first line-lamp word, 55 entries) and then every fifth tick (5.125 s; 0.5) for as long as the set stays in program mode |
| Feature lamps (Auto Answer, a message-sent lamp at the attendant) | written 0 about 2 s after entry; back 0.7 to 0.9 s after leaving |
| Leaving | `80=0`, `90=0`, `A0=0` again about 75 ms after the switch leaves P, the selected-line lamp 2, the other line lamps 0 (these follow within 0.3 to 2 s) and `81=0`; the reminders stop |

Things an emulator must tolerate or reproduce:

| Case | Words | Tag | Evidence |
|---|---|---|---|
| The switch overshoots through T on the way back from P | often 75 to 500 ms at T (status bit 11); the control unit ignores it | [M] | `2026-12-06_022613`, `2026-12-06_163143`, `2026-12-06_192356` |
| A worn P contact chatters for seconds (BIS-10 on the bench) | the 410 still entered program mode | [M1] | `2026-12-05_134154` |
| Leaving P with the handset already off hook | the lamps are cleared and no line is selected (selected-line lamp 0) until the set hangs up, when it gets 2 | [M1] | `2026-12-06_154814` |
| Going to P during a call on the speaker (on-hook Auto Dial call) | `18=5`, `8E=0`, the program-mode picture. Back at centre the line showed 8 and the marker was on the next line; pressing the line's button on hook gave A and a lift 3. Those are the lamp values of a held call (C.2), so the switch appears to put the call on hold; the lab log reads it as "the call was ended by the switch" | [M1] for the words, [?] for the meaning | `2026-12-07_000014` |
| Digits dialled in program mode | no word | [M] | - |

### F.2 Ring option of a line

| Case | Words | Tag | Evidence |
|---|---|---|---|
| A line button pressed in program mode | steps that line's option for this station: Ring (lamp 6) -> Delayed Ring (D) -> No Ring (4) -> Ring. One word per press, 75 ms after the key. Chris: 6 is red with slow flashing green, D a slow flashing red, 4 no red. The effect on incoming calls is in B.6 | [M] | `2026-12-05_010130`, `2026-12-06_022613`, `2026-12-06_192704`, `2026-12-06_202901`, `2026-12-06_204825` |

### F.3 Personalized ring

| Case | Words and timing | Tag | Evidence |
|---|---|---|---|
| Speaker (key 4C) pressed in program mode | steps the station's ring choice through 4 (factory), 5, 6, 7, 0, 1, 2, 3 and back to 4. 75 to 100 ms after each press the control unit sends one extra reminder word with the new choice (83, A3, C3, E3, 03, 23, 43, 63), so the user hears the new ring at once | [M] | `2026-12-05_235336`, `2026-12-06_230208` |
| The regular reminder schedule | not reset by the press: 17 of 17 regular reminders stay within 2 polls of the old tick (regular to regular across a press: 205 to 207 polls) and use the new code. The "repeated about 3.2 s later" of the 2026-12-05 entry is the rest of the running period: 2.8 to 3.7 s here, because Chris pressed 1.4 to 2.3 s after a reminder each time | [M] | the same, `2026-12-06_012437`; timing study, section 6 |
| Where the choice lives | the control unit stores it and puts it into the outside ring and the transfer ring for that station (0.5). The set keeps no setting. The eight rings: `SOUNDS.md`, personalized rings | [M] | 0.5 |

### F.4 Voice Announcement Disable

| Case | Words | Tag | Evidence |
|---|---|---|---|
| In program mode | the first Intercom lamp shows the setting: `81=1` = voice announcements allowed | [D + M] | `2026-12-05_233922`, `2026-12-06_192356`, `2026-12-06_204825`, `2026-12-06_230454` |
| Intercom (key 69) pressed | toggles it: `81=0` (disabled, intercom calls ring) or `81=1`, 50 ms after the key. The setting holds across leaving and re-entering program mode. Its effect is in D.3, C.8 and D.4 | [M] | the same |

### F.5 Programming a feature onto a button

Sequence: in program mode, the button, then a code (and for some a number). **No control
word is sent for the button, the code or the digits**: no lamp, no confirmation tone, no
refusal. The result shows only when the button is used. [M] (every programming capture
since `2026-12-06_000744`)

| Code | Feature | Captured in | Result on the data pair when used |
|---|---|---|---|
| `*6` + station | Auto Dial for a station (`*610`, `*611`) | `2026-12-06_001556` | lamp follows the station; D.7, D.9 |
| `*66` | Loudspeaker Page | `2026-12-06_210404` | D.6 |
| `*70` | Auto Answer-Intercom | `2026-12-06_162519` | toggle lamp; D.2 |
| `*71` | Do Not Disturb | `2026-12-06_001108` | toggle lamp; B.6 |
| `*72` | Privacy | `2026-12-06_001556` | toggle lamp; C.14 |
| `*85` | Call Pickup | `2026-12-06_162823` | silent prefix; C.15 |
| `*90` + number | Outside Auto Dial | `2026-12-06_022613`, `2026-12-07_000014` | E.2 |
| `*95` + `#60` | System Speed Dial button | `2026-12-06_210659` | the button did nothing [?]; E.3 |
| `#01`-`#22`, `*90` + number (no button) | Personal Speed Dial | `2026-12-06_155053` | E.4 |
| `**` + line buttons (no button) | Automatic Line Selection | `2026-12-06_163143` | F.7 |
| `*73`, `*74`, `*76` | Last Number, Saved Number, Touch-Tone Enable [D] | not captured | [?] |

| Finding | Detail | Tag | Evidence |
|---|---|---|---|
| A feature lives on one button | programming a feature onto a second button removes it from the first, and a button whose feature moved away is blank until it is programmed again: after `*71` went by mistake onto the Privacy button and then onto another button, the Privacy button no longer lit (Chris) until `*72` was programmed on it again | [I], from Chris's observation and one capture | `2026-12-06_000744`, `2026-12-06_001108`, `2026-12-06_001556` |
| Reprogramming takes effect at once | after `*66` on the attendant's Auto Dial 10 button that button no longer signalled and lamp 93 no longer acted as the busy lamp | [I] from the changed behaviour | `2026-12-06_210404`, `2026-12-06_211530` |

### F.6 Feature buttons that toggle

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Privacy, Do Not Disturb, Auto Answer pressed in normal mode | kept by the control unit: each press is answered within 50 ms by the button's lamp going to 1 or back to 0. No alert | [M] | `2026-12-06_001108`, `2026-12-06_001556`, `2026-12-06_162519` |

### F.7 Automatic Line Selection order (`**` + line buttons)

In program mode: `*`, `*`, then the line buttons in the wanted order, then back to
centre.

| Case | Words | Tag | Evidence |
|---|---|---|---|
| `**` and the line buttons | no word: after `**` line presses do not step the ring options | [M] | `2026-12-06_163143` |
| Leaving program mode | the selected-line lamp (2) sits on the first line of the new list, and lifting takes that line | [M] | `2026-12-06_163143` |
| Line presses after four lines have been entered | ring-option presses again (`89=D`, 4, 6) | [M1] | `2026-12-06_202901` |
| A line pressed three times in a row during entry | seems to have ended the entry early: the next two line presses were taken as ring-option presses (`87=D`, `89=D`) | [M1] for the words, [?] for the cause | `2026-12-06_192356` |
| `**` with no line | an empty list | - | B.16 |
| A line removed from the station in administration and restored | missing from the list until `**` is done again | - | G.3 |

---

## G. Administration (attendant set at line 10)

### G.1 Entering administration mode

Preconditions: option switch 1 on the control unit down (Admin, K.1); T/P of the attendant
set at P. Then **Administer (key 7C) or the code `#01`**, and it must be the first key
after the switch reached P.

| Case | Words | Tag | Evidence |
|---|---|---|---|
| Administer, or the `1` of `#01` | `81=3`, `A1=2`, line lamps 4 and then 0, `81=2` | [M] | `2026-12-05_002323`, `2026-12-06_011212`, `2026-12-06_203434`, `2026-12-06_204825` |
| The same with voice announcements disabled at the attendant set (81 at 0 in program mode) | the first word was `81=2` directly | [M] | the same |
| The program-mode reminder | stops (none in 80 s) | [M] | the same |
| Switch 1 up (Normal) | Administer is ignored: no word. Moving the switch itself causes no traffic | [M1] | `2026-12-05_002323` |
| Administer after any other key has been used in that visit to program mode | ignored; the user must go to centre and back to P | [M], twice | `2026-12-06_203952`, `2026-12-06_204825` |
| What other stations see | the attendant as busy for the whole session (its Auto Dial lamp at 1) | [M1] | `2026-12-06_153237` |

### G.2 Selecting a station

| Case | Words | Tag | Evidence |
|---|---|---|---|
| By its Auto Dial button, or by dialling its two-digit number (on the second digit) | that station's Auto Dial lamp 1, the lamps of the lines assigned to it 1, and `81` showing its restriction (3 if unrestricted, G.5). Selecting another station moves the picture. Selecting a station that is busy is allowed and silent | [M] | `2026-12-06_011212`, `2026-12-06_011535`, `2026-12-06_203434`, `2026-12-06_204825` |

### G.3 Line assignment, and the one audible refusal

| Case | Words | Tag | Evidence |
|---|---|---|---|
| A line button with a station selected | toggles that line for the station: lamp 1 -> 0 -> 1, one word per press | [M] | `2026-12-06_011212` |
| A line button with no station selected | nothing | [M] | `2026-12-06_011212` |
| The selected station is using that line at the moment | the change is refused: 0x0000 and **alert D6** once per press, 75 ms after the key, and no lamp change. After the station hangs up the same press works. D6 is fixed: it did not change when the attendant's own ring choice was changed. The manual calls it a "single, low-pitched ring" [D] | [M] | `2026-12-06_011535`, `2026-12-06_012437` |
| A line that was removed and given back | missing from that station's Automatic Line Selection list until `**` is programmed again: with Line A busy the set got Line C, skipping the idle Line B | [M]; Chris for the check after reprogramming | `2026-12-06_192057`, `2026-12-06_192356` |

What the station then sees is in B.13. Sound: `SOUNDS.md`, alert D6 (not yet recorded by
microphone).

### G.4 Transfer Return count (`*20` to `*29`)

Entered in administration with **no station selected** (Administration Manual pp. 17, 25
[D]).

| Case | Words | Tag | Evidence |
|---|---|---|---|
| `*23` with nothing selected | no word | [M1] | `2026-12-06_011212`; notes 2026-12-06 17:35 |
| Entered with a station selected | the last digit only cleared the selection (`81=2`, station lamp 0, line lamps 0) and the count did not change | [M1] | the same |
| The working entry | always made off the tap, so its (silent) trace on the attendant's wire is not captured; its effect is measured in C.6 | - | C.6 |

### G.5 Call restriction of a station

With a station selected, lamp 81 shows its restriction and each press of the first
Intercom button (key 69, "Restrict") steps it, answered within 50 ms. Order 3 -> 2 -> 6 ->
3. No alert. [M] (`2026-12-06_024237`, `2026-12-06_204825`). What a restricted station
can and cannot do is in section I.

| `81` | Look | Meaning [D, Administration Manual p. 23] |
|---|---|---|
| 3 | red + green steady | unrestricted |
| 2 | red only | no outside calls (outward restricted) |
| 6 | red + green slow flash | toll restricted |

### G.6 Button-free line operation (`*31`, `*32`, `*34`)

| Case | Words | Tag | Evidence |
|---|---|---|---|
| With a station selected, `*31` / `*32` / `*34` | 25 ms after the last key that station's Auto Dial lamp shows the setting: 8 = button-free with ringing (`*31`), 4 = button-free without ringing (`*32`), 1 = a button per line (`*34`). The station stays selected. The effect at the station is in B.14 | [M1] | `2026-12-06_152611` |
| `*4n` ("square" operation, which reassigns lines on every station) | deliberately not run | - | - |

### G.7 Paging groups (`*70` to `*79`)

[M] (`2026-12-06_203434`, `2026-12-06_203952`, `2026-12-06_204241`; the effect on pages
in D.5).

| Case | Words |
|---|---|
| `*7n` | on the last digit any station selection is cleared (`81=2`, its lamp 0, line lamps 0), then the Auto Dial lamps of the group's members go to 1. Factory group 70 is stations 11, 12, 13 [D + M] |
| A member's Auto Dial button | removes it (lamp 0), 50 ms after the key |
| Another station's button | adds it (lamp 1), 50 ms after the key |
| A fourth station (a group holds three) | refused **silently**: the key code is reported and nothing is sent, no lamp, no alert (five presses in a row) |
| Administer | closes the group (member lamps 0) and keeps the change; the change read back correctly on the next entry |
| Leaving program mode instead | also clears the lamps; whether a change made that way is kept has not been tested [?] |

### G.8 System Speed Dial entry

| Case | Words | Tag | Evidence |
|---|---|---|---|
| `#60` to `#99`, then `*90` and the number | no control word for any key and no alert. The number is stored (shown by using it, E.3) | [M] | `2026-12-06_140241`, `2026-12-06_210216` |
| `*92` (restriction override for a speed-dial number [D]) | not captured | [?] | - |

### G.9 System Reset (`*99`)

| Case | Words | Tag | Evidence |
|---|---|---|---|
| In administration mode, off hook, `*99` (captured once, before any other work) | 0.6 s after the last key was released the control unit sent 0x0000 twice and alert BE (two beeps heard) and then resent the lamps; the procedure ends with a power cycle [D, Administration Manual p. 27] | [M1] | `2026-12-05_002832` |
| The refusal case ("single low ring = system in use" [D]) | not tested and not going to be: `*99` erases all programming, and Chris has ruled that it and `*4n` are not to be run | [D] | - |

### G.10 Leaving administration mode

| Case | Words | Tag | Evidence |
|---|---|---|---|
| T/P back to centre | `A1=0`, the selected station's lamp 0, line lamps and 81 restored to the normal idle picture | [M] | `2026-12-06_024237`, `2026-12-06_152611` |
| One restore | lamp 8A showed 1 for one second during the restore, at the same time as Line A showed in use at line 11; not understood | [?] | `2026-12-06_011212` |

---

## H. Audio paths: what the control unit switches

The electrical facts of the two audio pairs are in `PROTOCOL.md` (physical layer) and
every tone and level in `SOUNDS.md`. For behaviour an emulator needs this much:

| Situation | `18` | `8E` | Conversation pair (pins 4-5) | Paging pair (pins 7-8) |
|---|---|---|---|---|
| Idle | 5 | 0 | quiet | quiet |
| Call on the handset | 5 | 0 | both directions | quiet |
| Call on the built-in speakerphone | 4 | 1 | both directions, the speakerphone microphone included | quiet |
| Handset call with the speaker switched on as well | 4 | 1 | both directions | quiet |
| Voice announce received | 1 | 1 | unchanged (quiet, or the call in progress) | the announce beep, then the caller's speech; the hands-free reply goes back on this pair |
| Group page received | 3 | 1 | unchanged | the pager's speech, no beep |
| Intercom caller | 5 (or 4) | - | dial tone, then beep / ringing / busy / error tone, then speech | quiet |

| Finding | Tag | Evidence |
|---|---|---|
| The control unit needs two independent audio paths to each set: one for the conversation and one for announcements and pages, which can be live at the same time (an announce arriving during an outside call) | [M] | `2026-12-06_000351`, `2026-12-06_013204`, `2026-12-06_015741`, `2026-12-06_021733` |
| Whether the called party's hands-free reply reaches the caller is decided by the set's own Microphone button; the control unit is not told | [M1] | `2026-12-06_020905`, `2026-12-06_021217` |
| Alert sounds (rings and beeps from alert words) are made by the set's ringer and are on neither pair; the announce beep is audio from the control unit and comes out of the speakerphone loudspeaker | [M] | `2026-12-06_223345`; notes 2026-12-06 23:20 |
| Call-progress tones the control unit must generate for intercom callers: dial tone, ringing tone, busy tone, error tone, announce beep. For outside lines it generates only DTMF (or loop pulses); dial tone and far-end tones are the line's | [M] | `SOUNDS.md` |

---

## I. Call restrictions at the restricted station

Set per station in administration (G.5). **Nothing on the data pair differs from an
unrestricted set**: the lift gives line lamp 3 as usual, the line is seized, the user
hears dial tone, the key codes are reported, and no refusal alert or lamp change is ever
sent. The control unit enforces the restriction by not sending DTMF for a digit ("the
buttons simply did nothing", Chris). Incoming calls and intercom calls are unaffected.
[M for the data pair; the tones are Chris by ear]

| Restriction | Digits withheld |
|---|---|
| Outward restricted | every digit |
| Toll restricted, option switch 6 down (Toll Prefix) | a first digit 1 or 0 |
| Toll restricted, option switch 6 up (Area Code) | a first digit 1 or 0, and a 0 or 1 in second place |

Both switch positions, same station, same digits (`2026-12-06_200627` switch up,
`2026-12-06_201757` switch down):

| Dialled | Switch 6 up (Area Code) | Switch 6 down (Toll Prefix) |
|---|---|---|
| `1` | withheld | withheld |
| `0` | withheld | withheld |
| `5 5` | sent, sent | sent, sent |
| `2 0` | sent, withheld | sent, sent |
| `2 1` | sent, withheld | sent, sent |

Third and later digits were not tried, nor whether a withheld digit blocks the rest of the
number. [?] Evidence also: `2026-12-06_185503` (outward), `2026-12-06_185757`,
`2026-12-06_185941` (toll). The file name of `2026-12-06_200627` says the switch had been
moved; it had not (notes 2026-12-06 20:15), and it was at Area Code for every restriction
capture before 20:17.

---

## J. Hook-switch rules

The asymmetry is R9. [M] for the table; notes 2026-12-06 18:23 and 21:15.

| What the set reported | What the control unit did | Evidence |
|---|---|---|
| On hook for 50 ms (2 polls) during a call | nothing; the call continues | `2026-12-06_182348` |
| On hook for 200 ms, 450 ms, 2 s during a call | call ended: line lamp 3 -> 2, 200 to 225 ms after the on-hook report; when the set is off hook again it is put back on the line as a fresh seizure (lamp 3) 125 to 150 ms later | `2026-12-06_182348` |
| Off hook for 100 and 125 ms while a call rings | call answered: lamp 6 -> 3 about 75 ms after the set is back on hook, then 3 -> 2 after another 175 ms; the ringing stops and the call is gone | `2026-12-06_211530` |
| Off hook for 50 to 75 ms, idle | the selected line is seized for 150 to 200 ms: lamp 2 -> 3 -> 2 | `2026-12-06_211530` |
| Off hook for one poll (25 ms) | acted on (a selected held line went A -> 3 -> 2: retrieved and released) | `2026-12-06_211530` |
| Off-hook flicks with a call on hold and the handset down | only the next idle line is seized and released; the held line stays at 8 until its button is pressed (C.2) | `2026-12-06_211530` |
| Off hook for 200 ms during a page | page answered and dropped | `2026-12-06_195855` |

| Open or advice | Tag |
|---|---|
| The threshold for a hang-up lies above 50 ms and at or below 200 ms; it has not been narrowed, and whether the 200 to 225 ms is a debounce timer or processing delay is not separated | [?] |
| Not tested: going off hook just before a transfer ring arrives | [?] |
| For a set emulator: to end a call hold "on hook" for at least 225 ms; never report a spurious off-hook poll | - |

---

## K. Switches on the control unit

### K.1 Option switches

The 410 has two banks of five small slide switches above the station jacks. With Feature
Package 2 only two have a job:

| Switch | Position | Function | Tag |
|---|---|---|---|
| 1 (leftmost, above jack 10) | down = Admin, up = Normal | lets the attendant set enter administration (G.1); may be left on Admin [D] | [M, Chris 2026-12-06 20:18] + [D, Administration Manual p. 5 drawing] |
| 6 (above jack 15) | down = Toll Prefix, up = Area Code | how a toll-restricted station's digits are judged (section I) | [M] `2026-12-06_200627`, `2026-12-06_201757` |
| 2-5, 7-10 | - | no Feature Package 2 function in the drawing | [D] |

Moving a switch causes no traffic to any set. The same switches are labelled "Ringing"
with standard features and "Outward Calls" with Feature Package 1 [D, Service Manual];
the Feature Package 2 stick-on label is missing on the bench unit.

### K.2 What an emulator needs from K.1

An "administration allowed" setting and a "toll prefix or area code" setting; both are
read when used, not when changed.

### K.3 Tone / Pulse switch

| Case | What happens | Tag | Evidence |
|---|---|---|---|
| Switch on Pulse | the set reports the same key codes and receives the same (nothing) as on Tone. The control unit sends loop pulses to the line in place of DTMF (Chris: "clicky pulses"), and the call completed. The dialling method is invisible on the data pair | [M1] | `2026-12-06_200325` |

---

## L. Power-off and memory

Measured on this unit: **nothing survives a power-off.** [M]

| Setting | After 10 to 14 s without power | Evidence |
|---|---|---|
| A paging group | factory value | `2026-12-06_204241` |
| A line's ring option, Voice Announcement Disable, a station's call restriction | factory values | `2026-12-06_204825` |
| A system speed-dial number, Voice Announcement Disable again, a reprogrammed button | gone after the next power-off (seen in passing) | notes 2026-12-06 22:03, 22:40; B.2 |
| Transfer Return count, line assignments, selection order, personalized ring | not tested one by one | - |

Chris's explanation: the Feature Package 2 cartridge keeps its memory with an on-board
battery, and the one in this unit is aged (his statement; the battery was not inspected).

**Design decision (Chris, 2026-12-06 21:40): the emulators must not copy this.** A healthy
system keeps its programming through a power cut. What an emulator should copy from a
power cycle is only the start-up order of A.1. The consequence for bench work (every
"bench state" list is void after a re-cabling, because the unit is switched off for it)
is in `BENCH.md`.

---

## M. Specific to this bench: not to emulate

| Item | What was seen | Why it is not behaviour of a Merlin control unit |
|---|---|---|
| Loss of all programming at power-off | section L | aged memory battery of this cartridge (Chris) |
| Outside dial tone, reorder tone | 350 + 440 Hz dial tone; 480 + 620 Hz bursts about 3 s after an incomplete number | made by the house PBX gateway and passed through; a control unit generates neither |
| Automatic Hold Release 0.8 s after the caller hangs up | C.4 | the 0.8 s is the gateway's loop-current cut; emulate the reaction to a disconnect signal, not the figure |
| Recall gives a second dial tone and the call rings back after hang-up | B.15 | the gateway treats the flash as hold; the control unit only sends the flash |
| Pulse-dialled call completes | K.3 | the gateway accepts loop pulses |
| Hold music, silent far end, test numbers 101 and 141 to 144 | most outside-call captures | the test-call tool and the house PBX (`BENCH.md`) |
| Silence on Lines C and D | B.11 | nothing is plugged into those line jacks; that a dead line can be seized is real |
| Dead red lamp on Line B of the 10-button set | Chris, 2026-12-05 and 2026-12-06 16:31 | a fault of that set |
| P contact of the BIS-10 chatters for seconds | F.1 | a worn switch; a control unit must tolerate it, a set emulator need not produce it |
| Faint whine from the classic sets' speakers when idle | notes 2026-12-05 22:36 | source not investigated |
| Single polls with bits 14 or 15 set inside a live session; control frames printed as bit strings, with the set's reply as a "stray burst" in the control slot | for example `2026-12-06_173954`, `2026-12-06_183326`, `2026-12-06_212132` | not decoder or capture glitches: the flagged words are on the wire with valid check bytes (meaning: `OPEN.md` A-2 [I]), and the bit strings are complete frames sent weak on pin 1, under the decoder's threshold, which the sets answered normally [M]. No check byte fails in any capture. Whether the weak level is a fault of this bench (cord, contact) is open (`OPEN.md` B-42) [I] |
| Station programming that changed "by itself" between captures (the Auto Dial 10 lamp at line 11 being 86, then 8A, then 86; paging group 70 back at its default) | notes 2026-12-06 19:17, 19:55 | most likely power cycles during re-cabling (section L); not all cases are explained [?] |
| File names and headings that say more than the capture holds | `2026-12-06_181526` ("announced"), `2026-12-06_200627` ("switch at area code"), `2026-12-06_203434` ("fourth member refused"), and others | planned steps that were not carried out; the log entries carry the corrections |

Real behaviour that is easy to mistake for a bench artefact: the BIS-34D's display shows
only its own clock on this system (no display traffic exists, `PROTOCOL.md`); the T/P
switch passing through T on its way back from P; rings at two sets being out of step
after a transfer return.

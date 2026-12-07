# Sounds of the Merlin system

Everything audible on the bench Merlin 410 (Feature Package 2) and its sets. State:
2026-12-07. Replaces `ALERT-SOUNDS.md`. The wire side (which word, when) is in
`PROTOCOL.md` 4.4 (alert words) and 4.3 (address 18); which feature causes a sound is
in `BEHAVIOUR.md`; open items are in `OPEN.md`.

**The sounds in one paragraph.** The set makes its rings and beeps itself, on its
ringer, from one command word per sound; it knows three pitches and builds every ring
from one 1.2 s frame. Everything a user hears in the handset or from the loudspeaker
(dial tone, ringing tone, busy, the announce beep, DTMF, speech) is analog audio made
or switched in the control unit. The control unit also does all the timing: the set
never repeats a sound on its own.

Sections 1-4 give the rules and the summary tables. The reference tables R1-R7 at the
end hold the per-recording measurements, the manual quotes, the sources and the list
of recordings.

Tags: [M] measured, [M1] measured once, [I] inference, [D] documentation, [?] unknown.
Captures are cited by timestamp id; ids without a date are from 2026-12-06. "Take n"
is a microphone recording listed in R6. Sets: line 10 (BIS-34D), line 11 (10-button),
line 12 (BIS-10). Microphone levels are comparable only within one take, and burst
lengths are good to about 20-50 ms.

## 1. The set's own sounds

### 1.1 Rules

1. **Two outputs** [M: takes 7, 8; Chris for the volume settings]:

   | Output | Plays | Volume control | Driven by |
   |---|---|---|---|
   | Ringer | every alert-word sound, also while the set is off hook | ringer volume | a control word 0x00XY; nothing on any audio pair |
   | Loudspeaker | announce beep and voice, group pages, speakerphone calls | speakerphone volume | analog audio from the control unit: pins 7-8 with `18=1` or `18=3`, pins 4-5 with `18=4` |

   The BIS-34D has the two volume controls separately [M]; the membrane sets have one
   slider for "alerting rings, speaker, and button clicks" [D, SVC:2761-2763].
2. **Three pitches** [M: take 5]: L about 545 Hz, M about 740-758 Hz, H about 1090 Hz.
   Ring tones are warbled at 20 Hz; beeps are a steady M tone (758 Hz, square-ish).
3. **One ring frame** [M for the three ring types, I as a general rule]: a ring is
   1.2 s in two halves of 0.6 s. The alert type selects the first half, the station's
   ring choice (PPP) fills the second half as three 200 ms slots.

   | Alert type | First 0.6 s | Second 0.6 s |
   |---|---|---|
   | 0F outside ring | M tone throughout | three slots by ring choice (1.3) |
   | 17 transfer ring | M tone for the first 0.2-0.3 s, then silence | three slots |
   | 03 program-mode reminder | silence | three slots |

   Ring choice 4, the default, has the M tone in all three slots, so the default
   outside ring sounds like one 1.2 s warble.
4. **Quiet forms**: the same figure 9-13 dB lower, sent when the set is off hook or its
   speaker is busy (bit 2 of the type clear) [M: five pairs, R1].
5. **One word, one figure.** The sound starts within one poll (25 ms) of the alert
   word and plays once; the control unit resends the word for every repetition, about
   every 5.125 s. The signalling beep (05, 01) instead lasts until the stop word [M].
6. Rings and beeps are never on pins 4-5 [M: `223345`]; pins 7-8 were not probed for
   this [?]. BIS-34D and BIS-10 ring alike [M]; no membrane set has been recorded [?].
7. US 4,477,697 [D] describes the same construction: a 5200 ms cycle (1200 ms active,
   4000 ms quiet), a 600 ms prefix in 100 ms steps, a 600 ms suffix of three 200 ms
   segments, tones of 530, 750 and 1060 Hz counted down from 15 kHz, 20 Hz amplitude
   modulation. Whether the alert code is that patent's ring data word bit for bit is a
   hypothesis only [I]; see `OPEN.md`.

### 1.2 What each alert code sounds like

Names and quotes are the manuals' (sources in R2). Measured numbers per take: R1.

| Code | Manual's name [D] | What is heard [M] | Level | Sent |
|---|---|---|---|---|
| 8F | Outside-call ring, "one long ring" | 1.2 s ring (2F in ring 1: M 0.6 s, then H L L) | full | every 5.125 s |
| 8B | Call-waiting ring, "brief ring" | the 8F ring | quiet, -10 dB | once |
| 97 | Transfer ring, "one short and one long ring"; also the transfer-return ring | 0.2 s burst, silence to 0.6 s, 0.6 s burst (37 in ring 1: second burst H L L) | full (4-5 dB under 8F) | every 5.125 s |
| 93 | not in the manuals: transfer ring during an announced transfer | the 97 figure | quiet, -9.5 dB re 97 | once |
| 83 | Program-mode reminder, "rings every 5 seconds" | 0.6 s of silence, then a 0.6 s ring in the station's ring choice | quiet, -13 to -15 dB re 8F | every 5.125 s |
| 96 | Hold reminder, "beeps every minute"; Line Request "beep" | one short warbled ring, 0.2-0.27 s; a ring, not a beep | full | hold: about every 62.8 s; else once |
| 92 | the hold reminder to a set that is off hook | the 96 figure | quiet, -9 to -10 dB | once seen |
| 0E | Intercom ring, "intercom (beep)" | one 0.6 s beep, steady 758 Hz | full | every 5.125 s |
| 0A | not in the manuals: intercom call to a busy set | the 0E beep, from the ringer although the set is off hook | quiet, -12 to -13 dB | once |
| 05 | Manual Signaling beep | steady 758 Hz for as long as the sender holds the button | full (3.5 dB under 8F) | once per press |
| 01 | the same to a set that is off hook | as 05 | quiet, -12.6 dB | once per press |
| D6 | Administration refusal, "single, low-pitched ring" | not recorded [?] | | once per refused key |
| BE | System Reset confirmation, "two-beep signal" | not recorded; Chris heard two beeps | | once |

### 1.3 The eight personalized rings

**Rule** [M: take 5; I for the bit reading]: the ring choice is a 3-bit number; bit 0
sets slot 1, bit 1 slot 2, bit 2 slot 3 (0 = L, 1 = H). Choice 4, the default, is the
exception: the M tone in all three slots.

| Choice (PPP) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Reminder code | 03 | 23 | 43 | 63 | 83 | A3 | C3 | E3 |
| Slots 1 2 3 | L L L | H L L | L H L | H H L | M M M | H L H | L H H | H H H |

- The choice applies to the reminder, the outside ring and the transfer ring (2F and
  37 measured in ring 1), not to beeps [M: `233356`, `234457`].
- In program mode the Speaker key steps it 4, 5, 6, 7, 0, 1, 2, 3, 4, and the control
  unit sends the reminder at once in the new ring [M; procedure D, UG2 p. 19].
- D6 and BE carry fixed values 6 and 5 in the field; their sound is not recorded [?].
- Waveform detail [M, take 5, coarse]: 50.11 ms structure (19.96 Hz) for L and H,
  50.16 ms for M. H looks like a 1090 Hz carrier with deep 20 Hz amplitude modulation,
  M like 738 Hz for 43 ms then about 806 Hz for 7 ms, L is undecided. The default
  ring's spectrum has lines 20 Hz apart (698 to 857 Hz, strongest 737-777) and a
  third-harmonic group at 2253-2293 Hz. H read 4.6 dB above and L 2.4 dB below M,
  which may be the microphone [?]. The exact waveform is open.

### 1.4 Sounds with no alert word

| Sound | What it is | Tag |
|---|---|---|
| Key click | two broadband clicks, 25-35 ms each, 70-80 ms apart, on every key press; the stronger one is locked to the poll timing within 2 ms, so the set makes it electronically [I]. The membrane sets' slider sets its volume [D] | [M] BIS-34D, BIS-10 |
| Self-test at T | the set rings continuously and flashes all lamps by itself (Chris); nothing is sent | [M] wire; sound not recorded |
| Announce beep | 651 Hz, 0.30-0.35 s, from the loudspeaker about 0.2 s after `18=1`; it is audio from the control unit (section 2). 37 dB below a ring at low speakerphone volume, 17 dB below at three quarters | [M] takes 7, 8 |
| Idle whine | membrane sets give a faint whine from the speaker; the volume slider removes it; BIS sets do not (Chris, 2026-12-05) | [?] source |

## 2. The control unit's tones

**Rule** [M, 2026-12-06]: the 410 has four pitches, all low-pass filtered square waves
(third harmonic 25-30 %, no second), with cadences that are whole numbers of 25 ms
polls. A caller hears them on pins 4-5; the announce beep also goes to the called set
on pins 7-8. Hypothesis [I]: one divider chain from 3906.25 Hz: / 11 = 355.11, / 9 =
434.03, / 8 = 488.28, / 6 = 651.04 Hz.

| Tone | Hz | Level (peak, pins 4-5) | Cadence | When | Capture |
|---|---|---|---|---|---|
| Intercom dial tone | 355.1 | 91 mV | steady | Intercom selected, off hook; stops at the first digit | `212551` |
| Intercom ringing tone | 434.1 | 83 mV, sagging to 70 mV in 30 s | 1.05 s on per 4.21 s (42 of 168 polls) | the called set is ringing (alert 0E) | `213658`, `213847`, `223736` |
| Busy tone | 488.3 | 98 mV | 0.525 s on, 0.52 s off | called jack has no set (0.53 s after the last digit); called set has Do Not Disturb on [M1] | `212819`, `235254` |
| Announce beep | 651.1 | 67 mV (on pins 7-8: 650.2 Hz, 125 mV peak to peak) | once, 0.32-0.35 s; on 7-8 it starts 0.2-0.38 s after the pair's level step | voice-announced call going through; then the speech path is open | `212819`, `235254`; 7-8: `013204`, `020015` |
| Intercom error tone [M1] | 434 and 651 alternating | 84 and 91 mV | 0.26 s each, no gap, until hang-up | Intercom then 5 (no such number); began at once | `234806` |

- The caller's ringing tone and the called set's ring run on separate timers (4.205 s
  and 5.125 s): the ring starts 0.385 s after the tone, then they drift [M: `223735`,
  `223736`].
- **What a caller does not get:** DTMF for intercom digits; any tone on a group page
  (silence after the dial tone; the paged sets get no beep either) [M: `212819`,
  `020629`]; rings or alert sounds. What the pager hears on a loudspeaker page is not
  recorded [?].
- Chris heard "alternating tones" after Intercom + 99 (2026-12-06, not recorded):
  very likely the error tone [I].
- **From the line, not the 410:** outside dial tone is the gateway's 350.0 + 439.9 Hz
  (186 mV each); 480 + 620 Hz bursts about 3 s after an incomplete number are most
  likely the gateway's reorder [I]; hold music 24-71 mV rms [M].
- Electrical side of both pairs: `PROTOCOL.md` 2.2.

## 3. DTMF

**Rule:** the set sends key codes only; the control unit makes the tones, one generator
per line circuit [I], and the user hears them on pins 4-5. A hand-keyed tone lasts as
long as the key is held; stored digits go out at about 65 ms on, 40 ms off. Levels:
low group 37-43 mV, high group 53-56 mV peak (the high group 2.5-3 dB stronger) [M].

Frequencies on line C [M: `220146`, all twelve keys; per-key figures in R7]:

| | 1215 Hz | 1336.7 Hz | 1485.3 Hz |
|---|---|---|---|
| **697.5 Hz** | 1 | 2 | 3 |
| **771.1 Hz** | 4 | 5 | 6 |
| **853.2 Hz** | 7 | 8 | 9 |
| **943.6 Hz** | * | 0 | # |

**Pitch differs from line to line** by a fixed fraction, the same for both tones of a
key, so each line has its own non-crystal generator [I]. Key 5 [M: `234806`; A and C
repeat to 0.2 Hz over four recordings each, B and D M1]:

| Line | A (live) | B (live) | C (nothing plugged in) | D (nothing plugged in) |
|---|---|---|---|---|
| Low / high Hz | 768.5 / 1332.1 | 768.9 / 1332.5 | 771.3 / 1337.1 | 769.2 / 1333.4 |
| Against line C | -0.36 % | -0.31 % | reference | -0.27 % |

Timing:

| Case | Tone | Gap | Capture | Tag |
|---|---|---|---|---|
| Hand-keyed | as long as the key: 77.5-85 ms for quick taps, 0.14-1.0 s held | - | `220146`, `213847`, `220441`, `234806` | [M] |
| System Speed Dial `#60` | 55-75 ms | onsets 103-108 ms apart (4 polls per digit) | `220441` | [M] |
| Outside Auto Dial button | 60-70 ms | 42-45 ms | `235655`, `2026-12-07_000407` | [M] |
| Pause in a stored number | - | 1.65 s; the manual says 1.5 s [D, UG2 p. 13] | the same two | [M] |

- There is no 80 ms minimum in the generator (stored digits are shorter). Whether one
  applies to hand-keyed digits is open [?]; "tone = max(80 ms, key held)" is withdrawn.
- An Auto Dial press on hook seizes the line; the first digit follows 3.3 s later [M].
- A Stop in a stored number halts dialling; a second press of the button sends the
  rest, starting about 0.1 s after it [M1: `2026-12-07_000407`]. Once, a second press
  4 s after the Stop found the line released and re-seized [?] (`OPEN.md`;
  `BEHAVIOUR.md` E). The number stored for those takes was Chris's own number and is
  not written here.
- `#` pressed four times gave two bursts; perhaps every other `#` is taken as the
  start of a dial code [I, not checked on the data pair].
- A line jack with nothing plugged in still gives DTMF in the handset [M]. Pulse
  dialling has not been recorded on the audio pair.

## 4. Not yet measured or verified

- By microphone: D6, BE, the self-test ring, any membrane set, and the outside and
  transfer rings in choices other than 1 and 4.
- The refusal ring D6: do not use `*99` as the trigger (System Reset is not to be run
  on this bench); changing a line that is in use triggers it.
- The ring waveform and the slot levels; pins 7-8 during a ring.
- Minimum hand-keyed DTMF length; the `#` observation; the released Auto Dial after
  Stop; what a loudspeaker-page caller hears.
- Manual questions: UG1's "intercom (one short)" came through a page summariser and
  disagrees with UG2's "intercom (beep)"; the bench agrees with UG2. "Beeps every
  minute" (ADM) against the measured 62.8 s. Whether Feature Package 1 has Line
  Request and Voice Announcement Disable.

---

## Reference tables

### R1. Set sounds, measured per code

Times are from the alert word. Level is against 8F in the same take unless stated.

| Code | Takes | Figure | Tone | Level |
|---|---|---|---|---|
| 8F | 2, 3, `222345`, `222723` (BIS-10) | one burst, 1.20-1.27 s | M, warbled | 0 dB |
| 2F | 9b | M 0.60 s, H 0.20 s, L 0.45 s; 1.25-1.30 s in all; every 5.100-5.124 s | M, H L L | - |
| 8B | 3 | one burst, 1.204 s | M, warbled | -10 dB |
| 97 | 1, 2, 6, `223016` (BIS-10) | burst 0.18-0.27 s, silence to +0.60 s, burst 0.59-0.66 s | M, warbled | -4 to -5 dB |
| 37 | 10b | M 0.30-0.35 s, silence to +0.60 s, H 0.2 s, L 0.5 s; every 5.124-5.175 s | M, H L L | - |
| 93 | 6 | 0.21 s, then 0.61 s from +0.60 s | M, warbled | -14.4 dB; 9.5 dB below 97 |
| 83 | 1, 2, 5, 6, `222345`, `222723` | silence 0.58-0.63 s, then one burst 0.59-0.61 s | slots by ring choice | -13 to -15 dB |
| 96 | 4 | one burst, about 0.27 s | M, warbled | -0.9 dB |
| 92 | 3 | one burst, 0.198 s at half height | M, warbled | -10 dB |
| 0E | 1, 2, `223016` (BIS-10) | one burst, 0.60-0.655 s | steady 758 Hz, third harmonic 2273 Hz at 11-19 % | -1 to -2 dB |
| 0A | 6 | one burst, 0.625 s, starting within 50 ms | steady 758 Hz | -13.6 dB |
| 05 | 3, 7 | from 0.06 s after the word to 0.07-0.09 s after the stop word (0.85-1.05 s) | steady 757.6 Hz | -3.5 dB |
| 01 | 7 | as 05 (1.075 s) | steady 758 Hz | 12.6 dB below 05 |

Quiet against full form: 8F / 8B 10 dB, 96 / 92 9 dB, 97 / 93 9.5 dB, 0E / 0A 12-13 dB
(across two takes), 05 / 01 12.6 dB.

### R2. What the manuals call each sound [D]

Source keys are in R4; ADM and SVC numbers are line numbers of the `.txt`, the others
printed pages. No document distinguishes membrane sets from BIS sets for any sound.

| Sound | Manual's words | Source | Code |
|---|---|---|---|
| Outside-call ring | "outside call (one long ring)"; "Voice terminal rings differently for incoming, transferred, and intercom calls." No cadence is given anywhere | UG2 p.4; ADM:350-352; UG1 p.5 | 8F |
| Intercom ring | "intercom (beep)" (UG2); "intercom (one short)" (UG1, via summariser); sets with Voice Announcement Disable "ring automatically instead to signal intercom calls" | UG2 p.4; UG1 p.5; ADM:654-658; SVC:1796-1807 | 0E |
| Voice-announce beep | "you'll hear a short beep followed by the caller's voice over your speaker"; caller: "When you hear the beep, make the announcement or start your conversation." | STD p.4; UG2 p.5, p.6 | none (audio) |
| Transfer ring | "transferred call (one short and one long ring)"; "the distinctive ring of a transferred call" | UG2 p.4; ADM:476-481, 1934-1936, 2007-2008; ADM1 p.14 | 97 |
| Transfer-return ring | "returns to your phone with the distinctive two-ring transferred call signal" | UG2 p.6; ADM:1450-1453, 488-491 | 97 |
| Call-waiting ring | "Provides brief ring or voice announcement from speaker and flashing green light to indicate that another call has come in" | ADM:326-329; UG1 p.5 | 8B |
| Hold reminder | "Beeps every minute as a reminder that a person is on hold."; "your voice terminal rings periodically to remind you of the held call" | ADM:392-394; UG2 p.6 | 96, 92 |
| Line Request | "When the line is free, you will hear a beep."; "returns a tone when the line becomes available" | UG2 p.5; ADM:408-413 | 96 |
| Manual Signaling | "Touching an Intercom Auto Dial button causes a beep at the voice terminal represented by the button."; works "even when they are busy on the telephone" | ADM:557-561; UG2 p.15 | 05, 01 |
| Program-mode reminder | "The voice terminal rings every 5 seconds to remind you it is in program mode."; fault "will not stop ringing" = switch left at P | ADM:1735, 2144; UG2 p.10; SVC:934-941 | 83 |
| Personalized ring | "Allows selection of one of eight ringing signals for any voice terminal."; "Touch Speaker repeatedly until you have a ring you like (there are eight)." The eight are not described. Feature Package 2 only | ADM:604-606; UG2 p.19 | PPP field |
| Confirmation | "If you hear a two-beep signal, you know the reset worked."; "You will hear two short tones." | ADM:1569-1570, 2349; SVC:5902-5906 | BE |
| Administration refusal | "The system automatically alerts you with a single, low-pitched ring if you try to administer a part of it that is in use." The only error tone the classic documents describe | ADM:815-817, 874-877, 1570-1572 | D6 |
| Self-test | "the red and green lights flash alternately and a tone sounds regularly"; KB: "the phone will ring continuously" | SVC:1470-1472, 4972-4976; STD p.5; KB | none (local) |
| Button click | "The volume control changes the volume of alerting rings, speaker, and button clicks." | SVC:2761-2763, 4989-4991 | none (local) |

### R3. Other documentary facts about sound [D]

Handset tones:

| Tone | Manual's words | Source |
|---|---|---|
| Outside dial tone | passed through from the line; faults are described as "no dial tone" | SVC:1177, 2113; ADM:2098 |
| Intercom dial tone | also given to an off-premises telephone that holds a call: "Intercom dial tone will indicate the call is on hold" | SVC:1829-1831, 1242 |
| Busy signal | "While Do Not Disturb is in effect, callers get a busy signal." | ADM:531-534; UG2 p.15 |
| Outside ringback | "Outside callers hear the usual ringing sound, even though your phone does not ring." (from the central office) | UG1, via summariser |
| Dialling | "you'll hear rotary clicks ... (hear tone signals)" | UG2 p.16 |
| Intercom ringback, error tone | not described in any document read (measured: section 2) | |

Things that are not separate set sounds:

| Item | Documents | Bench |
|---|---|---|
| Delayed Ring | the 8F ring starting late; ADM1 p.14: other sets ring "after two rings" | first ring 9.6 s after the call appeared [M1: `2026-12-05_234746`] |
| Group Page | a voice announcement over the speaker (ADM:1406-1409, UG2 p.17); no beep mentioned | no beep [M] |
| Loudspeaker-page tone | "all paging announcements are preceded by a tone", to the external paging system, by the Paging Signal switch on the Type II cartridge (SVC:438-442, 4072-4079) | not recorded |
| Extra Alert | external bell, horn or strobe on the Type III cartridge (ADM:727-731) | no such cartridge |
| Message Waiting, Privacy | lamps only (UG2 p.8; ADM:441-443) | lamps only [M] |
| Do Not Disturb | the set is silent (ADM:531-534) | no alert words [M] |
| "Peculiar ringing" | a fault symptom after a brief power outage on early 10-button sets (SVC:911-919, 2080-2084) | not tried |
| Night service, callback ring, priority ring | not found in any classic Merlin document | - |

Settings that change what rings (what the control unit then sends: `BEHAVIOUR.md` F
and G):

| Setting | Effect | Source |
|---|---|---|
| Line Ringing: Ring / Delayed Ring / No Ring | per line, per set; "does not affect ringing on intercom calls or transferred calls" | ADM:1604-1643; UG2 p.19 |
| Do Not Disturb (`*71` button) | no ringing; transfers return; intercom callers get busy | ADM:1766-1768, 531-534 |
| Voice Announcement Disable | intercom calls ring (0E); announced transfers arrive "as transfer rings" | UG2 p.20; ADM:654-658 |
| Personalized Ringing | one of eight rings | UG2 p.19 |
| Transfer Return count (`*21`-`*29`, `*20` off) | rings before an unanswered transfer returns; default three | ADM:1450-1457, 2319-2321 |
| Button-free ring (`*31` / `*32`) | whether a button-free set rings | ADM:1503-1508 |
| Ringing Yes/No switches | Standard Features only; with Feature Package 2 the switches mean something else | SVC:261-267 |

System 25 (`manuals/s25.txt`) is a different control unit: its ring cadences
(S25:6674-6679) must not be carried over.

### R4. Documentary sources

| Key | Document | Where |
|---|---|---|
| ADM | Administration Manual, Feature Package 2, 999-504-136 IS, Issue 2, Sept 1985 | `manuals/merlin-206-410-820-fp2-admin-manual.txt` |
| SVC | Service manual 518-600-012IS, with the set instruction sheets | `manuals/merlin-410-820-service-manual.txt` |
| UG2 | User's Guide, Feature Package 2, 999-500-136IS, Issue 2, Sept 1985 | `manuals/incoming/merlin-206-410-820-fp2-users-guide.txt` |
| PAT | US 4,477,697, ring encoding (filed 1982) | `patents/US4477697A.txt` |
| ADM1 | Administration Manual, Feature Package 1, 999-504-135 IS, Issue 5, July 1985 | https://support.avaya.com/css/P8/documents/100009171 |
| STD | Standard Features User's Guide, 999 502 136IS, Issue 1, June 1984 | https://archive.org/download/manualsonline-id-f036502a-7803-47e8-962a-dc4483c83164/f036502a-7803-47e8-962a-dc4483c83164.pdf |
| UG1 | User's Guide, Feature Package 1, 999-500-135IS, Issue 5. **Read only through an automated page summariser, pages 5-8 of 18: check quotes against a scan** | https://www.manualslib.com/manual/755979/AtAndt-Merlin-206.html |
| KB | Avaya article on the T/P test mode (covers later sets too) | https://support.avaya.com/kb/public/SOLN116162 |

A scan of UG1 was not reachable on 2026-12-05 (HTTP 522):
https://mirror.tipsy.coffee/packages/cios-dhitechnical/TheTelecomArchive_Mirror/999-500-135IS_I5.pdf
No recording of a classic Merlin set ringing was found online; our own are in R6.

### R5. How the recordings were made

- **Audio pairs:** Analog Discovery 3, 1+ and 2+ on the pair, minus leads and ground
  on pin 6, wide input range (`013704` clipped on the narrow one);
  `tools/capture_audio.py` writes `.wav`, `.npz`, `.png`. Hookup and limits: `BENCH.md`.
- **Microphone:** the laptop's built-in microphone beside the set, `pw-record` at
  48 kHz mono, input volume 0.30 (1.00 clips). Check the privacy switch and the mute
  first (two takes were lost to them).
- **Microphone with the data pair:** record both at once and press Hold once at the
  start; key code 63 in the status words and the click in the sound give the offset
  between the two clocks. Within a take the offset holds to 2-15 ms.
- **Tools** (`tools/README.md`): `mic_events.py` (events, lengths, levels, spectrum),
  `mic_slots.py` (L / M / H per 50 ms; bands 480-620, 690-800, 1020-1160 Hz),
  `audio_tones.py`, `dtmf_bursts.py`, `timeline.py`, `transcribe.py` (speech to text;
  prints false text on music and silence).
- A second set ringing in ring 4 nearby covers the L slots of the set under test
  (`232905`, `234457`); unplug it.

Clock offsets (microphone time = data time + offset):

| Take | 1 | sync | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9b | 10b |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Offset, s | 3.4 | 2.90 | 2.87 | 2.917 | 2.90 | 2.958 | 3.00 | 2.85 | 2.9 | 4.40 | 2.81 |
| From | tool start | clap | Hold | 5 clicks | ring | 8 clicks | rings | Hold | assumed | ring words | log |

### R6. Recordings

Source: "mic" = microphone `.wav`; "4-5", "7-8" = that pair (`.wav`, `.npz`, `.png`);
"data" = data-pair capture. Where two ids are given the first is the microphone file.

| Id | Take | Source | Content |
|---|---|---|---|
| `013151`, `013659`, `013812` | | 7-8, 4-5 | idle levels |
| `013204` | | 7-8 | voice announce to line 10: level step, beep, speech |
| `013400` | | 7-8 | announce with speech both ways: reply needs Microphone on |
| `013704` | | 4-5 | clipped, unusable |
| `014219`, `014442` | | 4-5 | announce calls with speech |
| `015038` | | 4-5 | narrated: live only while the handset is up |
| `015344` | | 4-5 | outside call on the handset, hold music |
| `015741` | | 7-8 | outside call on the speakerphone: silent |
| `020015` | | 7-8 | second voice announce |
| `020629` | | 7-8 | group page: no beep |
| `020905`, `021217` | | 7-8 | hands-free reply, alone and with the caller's handset unplugged |
| `021515`, `021733` | | 4-5 | outside call on the speakerphone: 4-5 both ways |
| `212551` | | 4-5 | outside dial tone, DTMF 5, intercom dial tone |
| `212819` | | 4-5 | announce beep, group page, busy tone |
| `213658`, `213847` | | 4-5 | ringing tone; three quick taps of 5 |
| `220146` | | 4-5 | all twelve keys on line C |
| `220330` | | 4-5 | nothing (stored number lost at power-off) |
| `220441` | | 4-5 | `#60` twice, two hand-keyed 5s |
| `220903` | | 4-5 | 5 on line A, 5 on line C |
| `221602`, `222242` | | mic | clipped / superseded |
| `222345` | | mic, line 10 | outside ring, Hold key x3, reminder |
| `222723` | | mic, line 12 | the same on the BIS-10 |
| `223016` | | mic, line 12 | intercom ring, transfer ring |
| `223345` | 1 | mic + 4-5 | 0E, 83, 8F, 97: nothing on 4-5 |
| `223735`, `223736` | sync | mic at line 12 + 4-5 of line 10 | ringing tone against the ring |
| `224021` | 2 | mic + data | 0E, 83, 8F, 97 |
| `224934`, `224935` | 3 | mic + data | 05, 8F, 8B, 92 |
| `225745` | 4 | mic + data | 96 |
| `230207`, `230208` | 5 | mic + data | all eight rings |
| `230454` | 6 | mic + data | 0A, 83, 97, 93 |
| `230946` | 7 | mic + data | 05, 01, two announce calls |
| `231452`, `231453` | 8 | mic + data | announce beep with the speakerphone volume up |
| `232905` | 9 | mic only | outside ring in ring 1 |
| `233356` | 9b | mic + data | 23, 2F |
| `234331` | 10 | data (mic muted) | 37 |
| `234457` | 10b | mic + data | 2F, 37 |
| `234806` | 11 | 4-5 | key 5 on lines A-D; error tone |
| `235254` | 12 | 4-5 | announce beep; busy tone with Do Not Disturb |
| `235655` | 13 | 4-5 | Outside Auto Dial with pause and stop |
| `2026-12-07_000014` | 14 | data | programming that button |
| `2026-12-07_000407` | 15 | 4-5 | pause; resume after Stop |

### R7. DTMF per key

Line C, peak mV per tone [M: `220146`; re-run with `tools/dtmf_bursts.py` 2026-12-07].

| Key | Low Hz | High Hz | Low mV | High mV | Held ms |
|---|---|---|---|---|---|
| 1 | 697.5 | 1215.6 | 37.2 | 53.1 | 325 |
| 2 | 697.3 | 1336.7 | 37.0 | 55.7 | 192 |
| 3 | 697.9 | 1485.6 | 37.5 | 55.5 | 143 |
| 4 | 771.0 | 1215.0 | 38.8 | 53.0 | 140 |
| 5 | 771.1 | 1336.7 | 39.4 | 55.8 | 192 |
| 6 | 771.1 | 1485.3 | 39.3 | 56.0 | 215 |
| 7 | 853.2 | 1215.0 | 41.0 | 53.0 | 218 |
| 8 | 853.3 | 1336.7 | 41.1 | 55.7 | 248 |
| 9 | 853.2 | 1485.3 | 41.0 | 56.0 | 303 |
| * | 943.9 | 1215.6 | 43.0 | 53.0 | 242 |
| 0 | 943.6 | 1336.7 | 42.9 | 55.7 | 295 |
| # | 943.6 | 1485.3 | 42.8 | 56.0 | 325, 370 |

Nominal: 697 / 770 / 852 / 941 and 1209 / 1336 / 1477 Hz. Line C reads +0.06 to +0.3 %
on the low group and +0.5 %, +0.05 %, +0.56 % on the high group.

# BENCH.md: the physical bench and how to work on it

The rules, the state the bench was left in, then reference tables: equipment, jacks,
hookups, test calls, recording, a cheat sheet of set procedures, known faults. What
the wire carries is in `PROTOCOL.md`, what the control unit does in `BEHAVIOUR.md`,
sounds in `SOUNDS.md`, tools and commands in `tools/README.md`, captures in
`captures/INDEX.md`.
Tags: [M] measured, [M1] measured once, [I] inference, [D] documentation, [?] unknown.

## 1. Rules

| # | Rule |
|---|---|
| 1 | **Never put a signal lead on pin 3.** It is -48 V against pin 6 [M] (jack 10, no set: 2026-12-04, and -48.31 and -48.19 V on 2026-12-07); the AD3 inputs work to +/-25 V. |
| 2 | **Passive only.** Nothing that drives a set or the data pair, nothing in a set's "Other" jack, no bridged pins, until a written plan exists and Chris has agreed (`DESIGN.md`, "Before driving a set"). The AD3's W1/W2 and V+/V- leads stay unconnected. |
| 3 | No System Reset (`*99`) and no `*4n` (it reassigns lines on every station). |
| 4 | Test calls only to 141-144 through `tools/ring_merlin.sh`. From a Merlin set only 101 and 102 (the house PBX's audio testers) may be dialled. No other numbers unless Chris asks. He offered his own number for takes 13 to 15 only; it is not written in this project ("Chris's own number"). |
| 5 | **After any power-off the 410 is at factory defaults** (fault F1), and Chris switches it off whenever he moves cords. Read the state off the lamps before relying on a setting. |
| 6 | WaveForms must be closed before a capture tool runs. |
| 7 | Restarting the GXW4216 gateway drops every analog line in the house for about 2.5 minutes: ask Chris first. |
| 8 | Claude cannot hear. What a sound was comes from Chris or from `tools/transcribe.py`. |
| 9 | Power the 410 off before touching the cartridge; pulling it at all is Chris's decision (`OPEN.md` D-9). |
| 10 | **Laptop on battery while the AD3 is connected.** Pin 6 against mains earth has never been measured; unplug the AD3's USB cable before plugging in the charger (working rule of the bench sessions; not in the log before 2026-12-07). |
| 11 | One recording at a time, started only on Chris's "go" or "set"; no long reports while one runs. |

## 2. State when last touched: 2026-12-07 22:30

**Changed 2026-12-08 evening (`notes/2026-12-08a`), not yet folded into the table:** AD3
probes are on the tap at pins 4 and 5 (1+ on wire 4; channel 2 with its two leads
reversed, to be swapped back; Chris asked at 22:45, not confirmed). After take 5 the
983 ohm resistor is out and the set's wire 4 is back (seen in the recording). The
headphone-to-RCA cable to the cartridge's music and page terminals is unplugged
(Chris 21:51). Whether the 410 lost power since 2026-12-07: asked, not answered.

Valid only if the 410 has not lost power since (rule 5). The 410 lost power between
2026-12-06 22:40 and this session (Chris, 20:05), so it started tonight from factory
defaults; the time of that power-off is not recorded. Source of every row: the log
`notes/2026-12-07c`; the cabling rows are as Chris confirmed at 22:35.

| Item | State | Source |
|---|---|---|
| Tap | on jack 10 with line 10 (BIS-34D), back to normal: the sense resistor used for the supply-current readings is out and the plain pin 3 jumper is in | Chris 22:35 |
| AD3 probes | not on the breadboard. Put 1+ on pin 1 and 2+ on pin 2, grounds on pin 6, before the next data capture | Chris 22:35 |
| Lines 11 and 12 | 10-button set in jack 11, BIS-10 in jack 12, both direct | Chris 22:35 |
| Option switches | not touched: 1 down (Admin), 6 up (Area Code), Tone | 2026-12-06 20:22 |
| Line jacks | A = gateway port 9 (141), B = port 10 (142), C and D empty | Chris 20:05 |
| Line 10 programming | factory defaults, except that Line A's ring option was cycled many times for the lamp videos and left on Ring (6) at 20:44; read the lamp in P before a call test | captures `2026-12-07_204130`, `204418` |
| Everything else | factory defaults [I] | rule 5 |
| A call in progress | none | captures of 20:48 |
| Fluke 117 | its current fuse is blown (11 A, 1000 V fast, Fluke PN 803293): volts and ohms only; current by sense resistor | log 21:2x |

Keep this section current: rewrite it at the end of every session and after every
re-cabling, and log every power-off with its time. Older "bench state" lists in the
log are void.

## 3. Equipment

| Item | What is known |
|---|---|
| Control unit | AT&T Merlin 410, delivered 2026-11-24 (sold as "with paging and music on hold"). Feature Package 2 cartridge with an aged memory battery (F1). Type II or III cartridge fitted: not recorded [?] |
| Line 10 set | BIS-34D: 34 buttons, display, speakerphone; idle status `0043`; separate ringer and speakerphone volumes |
| Line 11 set | classic 10-button, membrane (model number not read); idle `0042`; dead red lamp on Line B (F2) |
| Line 12 set | BIS-10; idle `0042`; worn T/P switch (F3); third station since 2026-12-06 19:35 |
| Fourth set | classic 34-button, no display; idle `0042`; on the tap once, 2026-12-05 22:36 [M1] |
| Gateway | Grandstream GXW4216 of the house PBX; ports 9-12 = extensions 141-144 = line jacks A-D |
| Scope | Digilent Analog Discovery 3 (AD3), serial 210415C1510D, flying leads, USB to lyra |
| Tap | two RJ45 screw-terminal breakouts back to back through a breadboard, 1:1. Cords straight or reversed, and the breadboard row reading: not confirmed [?] |
| Laptop | lyra: WaveForms 3.25.1, Adept runtime 2.30.1, `pw-record`; it was on battery for the first AD3 connection |
| Microphone | laptop built-in; hardware privacy switch and software mute have each cost a take; input level 0.30 does not clip. A Blue Yeti did not enumerate |
| Not on the bench | Hands-Free Unit, Headset Adapter, General Purpose Adapter, paging gear, music source, a 5-button set, set power supplies, Models 206 / 820, a second tap (`OPEN.md` H-9) |

## 4. Jacks

| Station jack | Set | Connection | Name in the documents |
|---|---|---|---|
| 10 (the administrator position) | BIS-34D | through the tap | line 10 (BIS-34D) |
| 11 | classic 10-button | direct | line 11 (10-button) |
| 12 | BIS-10 | direct | line 12 (BIS-10) |
| 13-19 | nothing; 15 served as "the empty jack" | | |

This is where each set belongs since 2026-12-06 20:32; Chris unplugs sets for
single-set recordings. Earlier the tap was on jack 11 from 2026-12-05 22:22 to
2026-12-06 01:05, at 02:35-02:37 and from 15:32 to 20:29, otherwise on jack 10; per
capture see `captures/INDEX.md`.

Line jacks A to D are the outside lines ("Line A" is not "line 10"): A and B go to
the gateway, C and D have nothing plugged in. An empty line jack can still be seized
(`BEHAVIOUR.md`, part 3, B).

Option switches: ten slide switches above the station jacks, no label on this unit
(F4). Switch 1 (leftmost) down = Admin; switch 6 up = Area Code; the others do
nothing with Feature Package 2. Found 2026-12-06 20:10 all up except switch 1; left
as in section 2. Functions: `BEHAVIOUR.md`, part 3, K.

## 5. Hookups

AD3 ground and both minus leads always go to pin 6; nothing ever goes to pin 3. Only
one pair can be recorded at a time; Chris moves the probes, and the move goes into
the log entry.

| Recording | 1+ | 2+ | Range | Note |
|---|---|---|---|---|
| Data pair | pin 1 | pin 2 | default | |
| Conversation pair | pin 4 | pin 5 | `--range 50` | the narrow default range clips on a call |
| Paging pair | pin 7 | pin 8 | `--range 50` | |

Pin roles and levels: `PROTOCOL.md`, "Physical layer". The audio pairs float, so the
DC level the scope shows on them is set by the scope (`OPEN.md` B-20).

AD3 limits [D] (WaveForms 3.25.1 help, `start10.html`, checked 2026-12-04): inputs
differential, 1 Mohm and 24 pF to ground each; above 500 mV/div each input may sit
+/-25 V from ground (+/-50 V absolute maximum); at 500 mV/div or below +/-5 V
differential and -20 to +5 V common mode. Flywires: 1+ orange, 1- orange/white, 2+
blue, 2- blue/white, grounds black, V+ red, V- white, W1 yellow, W2 yellow/white.

Software: WaveForms and Adept from the AUR; the Adept libraries are in
`/usr/lib/digilent/adept`, off the linker path (the capture tools set
`LD_LIBRARY_PATH` themselves); scripting through `/usr/lib/libdwf.so`.

## 6. Test calls

`tools/ring_merlin.sh 141` rings line jack A, `142` jack B; 143 and 144 ring nothing
while jacks C and D are empty. Chris approved the script for test calls on 2026-12-05;
options and behaviour are in `tools/README.md`. Write the send time it prints into the
log entry. Who may be called: rule 4.

The gateway's own dial tone, reorder tone, 800 ms loop-current cut, ring-back after a
flash and acceptance of pulse dialling look like Merlin behaviour and are not:
`BEHAVIOUR.md`, "Not to emulate".

## 7. Recording

Command lines, file formats and the alignment recipe are in `tools/README.md`
(sections 2 and 6). This is the bench side. A capture is finished when it has a log
entry and a row in `captures/INDEX.md`; the file label is only the plan.

| Recording | Before the take |
|---|---|
| Any AD3 capture | WaveForms closed; probes on the right pins (section 5; section 2 says where they were left) |
| Audio pair | put the pins in the label; key presses are not visible, so repeat the step on the data pair when "what was pressed when" matters |
| Microphone | privacy switch on, input not muted, level 0.30; laptop beside the set under test; other sets unplugged or silent (a second ringing set covers the recording); no volume control touched during the take |
| After re-cabling | a 5 s data capture as tap check: idle `0043` = BIS-34D on the tap, `0042` = another set |

**Combined take** (microphone with the data pair): start both recordings, wait about
5 s, press Hold once on hook as the marker, run the script of the take, then place
the test call. A marker pressed earlier falls before the data starts (takes 5, 8,
9b). With an audio pair there is no key code: clap at the mouthpiece with the handset
off hook. The clock offset differs from take to take (2.8 to 4.4 s) and is measured
each time. Levels are not comparable between microphone files: the ringer volume was
moved between takes, and the BIS-34D's ringer and speakerphone volumes are separate.

## 8. Cheat sheet

How to do things at a set; what each puts on the wire is in `BEHAVIOUR.md`, part 3.
UG = User's Guide, AM = Administration Manual (`SOURCES.md`); "-" = no page collected.
The T/P switch has three positions: T (test, sprung), centre, P (program).

Program a button: T/P to P, touch the button, dial the code, T/P to centre (chart: UG
pp. 11-12). A feature put on a second button leaves the first.

| Code | Feature | Manual |
|---|---|---|
| `*6` + station | Intercom Auto Dial; touched on hook it is Manual Signaling | AM p. 30; UG p. 15 |
| `*66` | Loudspeaker Page | UG |
| `*70` | Auto Answer-Intercom (for a Hands-Free Unit) | UG pp. 11, 15 |
| `*71` | Do Not Disturb (touch to switch on or off) | UG pp. 11, 15; AM p. 30 |
| `*72` | Privacy | - |
| `*85` | Call Pickup | UG p. 16 |
| `*90` + number | Outside Auto Dial. In the number: Hold = pause, Drop = stop (press the button again for the rest), Recall then Hold = flash, Transfer = switch to Touch-Tone | UG p. 13 |
| `*95` + `#60`-`#99` | System Speed Dial on a button (did nothing: `OPEN.md` B-7) | UG |

Other settings in P:

| To set | Steps in P | Manual |
|---|---|---|
| Ring option of a line | touch the line button: Ring, Delayed Ring, No Ring, Ring | AM p. 28 |
| Voice Announcement Disable | touch Intercom: green on = announcements allowed | UG p. 20; AM p. 13 |
| Personalized ring | touch Speaker: each touch steps to the next of eight and sounds it | UG p. 19 |
| Automatic Line Selection | dial `**`, touch the line buttons in order, each once | UG p. 20 |
| Personal Speed Dial (5- and 10-button sets) | dial `#01`-`#22`, `*90`, the number | UG p. 17 |

In use:

| To do | Steps | Manual |
|---|---|---|
| Self-test | hold T/P at T | Service Manual CIB 2853 |
| Transfer, plain / announced | Transfer, station, hang up / Transfer, Intercom, station, speak, hang up | UG p. 6 |
| Conference; drop a leg | Conference, then a line button; Drop, then that line's button | UG p. 7 |
| Line Request | on hook, touch a busy line's button | UG p. 5 |
| Group page; loudspeaker page | Intercom + `70`-`79`; Intercom + `6` | UG p. 17 |
| Call Pickup | Intercom first, lift, `#3` + the ringing station | UG p. 16 |
| Held call on a line without a button | `#*` | UG |
| Redial: last / saved | `#24` / `#23`, or the attendant set's buttons | - |
| System Speed Dial | `#60`-`#99` | AM p. 24 |
| Send Message (line 10) | Send Message, then the station's Auto Dial button; again to clear | AM p. 35 |
| Recall; group listening | Recall during a call; Speaker during a handset call | UG pp. 8, 9 |

Administration, at line 10 only:

| To do | Steps | Manual |
|---|---|---|
| Enter | switch 1 down; T/P to P; Administer (the Send Message button) or `#01` as the FIRST key in P | AM p. 17 |
| Leave | Administer closes the current item; T/P to centre leaves | - |
| Select a station | its Auto Dial button or its number | AM p. 17 |
| Give or take a line | station selected, touch the line button (then redo `**` at that station) | - |
| Call restriction | station selected, touch Restrict (left Intercom): none, outward, toll | AM p. 23 |
| Button-free operation | station selected: `*31` ringing, `*32` silent, `*34` normal | AM pp. 25-26 |
| Transfer Return | NO station selected: `*21`-`*29` rings, `*20` never | AM pp. 17, 25 |
| Paging group | `*70`-`*79`, then up to three Auto Dial buttons | AM p. 25 |
| System Speed Dial entry | `#60`-`#99`, then `*90` + number | AM p. 24 |
| System Reset, `*4n` | NOT to be run (rule 3). Reset was run once, 2026-12-05 00:28, before the rule | AM p. 27 |

## 9. Known faults and quirks of this bench

| Id | Fault | Consequence |
|---|---|---|
| F1 | **The 410 keeps no programming through a power-off** [M] 2026-12-06 20:42, 20:48. Cause by Chris: aged memory battery of the cartridge (not inspected) | assume factory defaults after any power-off; check every "setting vanished" puzzle against a power cycle; not to be emulated (`BEHAVIOUR.md`, "Not to emulate") |
| F2 | Line 11: the red lamp of Line B is dead | trust the wire there |
| F3 | Line 12: the P contact of the T/P switch chatters for seconds [M1] | status bit 10 chatters in its captures |
| F4 | No option-switch label on the control unit | use section 4 |
| F5 | Membrane sets: a faint whine from the idle speaker (`OPEN.md` B-21) | audible in microphone takes |
| F6 | T/P switches pass through T for 75 to 500 ms on the way back from P | short `08xx` status words are not presses of T |
| F7 | A faint 7.8 to 8.4 kHz tone at 0.3 mV on every audio-pair recording | ignore it |
| F8 | Pair 1-2 reads an unstable 400 to 734 ohm with the 410 unpowered | not known to be a fault |
| F9 | Line 12 is not on a tap | what it receives is inferred from line 10 and Chris's eyes |
| F10 | `DebugErc.log` in the project root is rewritten by the Adept runtime [I] | not project data |

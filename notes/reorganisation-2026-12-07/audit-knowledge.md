# Knowledge audit of merlin-atl (read-only), 2026-12-06

Input for the agent that will rewrite the knowledge base. Nothing in the project folder
was changed.

Read in full: `CLAUDE.md` (135 lines), `PROTOCOL.md` (587), `NOTES.md` (3443, all of
it), `ALERT-SOUNDS.md` (218), `SCENARIOS.md` (238), `HANDOFF-2026-11-25.md` (283).
Consulted: `patents/US4477697A.txt` (paragraphs at lines 29-49), one-line greps of
`patents/US4560837A.txt` and `US5048080A.txt`, a grep over the 121 decoded
`captures/*.txt`, and `tools/capture_atl.py` (imports only).

Line-number prefixes: **N** = NOTES.md, **P** = PROTOCOL.md, **C** = CLAUDE.md,
**A** = ALERT-SOUNDS.md, **S** = SCENARIOS.md, **H** = HANDOFF-2026-11-25.md. All line
numbers are those of the files as they stood at 23:36 on 2026-12-06 (the same state as
`backups/2026-12-06_2340_docs-and-tools_before-reorganisation.tar.gz`, presumably).
Provenance tags are the project's: [M], [M1], [I], [D], [?].

Contents: 0 two cross-document findings the log itself never made; 1 gaps; 2
contradictions and stale statements; 3 open questions and ideas; 4 design-relevant
facts; 5 proposed outline.

---

## 0. Two findings from cross-reading that are in no project document

Both are mine, made during this audit. Neither is a bench finding. Treat both as
hypotheses until Chris or the next agent has checked them; they are listed first
because they change what "open" means in sections 2 and 3.

### 0.1 The alert code is the ring data word of US 4,477,697, bit for bit [D + M, link is I]

The frozen handoff already summarises that patent (H L102-118) and lists as inference 2
"The 8-bit ring word probably occupies 8 of the 16 control-frame data bits" (H L177-178).
No later document mentions the patent (grep for `4,477`, `4477`, `M0`, `envelope`,
`suffix` in NOTES, PROTOCOL, CLAUDE, SCENARIOS, ALERT-SOUNDS: no hit). PROTOCOL.md
rebuilt the structure empirically as "PPP TTTTT" (P L157-158) and still lists the
meaning of the type bits as unknown (P L534-536, P L171 "not understood [?]").

Patent text (`patents/US4477697A.txt` lines 41-49), with M0 taken as the least
significant bit of the alert code:

| Bits of the alert code | Patent field | Patent meaning [D] |
|---|---|---|
| 1-0 (M1 M0) | envelope | 00 OFF; 01 (M0=1, M1=0) STEADY: tone until changed; 10 (M0=0, M1=1) SHORT: prefix segment only (600 ms); 11 LONG: prefix 600 ms + suffix 600 ms |
| 2 (M2) | volume | 1 = full, 0 = lower |
| 4-3 (M4 M3) | prefix state | 00 D0 no prefix; 01 (M3=1) D1 "outside": tone for the whole 600 ms; 10 (M4=1) D2 "inside": tone for the first 200 ms, 400 ms silent; 11 D3 "priority": 100 ms tone, 100 ms gap, 100 ms tone, 300 ms silent |
| 7-5 (M7 M6 M5) | LONG: suffix, three 200 ms slots, M5 = slot 1, M6 = slot 2, M7 = slot 3, 0 = low tone, 1 = high tone, **except 0,0,1 (our PPP 4) = medium tone in all three slots**. SHORT: M5-M6 alternate prefix frequency, M7 = 20 Hz modulation on. STEADY: M5/M6 = 0/0 medium, 0/1 low, 1/0 "special", 1/1 high; M7 = 20 Hz amplitude modulation on |

Patent numbers [D]: ring cycle 5200 ms = 1200 active + 4000 quiet; tones L 530, M 750,
H 1060 Hz from a 15 kHz clock; modulation 20 Hz; in LONG mode modulation is always on.

Every code measured on the bench decodes to what was heard and measured:

| Code | Decode by the patent | Measured (P L127-139, L174-186; N lines given) |
|---|---|---|
| 8F | LONG, full, D1, suffix (M5, M6, M7) = (0, 0, 1) = MMM | one warbled 1.2 s burst near 740-758 Hz (N L3120) |
| 2F | LONG, full, D1, suffix (M5, M6, M7) = (1, 0, 0) = H L L | M 0.6 s, H 0.2 s, L 0.45 s (N L3350) |
| 8B | LONG, lower, D1, MMM | the 8F figure, 10 dB down (N L3150) |
| 97 | LONG, full, D2, MMM | 0.22 s, silent to 0.60 s, then 0.6 s (N L3121) |
| 93 | LONG, lower, D2, MMM | the 97 figure, 14 dB down (N L3198-3199) |
| 83, A3 ... 63 | LONG, lower, D0, suffix = PPP | silent 0.6 s, then the three slots; 13 dB down; PPP bit 0 = slot 1, bit 1 = slot 2, bit 2 = slot 3, PPP 4 = MMM (N L3222-3241) |
| 0E | SHORT, full, D1, medium, modulation off | 0.6 s steady 758 Hz, no 20 Hz lines (N L3055-3057, L3118) |
| 0A | SHORT, lower, D1, medium, unmodulated | the same, 13.6 dB down (N L3189-3190) |
| 96 | SHORT, full, D2, medium, modulation on | one warbled burst 0.2-0.27 s, full level (N L3173-3176) |
| 92 | SHORT, lower, D2, modulated | 0.198 s warble, 10 dB down (N L3151) |
| 05 | STEADY, full, medium, unmodulated | steady 758 Hz until 0x0000 (N L3148, L3257-3258) |
| 01 | STEADY, lower | the same, 12.6 dB down (N L3259-3260) |
| D6 | SHORT, full, D2 (200 ms), M5/M6 = 0/1 = low tone, modulated | not yet recorded; manual: "single, low-pitched ring" (A L76) [D]. Prediction: 0.2 s near 545 Hz, warbled |
| BE | SHORT, full, D3 = two 100 ms pulses 100 ms apart, M5/M6 = 1/0 "special" frequency, modulated | not yet recorded; heard as "two beeps" (N L247, L252-253) |
| 00 | OFF | stop word |

Consequences if confirmed: "bit 2 = full alert" (P L145-150) is the patent's volume
bit [D]; the "type" field is envelope + volume + prefix; PPP 4 "does not follow the
rule" (P L177-178) is the patent's documented special case; D6 and BE are not "fixed
ring choices" (P L188-189) but SHORT-mode frequency/modulation selects; the two halves
found at 23:29 (N L3303-3310) are the patent's prefix and suffix; the 5.125 s repeat is
the patent's 5.2 s ring cycle; H L141-142 (0x0005 = "sound a predetermined alerting
tone") is our code 05. The patent also predicts codes never seen (STEADY low/high/
special, STEADY with modulation, SHORT D1 modulated, D3 in LONG mode), which a driven
set could confirm. Measured tones (M 740-758, L about 545, H about 1090 Hz) are about
1-3 % above the patent's 750/530/1060.

Caveats: the patent gives the M5/M6 frequency table for STEADY mode only and says of
SHORT mode just that M5-M6 select "frequencies other than the medium frequency"; the
D6 and BE rows apply the STEADY table to SHORT mode, which is my assumption. In the
patent D2 is the "inside call" prefix; the 410 uses it for the transfer ring and the
short attention ring. Not checked by me: the patent's FIG. 3-5 drawings (not in `patents/fig/`, which holds
only US 4,454,383), and the LONG-mode slot order against a ring with an asymmetric PPP
other than 1 (2F, HLL is the only long ring recorded in a non-default choice).

### 0.2 Bits 14 and 15 are used in both directions; the "glitch" frames have valid CRCs [M from raw captures, meaning I]

PROTOCOL.md says bit 15 of the control word is "the only time a bit above 12 has been
seen" (P L70-71) and shows status bits 15-12 as 0 (P L239-240); NOTES dismisses three
sightings as capture glitches (N L1398-1399 "a capture glitch, ignore"; N L1879-1880
"Not looked into [?]"; N L2855 "decode noise, ignored") and the 20:55 census says
"bits 13-14 are never set outside the not-answering flag" (N L2710-2711).

A grep of all `captures/*.txt` for status words with a top-nibble bit and control
words with bit 13/14 gives seven lines in four files. I recomputed the CRC-8 of every
word below (poly 0x9B, init 0xFF, xorout 0xFF): all valid.

| Capture file (prefix) | Line | Control | Status | Context |
|---|---|---|---|---|
| `2026-12-06_023736_...message-waiting...` | 1142-1143 | `c043` decoded in the control slot 0.70 ms after a garbled control frame (it is the set's reply), then `8100` | `4043` | first replies of a display set just plugged in (N L1277-1278) |
| `2026-12-06_140832_...loudspeaker-page...` | 77 | `8a80` (the previous non-filler word `1a80`, A8 = 0, sent again in the next slot with bit 15) | `4043` | idle scan; the log's "bit errors (status 4043, control 8a80)" |
| `2026-12-06_173954_...star25...` | 1330 | `9100` | `4042` | idle |
| same | 1339-1341 | two undecodable control frames (len 21, 22), then `d920` (bits 15 and 14 + 92 = 0, which had been sent as `1920` 75 ms earlier) | `c042`, `c042`, then `4042` | the log's "status words with top bits set (4042, c042)" |
| `2026-12-06_212132_...t7...` | 500 | `9100` after a corrupted exchange | `4143` | line 11 going off hook put noise on the pair |

Observations [M, 5 of 5]: every control word with bit 15 that was answered drew a
status word with bit 14 (0x4000) set. Status bit 15 (0x8000) appeared only after
control frames the decoder could not read (twice) and in a set's very first reply after
plug-in. Control bit 14 appeared once, in the word after two status words with bit 15.
In two cases the bit-15 control word repeats the previous command.

Hypothesis [I]: this is the retransmission scheme the link patent describes without
encoding (H L67-68, "the set reports a bad control frame via its status frame and the
controller retransmits"): control bit 15 = "I did not get a valid reply to my last
poll" (already P L77-79 for the unplug case), status bit 15 = "your last frame was
bad", bit 14 = acknowledgement of the other side's flag. Not tested; no control
experiment exists; needs a driven line to settle. The "stray burst" notes (N L2082,
L2338, L2567, L2620) are a different thing in the files I looked at (a control frame
the scope could not decode, with the set's normal reply mis-slotted), but should be
checked the same way.

---

## 1. GAPS: findings in NOTES.md that PROTOCOL.md does not have (or has only in part)

Format: ID | NOTES lines (entry) | finding with tag | where it belongs. "P sections"
refer to today's PROTOCOL.md numbering; section 5 below proposes new homes.

### 1.1 Before 2026-12-06 (bench section and 2026-12-05)

| ID | NOTES | Finding | Belongs in |
|---|---|---|---|
| G1 | L20-26, L29 (Bench) | Tap = two RJ45 screw-terminal breakouts back to back through a breadboard, 1:1, T568B colours; cords and whether straight or reversed "not yet reported" [?] | bench doc; P L29 says only "1:1 tap" |
| G2 | L50-57 | DMM, no set: pins 4, 5, 7, 8 read 0 V against pin 6, and pin 4 against pin 3 reads 0 V, so the audio pairs float relative to the power pair (transformer-isolated [I]) [M1] | P 2 |
| G3 | L85-90 | Two drivers are distinguishable: control-unit burst about 3.05 / 1.6 V, set burst about 3.15 / 1.55 V; turnaround gap about 92 us; idle 2.35 V with a set [M1]. P L43-44 gives one lumped range | P 2 |
| G4 | L115, L383-384 | Poll period measured exactly 25.00 ms; patent says about 25.3 ms (RCV 0.6, TA 0.075, TRNS 0.6, WAIT 10, HUNT 14 ms) [M]/[D] | P 3 |
| G5 | L379-399; H L55-68 | Patent facts never carried into the reference [D]: the set's receiver is off for 10 ms after it replies; transmitter = current source/sink clamped through two diodes to a 2.4 V rail (explains 3.1 / 1.7 V); receiver thresholds +/-1.2 V with a 0.1 V offset; 300 ohm termination at each end; the set drops a frame if the line goes quiet at B14/B16, is not quiet at C27, or the CRC fails; text typos ("+1.1 V", "R about -1.7 V") | P 2-3, tagged [D], beside the measured values |
| G6 | L212-222, L2481-2487, L2508-2528, L2553-2554 | Option switches of the 410: two banks of five above the station jacks; switch 1 (above jack 10) down = Admin, up = Normal [M: Chris 20:18, D drawing]; switch 6 (above jack 15) down = Toll Prefix, up = Area Code [M 20:17]; the other eight have no Feature Package 2 job [D]; this unit has no label sticker; the same switches are "Ringing" (standard features) and "Outward Calls" (FP1) [D, N L2474-2478] | new "control unit hardware" section; P L481 has only "sixth option switch" |
| G7 | L207-211 | System Reset procedure in full [D] (Admin, P, Administer, switch back to Normal, `*99`, power off and on, centre); "single low ring = system in use" | administration reference; P L439-440 is one line |
| G8 | L252, L582, L653, L1925, L1954, L3158 | Alert framing: an alert word is preceded 25 ms earlier by 0x0000 / 0x1000 (seen for BE, 0E, 96, 0A, 97, 05, 8F, 8B, 92); stated as a general rule only at L3158 [M]. P has it for 0E, 0A and 05 only (P L114-115, L172) | P 4 alert section |
| G9 | L361-377 | AD3 limits in full (at 500 mV/div or below: differential +/-5 V, common mode -20..+5 V; 1 Mohm, 24 pF), flywire colours, WaveForms/Adept paths, `LD_LIBRARY_PATH`, AD3 serial; laptop on battery at first connection; pin 6 to mains earth not checked [?] | bench/tools doc; P L585-587 partial |
| G10 | L401-409 | System 25 ATL line card [D]: three pairs per port, -24 V feed there, on-board protocol handler; no formats | sources doc |
| G11 | L438 | After leaving P the line lamps stayed at 6 for about 2 s before being resent [M1] | P 6 programming mode |
| G12 | L455-456 | BIS-10: the P bit chattered for seconds (worn switch); the 410 still entered program mode [M1] | P 5; design fact |
| G13 | L457-459 against L2183-2185 | Unplug seen twice: ten flagged words (2 x `9100`, 8 x `8100`) on 12-05; **twelve** on 12-06, and "the flag rides on whatever word was due" (`89c0` / `99c0`), then "a few last scan words", `19=0`, `18=5` [M] | P 3 (P L74-78 has the first only) |
| G14 | L512-516 | Classic membrane sets whine faintly from the speaker when idle; volume down removes it; BIS sets do not [M: Chris]; source not investigated | set-models section; open list |
| G15 | L527, L540-541, L1198, L1216, L1404, L1496, L1590, L600-601 | The first ring word does not keep a fixed distance from the line lamp: -25 ms, +0.45, +0.25, +0.97, +0.53, +0.69, +0.30 s; delayed ring +0.73 s after the marker returns [M]. P L336 states "25 ms later" from one capture | P 6 incoming call; open list |
| G16 | L626-628 against L3218-3219 | After a Speaker press in P the reminder is sent at once; the repeat came "about 3.2 s later" on 12-05 but "every 5.125-5.175 s" in take 5. Not reconciled | P 4; analysis item |
| G17 | L672-678, L697-704 | Programming a feature onto a second button removes it from the first; a button whose feature moved away goes blank until reprogrammed (`*71` moved from 72 to 67, `*72` restored Privacy) [I from M] | P 6 programming (S F6 has it) |
| G18 | L761-769 | Seen from the transfer target, the return to the sender shows only as a timing shift (gaps 5.199 and 5.150 s after five at 5.125 s); Chris heard "four full rings at 11, then both ring, out of sync" | P 6 transfer |
| G19 | L779, L1941-1946, L2242-2244 | Rule: Transfer + station digits = plain transfer ("transfer just dumps it"); Transfer, Intercom, digits = announced transfer [D User's Guide p. 6, M]. P uses both (P L341-345, L518-519) without stating the rule | P 6 transfer |
| G20 | L869-870 | Leaving administration: `8A=1` for one second, then 0, "not understood" [?] | open list |
| G21 | L880-881 | Selecting a busy station in administration is allowed and silent; only the change of a line in use is refused [M1] | P 6 administration |
| G22 | L916-920, L937, L1000, L1016, L1047, L2873 | DC level of the audio pairs as the scope shows it is not one figure: 7-8 idle +0.28 V (first take) / 2.25-2.3 V (later takes); 4-5 idle 2.45 / 2.5 / 2.71 V; DMM with no set 0 V; "the pair floats; the level is set by the scope inputs, not by the 410" (L919-920). P L36-37 quotes the 0.6 V and 0.2 V steps without that caveat | P 2 audio; open list |
| G23 | L921-926 | Announce beep on 7-8: 650.2 Hz, harmonics 0.24 / 0.09 / 0.06, starts 0.38 s after the pair's level step; a 7.8-8.4 kHz, 0.3 mV tone is always present (pickup suspected) | sounds doc; bench caveats |
| G24 | L1054-1060 | Both ends talking at once on 7-8: only 0.2-0.4 s bursts get through, consistent with a voice-switched speakerphone [?]; background 2-3 mV once the microphone is open | P 2 audio; open list |
| G25 | L988, L1083, L1103, L2872 | Transients on 4-5: +/-1.3 to +/-2 V at answer; a 0.2 s, 0.4 V rms thump on going off hook [M] | audio section |
| G26 | L1200 | Intercom pressed while off hook on a live line releases that line with no hold (`83=3,2,0`, `81=1,3`) [M1] | P 6 |
| G27 | L1228-1229 | Call Pickup was only tested on a line that also rang at the picking set; a call ringing only elsewhere is untested | open list |
| G28 | L1326-1343 with L1752-1759 | General Purpose Adapter: second-hand report, then User's Guide p. 22 [D] (Basic / Join switch: in Join the device shares the set's own call), which fits a device bridged on the conversation path "at least as well" as the 7-8 guess. P L37 carries only the first half | P 2; open list |
| G29 | L1345-1359 | "Other" jack: 8 contacts [M: Chris]; accessories through a D8AC cord [D]; no pinout anywhere; mapping plan and the rule "do not plug devices into Other before the map" | hardware / open list |

### 1.2 2026-12-06, 00:03 to 16:40 (night and afternoon sessions)

| ID | NOTES | Finding | Belongs in |
|---|---|---|---|
| G30 | L1456-1457 (15:32) | An ordinary station sees the attendant's administration session as "station 10 busy" (its Auto Dial 10 lamp = 1) [M1] | P 6 administration (S G12 has it) |
| G31 | L1476 (15:37) | Signal beep 05 held for as little as 75 ms (75, 450, 275, 600 ms) [M] | P 4 alert 05 (P L172 gives 0.83 / 2.03 s) |
| G32 | L1509-1527 (15:43) | User's Guide codes and rules [D]: `*70`, `*76` Touch-Tone Enable, `*85`, `*66`, `#*`, `##`, `**` + line buttons; stored-number special characters (Hold = 1.5 s pause, Drop = stop, Recall then Hold = flash, Transfer = switch to Touch-Tone); Personal Speed Dial `#01`-`#22` on 5- and 10-button sets only; p. 4 distinctive ringing | a feature / dial-code reference tagged [D] |
| G33 | L1561-1562 (15:48) | Leaving P with the handset already off hook leaves the set on no line (selected-line lamp 0) until it hangs up [M1] | P 6 (S F8 has it) |
| G34 | L1653-1655, L1666-1667 (16:28), L2762-2764 (21:02) | Feature lamps are blanked in program mode and restored on leaving: Auto Answer lamp 88 goes 0 two seconds after entering P and back 0.7 s after leaving; the attendant's message-sent red (94 = 2) goes 0 about 2 s after entering and back about 0.9 s after leaving [M] | P 6 programming mode |
| G35 | L1689-1691 (16:31), L2308-2312 (19:23), L2579-2581 (20:29) | Automatic Line Selection entry: after `**` line buttons draw nothing; once four entries are in, further line presses are ring-option presses again [M1]; pressing the same line three times seems to end entry mode early [?] | P 6 |
| G36 | L1178, L1693, L2313 | The T/P switch overshoots through T for 75-500 ms on its way back from P (`0842` / `0843` briefly) [M] | P 5; design fact |
| G37 | L1711-1719, L1760-1778 | Plans: drive one real set from a home-made control unit; visual set simulator replaying captures; revised five-step phasing | roadmap / design doc |
| G38 | L1721-1759 (17:00) | The manual gap check's page and line references, plus facts found on the way [D]: max run 1000 ft; "Model 410 supports up to fourteen units"; a set beyond 1000 ft or a deluxe set with an accessory needs its own supply; control unit 40 W; T position is spring-loaded; volume slider also sets button clicks; a set rings if plugged in at T or P; button-free 5-button set "only transferred and intercom calls ring"; quick reference p. 40 contradicts p. 25 on paging-group lamps; Standard Features personality without a cartridge | sources doc |

### 1.3 2026-12-06, 17:00 to 20:48 (gap list T1-T21, power-off)

| ID | NOTES | Finding | Belongs in |
|---|---|---|---|
| G39 | L1797-1798 (17:08, T3) | A test call never showed on line 11 (no `83=6`, no alert) while that set was off hook on Intercom; "Not explained" [?] | open list |
| G40 | L1855-1898 (17:35-17:47, T11) | **Transfer Return count.** Entered in administration with no station selected. `*21`: return 0.65 s after the last digit, before the sender had hung up; `*23`: 12.70 s (other runs that day 14.2, 15.57, 15.75 s); `*25`: 21.95 s; rings heard at the target equal the count (3 and 5). `*20`: no return for 58 s, the sender gets alert 96 once 61.1 s after Transfer (60.4 s after the last digit) and takes the call back with its line button; the target keeps ringing ("10+ times") [M]. A `*2n` entered with a station selected did not take (L1872-1873). 3 s spread at one setting and the 26 s of 00:26 unexplained [?] | P 6 transfer. Not in P at all |
| G41 | L1909-1913 (18:05, T1) | Automatic Hold Release came about 0.8 s after the far end hung up, the gateway's 800 ms loop-current cut; "the 410 does detect that cut" [M words, I link] | P 6 hold (P L421-422 has the lamps only) |
| G42 | L1922-1936 (18:09, T4) | With 0A: `81=4` stays 4, the red marker stays on the line in use, no 18 change, a lone 0x0000 5.1 s later. "BEEP.... BEEEP" was heard in the caller's handset on line 10; "two beeps against one alert word is still open" [?] (see O-24) | P 4 / P 6 (P L115 has the code) |
| G43 | L1939-1960 (18:15), L2262-2282 (19:20, T5) | Voice Announcement Disable at the target: a plain transfer arrives as plain 97 rings, each preceded by 0x0000 (18:15). An announced transfer (Transfer, Intercom, 11) becomes transfer rings at once: `81=4`, marker moved, `81=6`, line `4`, `81=4`, line `6`, alert 97 every 5.1 s; no 93, no `18=1`, no 8E, no rapid flash; `81` stays 4 while the sender stays on; the sender hears intercom ringing [M] | P 6. Not in P |
| G44 | L1962-1978 (18:17, T8) | Speaker pressed during a handset call: `18=4`, `8E=1`, both handset and speaker play. Handset hung up: `18=5`, then `18=4` 25 ms later, 8E stays 1, call stays on the speaker. Handset lifted again: `18=5`, `8E=0`, sent by the control unit with no Speaker press [M]. Reading: 18 switches only the speaker; the handset path follows the hook switch inside the set [I] | P 4 address 18 and P 6. Not in P |
| G45 | L1980-1994 (18:19, T7), L2844-2855 (21:21) | Recall (4E) during an outside call: no control word at all; the control unit flashes the CO line (dial tone heard; the gateway held the call and rang back after hang-up) [M, I]. With a second set bridged: again no control word, lamp stays F; the bridged set left 2.5-3 s later [M] | P 6. Not in P |
| G46 | L1996-2009 (18:22, T12) | Group page answered by lifting the handset: `18=5`, `81=3`, `8E=0`, caller's lamp 8 -> 1, all within 175 ms; from then an ordinary intercom call [M, twice] | P 6 (P L373-374 has it for announce only) |
| G47 | L2011-2030 (18:23, T19) | Hook flicks during a call: 50 ms on hook ignored; 200 ms, 450 ms, 2 s end the call; the lamp word `83=2` follows the on-hook report by 200-225 ms in every case; after a drop the set, off hook again, is put back on the line 125-150 ms later (fresh seizure). Debounce versus processing delay not separated [?] | P 5 / P 6. Not in P (only in C L92-93) |
| G48 | L2823-2842 (21:15, T19) | Off-hook flicks: a 100-125 ms lift on a ringing call answers it (6 -> 3 about 75 ms after the on-hook report, then 3 -> 2 after another 175 ms); idle, a 50-75 ms lift seizes the selected line for 175-200 ms; a one-poll (25 ms) off-hook report is acted on; with a call on hold and the handset down, flicks seize the next idle line only; pressing the held line's button on hook gives lamp A, then a lift retrieves it. "Asymmetry: 50 ms on hook is ignored, one poll of off hook is enough" | P 5 / P 6 (lamp A is at P L226; the rest is not in P) |
| G49 | L2032-2052 (18:26, T9) | Conference by adding a free line: Conference draws nothing; Line B `85=2,3` (both lines at 3); digits silent. Hold on a conference: `83=7`, `85=7`, `83=3`, `85=3`, `83=1` within 175 ms, then `85=8`, `83=8` after 2.0 s / 1.15 s / 0.85 s (not constant). One line button brings back the whole conference (`85=1`, `83=1`, `83=3`, `85=3`); the other line's button inside the conference does nothing; hang-up: `83=1,0`, `85=1`, `83=2`, `85=0` [M] | P 6 conference. Not in P |
| G50 | L2054-2076 (18:29, T9) | Drop of an undialled leg: `85=1,0`. Conference on hold, handset hung up: both legs stay at 8 and the selection moves to the first idle line (`87=2`). A held leg whose far end ends clears by itself (`85=0`); the remaining line is retrieved alone. A dead line (nothing in its jack) can be seized: silence [M, Chris] | P 6. Not in P |
| G51 | L2078-2094 (18:33, T10) | Hold reminder repeats: alert 96 at 62.05 s after Hold (59.87 s after the hang-up), then every 62.85 / 62.80 s; nothing else in between [M] | P 4 type 16 row and P 6 hold (P L166 has only "60.1 s after Hold") |
| G52 | L2096-2114 (18:51), L2564-2582 (20:29, T13) | Empty selection list (`**` and nothing): idle state becomes "Intercom selected" (`83=0`, `81=2`); lifting gives `81=3`; dialling a station number then places an announced intercom call with no Intercom press; a ringing line is still answered by lifting. At 18:51 the change showed only after the next call ended, at 20:29 at once [?] | P 6 line selection. Not in P |
| G53 | L2126-2136, L2147, L2167, L2498-2499 | Restricted station: line is seized, dial tone present, keys "simply did nothing (no DTMF)"; Intercom still works (L2128-2129). Third and later digits not tried (L2557) | P L477-482 has the rule; add the untested limit |
| G54 | L2200-2236 (19:05, T2, T17) | Line removed from a station: its button sends the key code and gets no control word; its lamp is never written; that line ringing sends nothing. A call on such a line transferred in: marker lamp off (`87=0`), alert 97, **no lamp lit anywhere**; lift, Hold and hang-up draw no control word; `#*` retrieves it (the action comes on the `*`: `83=2,0`); "a call on a line the set has no button for is invisible on the lamps for its whole life" [M]. The "chirp" on the dead button is the set's own key sound (Chris) | P 6. Not in P |
| G55 | L2246-2247 (19:17), L2342-2346 (19:48) | Two lines ringing at an idle set: one carries the marker (6), the other shows 4, one alert stream; when the marked one is answered elsewhere the marker moves to the other ringing line (`85=6`). A call on a non-selected line arrives as `85=4`, `83=0`, `85=6` | P 6 incoming call |
| G56 | L2304-2307, L2319-2320 (19:23) | A line removed from a station and given back is missing from that station's Automatic Line Selection list until `**` is reprogrammed [M: capture + Chris] | P 6 |
| G57 | L2321-2325 (19:27) | Ring-option cycle order confirmed again: Ring (6) -> Delayed (D) -> No Ring (4) -> Ring [M] | P 6 (P L220-223 has the values, not the cycle) |
| G58 | L2335-2360 (19:48, T20) | Two transfers to one set: the newer takes the red marker (6), the older drops to 4; alert 97 restarts on each arrival (1.07 s after the previous one); lifting answers the newer; after hang-up the older becomes 6 and 97 starts again. The older one did return to its sender meanwhile (Chris), with nothing on the target's wire. No lamp shows a station the set has no Auto Dial button for [M] | P 6. Not in P |
| G59 | L2362-2395 (19:51) | **Two intercom appearances.** Lamp 82 (second Intercom button, key 61): 1 when a third station takes the intercom while 81 is occupied, 4 when that station calls this set. A second intercom caller is never refused: speaker free -> announced (`18=1`, `82=4`, `8E=1`) even while the handset is on another intercom call; speaker already carrying an announce -> alert 0A once and the caller hears ringing [M, one run each] | P 4 lamp table and P 6. Not in P |
| G60 | L2397-2421 (19:55) | Group page to a set on a handset call: `18=3`, `81=4` (stays 4), `8E=1`, no alert, line stays selected; end `18=5`, `81=0`, `8E=0` [M] | P 6 (P L357-362 has the announce case only) |
| G61 | L2423-2433 (19:58) | Page from a station the set has no Auto Dial button for: no caller lamp. A 200 ms lift answers and drops the page (`18=5`, `81=3`, `8E=0`, `81=2,0`, `83=2`) [M1] | P 6 |
| G62 | L2442-2452 (20:00, T14) | A dead line can be held (lamp 5 elsewhere); with all lines busy a set can still take a held line by its button (`83=1,3`) [M1] | P 6 (P L423-425 has the no-free-line rule) |
| G63 | L2457-2479 (20:03, T21) | Tone/Pulse switch: the set reports the same key codes and receives nothing in both modes; pulses or tones are made on the line side; the gateway accepts loop pulses [M] | P 6. Not in P |
| G64 | L2595-2615 (20:34, T16) | `#01` gives exactly the words of the Administer button (A1 lamp included); dialling `1 1` selects station 11 like its Auto Dial button (`94=1`, its lines 1, `81=3`); `*70`: selection cleared, then the group's members' Auto Dial lamps = 1 [M] | P 6 administration (P L489 names `#01` in passing) |
| G65 | L2617-2637 (20:39, T15), L2654-2657 | Paging group editing: member buttons toggle their lamps; a fourth member is refused silently (key code only, no lamp, no alert; five presses); Administer closes the group (lamps 0); leaving P without Administer also clears. Group change read back correctly [M] | P 6 administration. Not in P |
| G66 | L2623-2625, L2671-2673 | Administer is ignored once any other key has been used in that visit to P [M, twice] | P L489 has it; keep |
| G67 | L2645-2649, L2680-2684 | Power-up with a set attached: off 9.77 s / 14.1 s; `0000`, 0.67 s, `1000`, fillers; the set answers from the first poll; first lamp words 6.6 s / 6.8 s after power-on even with T/P already at P [M] | P L487-488 has it, but P L87-88 and L441-442 say 3 s (see X-10) |
| G68 | L2691-2703 | Not individually tested through a power-off: speed dials, programmed buttons, Transfer Return count, line assignments, selection order, personalized ring (speed dial and Voice Announcement Disable loss were later seen in passing: L2963, L3107-3108). "Every bench-state list written before a re-cabling is void"; known power cycles 20:32, 20:42, 20:48, then the break before 22:01 (L2953) and before 22:40 (L3107) | bench doc; P L483-489 has the result |

### 1.4 2026-12-06, 20:55 to 23:33 (display, T22, tones, DTMF, microphone, rings, hardware)

| ID | NOTES | Finding | Belongs in |
|---|---|---|---|
| G69 | L2723-2741 | Display research [D]: display set documented only from System 25 R1V2 ("7305H04C ... V2 only", `s25.txt` L15763) and Merlin II Feature Module 2; 16 characters, 5x7 dots, "Local" mode with Set, Fwd, Rev, Time/Timer, Start, Stop (`s25.txt` L1689-1694, L2572-2574); Merlin II wording unverified; Merlin Plus R2 User's Guide (999-500-148) not retrieved | sources doc (P L537-545 has the verdict) |
| G70 | L2743-2754 (20:57) | `#60 *90 101` in P without Administer: no control word; whether stored is untested. Own Auto Dial button (54) on hook: alert 05 + `93=8` while held; with the speaker on: alert 01 (self-signal) | P 6; open list |
| G71 | L2756-2764 (21:02), L2802-2807 (21:11) | System Speed Dial stored silently in administration is really stored: `# 6 0` dialled **on hook** gives `18=4`, `8E=1`, `83=3` 175 ms after the third key, the same words as Outside Auto Dial [M] | P L490-495 says only "off hook ... sends nothing" (see X-16) |
| G72 | L2766-2776 (21:04) | Button programming on the BIS-34D: `*66`, `*95`, `*90 1 Hold 0 Drop 1` (Hold and Drop reported as their key codes 63 and 6B), `*90` + 17 digits: no control word for any key including the 17th; a refusal, if any, is invisible. After `*66` the button no longer signals (reprogramming took effect [I]) | P 6 programming |
| G73 | L2778-2800 (21:06) | Loudspeaker Page button (`*66`): nothing while Intercom is only selected on hook; with Intercom live (`81=3`) the button's own lamp lights (`93=1`), no 18 change, no alert; lamp off when the call ends [M, Chris saw it]. Outside Auto Dial with pause and stop starts like a plain one (`18=4`, `8E=1`, `83=3` within 250 ms); pause and stop cause no control word | P 6 (P L496-498 has the dial-code form only) |
| G74 | L2782-2784, L2808-2812 | The `*95 #60` button does nothing (three and two presses); "resume after Stop" untested | open list |
| G75 | L2847-2848 (21:21) | An Auto Dial lamp can show 3: station busy (green) on top of message-sent (red) [M1] | P 4 lamp table / P L470-471 |
| G76 | L2857-2873 (21:25) | **Tones on pins 4-5.** Outside dial tone = the gateway's 350.0 + 439.9 Hz, 186 / 187 mV peak, passed through. Intercom dial tone = one steady 355.1 Hz tone, odd harmonics only (91 mV; 30 % at 1065 Hz; 15 % at 1776 Hz; nothing at 710 Hz), a low-pass filtered square wave, no cadence. DTMF 5 on line A = 768.6 + 1332.2 Hz, 40 / 57 mV. Dial tone stops when the digit starts. Reorder from the gateway 480 + 620 Hz about 3 s after an incomplete number. Idle pair 2.71 V DC per pin, 1.6 mV rms [M] | sounds doc. In P: nothing (C L93-95 has four frequencies) |
| G77 | L2875-2888 (21:28) | Intercom caller's side: intercom digits make no DTMF; dial tone stops at the first digit; voice-announce call: one 651.1 Hz beep, 67 mV, 0.32 s, then open path; group page: no tone at all; call to an empty jack: busy tone 488.3 Hz, 98 mV, 0.525 s on / 0.52 s off (21 polls each), starting 0.53 s after the last digit. All three tones are odd-harmonic and fit one divider chain 3906.25 Hz / 11, / 8, / 6 [I] | sounds doc. Not in P |
| G78 | L2890-2915 (21:32, 21:34) | Intercom ringing tone to the caller: 434.1 Hz (3906.25 / 9 [I]), 83 mV sagging to 70 mV over 30 s, 1.05 s on per 4.21 s (42 polls in 168). Hand taps of DTMF 5: 80, 80, 77.5 ms | sounds doc. P L141-143 has "434 Hz, 1.05 s per 4.2 s" only |
| G79 | L2925-2960 (22:01) | **DTMF table**, all twelve keys on dead line C (low/high Hz): 1 697.5/1215.6, 2 697.3/1336.7, 3 697.9/1485.6, 4 771.0/1215.0, 5 771.1/1336.7, 6 771.1/1485.3, 7 853.2/1215.0, 8 853.3/1336.7, 9 853.2/1485.3, * 943.9/1215.6, 0 943.6/1336.7, # 943.6/1485.3. Low group 37-43 mV, high group 53-56 mV (high 2.5-3 dB stronger). Against nominal: low +0.06 to +0.3 %, high +0.5 / +0.05 / +0.56 %. The handset hears DTMF on a line with nothing plugged in. `#` pressed four times gave two bursts (dial-code start swallowed? [I], not checked on the data pair) [M] | sounds doc. Not in P |
| G80 | L2966-2982 (22:04) | Stored digits (speed dial): 55-75 ms tone, onsets 103-108 ms apart: about 65 ms on + 40 ms off, 4 polls per digit. "No 80 ms minimum in the generator"; whether hand-keyed digits have a minimum is undecided [M, I] | sounds doc. Not in P |
| G81 | L2984-2996 (22:09) | Same key, same recording: line A 768.5 + 1332.1 Hz, line C 771.3 + 1336.9 Hz, levels equal; the 0.36 % belongs to the line. One DTMF generator per line circuit with its own timing element [I]; lines B and D not measured | sounds doc. Not in P |
| G82 | L3014-3066 (22:23-22:31) | Microphone: ring period 5.12 s by ear as on the wire; ring timbre = lines 20 Hz apart (698, 737, 757, 777, 817, 857 Hz), third-harmonic group 2253-2293 Hz, pitch pattern repeating every 50 ms; BIS-10 and BIS-34D make the same ring (same lines, 1.22 s every 5.12 s); levels are not comparable across files (volume control moved) | sounds doc (P L122-139 has figures and levels, not the method caveats) |
| G83 | L3030-3032, L3046, L3159, L3214-3217, L2232-2233 | Key click: every key press makes two broadband clicks about 70-80 ms apart, no tone; the stronger one is locked to the poll timing to 2 ms, so the set makes it [I]; no alert word is involved; Chris calls it "the chirp you get from pressing any button"; the volume control sets its loudness [D, N L1750-1751] | P 5 "local to the set". Not in P |
| G84 | L3087-3102 (22:37) | Caller's ringing tone and the called set's ring start within 0.4 s of each other (ring 0.385 s after the tone), then drift (4.205 s against 5.11-5.16 s): two timers in the control unit | P L141-143 has the conclusion; add the start offset |
| G85 | L3110-3112, L3141, L3168, L3186, L3213-3217, L3256, L3344 | Method: microphone and data-pair clocks are aligned by a Hold key click; mic = data + 2.85-3.00 s (4.40 s in take 9b); spread 2-15 ms within a take | bench / method doc |
| G86 | L3156-3157 (22:49) | 8B is sent once; the waiting line's lamp ran 32 s at 4 and no 8F was ever sent for it while the set stayed off hook | P 6 call waiting (P L383-384 partial) |
| G87 | L3203-3205 (23:05) | Level of every lower-volume form against its partner: 8F/8B -10 dB; 96/92 -9 dB; 97/93 -9.5 dB; 0E/0A -12 to -13 dB; 05/01 -12.6 dB (L3260); 83 -13 to -15 dB | sounds doc (P L127-139 gives levels against 8F) |
| G88 | L3222-3250 (23:02) | Ring waveform detail: slot tones have a strict 50.11 ms (19.96 Hz) structure; H = 1090 Hz carrier with deep 20 Hz AM; M = 738 Hz for about 43 ms, then about 806 Hz for about 7 ms; L undecided; levels H +4.6 dB, L -2.4 dB against M (may be the microphone); open: exact waveform, 0.1 % period difference between M and H/L | sounds doc (P L174-180 has the slot scheme) |
| G89 | L3262-3288 (23:12-23:20) | Announce beep at the called set: 651 Hz, 0.30-0.345 s, from the **speakerphone loudspeaker**, starting about 0.2 s after `18=1`; its loudness follows the speakerphone volume control, not the ringer volume; alert-word sounds come from the set's ringer, also while off hook. Two sound outputs, two volume controls on the BIS-34D [M mic, Chris] | P 2 / P 4 / sounds doc. Not in P |
| G90 | L3290-3310, L3340-3354 | Covered by P L182-192. Missing there: the method (`tools/mic_slots.py` bands L 480-620, M 690-800, H 1020-1160 Hz) and that 97 in a non-default ring is still unrecorded | sounds doc |
| G91 | L3312-3338 | ESP32-C3-DevKitM-1 v1.0 evaluation [D, agent]: RMT can send and decode the frame but cannot time the 90 us reply (time it from the first edge: edge ISR + 600 us + 90 us, status word pre-encoded); UART unusable; no DAC; 8 free GPIOs; verdict: fake set workable with the radio off, mini control unit marginal (one hardware-timed port) | design doc. Not in P 8 |
| G92 | L3356-3382 | Hardware options [D, agent]: fake set on the owned C3, first step listen-only; control unit on RP2040 / RP2350 (one PIO state machine per port); ranking of five boards; breadboard line interface (two buffered rails 3.15 V and 1.5 V, 74HC4053 as switch with inhibit = high impedance, comparator or RS-485 receiver with about 1 k series resistors, 3 GPIOs); isolated 48 V supply with positive to ground, fused per port; list of things to measure before a PCB | design doc. Not in P 8 |
| G93 | L3160-3161 | `tools/timeline.py` ends with an IndexError on a blank last line (output complete before that) | tools doc / to fix |

Count: 93 gap items. The largest blocks missing from PROTOCOL.md are G40 (Transfer
Return), G43-G52 (T5, T7, T8, T9, T10, T12, T13, T19), G54 (T2/T17), G58-G59 (T20,
second intercom appearance), G63-G65 (T21, T15, T16), G71-G73 (T22), G76-G81 (tones and
DTMF), G83, G89, G91-G92.

---

## 2. CONTRADICTIONS AND STALE STATEMENTS

### 2.1 PROTOCOL.md against later NOTES entries (or against itself)

| ID | Says | Superseded by |
|---|---|---|
| X-1 | P L4: "as of 2026-12-05" | P itself cites 2026-12-06 23:33 (P L182) |
| X-2 | P L7-9: "Everything here was measured on one bench: ... a BIS-34D on station jack 10 ..., no CO lines connected, factory default programming" | N L461 (jack 11), L523 and L791 (line jacks A, B on the gateway), L2329 (three stations), four set models (N L517) |
| X-3 | P L561-562: "Behaviour with real CO lines (... but were unplugged for these captures)" under "Not known yet" | every outside-call capture since N L520 |
| X-4 | P L557-558: "Audio: levels and direction on pins 4-5, what pins 7-8 carry, what address 18 switches" under "Not known yet" | P L36-37, P L203; N L1479-1482, L1976-1978 |
| X-5 | P L550-552: "Lamp addresses never seen lit ...: 84 and 88 ..., 91 and 92, A2-AC" and P L284-285: "confirmed by watching the lamp word change: 81, 82, 83, 85, 87, 89, 8A, 93, 94, A1. The others follow the rule [I]" | P L199 itself says "[M] for 93-9C"; N L470 (86), L687 (9C), L714 (9B), L902-903 (95-9C), L1633 (88 = 1, Auto Answer). Still unlit: 84, 91, 92, A2-AC |
| X-6 | P L112: 97 "sent once in the 2.1 s before answer"; P L208: "the set appears to repeat the short-long figure within one command [I]" | N L3121-3124: "each word gives exactly one figure; the 5.125 s repeat is the control unit re-sending"; P L164 already says it repeats every 5.125 s. Chris's "short long, gap, short long, gap" from one word (N L548-550) is left unexplained by this |
| X-7 | P L145: "[I from three pairs, two of them heard as quieter by Chris]"; P L167: "which may be a loudness bit [I]" | five pairs measured by microphone, 9-13 dB (N L3203-3205, L3260); and section 0.1 [D] |
| X-8 | P L163 column "Seen with PPP": type 0F only "4" | P L183 / N L3347: 0x002F (PPP 1) |
| X-9 | P L74-78: "sets bit 15 on its next ten words ... about ten missed polls means 'set gone'" | N L2183-2185: "twelve polls with bit 15 set ... the flag rides on whatever word was due" |
| X-10 | P L87-88: "fillers only for about 3 s before starting the lamp scan [M1]"; P L441-442: "about 3 s of fillers, then the normal scan" | P L487-488 / N L2647-2649: "about 6.6 s after power-on before the control unit acts on the set at all"; N L2680-2684: 6.8 s. Both figures are measured (N L254-256 gives 3.7 s on 12-05); not reconciled, so this is an open question, not a correction |
| X-11 | P L397-398: "line lamp 3 -> 2 at once" | N L837: "`83=2` 200 ms later"; N L2025-2027: lamp word 200-225 ms after the on-hook report |
| X-12 | P L164: "starting 16.9 s after the sender hung up = after three ring cycles" | N L1846-1849: "The timer runs from the dialling, not from the sender's hang-up" (P L380-382 has the newer reading) |
| X-13 | P L409-411: "`*21` (Transfer Return count): on the last digit the selection is cleared" presented as the count being set | N L1872-1873: "`*21` last night did not take (a station was selected then), and the count was 3 all afternoon" |
| X-14 | P L36: "No announce beep on this pair"; P L141: "Rings and beeps never appear on pins 4-5" | true for the called set and for alert-word sounds; but the **caller's** pins 4-5 carry the 651.1 Hz announce beep and the ringing and busy tones (N L2880-2886, L2895-2898). Needs rewording, not retraction |
| X-15 | P L166: hold reminder "one short ring 60.1 s after Hold was pressed"; P L136: "61.7 s after the hang-up" | N L2086-2094: it repeats every 62.8 s; first one 62.05 s after Hold in that run; N L3171: 62.60 s after Hold; N L3151: 58.82 s after Hold (off hook). See X-29 |
| X-16 | P L490-492: System Speed Dial "used by dialling `#60` off hook on a line. The control unit sends nothing in either case" | N L2805-2807: dialled on hook it gives `18=4`, `8E=1`, `83=3` |
| X-17 | P L470-471: "The same lamp shows 1 (green) for busy" | N L2847-2848: 94 = 3 when the station is busy and has a message |
| X-18 | P L70-71: "bit 15 set, the only time a bit above 12 has been seen"; P L239-240: status bits 15-12 = 0 | section 0.2: `d920` (control bit 14), status `4043`, `4042`, `4143`, `c042`, `c043`, all with valid CRCs |
| X-19 | P L171: type 1E "not understood [?]"; P L177-178: "PPP 4, the default, does not follow the rule"; P L188-189: "the refusal ring uses 6 and the two-beep confirmation 5 regardless"; P L534-536: meaning of the pattern bits "not known" | section 0.1 (H L102-118; `patents/US4477697A.txt` L41-49) [D] |
| X-20 | P L206-208: per-address rows 0B, 08, 09 kept beside the alert model that replaced them (P L191-192 says so) | one alert table should replace the three overlapping ones at P L109-118, L127-139, L160-172 plus these rows. NOTES and SCENARIOS still use `08=F`, `09=7`, `083` in old entries, so a notation note must survive |
| X-21 | P L223: lamp D tagged [M1]; P L227: lamp F tagged [M1] | D seen in six captures (N L672, L1182, L2309, L2323, L2579, L2669); F seen again on 12-06 21:21 (N L2848) |
| X-22 | P L579: "150 s is the longest tried"; P section 9 lists two tools and two manuals | N L1829 (240 s), L2080 (200 s); C L35-42 lists eight more tools; four more documents exist under `manuals/` |
| X-23 | P L336: "08 = F, and 25 ms later the line lamp 2 -> 6" as the pattern for an incoming call | N L540-541 and six later captures: the lamp usually leads, by 0.25-0.97 s (G15) |
| X-24 | P L37: "Possibly a general second audio channel ... General Purpose Adapter" | N L1752-1759: the User's Guide's Basic / Join switch fits a device on the conversation path at least as well; "the guess stays unproven [?]" |

### 2.2 Earlier NOTES entries corrected by later ones (keep the log, but the reference must carry the later reading)

| ID | Earlier | Later |
|---|---|---|
| X-25 | N L931-933: "the hands-free reply from the called set is not on pins 7-8" | N L957-961: that was the Microphone-off state; with it on the reply is on 7-8 |
| X-26 | N L1002-1005, L1337-1340: guesses that the speakerphone / the GPA use 7-8 | N L1109-1111 (speakerphone is on 4-5); N L1752-1759 (GPA guess unproven) |
| X-27 | N L1850-1853: "the return comes at count + 2 ring periods. [I]" | N L1865-1867: "my 'count + 2 ring periods' guess looks wrong"; N L1872-1873. Still alive in S L184 ("return time looks like Transfer Return count + 2 ring periods: test under T11") |
| X-28 | N L1823-1825: Do Not Disturb halving the return time | corrected in place at 17:30 (same lines) |
| X-29 | N L2089-2091: reminder timed "about 59.85 s after the hang-up" [I, two points] | N L3171: 61.65 s after the hang-up; N L641-644: 60.1 s after Hold = 58.9 s after the hang-up. Neither reference is constant: 58.8-62.6 s after Hold over four runs |
| X-30 | N L1939-1960 heading and filename "announced transfer"; N L2218-2223 | corrected in place (N L1941-1946, L2221-2223, L2256-2257): both were plain transfers. The capture filenames still say "announced" |
| X-31 | N L2489 heading and filename "switch moved to ... Area Code" | N L2510-2513: the switch was not moved; N L2524-2526: it had been at Area Code all along, so the data stand, the heading does not |
| X-32 | N L2481-2487: "one position per station jack ... has not been established" | N L2515-2528, L2553-2554 |
| X-33 | N L1038, L1320, L1707: "paging group 70 = 10, 11, 13" | N L2412-2418 (it was 11, 12, 13; "my error ... don't overthink it. Closed") and N L2699-2703 (all earlier bench-state lists are void) |
| X-34 | N L3128-3130: "the ring-choice field selects the timbre and 0 means plain tone [I]" | N L3230: PPP 0 with type 03 is L L L with the 20 Hz structure; by section 0.1 the plain tone of 0E comes from SHORT mode with the modulation bit clear |
| X-35 | N L3030-3032: key click "is the mechanical key, not an electronic chirp" | N L3214-3217: the strong click is locked to the poll timing, "a click the SET makes (an electronic key click)" [I]; N L1750-1751 [D] the volume slider sets button clicks |
| X-36 | N L2906-2913: "a fixed minimum of about 75-80 ms" for DTMF [I] | N L2975-2977: "there is no 80 ms minimum tone length in the generator"; hand-keyed minimum undecided. Still alive in S L228 ("about 80 ms minimum") |
| X-37 | N L2949-2955: line A / line C pitch difference might be warm-up drift | N L2989-2992: same recording, nine seconds apart: it belongs to the line |
| X-38 | N L128-129: earlier guess "0x1000 meant set present" | corrected in the same entry (phase clock) |
| X-39 | N L158, L291, L588 ("05 unknown"), L749 | address 01 / word 0005 settled as alert words (N L726-735, L745-749) |
| X-40 | N L1787-1791, L1815: a "burst of writes to every address" read as an event | corrected 17:30: it is the ordinary scan |
| X-41 | N L1930-1936: which set heard "BEEP.... BEEEP", "still open [?]" | not formally closed, but N L2274, L2381 and L2895-2898 show the caller hears the 434 Hz ringing tone in this case; S L185 still lists it as open |
| X-42 | N L2207-2209, L2234-2235 (marker on Line C "cause still open") and N L2258-2260 (busy lamp 86 against 8A "I do not know what moved it") | partly explained for the marker by N L2304-2307 (removed line drops out of the selection list); the 86 / 8A move is still open. N L2699-2702 tells the reader to check such puzzles against a power cycle first; no re-cabling is recorded between 19:05 and 19:17 |

### 2.3 NOTES.md sections that are stale as a whole

- N L411-413 "Tools": "`--selftest` passes on synthetic data; not yet run on a real
  capture." Contradicted by N L109-117 (CRC confirmed on real data with it) and by
  `tools/capture_atl.py` L28 and L156, which runs `decode_atl.decode` on every capture.
- N L3384-3400 "Next session (agreed with Chris 2026-12-05)": "Passive only ... No
  driving of the line yet" is still the rule (N L1718-1719), but items 4 and 6 are done
  (hold/transfer/conference on live calls; display).
- N L3417-3426 "Programming/administration functions not yet captured": captured since:
  `*70` (N L1624), `*85` (L1647), `*66` (L2766-2797), `*90` (L1166), `*95` (L2769,
  L2781; the button does not work), `#01` (L2595), `*31/*32/*34` (L1410, L1433),
  restrictions (L1286, L2116-2562), `*70`-group paging (L2595-2657), `#60` + `*90`
  (L1361, L2756). Still not captured: `*73` / `*74`, `*76`, `*4n` (left out on purpose,
  S L197), `*92`.
- N L3428-3433: "Candidate captures next: unanswered transfer returning to sender,
  Delayed Ring / No Ring on a live call, Do Not Disturb, Call Pickup, two calls at
  once": all done.
- N L3439-3443 "Not done yet": "Pinout verification, first capture, check-field solve"
  are all done (N L58-59, L61, L95-105). The IEEE paper and the figures of the other
  five patents are still open.
- N L5-377: the section headed "Bench (per Chris, 2026-11-24)" holds everything up to
  2026-12-05 01:01 as nested bullets, and ends out of order (L361-377 are 12-04 items
  after 12-05 ones). Not wrong, but it is where a cold reader gets lost.
- Entries out of time order in 12-06 (append-only, so leave them, but an index must
  list them by time): 15:43 before 15:42 (L1509, L1529); 19:25 before 19:23 (L2284,
  L2297); 20:10 before 20:06 (L2481, L2489); 20:55 and 21:00 before 20:57 (L2705-2743);
  23:05 before 23:02 (L3181, L3207); the ESP32 entry between 23:29 and 23:33 (L3312).

### 2.4 CLAUDE.md

| ID | Says | Status |
|---|---|---|
| X-43 | C L45: decode_atl.py "`--selftest` passes; never run on a real capture" | stale (see 2.3) |
| X-44 | C L33: Installation Guide "not yet read" | read in full by an agent for the gap check (N L1738-1743); "body not yet read" by the main author only (N L1515-1516) |
| X-45 | C L57-58: "Start-up, unplug and the 10-poll timeout are captured" | ten on 12-05, twelve on 12-06 (X-9) |
| X-46 | C L60-61: "11 of 16 lamp value codes identified" | P L214-228 identifies ten (0, 1, 2, 3, 4, 5, 6, 8, D, F); 7 and A are seen without a settled look; 9, B, C, E unseen |
| X-47 | C L61: "12 alert codes measured" | twelve types if 92 and 0A are counted (03, 0F, 0B, 17, 13, 16, 12, 0E, 0A, 05, 01, 1E); as codes also D6 and 2F and the seven reminder variants. Say which is meant |
| X-48 | C L71-76: "Not done: lamp codes 9, B, C, E (unseen) and 7, A (meaning); addresses 00/01/19; display traffic; button-free operation, speed dial, loudspeaker paging; timing tolerances ...; the two emulators ...; personal speed dial, Auto Answer, pickup button, line selection order and the receiving side of transfers and pages were added on 2026-12-06 afternoon." | addresses 00/01 are settled (P L205, L210, L549); display settled as far as this 410 allows (C L90-91, P L537-545); button-free, speed dial and loudspeaker paging are captured (P L490-506); the sentence runs a "not done" list into a "were added" list. Still not done: 9, B, C, E; 7 and A; 19; timing tolerances; emulators; "Other" jack |
| X-49 | C L76-78: "Planned next ...: the T1-T24 gap list ..., then a visual set simulator" | T1-T8, T10-T14, T16, T17, T20, T21 are done; T9, T15, T18, T19, T22 part done; T23, T24 not started (S L182-205) |
| X-50 | C L81-82: "Settings changed during the session and left that way are listed at the end of `NOTES.md` for 2026-12-06" | no such list exists at the end of NOTES. The last bench-state statements are N L2559-2562 and L2703 ("factory defaults, apart from anything done after 20:48"), followed by two more power cuts (L2953, L3107) and re-set items (L2964, L3054, L3108, L3192-3193, L3296-3298: station 10 may be on ring choice 1) |
| X-51 | C L96: "Open: `*95` button does nothing, minimum DTMF length, remaining DTMF digits" | all twelve digits measured (N L2925-2944); minimum length: none in the generator, hand-keyed undecided (N L2975-2977); `*95` still open |
| X-52 | C L120-121: gateway loop-current cut of 800 ms "a figure that is a guess for the 410 (raise it if line buttons stay lit)" | N L1909-1913: a held call was released about 0.8 s after the far end hung up; "The 410 does detect that cut" |
| X-53 | C L19-20 and L29: NOTES.md holds "the bench inventory" and "what is not done yet" | true today; both parts are the stale ones (2.3) |
| X-54 | C L47: "State (2026-12-06, end of bench day 2)" with a separate "Evening of 2026-12-06" bullet (C L90-96) | two layers of state in one section; the evening bullet omits everything after 21:34 (DTMF table, all microphone work, personalized rings, hardware evaluations) |

### 2.5 ALERT-SOUNDS.md (written 2026-12-05, never updated)

| ID | Says | Now |
|---|---|---|
| X-55 | A L65 (#2): "heard as 'beep.... beeep' ... [?] The docs say one beep / one short, we heard two sounds" | one beep per 0E word (N L582-583; P L114); 0.6 s steady 758 Hz (N L3055-3057) |
| X-56 | A L66 (#3): beep "plausibly sent as audio by the control unit [?]"; trigger list includes "[?] group page" | measured: 650 Hz on pins 7-8 from the control unit (N L921-928); a group page has no beep (N L1033-1037) |
| X-57 | A L68 (#5): "0x97 plausible, if it is the same sound as #4 [?]" | same code (N L786) |
| X-58 | A L69 (#6) "Not measured" | 8B, once, the 8F figure 10 dB down (N L796, L3150); the "voice announcement" variant is N L655-663 |
| X-59 | A L70 (#7) "Not measured"; docs "every minute" | 96 on hook, 92 off hook; first after 59-62.6 s, then every 62.8 s (N L2086-2094, L3151, L3171) |
| X-60 | A L71 (#8) "Not measured" | 96 once (N L653, L657) |
| X-61 | A L72 (#9) "Not measured. [?] 0x05 ... Pure guess"; A L208 "0x05 remains unidentified" | 05 on hook, 01 off hook, tone lasts while the button is held (N L726-749) |
| X-62 | A L74 (#11) "Not measured ... or the set may store it locally"; "[?] whether the choice changes pitch, cadence or both" | the control unit stores it and sends it as bits 7-5 (N L629-631); pitch of three 200 ms slots (N L3228-3237); applies to the outside ring (N L3347-3350), not to the intercom beep |
| X-63 | A L76 (#13) "Not measured" | D6 (N L882-883, L899-900); sound not yet recorded |
| X-64 | A L78 (#15) button click "[?] BIS sets ... probably made by the set" | measured on BIS-34D and BIS-10: two clicks, no alert word (G83) |
| X-65 | A L116, L118, L119, L121 (Table 2): intercom dial tone, busy, ringback "Not described", reorder | 355.1 Hz steady; 488.3 Hz 0.525 / 0.52 s; 434.1 Hz 1.05 s per 4.21 s (G76-G78). Invalid intercom number gives "alternating tones" (N L849), not yet recorded |
| X-66 | A L85-86: Delayed Ring, FP1 "after two rings", "[?] whether FP2 uses the same delay" | first ring 9.6 s after arrival, two ring cycles skipped (N L600-602) |
| X-67 | A L166-205 "To capture": twelve unticked boxes | eleven are captured (personalized ring N L620, L3207; hold reminder; call waiting; Manual Signaling; Line Request; transfer return N L773; clean transfer ring N L751, L1490; Delayed Ring; refusal ring N L875; intercom to an off-hook set and group page N L646, L1461; Do Not Disturb N L680, L1780-1853). Only "a button touch sends no alert command" was never written down as checked, though every capture shows it |
| X-68 | A L207-208 "Already measured" list | lists six codes; fifteen are measured |
| X-69 | A L28: User's Guide cited as an online source only | local copy since N L1511 (`manuals/incoming/merlin-206-410-820-fp2-users-guide.*`) |
| X-70 | A L215-216: "Whether the BIS-10/22/34/34D sets make the same sounds as the membrane sets" | BIS-34D and BIS-10 make the same ring (N L3044-3045); no membrane set has been recorded by microphone yet |
| X-71 | A L135: "One slider for alerting rings, speaker, and button clicks" [D, membrane sets] | the BIS-34D has separate ringer and speakerphone volume controls (N L3264-3266, L3284-3288); model difference, not a contradiction |
| X-72 | A cites no patent | US 4,477,697 describes these sounds bit by bit (section 0.1) |

### 2.6 HANDOFF (frozen; do not edit; the new reference should carry a status table)

- H L174-185 inferences: 1 confirmed (N L95-105); 2 confirmed in substance (section
  0.1); 3 confirmed (addressed scheme, N L119-125); 4 settled: lamp words are static
  codes, so the set generates the cadence (P L95-96, L212-232), the handoff's test
  ("watch whether control frames change at a 50 ms rhythm while a line is on hold") is
  answered by every hold capture (lamp stays 8); 5 not addressed.
- H L187-198 unknowns: data-bit semantics largely known; check algorithm solved; bit
  order and polarity fixed by convention (P L46-48); error/NAK encoding: candidate in
  section 0.2; display: P L537-545; "whether the controller polls a port with no set":
  yes (N L61-67); set-type detection: only the idle code's bit 0 (P L252-256).
- H L120-123 LED cadences from US 4,560,837 [D] (flutter 50/50 ms on hold; wink 350 ms
  on / 50 ms off while the Transfer button is down elsewhere; flashing for ringing;
  transfer-ring flash 500/500 ms) match Chris's descriptions of lamp values 8, 5 and
  4 (N L479-480, L493-494, L1908) but are cited nowhere after the handoff; no lamp
  cadence has been measured on the bench.
- H L55 "300-ohm resistors at each end" against the unstable few hundred ohms measured
  on 1-2 (N L30-34): never compared.
- H L204-206: only the first 100k characters of the service manual had been reviewed;
  an agent has since read it in full (N L1744-1751).

### 2.7 SCENARIOS.md (the other auditor's file; only what touches the knowledge)

- S L73 (C4): "only the first was captured ... to verify": superseded by T10 (S L191).
- S L57 (B10): "intercom and transferred calls to a DND set: not captured": captured (S L184).
- S L185 (T4) "where the two beeps Chris heard come from": see X-41.
- S L184 (T3) right-hand cell: see X-27.
- S L228: "about 80 ms minimum" (X-36) and "Still to do: ... set sounds by microphone" in
  the paragraph that reports them done.
- S L234: "A second intercom call or a page arriving at a busy set from a third
  station": captured (S L106-107, D16 and D17).
- S L145 (G8) "Chris 12-06 02:0x, not captured": captured at 20:34-20:42 (N L2595-2657).
- S L143 (G6): `*2n` with a station selected did not set the count (X-13).

---

## 3. OPEN QUESTIONS AND IDEAS (consolidated, de-duplicated)

"Where" lists every place the item is mentioned. Items marked (new) come from this
audit.

### 3.1 Needs the bench as it is (passive capture, microphone, meter, or asking Chris)

| ID | Question | Where | What would settle it |
|---|---|---|---|
| O-1 | Standard Features personality without the cartridge (T23) | S L204; N L1740-1741 | owner's decision first (O-70); then captures of intercom, ring, lamps |
| O-2 | Brief power cut with the classic 10-button set: "peculiar ringing" (T24) | S L205; A L98-99 | data pair + microphone during a short power interruption |
| O-3 | Conference after Transfer; why the 3 -> 8 step on a held conference waits 0.85-2 s | S L190; N L2048, L2065-2066 | more runs; compare the delay with the phase bit and scan position in the three captures |
| O-4 | System Reset refusal and other administration refusals | S L196; A L192-196 | risky: a `*99` that is not refused wipes everything (moot on this unit, which forgets at power-off anyway) |
| O-5 | Does the self-test at T need the link (T held with the data pair open) | S L42, L199 | open pins 1-2 at the breadboard, hold T |
| O-6 | Off hook just before a transfer ring arrives | S L200; N L2842 | one capture |
| O-7 | Why the `*95 #60` button does nothing; resume after Stop; Transfer character; 16-digit limit; is `#60 *90` without Administer stored | S L203; N L2746-2747, L2782-2784, L2808-2812; C L96 | re-read User's Guide and Administration Manual on `*95`; captures |
| O-8 | Features never captured: `*76` Touch-Tone Enable, `##`, `*92` restriction override, `*73` / `*74`, flash inside a stored number, `*32` seen from the set, `*4n` (left out on purpose) | S L64, L197, L232-233; N L3417-3423 | one capture each |
| O-9 | Call Pickup of a call that rings only at another station; conference with an intercom party; transfer to a busy station; calls on Lines C and D | S L235-236; N L1228-1229 | captures (C and D need two more gateway ports) |
| O-10 | Toll restriction: third and later digits | N L2557; S L187 | a few dial attempts with Chris listening |
| O-11 | What lamp code A looks like (held line selected on hook, lasts until the lift); what 7 is | N L2837-2839; P L225-226 | ask Chris to watch while pressing a held line's button on hook; 7 needs a driven set |
| O-12 | Lamp flash cadences: none measured, only described by eye (new) | P L546-547; H L120-123 | phone video or a photodiode on the AD3 beside the data pair; compare with the patent's 50/50, 350/50, 500/500 ms and with the phase bit |
| O-13 | Address 19 (always 0); addresses 80 / 90 / A0 ("clear lamp block" [I]) | P L204, L209, L548-549 | passive capture cannot; see O-41 |
| O-14 | Status bit 9; two keys at once; anything that tells the 410 the set model | P L248-251, L553-556 | two-key press capture; the rest needs a driven line |
| O-15 | Busy lamp of line 10 on line 11 moved from 86 to 8A and back; marker on Line C at 19:05 | N L1804-1805, L2207-2209, L2234-2235, L2258-2260 | re-read the captures around 17:08 and 19:15 for a power-up sequence or reprogramming keys |
| O-16 | Outside call not shown to a set that is off hook on Intercom (17:08) | N L1797-1798 | repeat once |
| O-17 | Empty selection list: marker moved late at 18:51, at once at 20:29 | N L2109-2111, L2570-2572; S L194 | repeat; note whether a call was in progress |
| O-18 | Automatic Line Selection entry ended after a line was pressed three times | N L2308-2312 | repeat with a deliberate double press |
| O-19 | Transfer Return: 3 s spread at one count (12.7-15.75 s); the 26 s of 00:26; is there a system ring cadence the first ring waits for | N L766-769, L1865-1867, L1881-1885; S L192 | several runs at one count in one capture; analysis O-47 |
| O-20 | Hold reminder: timed from Hold or from the hang-up; why 62.8 s | N L2087-2094, L3171; S L191 | runs with different Hold-to-hang-up gaps |
| O-21 | Lamp-to-first-ring offset between -25 ms and +0.97 s | N L540-541; G15 | analysis O-47; scope on the CO line ring signal beside the data pair (see O-37) |
| O-22 | Power-up: 3.7 s against 6.6-6.8 s to the first lamp words; purpose of the 0x9000 words | N L254-256, L2647-2649; P L73 | compare the four power-up captures; one more with a stopwatch |
| O-23 | `8A=1` for one second on leaving administration | N L869-870 | look at whether station 11 pressed something; repeat |
| O-24 | Who heard "BEEP.... BEEEP" in T4, and "short long, gap, short long, gap" from one 97 word on 12-05 | N L548-550, L1930-1936; S L185 | ask Chris once; the first is very likely the caller's ringing tone |
| O-25 | Sounds still to record: refusal ring D6, two-beep BE, self-test ring, 97 in a non-default ring, any ring of a membrane set, Do Not Disturb busy tone, "alternating tones" for an invalid intercom number, busy tone for the set's own number, what the pager hears on a loudspeaker page, hold-music path | S L228; N L849-851, L1386-1387, L3155, L3310; A L215-216 | microphone + data pair; pins 4-5 capture. D6 and BE also test section 0.1 |
| O-26 | Are alert sounds really absent from pins 7-8 | N L3085 ("Pins 7-8 not probed in this take") | repeat take 1 with the probes on 7-8 |
| O-27 | DTMF: minimum length of a hand-keyed digit; `#` presses that give no tone; pitch on lines B and D | N L2912-2915, L2956-2958, L2975-2977, L2995; C L96 | AD3 channel 1 on pins 1-2, channel 2 on pins 4-5 in one recording, so key hold time and tone length share a clock |
| O-28 | Exact ring waveform (two alternating tones or modulation; L slot undecided; 0.1 % period difference) | N L3027-3029, L3242-3250 | probe on the sounder, or a synchronous average of the microphone data; the patent says 20 Hz amplitude modulation |
| O-29 | Hands-free on 7-8 when both ends talk; background level with the microphone open | N L1054-1060 | a scripted two-talker recording with Chris's account |
| O-30 | DC bias of the audio pairs: who supplies it and what it really is (0.28 V against 2.3 V on 7-8; 2.45-2.71 V on 4-5); impedance and levels | N L916-920, L2873, L3381; G22 | DMM with a set attached; scope with a known load |
| O-31 | Whine from the membrane sets' speakers | N L512-516 | plug one straight into a jack with no tap or scope |
| O-32 | Bench electrical loose ends: resistances 3-4, 3-7, 4-7; pin 6 to mains earth; tap cords straight or reversed; breadboard row reading; set supply current | N L24-26, L43, L369-370, L3381 | meter |
| O-33 | "Other" jack pin map | N L1345-1359; C L76 | continuity map, DC map, then scope (parked by Chris; the accessory cord is the obstacle) |
| O-34 | Which settings survive a power-off individually; state of the cartridge battery | N L2694-2697, L2919-2921 | inspect the battery (owner's decision, O-71) |
| O-35 | Station 12's line assignment and programming; whether the 17-digit dial reached anyone | N L2332-2333, L2789-2792, L2800 | administration read-back; the call log was deliberately not read |
| O-36 | Recall with a bridged set: did line 11 hang up or was it dropped | N L2852-2853 | tap on line 11, or ask Chris |

### 3.2 Needs driving the line or hardware that is not on the bench

| ID | Item | Where | Notes |
|---|---|---|---|
| O-37 | Recall flash length; ring detection; loop-current cut on the CO side | N L1994; S L188 | scope on a line jack. Ringing voltage on a CO pair is far above the AD3's +/-25 V working range: needs a divider or attenuating probe. Write the hookup down first |
| O-38 | Timing tolerances of the link: reply-delay window, poll-period tolerance, CRC-error behaviour, level and common-mode tolerance, who supplies the idle bias | P L559-560; S L238; N L3337-3338, L3379-3382; C L73 | a device that drives the pair |
| O-39 | Meaning of bits 14 / 15 in both directions (section 0.2) (new) | - | corrupt or withhold single frames and watch the flags |
| O-40 | Hook-switch threshold between 50 and 200 ms; shortest key press the 410 accepts | N L2027-2028; S L200 | fake set |
| O-41 | Sweep a real set: lamp values 9, B, C, E, 7, A; every alert code (and the patent's predictions); addresses 00-7F and B0-FF; 19; other values of 18; 80 / 90 / A0 | N L1711-1715, L3435-3437; S L237; C L71 | home-made control unit, or the deferred idea of AD3 outputs driving pins 1-2 while the 410 powers the set (N L3435-3437) |
| O-42 | Driver design on paper before anything is connected: set power (-48 V on pin 3, positive ground, fuse), line driver levels | N L1716-1719, L1761; N L3372-3378 | "nothing gets connected to a set until that is written down and Chris has agreed to it" |
| O-43 | Fake set, zero-risk first step: listen only on the ESP32-C3 beside a real set | N L3361-3364 | needs the receiver half of the line interface |
| O-44 | Display wire format | P L537-545; N L2737-2739 | a System 25 V2 or Merlin II control unit, or documents; not learnable from this 410 |
| O-45 | Equipment-bound features: Hands-Free Unit (Auto Answer), Headset Adapter, General Purpose / Multipurpose Adapter, Off-Premises Telephone Interface, Type II cartridge (music on hold, paging, pre-page tone), Type III (extra alert, power-failure jacks), power supplies, 5-button set, Models 206 / 820, a second tap | S L207-211, L229-231; N L1643, L2331 | purchases |
| O-46 | Better microphone (the Blue Yeti did not enumerate over USB); recordings found online | N L3000, L3016-3017; A L145-159 | - |

### 3.3 Analysis of captures and documents already in the folder (no bench needed)

| ID | Item | Where |
|---|---|---|
| O-47 | Timing study over all captures: offset of every first alert word from its lamp word; whether alert words of different calls fall on one 5.125 s grid; transfer-return delays; hold-reminder delays; conference-hold 3 -> 8 delay; reminder repeat after a Speaker press (3.2 s against 5.125 s) | G15, G16, O-19 to O-21 |
| O-48 | Flag-bit study (section 0.2): list every frame with bit 14 or 15 in either direction with the three polls before and after; treat "stray burst" lines the same way | N L1163, L1398, L1879-1880, L2082, L2338, L2567, L2620, L2855 |
| O-49 | Check section 0.1 against every alert word in `captures/*.txt`; read FIG. 3-5 of US 4,477,697 (drawings not downloaded) | H L102-118, L219-220 |
| O-50 | Is every alert word preceded by 0x0000; what is the lone 0x0000 that follows 0A after 5.1 s | G8; N L1927, L2380 |
| O-51 | Replay every capture through the planned simulator; proof-read SCENARIOS rows against the captures ("not yet proof-read row by row") | N L1700-1702, L1771-1774 |
| O-52 | Rebuild clean versions of the set sounds from the recordings; test the patent's generator model (15 kHz clock, dividers 20 / 28 / 14, 20 Hz AM) against the measured 740-758 / 545 / 1090 Hz | N L3017; section 0.1 |
| O-53 | The 3906.25 Hz divider-chain idea for the 410's tones (355.1, 434.1, 488.3, 651.1 Hz); one DTMF generator per line | N L2887-2888, L2899, L2993-2995 |
| O-54 | Lamp cadence against the phase bit: do lamp words or bit 12 line up with what the patent says | P L546-547; H L182-184 |
| O-55 | Documents not yet read or not yet obtained: Installation Guide body (by the main author); figures of the other five patents and the rest of four patent texts; IEEE paper (paywalled); a scan of the FP1 User's Guide to check the summariser's quotes; FP1 Administration Manual for Line Request and Voice Announcement Disable; Merlin Plus R2 User's Guide (999-500-148); TN762B documents; US 4,506,346 and the two serial numbers; a teardown (photograph a set's board) | N L1515-1516, L2739, L3440-3442; A L212-218; H L208-224 |
| O-56 | Manual contradictions to resolve by reading: quick reference p. 40 against p. 25 on paging-group lamps; "Beeps every minute" against 62.8 s | N L1737; A L70 |
| O-57 | Fix `tools/timeline.py` (IndexError on a blank last line) | N L3160-3161 |
| O-58 | Second-hand claims to keep as [?]: adjunct port usable with an outside line or as a modem dial-in; analog phone on a GPA keeps tone during the set's call | N L1326-1343, L1353-1355 |

### 3.4 Owner's decisions

| ID | Decision | Where |
|---|---|---|
| O-60 | Phasing. Revised order on the table: (1) finish passive capture, (2) visual simulator + replay, with the driver design on paper, (3) drive one real set beside the simulator, (4) control-unit logic against the simulator and SCENARIOS, (5) mini Merlin. "Nothing decided" | N L1760-1778; C L76-78 |
| O-61 | Whether and when to drive a real set; approval of the written hookup | N L1711-1719, L3386-3387, L3435-3437 |
| O-62 | Hardware: start the fake set on the owned ESP32-C3; buy a Pico 2 W / RP2040 board for the control unit; RP2040 + ESP32 module split; long-term a custom PCB from an online assembly service | N L3312-3382 |
| O-63 | Two emulators (410 and handset), software models first | N L3402-3408; C L73-74 |
| O-64 | Emulators must not copy the memory loss at power-off (decided, 2026-12-06 21:40) | N L2917-2923; P L485-487; C L87-89 |
| O-65 | "Other" jack: parked | N L1356 |
| O-66 | Leave `*4n` and the `*99` refusal untested (decided so far) | S L196-197 |
| O-67 | Reading the house PBX call log for the 17-digit dial: deliberately not done | N L2791-2792, L2800 |
| O-68 | Admin switch left down on purpose; Toll Prefix / Area Code switch up | N L2559-2562 |
| O-69 | Keep recording sounds with the laptop microphone, or fetch better gear; collect recordings online | N L3016-3017, L3428-3431 |
| O-70 | Pull the cartridge for T23 (power off first; does programming survive is moot here) | S L204 |
| O-71 | Replace the cartridge's memory battery | N L2919-2921 |
| O-72 | Whether to accept section 0.1 and 0.2 into the reference, and at what tag (new) | this report |

---

## 4. DESIGN-RELEVANT FACTS now only in NOTES.md prose

What an emulator author needs and cannot find in PROTOCOL.md today. Tags as in the log.

### 4.1 Link and electrical

- D1. Control-unit burst about 3.05 / 1.6 V, set burst about 3.15 / 1.55 V; idle 1.7 V
  without a set, 2.35 V with one (the set raises the idle level); 603 us per frame, gap
  about 92 us; relaxes in about 50 us [M1] (N L72-75, L85-90).
- D2. [D] The set's receiver is off for 10 ms after it replies, so a poll sooner than
  about 11 ms after the last one is not heard; the set discards a frame whose line goes
  quiet at bits 14 / 16, that is not quiet three bit times after bit 24, or whose CRC
  fails; 300 ohm termination each end; receiver thresholds +/-1.2 V (N L383-394; H
  L55-68).
- D3. Poll period 25.00 ms exactly, not the patent's 25.3 [M] (N L115).
- D4. Reaction time of the 410: a key is answered 50 ms (2 polls) after it first
  appears, sometimes 25 or 75 ms; a burst of changes goes out one word per poll, 25 ms
  apart, pushing the fillers aside [M] (N L156-157; S L31).
- D5. Unplug: 10 to 12 polls with bit 15 riding on whatever word was due, then `8E=0`,
  `8F=0`, `00=0`, `19=0`, `18=5`, then fillers only (N L457-459, L2183-2185).
- D6. Attach: within 50 ms of the first reply `80=0`, `90=0`, `A0=0`, `00=0`, lamps,
  scan; at P the program-mode picture and reminder follow at once; at T fillers only
  until the switch leaves T (N L428-430, L2186-2198).
- D7. Power-up of the control unit: `0000`, 0.65-0.68 s, `1000`, fillers; first lamp
  words 3.7 s (12-05) or 6.6-6.8 s (12-06) later; a set answers the very first poll, so
  a set powers up faster than the control unit (N L254-256, L263-264, L2645-2649).
- D8. Candidate retransmission flags, section 0.2 [I].
- D9. Every pin: never put a signal lead on pin 3; AD3 inputs +/-25 V working (N L60,
  L361-365). Unplugging a set spiked the data pins to about -5.5 V for an instant
  (N L457-458).

### 4.2 Status word (what a fake set must do, what a fake control unit must tolerate)

- D10. Keys are levels held for the press: 75-225 ms typical, 1.4 s seen; the shortest
  accepted was 75 ms (signal beep) (N L142-147, L300, L1160, L1476).
- D11. Hang-up is debounced, pick-up is not: 50 ms on hook is ignored; 200 ms ends the
  call, with the lamp word 200-225 ms after the report; one poll (25 ms) of off hook is
  acted on (a 100 ms lift answers a ringing call, lamp 6 -> 3 arriving 75 ms after the
  set is back on hook; an idle set seizes its selected line for 175-200 ms) (N L2016-2030,
  L2826-2841).
- D12. The T/P switch passes through T for 75-500 ms on its way back from P, and a worn
  P contact chatters for seconds; the 410 copes with both (N L455-456, L1178, L1693,
  L2313).
- D13. Local to the set, never reported: HFAI and Microphone buttons, the display's
  four clock buttons, volume controls, the key click (two clicks 70-80 ms apart), the
  self-test at T (lamps and continuous ring), the hands-free microphone gating
  (N L296-307, L439-440, L957-961, L2814-2821, L3030-3032, L3214-3217).
- D14. Idle code 43 on the display set, 42 on the three others; the 410 sends all four
  the same 39-word scan (N L428-430, L508-509).

### 4.3 Alerts (the sounder a fake set needs; the timers a fake control unit needs)

- D15. One alert word = one figure; the sound starts within one poll; the control unit
  makes the repetition (5.125 s = 205 polls for 8F, 97, 83, 0E) (N L3123-3124).
- D16. Each alert word is preceded 25 ms earlier by 0x0000 (N L3158).
- D17. 05 / 01 sound until the next 0x0000: on about 0.06 s after the word, off
  0.07-0.09 s after the stop word (N L3148).
- D18. Figures and levels: the table at P L127-139, plus the patent decode of section
  0.1; lower-volume forms are 9-13 dB down (N L3203-3205).
- D19. Sent once: 8B (call waiting; no 8F follows while the set stays off hook), 93
  (0.2-0.95 s after the announce opens), 0A (with a lone 0x0000 5.1 s later), 96 for
  Line Request, D6 per refused press (N L796, L1618-1619, L1925-1928, L3156-3157).
- D20. Hold reminder: 96 on hook, 92 off hook; first after 58.8-62.6 s, then every
  62.8 s; also sent to the sender of a transfer when Transfer Return is off
  (N L2086-2094, L1890-1894, L3151, L3171).
- D21. Personalized ring: the control unit stores each station's choice and puts it in
  bits 7-5 of ring words; a Speaker press in P is answered by a reminder word with the
  new choice 75-100 ms later; order 4, 5, 6, 7, 0, 1, 2, 3 (N L626-631, L3218-3220).
- D22. Delayed Ring: lamp 6 for one poll, then 4 with the marker moved; marker back
  after 8.9 s; first ring 9.6 s after arrival (N L596-602).
- D23. Transfer Return: about one ring period per count after the last dialled digit
  (0.65 s, 12.7-15.75 s, 21.95 s for counts 1, 3, 5); off = never; the target keeps
  getting 97 and nothing marks the return on its wire (N L1846-1849, L1861-1897,
  L764-765).
- D24. The caller's ringing tone (1.05 s per 4.21 s) and the called set's ring (per
  5.125 s) run on separate timers, the ring starting about 0.39 s after the tone
  (N L3096-3102).
- D25. Ring tone parameters for a synthesiser: M about 740-758 Hz, L about 545 Hz,
  H about 1090 Hz, 20 Hz (19.96 Hz) modulation, 200 ms slots, 0.6 s halves
  (N L3222-3247, L3350); patent values 750 / 530 / 1060 Hz from 15 kHz [D].

### 4.4 Lamps and audio control

- D26. Hold: 3 -> 7 -> 3 -> 1 -> 8 within 100 ms; Transfer: 3 -> 7 -> 5 -> 8 within
  75 ms; conference hold: 7, 7, 3, 3, 1 within 175 ms and 8, 8 after 0.85-2 s
  (N L488, L542, L2043-2044).
- D27. The red marker (value 2 or the red half of 3 / 6) is the set's selected line;
  it moves to the next line in the station's selection order when another station
  takes the line, to a ringing line, to the newest transfer; with every line busy
  nothing carries it and an off-hook report gets no reply; with an empty selection
  list it sits on Intercom (N L333-334, L2349-2351, L2445-2455, L2570-2577).
- D28. Lamp codes on an Auto Dial button: 1 busy, 8 calling or signalling in, 2
  message sent (attendant), 3 busy + message; in administration 8 / 4 / 1 for
  button-free ringing / not ringing / normal (N L1239, L1425-1427, L2847-2848).
- D29. Feature lamps are blanked during program mode and restored 0.7-0.9 s after it
  (N L1653-1655, L2762-2764).
- D30. Address 18: 5 handset or idle, 4 speaker on (also beside a lifted handset),
  1 voice announce, 3 group page. Handset hung up with the speaker on: 5 then 4 within
  25 ms. Lifting the handset on a speaker call: the control unit sends `18=5`, `8E=0`
  by itself. On-hook dialling by Auto Dial or `#60`: the control unit switches the
  speaker on 175-250 ms after the key (N L1176-1179, L1479-1482, L1968-1978, L2785,
  L2805).
- D31. Two intercom appearances per set (lamps 81 and 82); a second intercom caller is
  announced if the speaker is free, otherwise gets 0A and hears ringing (N L2384-2394).
- D32. A set with no button for a line gets no lamp word for a call on it, only the
  alert and the marker leaving and returning; `#*` retrieves a held call there
  (N L2229-2231).
- D33. Lamp flash rates are not measured. Candidates [D]: flutter 50/50 ms, wink
  350 ms on / 50 ms off, flash 500/500 ms (H L120-123); the phase bit (1 Hz) is the
  likely timebase [I] (P L95-96).

### 4.5 Tones and audio a control-unit emulator must generate

- D34. Intercom dial tone 355.1 Hz steady; ringing 434.1 Hz, 1.05 s on per 4.21 s
  (42 of 168 polls); busy 488.3 Hz, 0.525 s on / 0.52 s off (21 + 21 polls), starting
  0.53 s after the last digit; announce beep 651.1 Hz, 0.32 s. All are low-pass
  filtered square waves (third harmonic 25-30 %, no even harmonics), about 67-98 mV
  peak on pins 4-5 (N L2869-2871, L2880-2888, L2895-2898).
- D35. Dial tone stops at the first digit; intercom digits make no DTMF; a group page
  gives the caller no tone at all (N L2878-2883).
- D36. DTMF: table in G79; low group about 40 mV, high group about 55 mV peak at the
  set; hand-keyed digits last as long as the key (80 ms to 0.85 s seen); stored digits
  about 65 ms on, 40 ms off; a line with nothing plugged in still gets DTMF; pitch
  differs 0.36 % between lines (N L2864-2866, L2931-2955, L2971-2977, L2989-2992).
- D37. Announce beep at the called set: on pins 7-8, about 125 mV p-p, 0.2 s after
  `18=1` (0.38 s after the pair's level step); the set plays it through the
  speakerphone loudspeaker at the speakerphone volume; alert sounds come from the
  ringer at the ringer volume, also when off hook (N L921-922, L3262-3288).
- D38. Conversation pair 4-5: one 2-wire both-way circuit for handset and
  speakerphone; speech 10-70 mV rms, hold music 24-71 mV rms, gateway dial tone
  186 mV peak per tone; off-hook thump 0.4 V rms for 0.2 s; answer transients up to
  +/-2 V (N L988-989, L1083, L1104-1106, L2862-2863, L2872).
- D39. Paging pair 7-8: announcement up to 0.6 V p-p, reply 20-70 mV rms and only with
  the set's Microphone button on; behaves half-duplex when both talk [?]
  (N L920-923, L1051-1058, L1071-1075).

### 4.6 Behaviour rules of the control unit

- D40. The set is a dumb terminal: all memories (redial, saved number, speed dials,
  Auto Dial), restrictions, pulse or tone dialling, the Recall flash and Automatic
  Hold Release are invisible on the data pair (N L1157-1162, L1376-1378, L1578-1581,
  L1986-1987, L2130-2136, L2470-2472).
- D41. Restriction is done by withholding DTMF after seizing the line: outward = every
  digit; toll with switch 6 down = first digit 1 or 0; with it up = also a 0 or 1 in
  second place (N L2545-2557).
- D42. Programming and administration keys are silent unless a lamp has something to
  show; refusals are silent (fourth paging-group member) except the change of a line
  in use (D6) (N L2632-2636, L3425-3426).
- D43. Administration: needs switch 1 down; Administer or `#01` only as the first key
  after T/P goes to P; a station is selected by its Auto Dial button or by dialling its
  number; `*2n` only with no station selected; the 5 s reminder stops; other stations
  see the attendant as busy (N L861-862, L1456-1457, L1872-1873, L2602-2605,
  L2671-2673).
- D44. Do Not Disturb: outside calls are handled as No Ring; intercom callers get busy
  tone with no control word; a transfer is parked at lamp 8 on the sender, delivered if
  Do Not Disturb ends, otherwise returned like any unanswered transfer; nothing shows
  it on other sets (N L1792-1805, L1833-1849).
- D45. Voice Announcement Disable is a property of the called set: 0E rings instead of
  an announce, 0A if it is off hook, and an announced transfer becomes plain 97 rings
  with `81=4` (N L565-571, L1925-1928, L2271-2280).
- D46. Automatic Hold Release follows the CO line's disconnect signal by about 0.8 s
  with the gateway's 800 ms loop-current cut; the holder's lamp goes 8 -> 0 and the
  marker returns, no alert (N L1909-1913).
- D47. A line jack with nothing connected can be seized (silence), dialled on and held
  (N L2069, L2444, L2927-2929).
- D48. A line removed from a station and restored is not put back in that station's
  selection order (N L2304-2307).
- D49. Do not emulate the loss of programming at power-off; it is a fault of this unit
  (N L2917-2923).
- D50. Capacity and wiring [D]: up to fourteen units on a 410's supply; 1000 ft
  maximum run; beyond that, or a deluxe set with an accessory, needs its own supply;
  control unit 40 W (N L1742-1746).

### 4.7 Hardware notes for the emulators

- D51. ESP32-C3: time the reply from the first edge of the control frame (edge
  interrupt + 600 us + 90 us) with the status word pre-encoded; radio off; RMT's
  end-of-frame is too late; no UART; no DAC (N L3321-3326).
- D52. Line interface proposal: rails 3.15 V and 1.5 V around 2.3 V, analog switch
  with inhibit for the high-impedance state, comparator receiver; a 3.3 V RS-485
  driver does not match the levels (N L3327-3330, L3372-3375).
- D53. Control unit: one hardware-timed port per PIO state machine on RP2040 / RP2350;
  isolated 48 V with positive to ground, fused per port (N L3365-3378).
- D54. To measure before a PCB: reply-delay window, poll-period tolerance, level and
  common-mode tolerance, idle-bias supplier, CRC-error behaviour, set supply current,
  audio pair bias / impedance / levels, what a set needs from a control unit
  (N L3379-3382).

---

## 5. PROPOSED OUTLINE FOR THE REORGANISED KNOWLEDGE BASE

### 5.1 Why PROTOCOL.md cannot stay one file as it is

It mixes five kinds of content: the wire format (sections 2-5, about 300 lines), three
overlapping alert tables plus two older per-address rows (P L105-210), a 220-line
unordered bullet list of control-unit behaviour (section 6, in capture order, not
feature order), open questions (section 7, half stale), and tool notes (section 9,
stale). The 12-06 evening work went into CLAUDE.md's state bullets and NOTES only.
Keep the name `PROTOCOL.md` for the wire protocol, which is what both emulators share,
and give the other four kinds their own documents.

### 5.2 Documents and what each owns

| Document | Owns | Built from |
|---|---|---|
| `CLAUDE.md` | Index and rules only: what the project is, the provenance tags, the working rules (ask before driving anything, never pin 3, no unrequested calls), a "where to find" table (topic -> document and section), ten lines of state with a date, pointer to `OPEN.md`. No protocol facts of its own beyond the one-paragraph summary | today's C L1-46, L100-135; state bullets C L47-99 move out |
| `PROTOCOL.md` | The wire: pinout and electricals (measured beside patent [D] values); link layer (timing, CRC, start-up, attach, unplug, candidate flag bits); control word (phase bit, filler, scan, lamp addresses, lamp value table with the look, the uses and the [D] cadence candidates, address 18, **one** alert table: code, patent fields, measured figure, level, repetition, uses, tag); status word (flags, key codes, per-model idle code, what is local to the set); a notation note for the old `08=F` / `09=7` forms. Every row tagged. Target under 400 lines | P sections 1-5 and 8 (first half); G2-G5, G8, G12, G13, G36, G47, G48, G75, G83; section 0 of this report at whatever tag the owner accepts |
| `BEHAVIOUR.md` | What the control unit does, by feature, in the lettering SCENARIOS.md already uses (A link and start-up, B lines, C hold / transfer / conference, D intercom / paging / signalling, E dialling memories, F programming, G administration, plus restrictions, power-off, option switches). Each sequence: words in order, timings, tag, capture date. SCENARIOS rows cite `BEHAVIOUR.md` sections; BEHAVIOUR cites the dated note | P section 6 (P L313-530) re-sorted; G6, G7, G11, G15-G21, G26, G30, G33-G35, G40-G46, G49-G66, G70-G74, G86 |
| `SOUNDS.md` (replaces `ALERT-SOUNDS.md`, which moves into it whole) | Everything audible. Part 1 set sounds: per alert, the manual's name and quote [D], the code, the measured figure, level and timbre [M], which output and volume control. Part 2 control-unit tones on pins 4-5 and 7-8. Part 3 DTMF table and timing. Part 4 recording method and the list of recordings. Part 5 the documentary research as it is (sources, not-fetched list, features that change ringing), with its "Measured code" column and checklist brought up to date | A L1-218; P L122-143, L174-192; G23, G76-G85, G87-G90; X-55 to X-72 |
| `SCENARIOS.md` | Unchanged role: acceptance list and capture index. Its "Not captured yet" section moves to `OPEN.md`; the T-list stays as a record with a pointer | other auditor |
| `OPEN.md` | The one list of open questions, ideas and decisions, in the four groups of section 3, each with an ID, the sources, and what would settle it. Closed items are struck with a date and a pointer, not deleted | P section 7; C "Not done"; N L3384-3443; S L218-238; A L161-218; section 3 of this report |
| `DESIGN.md` | The emulators: goals (fake set, mini Merlin, simulator), requirements drawn from PROTOCOL and BEHAVIOUR, design decisions with their dates (do not emulate the memory loss), hardware evaluations (ESP32-C3, Pico class, line interface, supply), the measure-before-PCB list, the phasing proposals. Marked as documentation and agent research where it is | P section 8; N L1695-1719, L1760-1778, L3312-3338, L3356-3382, L3402-3415, L3435-3437; section 4.7 |
| `BENCH.md` | The physical bench and how to work on it: inventory (sets, 410, cartridge, gateway ports, AD3, tap), jack and station assignment, option switches as found, AD3 hookups for data and audio with limits, safety rules, the test-call tool and numbers, recording procedure (microphone + data pair, clock alignment), cheat sheet of procedures (enter administration, System Reset, Voice Announcement Disable, ring option, selection order), known faults (dead red lamp on Line B of the 10-button set, worn T/P switch on the BIS-10, aged memory battery), and "current state" with the rule that it is void after any power-off | N L5-60, L361-377, L441, L455-456, L1309-1324, L1703-1708, L2327-2333, L2481-2528, L2559-2562, L2584-2593, L2699-2703; C L79-99; P section 9; G1, G9, G68, G85, G93 |
| `SOURCES.md` | Manuals and patents: what each file is, what it does and does not contain, page and text-line pointers (the gap-check list N L1728-1751), the patent facts used ([D]: link timing, ring word, LED cadences, example frame), display research, documents not yet obtained, and a status table for the handoff's inferences and unknowns (section 2.6) so the frozen file never needs editing | N L185-189, L379-409, L1509-1527, L1721-1759, L2723-2741; C L30-34; A L14-54; H sections 3-6 |
| `HANDOFF-2026-11-25.md` | Frozen, untouched | - |
| `notes/` | The dated lab log (see 5.3) | NOTES.md |

### 5.3 NOTES.md: split by day into `notes/`, with an index. Recommended, with conditions

Why split:

- At 3443 lines and 221 KB the file cannot be read in one call; this audit needed six
  chunks. An agent that needs one entry reads the wrong 500 lines first.
- 2740 of the lines are one day (2026-12-06, N L646-3382). A per-day split alone leaves
  that problem, so 12-06 should be four files by session.
- Everything that cites the log already cites it by date and time (SCENARIOS evidence
  column, PROTOCOL tags, capture filenames). Files named by date make those citations
  resolvable without a search.
- Append-only becomes natural: a new bench day is a new file; old files are never
  opened for writing.

Why one might not: every `NOTES.md` reference in CLAUDE.md, PROTOCOL.md and
SCENARIOS.md has to be redirected; line numbers (including all N numbers in this
report) stop working; and grep over a folder is no better than grep over a file.
The first two are answered by the index, which should carry the old line range of
every file.

Proposed files (text moved verbatim, nothing rewritten; old line ranges in brackets):

- `notes/INDEX.md`: one line per entry in true time order: date, time, heading, file,
  one-line result, and a marker where a later entry corrects it (the X-25 to X-42 list
  is the starting set). Also the map "old NOTES.md lines -> file".
- `notes/2026-11-24_to_12-05_bench-setup-and-first-captures.md` [N L1-413]: the
  "Bench" section, the patent and System 25 reading notes, the old "Tools" stub.
- `notes/2026-12-05.md` [N L415-645].
- `notes/2026-12-06_a_night_0003-0245.md` [N L646-1325].
- `notes/2026-12-06_b_afternoon_1402-1640.md` [N L1326-1720] (includes the two undated
  "(later)" entries).
- `notes/2026-12-06_c_gap-list_1700-2048.md` [N L1721-2704].
- `notes/2026-12-06_d_evening_2055-2333.md` [N L2705-3382].
- `notes/planning-as-of-2026-12-06.md` [N L3384-3443]: "Next session" and "Not done
  yet" kept verbatim as a dated snapshot; their live content goes to `OPEN.md` and
  `DESIGN.md`.
- `NOTES.md` stays as a ten-line stub pointing at `notes/INDEX.md`, so old references
  still land somewhere.

Conditions: keep the out-of-order entries where they are (2.3) and order them only in
the index; do not edit entry text, including the misleading headings of X-30 and X-31
(the index carries the warning); new entries get one heading per capture with date and
time, as the 12-06 entries already do.

### 5.4 The two-hop rule

Hop 1 is CLAUDE.md's "where to find" table; hop 2 is the section of the document it
names. For this to hold:

- CLAUDE.md's table needs a row per topic an agent will ask for, not per file. Minimum
  rows: pinout and levels; frame and CRC; lamp addresses; lamp values; alert codes and
  sounds; key codes; audio control 18; tones and DTMF; behaviour by feature (one row
  per SCENARIOS letter); administration and option switches; power-off behaviour;
  bench hookup and safety; tools; test calls and the house PBX; manuals and patents;
  open questions; emulator design; lab evidence by date.
- Every reference document starts with a contents list of its sections.
- Lab evidence: CLAUDE.md -> `notes/INDEX.md` -> the entry's file. BEHAVIOUR and
  SOUNDS rows cite date and time, which the index resolves.
- No fact lives only in CLAUDE.md. Today the tone frequencies (C L93-95), the
  hang-up/pick-up asymmetry (C L92-93) and the "assume factory defaults after any
  re-cabling" rule (C L83-87) do.

### 5.5 Migration checklist (nothing deleted without a new home)

| From | To |
|---|---|
| P L1-13 header and tags | PROTOCOL.md header, bench description corrected (X-1, X-2) |
| P L15-88 | PROTOCOL.md sections 1-3, with G2-G5, G13, X-9, X-10, X-18 |
| P L90-104 | PROTOCOL.md control word |
| P L105-192 (three alert tables, PPP text) | one alert table in PROTOCOL.md; sound detail in SOUNDS.md |
| P L194-210 address table | PROTOCOL.md; rows 0B / 08 / 09 become the notation note (X-20) |
| P L212-235 lamp values | PROTOCOL.md, with tags raised (X-21), 3 on Auto Dial lamps (X-17), cadence candidates |
| P L237-311 status word, key codes | PROTOCOL.md, with G12, G36, G47, G48, G83, X-5 |
| P L313-530 section 6 | BEHAVIOUR.md by feature; corrections X-11 to X-13, X-16, X-23 |
| P L532-562 section 7 | OPEN.md (stale lines per X-3 to X-5 closed with pointers) |
| P L564-573 section 8 | DESIGN.md |
| P L575-587 section 9 | BENCH.md |
| A whole file | SOUNDS.md part 5, updated per X-55 to X-72; leave a one-line `ALERT-SOUNDS.md` stub or update the CLAUDE.md row |
| C L47-99 state | ten dated lines in CLAUDE.md; the rest to BENCH.md, OPEN.md, SOUNDS.md |
| C L109-135 house phone network | stays in CLAUDE.md (it is a pointer to another host's notes), with X-52 |
| S L218-238 | OPEN.md |
| N L3384-3443 | `notes/planning-as-of-2026-12-06.md` verbatim + OPEN.md / DESIGN.md |
| N everything else | `notes/` files verbatim |

Suggested order of work for the rewrite: (1) split the notes and write the index,
because every other document cites it; (2) PROTOCOL.md; (3) SOUNDS.md; (4)
BEHAVIOUR.md against SCENARIOS.md with the other auditor's findings; (5) OPEN.md;
(6) BENCH.md, SOURCES.md, DESIGN.md; (7) CLAUDE.md last, when the targets of its table
exist.

### 5.6 Things the rewrite should ask Chris before fixing as fact

- Section 0.1 (patent ring word) and 0.2 (flag bits): accept, and at which tag.
- X-10 (3.7 s or 6.6 s to the first lamp words) and X-9 (ten or twelve polls): both are
  measured; the reference should give the range, not pick one.
- O-24 (who heard which beeps).
- The current bench state after the last power cuts (X-50): only Chris or the lamps
  can say.

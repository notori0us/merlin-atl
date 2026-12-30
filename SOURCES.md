# SOURCES.md: manuals, patents and other documents

**Short version.** Everything from a document is [D], not bench fact; the measured
side is in `PROTOCOL.md`, `BEHAVIOUR.md` and `SOUNDS.md`.

- No document gives the pinout, the message formats or the CRC; all three were
  measured. The manuals describe features and procedures only.
- The link layer is US 4,454,383 (read in full). The other five patents were read
  only through a truncating summariser, apart from the ring-word paragraphs of
  US 4,477,697.
- The four Feature Package 2 era manuals never mention a display set; display data
  cannot be learned from this 410 (section 4).
- Passages "read by an agent" were not all re-read by the main author: check the page
  before quoting.
- The frozen `HANDOFF-2026-11-25.md` is never edited; section 7 says what became of
  its open statements.

"L" + number is a line of the `.txt` transcription. Keys: AM Administration Manual,
SM Service Manual, UG User's Guide, IG Installation Guide, S25 System 25 manual.

## 1. In the folder

The manuals are AT&T's and are not in the git repository: `manuals/` exists only in the
working folder (`.gitignore`). The same goes for the saved patent pages (`.html`); the
patent text (`.txt`) and figures are in git.

| Key | File under `manuals/` | Document | Read | Gives | Lacks |
|---|---|---|---|---|---|
| AM | `merlin-206-410-820-fp2-admin-manual` | Administration Manual, Feature Package 2, 999-504-136 IS, Issue 2, Sept 1985, 42 pp. | pages below; an agent in full | control unit drawing with option switches, default button layouts, administration, feature chart | anything electrical; a display set (p. 32 knows two 34-button sets only); memory retention |
| SM | `merlin-410-820-service-manual` | Service and Maintenance Manual 518-600-012IS, Feb 1985, 177 pp. of instruction sheets (CIB) | an agent in full | hardware, switches, wire colours, accessories, power budget, cartridge types | pin functions; signalling; a display set |
| UG | `incoming/merlin-206-410-820-fp2-users-guide` | User's Guide, Feature Package 2, 999-500-136IS, Issue 2, Sept 1985, 26 pp. (a 2000 re-typeset from archive.org, button symbols missing) | pp. 17, 22; an agent in full | programming codes and procedures per set | the display; signalling |
| IG | `incoming/merlin-206-410-installation-guide` | Installation Guide, Models 206 and 410, 518-600-000 IS, Issue 5, July 1986 | an agent in full | Ringing and Tone/Pulse switches, Standard Features without a cartridge, power limits | any pinout |
| S25 | `system25-ref.pdf`, `s25.txt` | AT&T System 25 Reference Manual (R1V1-R1V2). Another control unit with related sets: cross-reference only | ATL line card section; display passages by agents | ATL line circuit pack ZTN79; the display set (V2 only) | message formats; a jack pinout |

Each manual is a `.pdf` with a `.txt` beside it; diagrams are not in the `.txt`.

| Patent in `patents/` (`.html`, `.txt`) | Subject | Gives | Read |
|---|---|---|---|
| US 4,454,383, Judd, filed 1982-11-22 (Ser. No. 443,392) | "Asynchronous data transmission method and circuitry" | the link layer of the data pair | in full with all figures (`patents/fig/`), 2026-12-04 |
| US 4,477,697, Judd et al., filed 1982-11-22 (Ser. No. 443,391) | "Method and circuitry for encoding telephone ringing signals" | the 8-bit ring word and the set's ring generator | summariser; FIG. 2-5 paragraphs directly; drawings FIG. 3-5 not downloaded |
| US 4,560,837, Carson et al., filed 1983 | "Call transfer method and circuitry" | Merlin-shaped hardware, LED cadences, names Judd's link | summariser, truncated |
| US 4,629,832, Carson et al., filed 1984 | "Communication system administration method and circuitry" | the T/P-style mode switch, administration | summariser, truncated |
| US 5,048,080, Bell et al., filed 1990 | "Control and interface apparatus for telephone systems" | 16-bit message + 8-bit check; one example frame | summariser, truncated |
| US 5,097,501, Kutzavitch, filed 1990 | "Key telephone interface" | same framing on a -48 V service pair | summariser, truncated |

The two 1990 patents look like the later Partner system [I, handoff]; their example
frame still fits the CRC measured here.

## 2. Where to look

| Topic | Where |
|---|---|
| **AM.** Control unit drawing: option switches, callouts 3 (Admin/Normal) and 4 (Toll Prefix/Area Code) | p. 5 |
| Voice Announcement Disable as a Feature Package 2 feature; General Purpose Adapter as an accessory (no wiring) | pp. 13, 15 |
| Toll Prefix / Area Code rule | p. 16 |
| Entering administration; `#01` for the Administer button | p. 17, L870-881 |
| Default button layouts (jack 10 differs) | pp. 19-22 |
| Call restriction | p. 23 |
| System Speed Dial `#60`-`#99` | p. 24 |
| Group paging `*70`-`*79`, three members | p. 25, L1421-1441 |
| Transfer Return `*20`-`*29` | pp. 17, 25, L1450-1457 |
| Button-free operation `*31` / `*32` / `*34` | pp. 25-26 |
| System Reset and its refusal ("single low ring") | p. 27, L1560-1573 |
| Line ring options and their lamps | p. 28, L1624-1636 |
| Program-mode reminder "rings every 5 seconds"; `*71`; Auto Dial `*6` | p. 30, L1766-1776 |
| Transfer without a line button; transfer ring | p. 33, L1905-1915, L1998-2008 |
| Send Message | p. 35 |
| "Outward Calls switches" | p. 36, L2090-2091 |
| Quick reference; contradicts p. 25 on paging-group lamps (`OPEN.md` A-10) | p. 40, L2310-2311 |
| Call-waiting ring; Automatic Hold Release; hold reminder "every minute"; Do Not Disturb; Manual Signaling; Extra Alert | L326-329; L385-390; L392-394; L531-534; L557-561; L727-731 |
| **SM.** Switches printed "Ringing"; the stick-on Feature Package 2 label; Admin may stay on | p. 7, L359-361 |
| Paging Signal switch and terminals of the Type II cartridge | L438-442, L4117-4118; CIB 2871, L4016-4080 |
| Button-free 5-button set | L1070-1075 |
| Self-test failure causes | L1470-1531, L2279-2291 |
| Two simultaneous transfers; Voice Announcement Disable "applies only to certain feature cartridges" | L1744-1757; about L1800 |
| Volume slider also sets button clicks (membrane sets) | L2761-2763 |
| T position is spring-loaded | CIB 2853, L2836-2840 |
| Plug 700A8 wire colours: 1 white-orange, 2 orange, 3 white-green, 4 blue, 5 white-blue, 6 green, 7 white-brown, 8 brown; no functions given. Jack 103A colours | CIB 2860, L3300-3308; L1481-1488 |
| "Line" and "Other" jacks; accessories; Manual Multipurpose Adapter; no pinout | CIB 2864 |
| Power: "Model 410 supports up to fourteen units"; maximum run 1000 ft | CIB 2866, L3650-3660; CIB 3006, L5583 |
| **UG.** Distinctive ringing | p. 4 |
| Line Request; Transfer; Conference; Recall; Speaker with the handset | pp. 5-9: L160-162, L188-190, L214-242, L247-253, L269-277 |
| Feature chart; `*70`, `*71`; Do Not Disturb, Manual Signaling | pp. 11-12; p. 15, L453-455 |
| Special characters in an Outside Auto Dial number | p. 13 |
| Call Pickup | p. 16 |
| Personal Speed Dial; group page | p. 17 |
| Personalized ring; Automatic Line Selection; Voice Announcement Disable | pp. 19-20 |
| General Purpose Adapter with the Basic / Join switch | p. 22, L654-664 |
| `*76`, `*66`, `#*`, `##` | named by the agent, page not noted |
| **IG.** Control unit 40 W; Tone/Pulse switch; "Ringing" switches | p. 6, L240-254 |
| A set rings if plugged in with T/P at T or P | p. 15, L564-565 |
| Standard Features without a cartridge ("three short rings", Intercom-Ring / Intercom-Voice buttons) | p. 19, L703-705; p. 22, L797-813 |
| Own supply beyond 1000 ft or for a deluxe set with an accessory | p. 20, L751-753 |
| **S25.** ATL Line ZTN79: voice, control and power pair per port, -24 V feed, an 8-bit "protocol handler" for "the control information message format used by the 7300H series voice terminals" | p. 3-22, Fig. 3-11 |
| Display module (16 characters, 5x7; Local, Set, Fwd, Rev, Time/Timer Exit, Start, Stop) | L1689-1694, L2572-2574; "the system then displays the appropriate information" L1617 |
| "BIS Voice Terminal With Display (7305H04C) ... (V2 only)" | L15763 |

Page-by-page quotes about sounds: `SOUNDS.md`, R2 to R4.

## 3. What the project takes from the patents

| Fact [D] | Where it is set beside the measurement |
|---|---|
| US 4,454,383: frame timing, levels, transmitter, thresholds, 300 ohm termination | `PROTOCOL.md`, "Physical layer" |
| Same: the set's validity checks, its receiver off for 10 ms after a reply, and a retransmission whose encoding is not given | `PROTOCOL.md`, "Link layer"; candidate encoding `OPEN.md` A-2 |
| US 4,477,697: ring cycle, prefix and suffix, tones, modulation | `SOUNDS.md`, section 1; the bit-for-bit reading is `OPEN.md` A-1 |
| US 4,560,837 and 4,629,832: LED cadences (ring flash 1.2 s / 4.0 s, flash 500 / 500 ms, flutter 50 / 50 ms, wink 350 / 50 ms); a red and a green LED per button | `PROTOCOL.md`, "Lamp values"; unmeasured, `OPEN.md` B-17 |
| US 5,048,080: example frame `000000000000010100010100` = data 0x0005, check 0x14, "sound an alerting tone" | `PROTOCOL.md`, "Conventions"; fits the CRC and alert word 05 [M] |

Kept only here: the link patent's "+1.1 V" and "R about -1.7 V" are typos against its
own Fig. 4; its text and Fig. 5 disagree on the length of WAIT (immaterial); its
register is fed from the "negative pulse" comparator, so stored bits may be inverted
against the line (convention only). The two Carson patents say keys, digits and
off-hook go as data words on the control pair and that LED updates come from
per-station "terminal adapter" software; the calls they list (HOLD, CONNECT, ALERT,
RED(ON), GREEN(F), TONE(TNS)) are controller functions, not wire formats.

## 4. Display research (2026-12-06)

- The display set appears in documents only from System 25 R1V2 and Merlin II Feature
  Module 2 on [D]; AM, SM, UG and IG do not know it.
- S25 describes a 16-character display with a "Local" mode (clock, timer) and
  separately "the system then displays the appropriate information". The passages
  describe the attendant console's display module; they were applied to the BIS-34D
  because Chris read the same button names off it.
- Merlin II "System Features" pp. 2-46 to 2-55 (web summariser, unchecked): caller
  number, programming help and messages come from the control unit [D, unverified].
- Bench [M]: no display traffic on this 410 (`PROTOCOL.md`, "Control word").
- Verdict [I]: with Feature Package 2 the display is a clock local to the set. This
  rests on silence and dates, not on a statement. The wire format has no source
  (`OPEN.md` H-8).

## 5. Not in the folder

Read online (URLs for the first five: `SOUNDS.md`, R4):

| Document | How read |
|---|---|
| Administration Manual, Feature Package 1, 999-504-135 IS | PDF, searched for sound terms only |
| Standard Features User's Guide, 999 502 136IS, June 1984 | PDF |
| User's Guide, Feature Package 1, 999-500-135IS | automated summariser only, pp. 5-8 of 18: quotes unchecked |
| Avaya article on the T/P test mode (SOLN116162) | HTML |
| Merlin Plus user card, 999-502-144 IS | PDF; cross-reference only |
| Merlin II "System Features" pp. 2-46 to 2-55 | web summariser |
| Merlin Legend manual, Table 1-1 ("analog multiline telephone protocol (40 kbps)"); IEEE paper "The MERLIN Communications System", abstract | handoff |

Not yet obtained or read (`OPEN.md` A-9):

| Document | Why it matters |
|---|---|
| Drawings FIG. 3-5 of US 4,477,697 (URLs at the end of the `.txt`) | hypothesis A-1 |
| A full read of the four summarised patents and their drawings | LED cadences, administration, frame examples |
| Installation Guide, by the main author | Standard Features personality (T23) |
| IEEE paper, full text (paywalled) | block diagrams, processor, custom ICs |
| A scan of the Feature Package 1 User's Guide (sources gave 403 / 522) | to check the summariser's quotes |
| Merlin Plus R2 User's Guide (999-500-148); Merlin II System Features read directly | display |
| Definity / System 75 documents on the TN762B hybrid line pack | same wire protocol? |
| US 4,506,346; US 4,631,364; Ser. Nos. 448,739 and 496,484; "cited by" lists of the two Judd patents | family background, later message formats |
| A teardown of a set and of the station interface (`OPEN.md` D-18) | transceiver, custom ICs, sounder |
| A statement on memory retention (not found in AM, SM, UG by a quick search) | `BENCH.md` fault F1 |

## 6. Second-hand sources (all [?])

- A correspondent of Chris's (2026-12-06): on a Model 820 with Feature Package 2, an
  analog phone on a set's adjunct adapter (switch on "voice") still has tone while
  the set is on an intercom call; "I think there's a way to set the adjunct port to
  use one of the outside lines ... I've read it's possible to use it as an analog
  modem dial-in". The adapter with Voice / Data switches is the Manual Multipurpose
  Adapter of SM, which may differ from UG's General Purpose Adapter.
- Forum pinout claims (handoff 2.6): superseded by measurement. One poster says a
  3-pair cord (no pins 1 and 8) leaves the set dead; not tested.
- Chris, 2026-12-06: before 1995 every area code had 0 or 1 as its middle digit (used
  to read the Area Code restriction rule).

## 7. Status of the frozen handoff (2026-12-07)

| Handoff item | Status | Where |
|---|---|---|
| Inference 1: 8-bit check over 16 data bits | confirmed [M]: CRC-8, polynomial 0x9B, init 0xFF, final XOR 0xFF | `PROTOCOL.md`, "Check field" |
| Inference 2: the ring word rides in some control frames | alert words exist [M]; bit-for-bit identity is a hypothesis | `OPEN.md` A-1 |
| Inference 3: addressed scheme for lamps and buttons | lamps yes [M]; buttons no: one key code held while down | `PROTOCOL.md`, "Control word", "Status word" |
| Inference 4: who makes the LED cadence | the set [M]: lamp words are static codes | `PROTOCOL.md`, "Lamp values" |
| Inference 5: the 1990 patents are Partner | not addressed | section 1 |
| Unknown: meaning of the 16 data bits | largely known [M] | `PROTOCOL.md` |
| Unknown: check algorithm; polling of an empty port | solved [M]; yes [M] | `PROTOCOL.md`, "Link layer" |
| Unknown: bit order and polarity | fixed by convention; reproduces the patent example | `PROTOCOL.md`, "Conventions" |
| Unknown: error / NAK encoding | candidate only | `OPEN.md` A-2 |
| Unknown: display text | not learnable here | section 4 |
| Unknown: set type detection | only bit 0 of the idle code differs [M] | `OPEN.md` H-11 |
| Unknown: schematic, ICs | nothing | section 5 |
| 2.1: read US 4,454,383 in full | done 2026-12-04; the summary was accurate | section 3 |
| 2.6: pinout unverified; -48 V or -24 V; second voice pair | measured: 1-2 data, 3 = -48 V, 6 ground, 4-5 conversation, 7-8 paging | `PROTOCOL.md`, "Physical layer" |
| 5: service manual read only in part | read in full by an agent; still nothing electrical | section 1 |
| 6: System 25 ATL section | read | section 2 |
| 6: IEEE paper, TN762B, other patents, figures, teardown | open | section 5 |
| 7: capture plan steps 1-8 | done | `PROTOCOL.md` |
| 7: step 9, fault injection | not done; needs a driven line | `OPEN.md` H-2, H-3 |
| 7: "ESP32 RMT or a timer path" | evaluated from documentation | `DESIGN.md` section 5 |
| 8: first tasks | done, except the IEEE paper | |

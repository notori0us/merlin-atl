# 2026-12-08a, evening: music-on-hold input, first test

Bench session with Chris. No recording ("just testing"). Append-only. Whether the 410
lost power since 2026-12-07 22:30: not asked [?].

## 2026-12-08 21:45 Hookup: laptop headphone jack to the cartridge (Chris)

Chris: a headphone-to-RCA cable in lyra's headphone jack; white (left) "set to the page
out on the merlin 410", red (right) "on MOH". Which terminals exactly and how the RCA
ends are joined to them: not stated [?]. Laptop on battery (checked, `ACAD/online` 0).
Per CIB 2871 [D]: M1/M2 = dry balanced 8-ohm input, distorts above 0.3 V peak to peak,
protected above that; T/R = 600-ohm dry balanced output. So the white lead is an output
on an output and tests nothing; Chris was told to unplug it. This confirms the cartridge
is the Music-on-Hold/Paging Type II (`BENCH.md` equipment table had it as not recorded)
[I from Chris naming both connections; the label was not read out].

## 2026-12-08 21:49 Music on hold heard by the held caller [M1, by ear]

Source: `pw-play` of a 440 Hz tone, about 1 s on / 1 s off, right channel only, left
silent, file peak -3 dBFS, sink volume 0.50 (0.40 at the first start, 21:47:23; Chris
or the desktop changed it). Level at M1/M2 estimated about 0.25 V peak to peak, not
measured [I]. Firefox also had an audio stream open on both channels [?].
Method (service manual L2441-2448): dial an outside line from one set, answer on
another, press Hold, listen on the first.
Chris, about 21:51: "i hear the tone on hold". Which sets, which line, how loud, clean or
distorted, and whether the on/off pulsing came through: not stated [?].
Not tested: the page output, background music to T/R, the Paging Signal tone, the 1/2
contacts, a held call from outside the 410.

## 2026-12-08 21:50 Tone stopped (corrects a time above)

Chris: "ok stop the tones it's fine". Player stopped, none running at 21:50:35. So his
"i hear the tone on hold" came between 21:49:08 and 21:50, not "about 21:51" as the
entry above says (that time was a guess, no clock was read).

## 2026-12-08 21:51 Cable unplugged (Chris)

Chris: "unplugged". Which end, and whether both leads are off the cartridge: not stated [?].

## 2026-12-08 21:58 Cartridge is aftermarket; Chris wants hardware design to start

Chris: "let's leave page output cos my cartridge is aftermarket". So the cartridge is
not AT&T's 151A, and CIB 2871's figures (0.3 V limit, 8-ohm input, 600-ohm T/R, the
Paging Signal tone) may not describe it; the 21:45 entry's "confirms the cartridge is
the Music-on-Hold/Paging Type II" is withdrawn. Maker and model: not stated [?]. Page
output: left alone at his wish.
Chris, same message: "can we start with hardware design or what else is needed? i want
to be able to order the MVP of what we need". A wish, not yet a decision on D-1, D-2 or
D-3: what the MVP is has not been agreed.

## 2026-12-08 21:58 Chris: drive a set from the AD3 with replays

Chris: "if we could try to drive a handset through replays and the analog discovery
that would be really cool". Reading [I]: "handset" = a voice terminal; this is the
deferred variant of `DRIVE-AD3-DRAFT.md`. Interest stated; the draft is still not
agreed and `BENCH.md` rule 2 stands until he agrees to a hookup.

## 2026-12-08 22:06 B-20: proposed hookup and steps (written for Chris's agreement; nothing done)

Chris: "ok let's do b-20, what do you need". Question to answer for the port front end:
for each audio pair, is there DC on it and from which end, and what impedance does each
end present at speech frequencies. Proposal by Claude [I throughout]:

Part 1, meter only, no new hookup. Fluke on DC volts (10 Mohm), at the tap's screw
terminals, BIS-34D on jack 10: pin 4 to 5, 4 to 6, 5 to 6, then 7 to 8, 7 to 6, 8 to 6;
each with the set idle and again with it on a call (handset up on Intercom is enough;
for 7-8 during a voice-announced intercom call to it). Then the set unplugged: ohms
4 to 5 and 7 to 8 at the set's cord plug, both lead directions, handset down and up.
Tells: DC across a pair or not; whether the 0.6 V and 0.2 V steps seen through the
scope are real against pin 6 with a 10 Mohm meter.

Part 2, scope and one resistor: the new hookup (a resistor across pins 4 and 5 is a
bridge, rule 2). Scope as for every conversation-pair recording: 1+ on pin 4, 2+ on pin
5, minus leads and ground on pin 6, `capture_audio.py --range 50`. Steady source: the
gateway's dial tone on Line A (two tones, 186 mV peak each measured before), handset
up. Three takes of about 10 s each, same call if the dial tone lasts:
  a. as it is (410 and set both on the pair);
  b. resistor R across pins 4 and 5 on the breadboard;
  c. R out, and the set's pin 4 wire lifted at the set-side breakout (set off the pair,
     data and power still through), then c2 the same with R in.
From the tone level V in each: c and c2 give the 410's source impedance,
Z410 = R (Vc - Vc2) / Vc2; a against c gives the set's load, Zset = Z410 Va / (Vc - Va);
b is a cross-check (R in parallel with both). R near the expected value reads best:
300 to 680 ohm, value read with the meter first. Only magnitudes at the two dial-tone
frequencies; no phase.
Hazard: pin 3 (-48 V) is the terminal next to pin 4. R goes into breadboard rows, not
onto screw terminals, placed with the 410 off or with one hand and no lead near row 3.
A slip of R from row 3 to row 4 puts -48 V through R on a floating winding and a scope
input (+/-50 V rated): no current path to speak of, but stop and say so.
Not covered: the set as source (microphone), the paging pair's impedance (no steady
source yet), phase. Later takes.

## 2026-12-08 22:13 B-20 part 1: DC on the audio pairs by meter (Chris)

Readings as Chris typed them, "idle / on a call" in the order of the table he was given
[I: he did not restate the columns, the set, the jack, the meter, the kind of call or
which lead was on which pin]. Asked for: BIS-34D on jack 10 through the tap, Fluke on
DC volts at the tap's screw terminals, call = handset up on Intercom.

| Pins | Idle | On a call |
|---|---|---|
| 4 to 5 | 0 | -0.004 V |
| 4 to 6 | 2.379 V | 2.922 V |
| 5 to 6 | 2.265 V | 2.828 V |
| 7 to 8 | 0 | 0 |
| 7 to 6 | 2.389 V | 2.385 V |
| 8 to 6 | 2.285 V | 2.282 V |

Reading [I]: no DC across either pair in either state (4 mV at most), so both are dry
pairs. Against pin 6 both sit near 2.3 to 2.4 V on a 10 Mohm meter, and the conversation
pair rises 0.54 to 0.56 V while the set is on a call: the step seen through the scope
(`PROTOCOL.md` 2.2) is real and not made by the scope [M1 by meter]. The paging pair
does not move on a handset call.
Not explained [?]: in all four columns the even pin reads 0.09 to 0.11 V lower against
pin 6 than the odd pin, yet the pair reads 0 across. Readings were one after the other,
not at once; a sagging level under the meter, or unequal source resistance of the two
wires, would both do it. Check asked: 4-6, 5-6, 4-6 again, and whether a reading drifts
while the probe is held.

## 2026-12-08 22:15 B-20 part 1: the check on the 0.1 V difference (Chris)

Chris, in this order: 4-6 2.388, 5-6 2.407, 4-6 2.403 (set idle [I]; whether a held
reading drifted: not stated [?]). The even pin is no longer lower: pin 5 read between
two readings of pin 4, and pin 4 itself moved 15 mV. With the 0 V across the pair this
says the two wires are at one level [I], and that the level against pin 6 moves from
reading to reading: 2.265 to 2.407 V over tonight's five idle readings of pins 4 and 5.
The 0.1 V "difference" of the entry above was that movement, not a property of a wire
[I]. What moves it: [?].

## 2026-12-08 22:18 B-20 part 1: unplugged set, resistance of the audio pairs (Chris)

As Chris typed them. Asked for: the set unplugged from everything, ohms at its cord
plug. Which set: not stated, the BIS-34D was the one on the tap [I]. Meter: not stated.

| Pins | Handset down | Handset up |
|---|---|---|
| 4 to 5 | 0.938 kohm | 0.945 kohm |
| 4 to 5, leads swapped | 0.944 kohm | 0.945 kohm |
| 7 to 8 | 221.6 kohm | 221.1 kohm |
| 7 to 8, leads swapped | 221.5 kohm | 221.1 kohm |

Reading [I]: both pairs are the same both ways (no diode in the path) and do not change
with the hook switch (the hook switch does not open or close either pair in an
unpowered set). Conversation pair: about 940 ohm at DC in the set, against 62 ohm into
the unpowered 410 (`PROTOCOL.md` 2.2). Paging pair: 221 kohm in the set, against 55 ohm
into the 410, so on that pair the set looks like a high-resistance listener and the 410
like a low-resistance source. All of this is DC on an unpowered set; what a powered set
presents at speech frequencies is part 2. [M1]

## 2026-12-08 22:19 Set confirmed; no resistor for part 2

Chris: "yes it was the 34D" (the resistance table above is the BIS-34D). And: "I have
no such resistor" (300 to 680 ohm). Part 2 not agreed and not started.

## 2026-12-08 22:22 Part 2: resistor on hand

Chris: "I have a .983 kOhm resistor" (his meter reading [I]). R = 983 ohm for part 2.

## 2026-12-08 22:24 B-20 part 2, take 1: dial tone with the set on the pair (`2026-12-08_222444`)

Chris before the take: "scope plugged in, leads on. yes pin 4 can lift". Part 2 hookup
taken as agreed by that [I: he did not say "agreed"; he asked what "lift" means].
Whether the 410 lost power since 2026-12-07: asked twice, not answered [?].
Recording: `capture_audio.py` 45 s, 50 kS/s, range 50, started 22:24:44, lost 0, corrupt 0.
Raw file read per second (Fourier amplitude at 350 and 440 Hz on each channel):
- 0 to 16 s: both channels 0 V (+0.011, -0.030). At 16.6 s they step to +2.42 V and
  -2.43 V. Cause not stated; the set had been unplugged for the ohm readings, so this is
  probably the set being plugged in again [I]. If so the bias on pins 4 and 5 comes from
  the set, as the 0 V on a jack without a set said before (`PROTOCOL.md` 2.2) [I].
- **Channel 2 reads the mirror of channel 1** (-2.43 V against +2.42 V, and its tone in
  phase with channel 1's): its two leads are the other way round, 2- on the pair and 2+
  on pin 6, or the like [I]. The pair voltage in this take is therefore ch1 + ch2, not
  ch1 - ch2; the tool's "diff" column and the .wav are wrong for this file.
- 20.9 s handset up (levels to +2.99 / -3.00 V), dial tone until 31.8 s, hang-up.
- Dial tone on the pair, seconds 22 to 30: 350 Hz 184.4 mV peak, 440 Hz 184.3 mV peak
  (ch1 93.4, ch2 91.0 mV), steady to 0.1 mV. Earlier figure: 186 mV peak per tone.
State of the tap: as it is, set on the pair, no resistor. [M1]

## 2026-12-08 22:27 Chris confirms: the step at 16.6 s of take 1 was the set being plugged in

Chris: "yes, that's correct, that was me plugging it in. and channel 1 is plugged into
wire 4, channel 2 wire 5". So on jack 10 the conversation pair reads 0 V against pin 6
with no set and +2.42 V within a second of the set being plugged in: the set supplies
that bias [M1, `2026-12-08_222444`; agrees with the DMM reading of 0 V on an empty
jack]. Which of channel 2's two leads is on wire 5: not stated; the recording says its
minus lead [I]. Leads left as they are for the takes of part 2.

## 2026-12-08 22:30 B-20 part 2, take 2: 983 ohm across pins 4 and 5 (`2026-12-08_223043`)

Before it Chris asked how safe the resistor is; answer given: harmless across the pair
(no DC, under 0.2 mA of tone), the hazard is a leg on pin 3 while placing it; power off
for each change recommended. Whether he switched off: not stated [?]. Chris: "set,
resistor is in, go". Recording 40 s, started 22:30:43, lost 0, corrupt 0; scope leads
unchanged (channel 2 mirrored, pair = ch1 + ch2). Handset up at about 3 s, down at 12 s.
Dial tone on the pair, seconds 4 to 11: 350 Hz 159.1 mV peak, 440 Hz 160.3 mV peak,
steady to under 0.1 mV. Idle levels +2.38 / -2.35 V, on the call +2.94 / -2.91 V.
Against take 1 (184.4 / 184.3 mV): ratio 0.863 and 0.870. If both ends are resistive,
the two in parallel are R (V1 / V2 - 1) = 156 ohm at 350 Hz and 147 ohm at 440 Hz [I;
rests on the dial tone having the same level on both calls, which take 5 checks].

## 2026-12-08 22:34 B-20 part 2, take 3: set off the pair, no resistor (`2026-12-08_223451`)

Chris: "set" (asked for: resistor out, wire 4 pulled on the set side, scope leads
untouched). Recording 40 s, started 22:34:51, lost 0, corrupt 0. Handset up at about
2 s, down at 11 s.
Dial tone, seconds 3 to 10: 350 Hz 233.0 mV peak, 440 Hz 230.3 mV peak, steady to 0.1 mV.
All of it is on channel 1 (wire 4); channel 2 (wire 5) carries 0.2 mV. Expected with
wire 4 open to the set [I]: wire 5 is still held by the set, wire 4 hangs on the 410's
winding and swings the whole tone. In takes 1 and 2 the two channels carried half each.
DC unchanged (+2.40 / -2.36 V idle, +2.99 / -2.95 V on the call): the set's bias reaches
wire 4 through the 410's winding [I].
With takes 1 and 2, both ends taken as resistive [I]: set on / set off = 0.791 and
0.800; the 410 then presents 198 ohm at 350 Hz and 184 ohm at 440 Hz, the set 749 and
737 ohm. Take 4 gives the 410's figure a second way.

## 2026-12-08 22:37 B-20 part 2, take 4: set off the pair, 983 ohm across (`2026-12-08_223710`)

Chris: "resistor in" (wire 4 still pulled). Recording 40 s, started 22:37:10, lost 0,
corrupt 0. Handset up at about 4 s, down at 13 s. Dial tone, seconds 5 to 12: 350 Hz
195.4 mV peak, 440 Hz 194.6 mV peak; less steady than the other takes (196.4 falling to
194.6, then 195.3) [?]. All on channel 1 again.
Worked out, both ends taken as resistive [I]:
- 410, from takes 3 and 4 alone, R (V3 / V4 - 1): 189 ohm at 350 Hz, 180 ohm at 440 Hz.
  From takes 1 to 3 it was 198 and 184: the two ways agree within 5 %.
- BIS-34D on a call, from that and take 1 / take 3: 718 ohm at 350 Hz, 723 ohm at 440 Hz.
- Cross-check: these figures predict 160.0 and 160.2 mV for take 2; measured 159.1 and 160.3.
Still rests on the dial tone being the same on every call (take 5).

## 2026-12-08 22:39 B-20 part 2, take 5: control, tap as in take 1 (`2026-12-08_223921`)

Chris: "go" (asked for: resistor out, wire 4 back). Recording 40 s, started 22:39:21,
lost 0, corrupt 0. Handset up at about 4 s, down at 15 s, up again from 17 to 20 s.
Dial tone, seconds 5 to 14: 350 Hz 186.0 mV peak, 440 Hz 185.8 mV peak; the second lift
185.8. Half on each channel again (93.4 and 92.4 mV), so wire 4 is back. Take 1 read
184.4 / 184.3: the same state 15 minutes apart differs by 0.9 %. Idle level this time
+2.31 / -2.27 V and +2.85 / -2.81 V on the call, against +2.42 and +2.99 V in take 1:
the bias wanders as the meter readings said, the tone does not follow it.
Correction to the entry of 22:37: the prediction for take 2 at 440 Hz is 160.7 mV, not 160.2.

## 2026-12-08 22:45 B-20 part 2: result

Conversation pair, pins 4-5, jack 10, BIS-34D with the handset up on Line A, gateway
dial tone as the source, R = 983 ohm (Chris's meter), levels by Fourier amplitude per
second from the raw .npz, pair voltage = ch1 + ch2 (channel 2's leads reversed).

| Take | State | 350 Hz | 440 Hz |
|---|---|---|---|
| 1 | set on the pair | 184.4 mV | 184.3 mV |
| 2 | set on, R across | 159.1 | 160.3 |
| 3 | set off (wire 4 pulled) | 233.0 | 230.3 |
| 4 | set off, R across | 195.4 | 194.6 |
| 5 | as take 1 | 186.0 | 185.8 |

- The 410's side of the pair, on an outside call: 180 to 200 ohm (189 / 180 from takes
  3 and 4; 198 / 184 from takes 1 to 3) [M1].
- The BIS-34D's side, handset up: 720 to 750 ohm (718 / 723; 749 / 737) [M1].
- Both taken as plain resistance: only magnitudes at two frequencies were measured, no
  phase, nothing above 440 Hz [I]. One set, one jack, one line, one state of the call.
- Control: takes 1 and 5 agree to 0.9 %, which moves the figures by a few percent.
- The 2.4 V on the pair comes from the set (take 1, 16.6 s) [M1].
Not measured: the set as the source (microphone), speakerphone, an intercom call, the
other set models, the paging pair, anything at 1 to 3 kHz.

## 2026-12-08 22:41 Chris: touch-tones last as long as the key is held

Chris, asked whether the 410 keeps a touch-tone going while the key is down: "the 410
does keep them the whole time" [his observation; no capture cited].

## 2026-12-08 22:44 Chris: yes to scope-driving a set; MVP = two sets with audio and SIP

Asked whether to go ahead with the scope-drive test and whether a one-port MVP without
audio is what he wants to order. Chris: "sure, can we scope drive a real set tonight?
and I want audio/sip for two line so we can drive 2 handsets".
- Driving a set: agreed in principle, which lifts his "not right now" of 2026-12-06
  (D-2). No hookup is agreed by this: each rung of `DRIVE-AD3-DRAFT.md` still gets its
  own go, and the draft's parts (two 150 ohm, 300 ohm, clamps) are not on the bench.
- MVP scope, his words: audio and SIP, two sets. Reading [I]: two station ports with
  both audio pairs, outside lines by SIP; whether "two line" also means two SIP lines:
  not asked yet [?]. This replaces Claude's one-port, no-audio proposal. Architecture
  and parts: not decided.
B-20: Chris did not take up the touch-tone takes; left as recorded.

## 2026-12-08 22:45 MVP scope clarified (Chris)

Chris: "it's to emulate 410 so like 2 merlin sets 10 and 11, with one voice line emulated
in SIP". So the MVP is an emulated 410 with two station ports (stations 10 and 11), audio
on both, and one outside line as a SIP line. His statement of scope; how it is built and
what is ordered: not decided.

## 2026-12-08 22:46 Hardware Chris has or has ordered

Chris: "I ordered 2 raspberry pi pico 2W, but I do own many raspberry pi generally" and
"I also have a korad power supply". Two Pico 2 W are ordered (first purchase under D-3;
date of order and delivery not stated). Raspberry Pi models owned: not stated [?]. Korad
model, its voltage range and whether its output floats: not stated [?].

## 2026-12-08 22:47 Driver for the loopback rung written, not run

`tools/drive_atl.py`: stream ("play") mode on W1 and W2 at 400 kS/s, idle at the
offset for 1 s before and 0.5 s after, scope records both, decoded words compared with
the script; stops at the first lost generator sample; refuses anything but
`--hookup loopback`. Checked offline only (samples, windowing, decode of 200 fillers);
the device has not been opened by it. SDK calls taken from Digilent's examples and the
SDK manual on lyra, untested in this combination [D, ?].

## 2026-12-08 22:52 Korad model; Chris asks why not a PCB now

Chris: "korad 30v 5a. oh darn. well we can use the 410's power lines." So the bench
supply stops at 30 V; for the scope-drive test the set stays powered by the 410 (the
draft's option B). And: "can't we just design a PCB for this that accepts a pico 2W?
what's stopping us?" A question; nothing decided.

## 2026-12-08 23:02 Host for the development board (Chris)

Chris: 150 ohm 1 % half-watt metal film resistors (a bag of 100) chosen for the
scope-drive test; whether ordered: not stated [?]. On the build: "this is for dev, but
I'm just thinking final product eventually"; "I have a pi 5 on hand, but we could also
drive it from this laptop". Discussed, nothing decided: a board carrying the Pico 2 W
for the wire, joined by USB to a Linux host (lyra first, the Pi 5 later) that runs the
engine and SIP; the final product's shape left open.

## 2026-12-08 23:04 First order list proposed (Claude); loopback put off

Chris: "I'll do scope loopback later, just need to order what we need". List given to
him, in two parts. Now: 150 ohm 1 % resistors (his pick), a 1 % resistor assortment,
bidirectional 6.8 V TVS diodes P6KE6.8CA (clamps for the AD3 outputs), 8-position jack
screw-terminal breakouts, a two-prong 48 V DC adapter of 0.5 to 1 A, fuses about 125 mA
with holders, 22 ohm resistors of 1 W, 74ACT125 and LM393 in DIP, 0.1 uF capacitors,
breadboard and wire, headers for the Picos. Later, after a schematic: audio interface
or codec, 600 ohm 1:1 transformers, the PCB.
Checked by web search only, from search summaries and distributor listings, no datasheet
opened [D, weak]: P6KE6.8CA stand-off 5.8 V, breakdown 6.45 to 7.14 V at 10 mA, clamp
10.5 V at about 57 A; SN74ACT125 four 3-state buffers, 4.5 to 5.5 V, TTL-compatible
inputs, 24 mA drive class (DIP package not confirmed for TI's part); candidate
transformers Triad SP-70 (600:600, 300 Hz to 100 kHz) and TY-145P (600CT:600CT, 200 Hz to
15 kHz); Behringer UMC404HD is USB class compliant on Linux but one article reports that
kernels 7.2.10 and later, 7.3 included, may fail to probe it (lyra runs 7.3.6): not
verified, so not on the first order.
The line driver these logic parts are for (four 3-state buffers per port through
resistors to make 3.05 / 1.6 V on the pair, two comparators to receive) is Claude's
sketch of tonight, not drawn, not reviewed, not built [I].

## 2026-12-08 23:13 Decided by Chris: a bench step without audio before the PCB

Laid out for him: straight to a PCB (less building; a wrong guess costs a second board,
one to two weeks) against trying line driver and power on the bench first (about 30
dollars of parts, one throwaway build, a set running on our hardware when the Picos
arrive). Claude recommended the bench step for driver and power only, audio first tried
on the PCB with adjustable parts. Chris: "bench step no audio makes sense. we can make
lights light up and stuff and it's simple right? and that will answer everything we need
for PCB..?"
Order of work as agreed: 1 scope-drive test (410 powers the set, 150 ohm in each lead);
2 one breadboard port on a Pico 2 W, 48 V from an adapter, engine on lyra: lamps, keys,
rings; 3 a two-port PCB with audio and one SIP line, designed meanwhile.
Answer given to his question: step 2 settles driver levels, timing and power for the
PCB; it does not settle audio (front end, speech-band impedance, the hands-free reply on
pins 7-8), which the PCB tries first.

## 2026-12-08 23:36 Agents started; 48 V from USB and PoE noted

Chris asked for agents to validate the bench design, select parts by value (power
supply included) and sketch the test breadboard. Started: one design agent writing
`BENCH-PORT-DRAFT.md`; a validator and a parts agent follow when it exists.
Chris asked whether 48 V can come from USB. Answer given [I, no part checked]: yes for
power (two sets peak about 6 W), but a plain boost module has the wrong polarity, since
pin 6 must be logic ground and pin 3 sit 48 V below it; an isolated 5 V to 48 V converter
or an inverting converter works. Wall adapter kept for the bench. Chris: "I like that,
cool. PoE def something to consider later": Power over Ethernet as the 48 V source of a
final product is an idea for later, not a decision.

## 2026-12-08 23:42 Bench design draft written by an agent; review and parts agents started

`BENCH-PORT-DRAFT.md` (agent, unreviewed, not agreed; datasheet figures from memory).
Review goes to `notes/2026-12-08b_bench-port-draft_review.md`, parts to
`BENCH-PORT-PARTS.md`; both running.
Voice tests on the bench ("step 2b"): after Chris chose "bench step no audio" he asked
whether test points on the PCB are better or worse than testing voice too; Claude
recommended adding a voice test with one transformer, the laptop's headphone output and
the scope as listener. Chris's next message began "ok" and asked for the agents. Reading
[I]: he accepted; not said in so many words, to be confirmed.

## 2026-12-08 23:49 Confirmed by Chris: voice tests are part of the bench step

Chris: "yes I intended to include voice tests on the bench." So the order of work is:
1 scope-drive test; 2 one breadboard port on a Pico (lamps, keys, rings); 2b voice tests
on that port (one transformer, laptop headphone output in, scope as listener); 3 the
two-port PCB. This replaces "no audio on the bench" in the entry of the decision above.

## 2026-12-08 23:57 Review and parts list back; draft being revised

Review (`notes/2026-12-08b_bench-port-draft_review.md`, agent, datasheets opened):
the electrical design recomputes to the draft's numbers; not buildable as written. One
blocker: nothing in the ladder proves which breakout terminal reaches the set's pin 3,
so a mirrored breakout or reversing cord could feed a set 48 V reversed. Ten should-fix
items (driver chip not made in DIP, laptop sleep, an earthed supply, plug-transient
currents, LED placement, ladder values, serial link, bit-15 words after one missed
reply, the short-circuit case, the voice-test hookup).
Parts (`BENCH-PORT-PARTS.md`, agent on a smaller model): one Mouser order, 176 dollars
of parts with a third of the prices estimated (vendor pages would not open); 48 V from
a Mean Well GST18U48-P1J wall adapter (class II, 0.375 A, datasheet read); no ready-made
isolated 5 V to 48 V module of enough power found; transformer Triad SP-70.
Claude's choices passed to the design agent for the revision: SN74ACT244N as the driver,
22 ohm 5 W feed resistor, a bought breakout for the port. Not Chris's decisions.

## 2026-12-09 00:00 What Chris has for the breadboard port

Chris: "I have headers not soldered but should be fine, and breadboard and jumper wire".
So pin headers (to be soldered to the Picos by him), a breadboard and jumper wire come
off the parts list.

## 2026-12-09 00:02 Draft revised after review; one order table

The design agent revised `BENCH-PORT-DRAFT.md` (554 lines): F1 became rungs 3c and 4
(the negative terminal is found at the set end of the cord on a probe breakout, first
on the 410, then on our feed; hard stop); U1 is SN74ACT244N with two buffers in parallel
per output; Ru 180 ohm, Rd 150 ohm, computed 3.06 / 1.58 V at datasheet worst case;
sleep inhibitor, raw serial with whole-word commands, one missed reply held by the
bridge (rung 12) before the engine's bit-15 words are let through (rung 12b, needs
Chris's agreement there); Rf 5 W; SP-70 figures in the voice tests. From memory and
marked so in the draft: the '244 pin numbers, and that outputs of one package may be
paralleled. Still a draft, not agreed.
`BENCH-PORT-PARTS.md` section 0 (Claude): one order table for one port after the review
and Chris's stock, about 100 to 105 dollars of parts, a third at estimated prices.
`CLAUDE.md` index row added for the three files.

## 2026-12-09 00:09 Ordering: what did not work

- Chris asked whether Firefox could be driven to build a Mouser cart. A first attempt
  from the main session was stopped by him ("when we drive browsers, we should use haiku
  or lesser models generally"). A Haiku agent then tried with a separate Firefox profile;
  Chris: "mouser didn't like that, bot check". He stopped the agent; it returned no report.
- `BENCH-PORT-MOUSER-LIST.txt` (manufacturer part number, quantity) pasted into Mouser's
  part-number import: "didn't work basically at all, almost everything missed" (Chris).
  Cause not established; Claude's guess is that the import wants Mouser's own stock
  numbers [?]. The file is kept but is not a working import.
- Given instead: 11 Mouser lines as search links (adapter, Adafruit 368, SN74ACT244N,
  LM393P, SP-70, fuse and holder, switch, P6KE6.8CA, 22 ohm 5 W, 1 kohm 2 W), and the
  generic parts (a 1 % resistor assortment, capacitors, 1N4007, LEDs, a terminal strip, a
  jack breakout, an RCA socket) from Amazon. The odd resistor values of the late
  driver-strength rung are left for later. Whether anything was ordered: not recorded.

## 2026-12-09 00:10 SN74ACT244N shown as end of life at Mouser (Chris)

Chris: "SN74ACT244N listed as EOL but it's there". Agrees with the parts agent's reading
of TI's package table (PDIP, lifecycle "Last"). Answer given: buy it for the breadboard,
with spares; the PCB must not carry this package and takes a current surface-mount
driver, to be chosen at the PCB design [I: that TI's surface-mount ACT parts stay
active was not checked].

## 2026-12-09 00:14 Synced with sagitta both ways (Chris asked)

To sagitta: this folder. Compared first by file list, size and date: sagitta had no file
that lyra lacked and none newer; the 9 files that differed held no line missing here
except three `OPEN.md` rows rewritten tonight. Committed on lyra (12d6b89, everything
uncommitted since 2026-12-07 except `faceplates/`), then 31 files and `.git` copied by
tar over ssh (lyra has no rsync) and checked by SHA-256; 653 files on both sides.
From sagitta: `merlin-emu` fast-forwarded from 92b68a7 to f55ed9c (GitHub, the commit
sagitta is on, its tree clean); the private traces in `~/.local/share/merlin-emu`
(277 files that existed only on sagitta: golden-private-score, golden-private-score-v0,
tmp-honest) copied, both folders then identical by SHA-256 (403 files).

# DRIVE-AD3-DRAFT.md: driving one set from the Analog Discovery 3

**Status: DRAFT, written by a research agent on 2026-12-07. Not reviewed. Not agreed
by Chris. Nothing may be connected, and no output enabled, on the basis of this file
until Chris has agreed (`BENCH.md` rule 2, `OPEN.md` D-2). It is input for H-6, not
H-6 itself.** Paper work only: no hardware was touched, no capture tool was run, the
AD3 was not opened, not even to read its buffer sizes.

Question (Chris): can the AD3 itself, before any custom hardware, send scripted polls
to a real set (lamps, alerts, sweeps) and record the replies? Reacting to keys in
real time is not required.

Tags as in the project: [M] measured, [M1] measured once, [I] inference, [?] unknown,
[D] documentation with its source. Sources used for [D]:

| Short name | Source |
|---|---|
| D-help | WaveForms 3.25.1 help installed on lyra, `/usr/share/digilent/waveforms/doc/start10.html` ("Getting started with the Analog Discovery 3"); same page online at https://files.digilent.com/manuals/WaveForms/3.24.3/start10.html (the online copy refused the fetch; the local file was read) |
| D-spec | "Analog Discovery 3 Specifications", Digilent, PDF dated 2023-12, read from https://assets.testequity.com/te1/Documents/pdf/digilent/Digilent_Analog-Discovery-3-Specifications_1123.pdf (Digilent's own page https://digilent.com/reference/test-and-measurement/analog-discovery-3/specifications refused the fetch) |
| D-sdk | "WaveForms SDK Reference Manual", revised 2026-03-04, installed on lyra as `/usr/share/digilent/waveforms/manual/dwfsdk.pdf` |
| D-samples | Digilent's Python examples in `/usr/share/digilent/waveforms/samples/py/` (`AnalogOut_Play.py`, `AnalogOutIn_PlayRecord.py`, `AnalogOut_Sync.py`, `AnalogOut_Pulse.py`, `dwfconstants.py`) |
| D-patent | US 4,454,383 as quoted in `PROTOCOL.md` 2.1 and 3.2 (not re-read here) |

## 1. Answer in short

- **Feasible on paper** [I]: the AD3's two waveform outputs (W1, W2) through one
  resistor each can make the three-level signal at adjustable levels, and its scope
  can record the pair at the same time with today's hookup and today's decoder.
- **The simplest power arrangement is the one Chris already named** (planning note of
  2026-12-07): the 410 keeps feeding pins 3 and 6, the data pair is cut at the
  breadboard and only its set side goes to the AD3. No purchase, same grounding as
  today's passive captures [I].
- Three things decide whether it works, and none is known: what a set accepts
  (levels, missing phase bit or scan) [?]; whether the AD3's stream mode stays
  gap-free at the needed rate from Python on lyra [?]; how the AD3's outputs behave
  when the script stops or the USB cable is pulled [?]. The first two rungs of the
  ladder (section 6) answer the AD3 questions with no set and no 48 V anywhere near.
- It changes `BENCH.md` rule 2 ("W1/W2 stay unconnected"). That is Chris's decision.

## 2. What the AD3 can do

### 2.1 Documented

| Subject | Fact | Source |
|---|---|---|
| Wavegen range | two single-ended outputs, +/-5 V, 14 bits; resolution about 0.7 mV above 1.25 V of output | D-spec, D-help |
| Wavegen output impedance | "0 ohm", "not precisely controlled"; a 33 ohm PTC sits inside the output buffer's feedback loop | D-spec footnote; D-help section 6 |
| Wavegen current | 30 mA for clean output, up to 40 mA "before hardware cutoff" | D-spec footnote 7; D-help |
| Wavegen bandwidth | with the flywires 9 MHz at -3 dB, 2.9 MHz at -0.5 dB (D-spec); "0.5 dB output bandwidth is 4 MHz" (D-help). Slew 400 V/us | D-spec, D-help |
| Wavegen when disabled or closed | "not in high impedance but close to 0 V" | D-help section 6 |
| Wavegen limits | recommended +/-5 V, 30 mA; absolute +/-10 V, 40 mA (D-help table). "Overvoltage protection: short-circuit to ground, +/-15 V" (D-spec). The two documents differ; this plan uses the lower figure | D-help, D-spec |
| Custom waveform buffer | "up to 32,768 samples per channel", depending on the device configuration chosen (D-spec); the help text says 16 Ki (D-help, garbled sentence) | D-spec, D-help |
| Custom waveform, timing | `funcCustomPattern` and `funcPlayPattern`: constant sample rate, an integer division of the system clock (100 MHz by default, adjustable 50 to 125 MHz). `funcCustom` and `funcPlay` let single samples vary by one clock period to hit an average rate | D-sdk section 6.2, `DwfParamFrequency` |
| Custom data and the buffer | samples given to `FDwfAnalogOutNodeDataSet` "will be interpolated to the device buffer size" | D-sdk |
| Run, wait, repeat | each output has a state machine: wait for a set time, run for a set time, repeat N times; the idle output can be the offset level (`DwfAnalogOutIdleOffset`) | D-sdk section 6; `AnalogOut_Pulse.py` |
| Double buffer | `funcDualCustom`: "double buffering of the waveform in the device for smooth switching" | D-sdk section 6.2 |
| Change while running | `FDwfDeviceAutoConfigureSet(3)`: "the analog-out configuration will be applied dynamically, without stopping the instrument" | D-sdk |
| Play (stream) mode | the PC prefills the device buffer and keeps sending chunks (`FDwfAnalogOutNodePlayStatus`, `FDwfAnalogOutNodePlayData`). If the PC is too slow "the device buffer gets emptied and generated samples are repeated"; lost and possibly corrupt samples are counted | D-sdk section 6.1; `AnalogOut_Play.py` |
| Two outputs in step | `FDwfAnalogOutMasterSet(channel 2, master = channel 1)`: one state machine starts both | D-sdk; `AnalogOut_Sync.py` |
| Scope together with wavegen | recording while playing, the scope triggered from the generator (`trigsrcAnalogOut1`), is a Digilent example; "arbitrary waveform generator start" is a listed trigger source | `AnalogOutIn_PlayRecord.py`; D-spec |
| Scope streaming | record mode to PC memory up to about 10 MS/s in total, depending on the PC | D-spec |
| Scope inputs | 1 Mohm and 24 pF each to ground; +/-25 V on the high range; protection +/-50 V DC | D-spec, D-help; `BENCH.md` section 5 |
| Digital pins | 3.3 V LVCMOS outputs (4 to 16 mA), inputs 5 V tolerant, protected to +/-20 V through 220 ohm PTCs, can be three-stated; pattern buffer up to 32,768 samples | D-spec, D-help section 8 |
| Supplies V+ / V- | 0.5 to 5 V and -0.5 to -5 V only | D-help, D-spec |

### 2.2 The Python interface in use here

- `tools/capture_atl.py` imports `ctypes` and loads `/usr/lib/libdwf.so` directly; no
  wrapper package. The project `.venv` has numpy and matplotlib but no `pydwf` or
  `dwfpy` [read from the files, 2026-12-07]. Every function named in 2.1 is a plain C
  call in that same library [D-sdk], so nothing has to be installed [I].
- The capture tool already uses record mode on both scope channels at 400 kS/s and
  sets `DwfParamOnClose` to 0 ("run": keep running after close) [read from the file;
  meaning per `AnalogOut_Sync.py`].

### 2.3 Not documented: inferred or unknown

| Question | State |
|---|---|
| Highest gap-free play rate for two outputs while two scope channels record | [?]. No figure in D-sdk, D-spec or D-help. 400 kS/s out and in is far below the 10 MS/s scope figure, so it is plausible [I], but it must be shown on this laptop (rung 1) |
| Size of the play buffer in the default configuration | [?] 16,384 or 32,768 samples; `FDwfAnalogOutNodeDataInfo` reports it, which needs the device open (not done) |
| What "samples are repeated" does to a frame stream | [I] the old buffer content goes out again: stale frames, and probably one frame cut where the buffer wraps. A set should drop a cut frame (bad CRC) [D-patent], and a stale word is a word it has already had. Not safe to assume; see 7 |
| Timing resolution of the wait and run times | [?]; expected to be the system clock [I] |
| Whether changing the buffer in the wait time (dynamic configure or `funcDualCustom`) is free of glitches | [?] |
| Output state after a script crash, after close, and with USB unplugged | close: [?] (depends on `DwfParamOnClose`); unpowered: [?], most likely a clamp to about 0 V through the protection parts [I] |
| Skew between W1 and W2 | [?] for the wavegen; expected a few ns [I] (the digital pins are quoted at 2 ns) |

## 3. The signal to make

### 3.1 What is on the wire today (all from `PROTOCOL.md` 2.1 and 3)

| Quantity | Value | Tag |
|---|---|---|
| Idle, both wires against pin 6, set attached | 2.35 V | [M] |
| Control unit driving, set attached | 3.05 V on one wire, 1.6 V on the other: +/-1.45 V differential around 2.33 V | [M1] |
| Set driving | 3.15 / 1.55 V: +/-1.6 V | [M1] |
| Patent | 3.1 / 1.7 V around a 2.4 V rail; receiver decides beyond +/-1.2 V, quiet within +/-0.5 V | [D-patent] |
| Bit | 25 us, NRZ, pin 1 higher = 1, most significant bit first | [M] |
| Frame | 16 data bits + CRC-8 (poly 0x9B, init 0xFF, final XOR 0xFF), 24 bits, 600 us, no start bit; idle before and after | [M] |
| Poll period | 25.00 ms | [M] |
| Reply | starts 80 to 105 us after the frame, 24 bits | [M] |
| Termination | set 299 to 307 ohm across pins 1-2 (unplugged) [M]; 300 ohm at each end [D-patent]; set pins to pin 6: 21.5 kohm, 22.5 kohm or 7.9 Mohm by model (unplugged) | [M] |
| Weakest control frames a set answered | bit cells of 0.65 to 0.79 V differential at the tap; frames starting at 0.24 and 0.44 V drew status bits 15 and 14 | [M], lower bound [M1] |
| Never tested | higher levels than the 410's, other common-mode levels, other bit rates, other poll periods, missing phase bit, missing scan | [?] |

### 3.2 Candidate circuit

    AD3 W1 ---+---[ Rs 150 ohm ]--------- pin 1 (set side only) --- AD3 scope 1+
              |
             [Z]  clamp to ground, about 6 to 7 V both ways
              |
    AD3 GND --+-------------------------- pin 6 ------------------- AD3 scope 1-, 2-
              |
             [Z]
              |
    AD3 W2 ---+---[ Rs 150 ohm ]--------- pin 2 (set side only) --- AD3 scope 2+

    the set's own 300 ohm sits across pins 1-2 inside the set

| Choice | Value | Reasoning | Tag |
|---|---|---|---|
| Rs | 150 ohm, 1 % metal film, one in each lead, at the AD3 end of the flywire so the far tip is never a bare 0 ohm output | the outputs are about 0 ohm, so the pair sees 150 + 150 = 300 ohm between pins 1 and 2: the control-unit end termination of the patent. Each resistor also limits fault current | [I] from D-spec, D-patent |
| Idle | both outputs at the same DC level, 2.35 V | the AD3 cannot release the pair (2.1), so "idle" is made as "both wires equal": differential 0, and the set can drive against our 300 ohm exactly as against the 410 | [I] |
| Driven | W1 = 2.35 + A, W2 = 2.35 - A for a 1; swapped for a 0 | open-circuit differential 2A; into the set's 300 ohm the wires get half: +/-A. A = 1.45 V copies the 410: outputs swing 0.90 to 3.80 V, inside +/-5 V; current 2.9 V / 600 ohm = 4.8 mA, far under 30 mA | [I] |
| Level control | A and the 2.35 V are numbers in software | this is what makes the AD3 useful for the tolerance questions (H-2) | [I] |
| Clamp Z | a bidirectional clamp from each W pin to AD3 ground that does not conduct at 3.8 V and holds under 10 V (for example a 6.8 V bidirectional TVS or two 5.1 V zeners back to back). **Part and ratings not checked against any datasheet** | keeps a W pin inside its +/-10 V absolute rating when the far end of Rs meets a foreign voltage; see 5 | [I], to verify |
| Scope | unchanged: 1+ on pin 1, 2+ on pin 2, minus leads and ground on pin 6, 50 V range | the scope then sees our frames as the set sees them, and the set's replies; `capture_atl.py`'s reading and `decode_atl.py` apply unchanged | [I] |

What the set's reply should look like [I]: the set drives +/-1.6 V into our 300 ohm
(5 mA into the outputs, which hold 2.35 V), as it does into the 410.

Unknowns in this circuit:

- If the powered set does not present a plain 300 ohm while receiving, the wire level
  is not A but up to 2A [?]. Rung 3 therefore starts low and steps A up while the
  scope shows the real level.
- The 410's driver is a current source clamped by diodes [D-patent]; ours is a
  voltage behind a resistor, with edges of tens of nanoseconds instead of "within one
  2.5 us sample" [M]. Whether a set minds faster edges is [?]; on a cord of a few
  feet it should not [I]. A capacitor of about 1 nF across the pair would slow them
  if wanted [I].
- When the script is not running the outputs are near 0 V (2.1): both wires are then
  pulled to about 0 V through 150 ohm, differential still zero. Wires at 0 V are
  outside anything seen in normal running (lowest idle 1.66 V); plug transients
  reached -5 V for 50 to 70 ms without harm [M1]. Probably harmless [I], not known
  [?]. Avoided by procedure: outputs idle at 2.35 V first, then the two leads are
  connected; leads off before the script ends (section 6, common rules).

Not chosen: the digital pins. They can three-state, but give only 3.3 V and 0 V (a
1.65 V common mode, fixed swing), would need a separate bias and termination
network, and the stream ("play") mode of the pattern generator is documented for the
Digital Discovery only [D-sdk section on `FDwfDigitalOutPlay*`]. Kept as a fallback.

### 3.3 Swapped leads

A frame with every bit inverted never passes the CRC: checked offline for all 65,536
words with `crc8()` of `tools/decode_atl.py`, 0 pass [computed 2026-12-07, not a
bench measurement]. So W1 and W2 swapped means the set should ignore everything [I,
from D-patent's "drops the frame if the CRC fails"]. No wrong command can result.

## 4. Powering the set

The set needs 15 to 22 mA idle and up to 70 mA (self-test) at about 47 V
(`PROTOCOL.md` 2.3) [M]. The AD3's supplies reach 5 V [D-help], so the AD3 cannot
power a set.

| | A: separate isolated 48 V supply | B: the 410 keeps feeding pins 3 and 6 |
|---|---|---|
| Hookup | supply plus to pin 6, minus through about 22 ohm and a fuse of about 100 mA to pin 3; no 410 at all | tap stays in jack 10; pins 3, 6, 4, 5, 7, 8 pass through as today; pins 1 and 2 are cut between the two breakouts; the set side goes to Rs, the 410 side is left open (or gets a 300 ohm resistor) |
| To buy | an isolated 48 V supply with a current limit; none is on the bench (`BENCH.md` section 3) | nothing |
| Feed | 22 ohm copies the 410's slope [M]; the 410's feed is not a plain resistance at low current [M1], so not identical | the real feed |
| What the 410 does | absent | polls its now empty data pins for ever with fillers, as on any jack without a set [M]; treats jack 10 as "no set" [I]. The -48 V stays on: an empty jack shows -48.2 V [M], and a set left on power with the 410 not hearing it is not a new state in kind (a set sat without power on an attached data pair for a while on 2026-12-07 and came back normally [M1]; the reverse, power without polls, has not been observed [?]) |
| Clean cut possible? | - | depends on how pins 1 and 2 cross the breadboard: only pin 3 is known to be a jumper (`notes/2026-12-07c`); rows and cords are unconfirmed (`BENCH.md` section 3) [?]. Chris has to look. Proof of a clean cut is a passive capture on the set side showing no polls at all (rung 2) |
| Grounding | AD3 ground on pin 6 = supply plus. The supply must float; a grounded supply plus a grounded laptop makes a loop | AD3 ground on pin 6 exactly as in every capture so far; laptop on battery (rule 10), no charger, no earthed USB device, no AD3 auxiliary supply [I]. Pin 6 against mains earth is still unmeasured (B-22) |
| 48 V near the leads | yes, but current-limited by us | yes, with the 410 behind it: about 23 ohm, so a short can pass about 2 A [I from M] |
| Audio | none: the pairs 4-5 and 7-8 are dead. Alerts still sound (the set's own ringer) [I] | pairs stay on the 410, silent while the 410 sees no set [I] |
| Other use | needed anyway for the fake control unit later; 24 V may be enough (System 25 feeds the same set family from -24 V [D, `DESIGN.md` 8]) [I] | none later |

Suggested [I]: B first. It adds one new thing (the AD3's outputs) instead of two.
For B, take pin 3 off the breadboard altogether: one insulated wire straight from
screw terminal 3 of one breakout to terminal 3 of the other. Then no open breadboard
row carries -48 V while leads are being moved.

With B the 410 is switched off while Chris re-cables (his habit, rule 5), so it
starts from factory defaults again; that does not matter for this work.

## 5. Fault cases

Ratings: wavegen pin absolute +/-10 V, 40 mA [D-help] (D-spec says protected to
+/-15 V and against a short to ground); scope input +/-50 V [D-help, D-spec];
digital pin +/-20 V [D-help]. All consequences below are [I]; none was tried.

| Slip | What the AD3 pin sees | Outcome | Guard |
|---|---|---|---|
| A W lead tip (after its Rs) on pin 3 | -48 V behind about 23 ohm on the far side of 150 ohm. Without a clamp the W pin is dragged toward -40 V: far beyond its rating. With the clamp the pin stays near -7 V, about 0.24 A flows, the 150 ohm resistor takes about 8 W and burns | without clamp: output stage probably destroyed. With clamp: a burnt resistor, perhaps the clamp | pin 3 off the breadboard (section 4); Rs at the AD3 end; clamp; optionally a 50 mA fast fuse in each lead (its resistance counts toward the 150 ohm); wire with the 410 off |
| A bare W pin (no Rs) on pin 3 | -48 V at 23 ohm straight into the output | output destroyed | never use a W lead without its resistor fitted |
| A scope + lead on pin 3 | -48 V: inside the +/-50 V protection, outside the +/-25 V working range | survives per the documents; reading clipped. Already rule 1 | rule 1 |
| An AD3 ground or minus lead on pin 3 while another ground is on pin 6 | a dead short of the 410's supply through the AD3's ground wiring, about 2 A | flywire or the AD3's ground path may burn; the 410's feed is stressed. This hazard exists today | rule 1; pin 3 off the breadboard |
| A W lead on pin 6 | output through 150 ohm to ground, 16 to 25 mA | harmless; the pair is unbalanced, frames fail | scope shows it |
| W1 and W2 swapped | normal levels, inverted bits | set ignores all frames (3.3) | rung 1 fixes the polarity against the decoder |
| W leads on pins 4-5 or 7-8 | 2.35 V DC and frames into a 62 or 55 ohm transformer winding [M: resistances], current limited by 2 x 150 ohm to about 8 mA | probably harmless to both; clicks in the set | check the rows before connecting |
| The 410 side of the pair not cut (both drive) | the 410's current-source driver against ours through 150 ohm: under 15 mA either way | frames collide; nothing should break | rung 2: no polls may be visible on the set side before any output is enabled |
| Only one wire cut | the pair is unbalanced, the 410's polls half visible | as above | rung 2 |
| Script stops or crashes with leads on | outputs to about 0 V or held (2.3) | wires near 0 V, no frames; set gets no polls | leads off first; behaviour measured in rung 1 |
| USB cable pulled with leads on | unpowered outputs, state [?] | wires probably clamped near 0 V | rule: W leads off before the USB cable (and so before the charger, rule 10) |
| Play underrun | stale or cut frames repeat (2.3) | old words again, at worst a cut frame; see 7 | counters checked every loop, stream stops at the first lost sample; the capture shows what really went out |
| Set plugged or unplugged while the leads are on | the -5 V / +10.8 V transients of `PROTOCOL.md` 2.1 on the W pins through 150 ohm | inside +/-10 V at the pin with the clamp; without it borderline | never plug or unplug with the W leads on |

## 6. Test ladder

Common rules for every rung: one step per "go" from Chris; laptop on battery; the
scope records the whole rung and the capture is decoded before the next rung; a
capture gets its log entry and index row as always. From rung 3 on: outputs idle at
2.35 V and checked on the scope before the W leads go on; W leads off before the
script ends. Stop always means: W leads off first, then look.

| # | Rung | Connected | Expected | Stop if |
|---|---|---|---|---|
| 0 | Offline: build the sample streams, decode them with `decode_atl.decode()` | nothing, no AD3 | every word comes back, CRC good, 25.000 ms apart. A first throwaway model did this on 2026-12-07 (80 polls, 400 kS/s, with and without a modelled reply) [computed] | any mismatch |
| 1 | Loopback on a dummy load. (a) one repeated filler by run / wait / repeat; (b) a 60 s scripted stream in play mode; (c) kill the script, close the device, pull USB, each while recording or with a meter on the load | AD3 only, on a separate piece of breadboard: W1 and W2 through their Rs to a 300 ohm resistor, scope across it. No set, no tap, no 410, no 48 V on that board | decoded words equal the script, zero lost or corrupt samples in and out, period 25.00 ms, bit time inside the decoder's 3 % check, levels +/-A at the resistor, idle 2.35 V, polarity right. (c) tells what the outputs do when things stop | anything lost; any frame not in the script; any level outside 0 to 5 V |
| 2 | The cut, passive. Tap re-cabled for option B, set powered by the 410, W leads NOT connected | scope on the set side of the cut as in a normal capture | no polls at all on the set side; the set's own idle level on pins 1 and 2 with no control unit (never measured before [?]); set dark and silent or whatever it does unpolled (H-12) | any poll visible (cut not clean); pins outside 0 to 5 V |
| 3 | First contact: the filler 0x0100 only, repeated every 25 ms, method 1(a). A stepped up from 0.4 V toward 1.45 V in a few steps, each a few seconds | W leads on pins 1 and 2 of the set side; a set whose loss would hurt least (not the BIS-34D, the only display set) | at some A the set starts answering 0x0042 (0x0043 on the BIS-34D) about 90 us after each frame; the step where it starts is the first receive-threshold reading (H-2); wire level against A tells whether the set really loads like 300 ohm. Lifting the handset should show bit 8 | wire level above 3.3 V or below 1.3 V on either pin while driving; replies with bits 15 or 14 that do not go away as A rises; any sound, smell or lamp behaviour Chris does not like; supply current (if the sense resistor is in) above the self-test figure |
| 4 | Fillers with the phase bit (0x0100 / 0x1100, 20 polls each), play mode, 30 s | as 3, A at the value that gave clean replies with margin, not above 1.45 V | steady clean replies; nothing visible on the set | as 3; any lost sample |
| 5 | One lamp word: fillers, then `8E=1` (Speakerphone lamp) or `83=1` once, fillers for 5 s, then the same address with 0 | as 4 | lamp on, stays on without being resent (or goes out: either answers part of H-12), then off | as 3 |
| 6 | The attach sequence and two passes of the real scan, replayed from a decoded capture with all lamps 0 except one | as 4 | set behaves as on the 410 at idle | as 3 |
| 7 | One alert: 0x0000, then alert 96 (short ring, 0.2 s), once. Ringer volume turned down first. Then 05 followed by 0x0000 after 0.5 s (start and stop of a steady tone) | as 4 | one short ring; a 0.5 s beep that stops | a sound that does not stop: send 0x0000; if that fails, W leads off and unplug the set |
| 8 | Scripted lamp scan: every known lamp address with value 1, one per 200 ms, then all 0; then the known values 1-6, 8, A, D, F on one lamp, 3 s each, filmed | as 4 | lamps as in `PROTOCOL.md` 4.2; value 4 with the phase bit frozen should not flash [I]: a direct test of "the set makes the rhythm from the phase bit" | as 3 |
| 9 | Unseen lamp values 7, 9, B, C, E on one lamp (7 has been on the wire for 25 to 100 ms steps only; the other four never), 3 s each, 0 between, filmed | as 4 | unknown [?]; that is the point (H-5, B-17) | as 3; a set that stops answering |
| 10 | Alert codes: first the known ones as a check against `SOUNDS.md`, then unseen types, one per take, each followed by 0x0000 after 3 s; microphone running | as 4, ringer volume low | A-1 predicts each sound; unknown codes may be silent or steady | as 7 |
| 11 | Later, each only with its own agreement: level and common-mode sweeps, bit-rate and poll-period sweeps, damaged frames (H-2, H-3); addresses never sent (11-17, 1A-7F, B0-FF: the BIS-34D's display lives somewhere there [I]) | as 4 | unknown | as 3 |

Rungs 0 and 1 use no set and no 48 V, but rung 1 still enables the outputs, so it
too waits for Chris's agreement.

## 7. Software

Nothing below exists; names are proposals.

| Piece | Does | Reuses |
|---|---|---|
| `tools/atl_frames.py` (pure Python, no hardware) | word list to sample streams. `frame_bits(word)` = 16 bits + `crc8(word)`; builders for filler, phase bit (flip every 20 polls), lamp word, alert word preceded by 0x0000, the 44-slot scan of `PROTOCOL.md` 4.1; a small script format ("at poll N send word W"); optional replay of the control column of a decoded `.txt` | `crc8()` from `tools/decode_atl.py`; the `.txt` format of `tools/README.md` section 3 |
| check mode of the same file | turns the stream for W1 and W2 into the differential the wire would see ((W1 - W2) / 2), runs `decode_atl.decode()` on it and compares word for word with the script; refuses to write the stream file otherwise. Prints min and max of each output | `decode()`, `crc_ok()`, `fmt()` from `decode_atl.py`; `tools/timeline.py` on the result to read it as lamps and alerts |
| `tools/drive_atl.py` (hardware) | loads only a stream file that passed the check; refuses any sample outside 0 to 4.5 V; sets W2's master to W1, offset 2.35 V, idle = offset; starts the scope recording as `capture_atl.py` does, then the outputs; in play mode reads the lost and corrupt counters each loop and stops on the first non-zero; writes the capture `.csv` and decoded `.txt` in the usual format plus the script it played | the `record()` loop and file writing of `tools/capture_atl.py`; `decode_atl.report()`; pattern of `AnalogOutIn_PlayRecord.py` [D-samples] |
| after the take | compare the decoded control column with the script (what really went out), then read the status column | `tools/timeline.py`, `tools/raw_window.py` for levels and weakest cells, `tools/flag_census.py` for bits 15 and 14 |

Two output methods, both needed [I]:

- **Repeated word** (rungs 1a, 3): a custom buffer holding one frame, run time 600 us,
  wait time 24.4 ms, repeat without end, idle at the offset [D-sdk for each feature;
  the combination is untested]. The device does the timing; no data flows over USB,
  so there is nothing to underrun. A 24-bit frame fills the buffer evenly (16,384
  samples = 682.67 per bit, so bit edges land within one buffer sample, about 37 ns
  [I]). Loading a new word during the wait (`funcDualCustom` or dynamic configure)
  would give scripts without streaming; whether that is glitch-free is [?], test in
  rung 1.
- **Stream** (rung 1b, 4 onward): `funcPlayPattern` at 400 kS/s = 100 MHz / 250, so
  10 samples per bit and exactly 10,000 per poll; the same rate the captures use, on
  the same clock, so generator and scope cannot drift apart [I]. 200 kS/s (5 per bit)
  is the fallback if 400 loses samples. One sample per bit would also draw correct
  edges (the output holds each sample) [I] and is the last resort.

Sample-rate note: the patent's set samples at six times the bit rate [D-patent], so
an edge placed within a fraction of a microsecond is far finer than the receiver
looks.

## 8. Open questions and risks

Biggest first.

1. **What a set tolerates is unknown** [?]: levels above the 410's, a different
   common mode, fast edges, wires held at 0 V, polls that stop. The evidence that it
   is forgiving is thin: weak frames answered [M], plug transients survived [M1]. The
   ladder limits the first contact to the 410's own levels or less.
2. **Unknown commands** [?]: values 9, B, C, E, unseen alert types and above all
   unseen addresses may do things that do not stop by themselves (a steady tone is
   known: 05 until 0x0000). Nothing suggests a command can damage a set [I], but the
   sets are forty years old and not replaceable at will. One new code per take, the
   stop word ready, the plug as last resort.
3. **-48 V beside the AD3's outputs.** A W pin is rated +/-10 V. The scope leads
   have lived next to pin 3 for two weeks, but they are rated +/-50 V. The clamp in
   3.2 is a paper design with unchecked parts.
4. **Play mode on this laptop** [?]: no documented rate, underrun repeats old
   samples. Rung 1 measures it; the fallback is the repeated-word method.
5. **Does the set need the phase bit, alternate fillers, the scan, the attach
   sequence?** [?] (H-12). The patent's set answers any valid frame [D-patent]; rungs
   3 to 6 add the pieces one at a time so the answer falls out.
6. **The cut at the breadboard** [?]: not known whether pins 1 and 2 can be separated
   without rebuilding the tap. The tap is also where frames get damaged today (B-42);
   a driven test through the same breadboard inherits that, and bits 15 / 14 in the
   replies may be the breadboard, not our signal.
7. **The 410 with a powered set it cannot hear**: expected "no set" behaviour [I],
   never observed [?].
8. **Reading results**: lamp looks and sounds still need Chris's eyes, a camera or
   the microphone; the AD3 has only two scope channels, both on the data pair.
9. This plan does not cover the reverse role (AD3 as a fake set answering the 410):
   that needs a reply 90 us after a frame the AD3 does not know in advance, which
   stream mode cannot do [I].

## 9. For the reviewer

Things found while reading that do not match, or that this draft could not settle:

- `BENCH.md` rule 1 tags the -48 V as [M1] (one reading, 2026-12-04); `PROTOCOL.md`
  2 tags it [M] with a second date, and 2.3 has further readings.
- `DESIGN.md` 8 gives the idle level with a set as 2.1-2.4 V; `PROTOCOL.md` 2.1 says
  2.35 V.
- `PROTOCOL.md` 1 says "the CRC cannot rule out the inverted reading". With the
  stated CRC an inverted frame never checks (3.3 above). The sentence may mean that
  another CRC would fit inverted bits; as written it reads as if inversion were
  invisible to the check.
- `tools/capture_atl.py` points to `NOTES.md` for the hookup; the hookup is in
  `BENCH.md` section 5.
- `BENCH.md` section 5 quotes the AD3 inputs from the help page; the help page and
  the specification sheet disagree on the wavegen's ratings (+/-10 V absolute against
  "+/-15 V protection") and bandwidth, and on buffer sizes (16 Ki against 32,768).
- Not verified here: every [?] of 2.3; the clamp parts; the fuse idea; whether the
  default device configuration gives 16,384 or 32,768 wavegen samples; Digilent's
  forum (all fetches refused), so no staff statement on play-mode rates was read.

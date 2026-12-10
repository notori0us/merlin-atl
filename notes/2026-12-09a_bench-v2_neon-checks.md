# 2026-12-09a: bench V2, outside checks by Gemini 4 Neon (High)

Session on sagitta, no bench work. Each step of `BENCH-V2.md` was sent to Gemini 4 Neon
(High) through the `agy` CLI (`--model gemini-4-neon-high --mode plan`; the CLI log names
the model for every call). The briefs were written for the purpose: no names, no host
names, no file access. Its datasheet figures are from its memory unless it says otherwise.
Below: what was done with each finding, then the replies as received.

## What was done with the findings

| Check | Finding | Done |
|---|---|---|
| 0 priorities | start first polls at the normal level; ten ports by 2.5 ms slots on two state machines; bring-up firmware before the bridge; receiver hysteresis and input range; tests for 40 Hz leak, long cable, blackout recovery, USB pull; AD3 as audio source; consider the console adapter first | adopted, except the product order (owner's call, open) |
| 0 | clamp diodes on the bench data pair | declined: rule 6 of 4.4 |
| 1 goals and ladder | go and spelled-out checks for the 48 V adapter; power-on/off transients of the set alone before the board is joined (6b); per-set loop with its own go; signature test in normal polarity only; 24 V under polling; stop rules for the margin rungs; 0.3 V as a cap on our stimulus; one hour of active traffic; inrush; driver candidate before the protocol sweep | adopted |
| 2 circuit | LED2 across the jack, not before the limiter; U3 orientation, guard diode, live tab; DC check before T1; path B can stall a constant-power set at 24 V; matching 2 Mohm on the (-) inputs; the set's 21.5 kohm is for the pair, so bias 120 kohm | adopted; path A with the Korad at 24 and 30 V |
| 3 firmware | poll loop never waits for USB; `START`, `PORTS`, `RESET`, `HANG`, `PHASE auto/0/1`, port and sequence on every line; send starts receive by a PIO flag; slot length as the period knob; blanking and edge re-alignment; frozen `RAWRX`; udev rule; radio off, PIO block 1; 400 kHz; Rust, second Pico as debug probe | adopted |
| 4 parts | SW1 under-rated at 28 V DC: two poles in series; DE pull-down and higher leg resistors for U4; mains cord for the B adapter; short tests kept short; shunt placement and inrush wording; spares | adopted; 8.2 ohm instead of 6.8 ohm as the higher limit so F1 stays |
| 4 | SP-70 pins do not fit a breadboard (from its memory) | not adopted: the datasheet read on 2026-12-08 says they fit; noted as unverified |
| 4 | THVD2410 is 250 kb/s (from its memory) | not adopted: the datasheet read today says 500 kb/s |


## Reply to check 0 priorities and plan

**Prioritised Top Concerns

1. **You have a hardware protection gap on the bench that puts the sets, Pico, Analog Discovery 3, and laptop at risk.**
   - **No clamps on the data pair** on a 5-sitting solderless breadboard relies entirely on discipline. On an 8P8C jack, **pin 2 (data) and pin 4 (audio) are physically adjacent to pin 3 (-48 V)**, and a loose pin-6 jumper forces the set's 15–70 mA return current through pins 1–2 straight into the SN74ACT244N, Pico, AD3, and laptop.
   - **The 160 mA time-lag fuse will not protect a 40-year-old set.** A 160 mA T-fuse typically holds 250–350 mA for minutes and only opens rapidly around 4–5× rated current (~650–800 mA) *(from memory, standard IEC/UL T-fuse curves)*, whereas the Mean Well GST18U48-P1J enters overload hiccup around 110–150% of 0.375 A (~0.41–0.56 A) *(from memory, GST18 datasheet)*. A 250 mA set fault can cook a phone without blowing the fuse.
   - **No rule explicitly forbids using the BIS-34D first.** Never connect your only display set until a common 10-button set has passed every electrical and protocol rung.

2. **Your bench plan is waterfall-blocked on firmware that already fails its own 10-port scaling goal.**
   - The RP2350 (Pico 2) has **12 PIO state machines** (3 PIO blocks × 4 SMs) *(from memory, RP2350 datasheet)*. Your draft uses **2 SMs per port**, which caps out at **6 ports**, not 10.
   - Worse, you identified firmware + Rust host bridge as the longest piece of work, yet placed it at **Rung 0** before ever probing a real set's electrical load or getting a single reply. You risk spending weeks writing the wrong bridge/PIO architecture before learning the physical layer's real quirks.

3. **The LM393 receiver has three concrete breadboard/electrical defects: common-mode margin, zero hysteresis, and high-impedance crosstalk.**
   - With 47k/180k dividers to 3.3 V and GND, `V(-) = 0.793 * V_line + 0.683 V`. When a set replies at `2.35 + 0.80 = 3.15 V` (or your driver hits ~3.25 V on a high USB VBUS), `V(-)` reaches **3.18–3.26 V**. An LM393's common-mode input ceiling is `Vcc - 1.5 V` at 25 °C (`Vcc - 2.0 V` over temp) *(from memory, TI LM393 datasheet)* — which at USB VBUS = 4.75 V is **3.25 V** (2.75 V over temp). You are sitting right on the cliff edge.
   - **Zero hysteresis** on a 37.3 kΩ input node (`47k || 180k`) sitting on a solderless breadboard next to 2 ns-edge ACT logic (`SN74ACT244N`) is an invitation to transition chatter and crosstalk.
   - The accidental **1.65 V idle bias** does not match the 410's **2.35 V idle**, so the common-mode jumps ~0.7 V every time you enter/exit Hi-Z unless the set holds the bias itself.

4. **The bench driver circuit is a dead end for a 10-port PCB and risks 40 Hz audio buzz.**
   - `SN74ACT244N` is TI lifecycle "Last", has no partial-power-down (`I_off`) isolation (so pulling USB while 48 V is on back-powers the 5 V rail / clamps the data pair via internal ESD diodes at ~20 mA), drives ~2 ns edges *(from memory, ACT family specs)* that will couple a **40 Hz buzz** (25.00 ms poll rate + harmonics) into the adjacent audio pairs, runs on an unregulated USB VBUS rail, and has **2.5× higher source impedance** (~157 Ω vs. 62 Ω inferred on the 410).

5. **Two key bench measurements are missing or risky as planned:**
   - **Audio complex impedance & 40 Hz data-to-audio crosstalk** are missing from the audio plan — critical for designing a 2-wire hybrid for SIP without echo/buzz — and using the laptop headphone output instead of the Analog Discovery 3's calibrated AWG/Network Analyzer is unnecessary friction.
   - **Analog Discovery 3 common-mode voltage hazard:** Do not probe across the 22 Ω resistor on the `-48 V` leg with 1× AD3 flywires; AD3 scope inputs are ±25 V usable / ±50 V absolute maximum *(from memory, Digilent AD3 reference manual)*, so `-48 V` sits right at destruction threshold.

---

**Answers to Your Questions

**1. Are the bench goals the right ones? What is missing or mis-prioritised?

Mostly right, but tilted too heavily toward **protocol exploration and premature 10-port firmware** while under-specifying **physical/audio margins needed for the two PCBs**.

- **Mis-prioritised:**
  - **Goal 6 (10-port-scalable firmware on the bench) is premature** and currently broken by the 12-SM math anyway. Decouple bench bring-up from 10-port firmware architecture; use a minimal standalone Pico firmware for hardware characterization, and validate 10-port TDM scaling cleanly once you know the physical layer.
  - **Deferring the 2-jack passive capture on the 410** is backwards. Capturing two jacks simultaneously takes 15 minutes and immediately informs your 10-port polling architecture. Do it before writing firmware.
  - **Console Adapter (1–2 ports) vs. Mini 410 (10 ports):** The Console Adapter is far simpler, gives you a usable product fast, and de-risks a real PCB spin before committing to a 10-port audio/SIP board. Treat Console Adapter inputs as P0 and 10-port scaling as P1.

- **Missing from the bench goals:**
  1. **Unpowered set pin-to-pin DC resistance survey** (5 minutes with a DMM on an unplugged set): tells you immediately whether pins 1–2, 4–5, and 7–8 are transformer-coupled or DC-coupled, and reveals the sneak path behind the `-5 V` hot-plug transient.
  2. **Cable-length margin:** Test with a realistic station run (e.g., 25–50 m of Cat5/station wire, or simulated ~3–5 nF + 10–20 Ω loop), not just a 2 m cord. This directly tests whether a 160 Ω driver or 0.86 V comparator threshold survives real wiring.
  3. **Data-to-audio crosstalk (40 Hz buzz):** Listen/measure on pins 4–5 and 7–8 while polling pins 1–2 to determine how much slew-rate limiting the data driver needs.
  4. **Complex impedance `Z(f)` (magnitude + phase, 300–3400 Hz)** on pins 4–5 (handset off-hook, speakerphone, on-hook) and **DC bias + duplex mode** on pins 7–8. A single resistive number (~730 Ω) isn't enough to balance a 2-wire hybrid.
  5. **Set-to-set variance & 24 V full-load check:** Measure both a 10-button set and (later) the BIS-34D. If testing 24 V operation, test it at **full ringer + speaker + all lamps lit**, not just idle — older sets often boot logic at 24 V but brown out or fail to ring.

---

**2. Is the port circuit sound for the bench and as the basis for a 10-port PCB? What would you change?

**For the bench:** It can work with targeted fixes, **not as drawn**.
**For a 10-port PCB:** **No — replace both the driver and receiver topology.**

**Minimum fixes if you keep the breadboard circuit for quick bring-up:**
1. **Add clamps now:** Put dual Schottky diodes (e.g., `BAT54S` or `1N5819`) from pins 1 and 2 to GND and 5 V, plus a **5.6 V Zener/TVS** across 5 V to GND (so positive surges don't lift USB VBUS). Because the ACT244 already has 150/180 Ω in series, line-side clamps keep ACT244 clamp currents near zero.
2. **Add comparator hysteresis & lower node impedance:** Scale the LM393 divider down ~3–4× (e.g., `12k` / `47k` instead of `47k` / `180k` — still limits a `-48 V` fault to ~4 mA, cuts breadboard noise pickup and RC lag by 4×), add a positive-feedback resistor (~470k–1M from pulled-up output to `+` input for ~100–150 mV hysteresis), and either attenuate slightly more (e.g., 0.5× instead of 0.79×) or swap the LM393 for a **rail-to-rail input comparator** (e.g., `TLV3202`, `TLV1702`, or `MCP6562`; check supply rating — `TLV1702` handles up to 36 V *(from memory)*).
3. **Fix the rail and idle bias:** Don't drive from raw USB VBUS if you are measuring tight level margins (Rung 8 / margin steps); power the driver from a clean local **5.0 V** bench rail or buck-boost. Once Rung 5 tells you whether the set biases pins 1–2 to 2.35 V on its own, either leave the line AC-center-tapped (`150 Ω + 150 Ω` with a `100 nF` cap to GND at the midpoint) or add a gentle 2.35 V midpoint bias so idle matches the 410 instead of drifting to 1.65 V.
4. **Slew-limit the ACT244:** Keep the optional capacitor (try `470 pF–1 nF` across the pair, or `1 nF` to GND at each driver output before the series resistors) rather than running raw 2 ns ACT edges.

**Better basis for BOTH the bench (if you haven't built it yet) and the 10-port PCB:**
- **Driver:** Use a **slew-rate-limited, ±70 V fault-protected 5 V RS-485 transceiver** as the ternary transmitter — e.g., TI **`THVD2410`** (250 kbps slew-limited -> ~0.5–1 µs edges, ±70 V DC fault tolerance on A/B, ±15 kV ESD, high-Z when unpowered, SOIC-8) *(from memory, verify datasheet)*.
  - `DE = 0` gives Hi-Z idle (0 V diff); `DE = 1, D = 1/0` gives `+` / `-` pulses with matched symmetric drive.
  - Put series resistors (`~150 Ω` per leg, or tuned once you know the set's real load) to hit 1.45 V differential, with a split `150 Ω + 150 Ω` local termination biased/bypassed at ~2.35 V. (If bench tests show the set actually needs ~62 Ω source impedance, add a lower-voltage drive rail or a 2:1 pulse transformer *if* the 24-bit line code is DC-balanced / flux-resets cleanly over 600 µs.)
- **Receiver:** Dedicated **window comparator with built-in/external hysteresis** (e.g., `TLV3202` or `TLV1702`) fed from pins 1–2 through `15k` current-limiting resistors and clamped to 0–5 V. Aim for a **`0.55–0.65 V` differential trip point with ~100 mV hysteresis** (better long-cable margin than 0.86 V while still well above noise).
- **Rail:** On the PCB, generate a regulated **5.0 V** rail (local buck from 48 V) for the transceivers — never raw USB VBUS.

---

**3. Is the power/ground scheme safe for the sets and equipment? Anything missed?

The **positive-ground topology** (`+48 V = pin 6 = logic GND`, `-48 V = pin 3`) with a floating Class II adapter is electrically sound in principle, **with five gaps to fix:**

1. **Replace reliance on the 160 mA time-lag fuse with an active ~100–120 mA current limiter.**
   - A 2-terminal **`LM317HV`** current limiter (`Vin - Vout` rated to 60 V *(from memory)*, with a `10–12 Ω` resistor for `105–125 mA` hard limit, ~3 V drop -> ~45 V at the set) or a simple 2-BJT current limiter (`MJE350` + `2N5401`) costs ~$2, eliminates 2.2 A turn-on inrush spikes, prevents Mean Well hiccup fights, and actually saves a 40-year-old set from a 200–300 mA partial fault. Keep a fast fuse upstream as backup.
2. **Place the feed LED and a shunt clamp diode correctly:**
   - Put the feed LED **on the set side of the toggle switch** (across pins 3 and 6 through a current-limiting resistor) so it indicates live voltage at the jack AND bleeds the set's bulk capacitors to 0 V after switching off.
   - Add a reverse-biased **shunt clamp diode** (`1N4007`, cathode to pin 6, anode to pin 3) across the jack side to absorb any inductive kick when the toggle switch opens (a series `1N4007` alone blocks reverse current and lets pin 3 kick!).
3. **Verify your bench PSU is truly floating before Rung 5**, and understand what **"laptop on battery"** does and doesn't protect:
   - With a truly floating Class II Mean Well adapter (and unstrapped floating bench PSU), the bench is safe *even with an earthed laptop* — in fact, running the laptop on battery leaves the entire bench floating on the GST18U48's primary-to-secondary **Y-capacitor** (~1–2 nF), which injects 60 Hz common-mode hum into your AD3 and audio tests.
   - Where "laptop on battery" *is* essential is **Rung 3c/4 (probing the real 410)**, whose earth reference is unknown.
4. **USB disconnect / Pico unpowered while 48 V is on:**
   - As you noted, pulling USB drops VBUS to 0 V while the set is still powered at 48 V, forward-biasing the SN74ACT244N output ESD diodes (`~21 mA` from a 2.35 V idle line through `150 || 180 Ω`). Moving to a fault-protected RS-485 driver (`THVD2410`, high-Z when unpowered) or adding a physical **data-pair disconnect switch** (or powering the bench 5 V rail from the same main switch as the 48 V feed) eliminates this completely.
5. **Analog Discovery 3 voltage rating & audio DC check:**
   - Never put 1× AD3 probes across the 22 Ω resistor on the `-48 V` leg (`-48 V` is right at the AD3's ±50 V abs max *(from memory)*). Use a 10× probe, a 10:1 resistive divider, or a floating DMM to measure feed current.
   - Before connecting the **Triad SP-70** transformer to pins 4–5 or 7–8, measure DC voltage across each pair and to pin 6. Small 600:600 audio transformers like the SP-70 saturate quickly with even a few mA of DC, and their ~70–100 Ω winding resistance *(from memory)* must be subtracted out when computing set impedance.

---

**4. Was dropping the scope-drive step reasonable? Is the ladder order right? What is over-cautious vs. under-covered?

- **Dropping the "410-powered + scope-driven" step was reasonable** — splitting a live 410 cord and tying the AD3 ground to an uncharacterized 410 adds real ground-loop/hot-plug risk. **However**, you threw out the baby with the bathwater by letting full firmware + Rust bridge (Rung 0) block hardware bring-up.
  - **Better middle ground:** Build a tiny, throwaway ~100-line Pico firmware (hardcoded 25 ms filler poll, prints decoded RX hex over serial, simple keypresses for lamp/ring/bad-CRC/period) to run **Rungs 1–10 and the electrical sweeps first**. Integrate the Rust engine bridge only at Rung 11–12.

- **Ordering changes:**
  1. **Before Rung 1:** (a) DMM resistance survey on an unplugged 10-button set; (b) 2-jack passive capture on the 410 (and ideally the 20–30 hot-plug captures too, so you know the hot-plug current profile early).
  2. **Defer Rung 0 (full bridge)** to right before Rung 11–12.
  3. **Move basic audio DC check and 40 Hz buzz check up to Rung 6–10** (don't wait until the last sitting to discover the data driver ruins voice quality).

- **Over-cautious / bloated rungs:**
  - **Rung 3b (swapping resistor pairs to test comparator thresholds):** Unnecessary. Sweep the comparator input with the AD3 AWG triangle wave and measure both thresholds directly in 30 seconds.
  - **Rung 8 (starting at 1.02 V with a 300/270 Ω pair before the working pair):** Counterproductive. The real 410 drives 1.45 V; once Rung 2 verifies 1.5 V into a 300 Ω dummy load on the scope, 1.5 V is completely safe for the set. Starting at 1.02 V risks sitting too close to the set's 0.65–0.79 V dropout threshold and wasting time debugging a false negative. Start at nominal (~1.45–1.5 V) and run the margin sweep afterward.
  - **Hand-swapping 5 resistor pairs for level margin** on a live breadboard next to 48 V adds wiring-error risk; use a clean variable supply rail into the driver (or a dual pot / AD3 AWG drive through a buffer) instead.
  - **17 formal go-gated rungs across 5 sittings** can easily compress to **3 focused sittings** once the bridge is decoupled and breadboard resistor-swapping is removed.

- **Under-covered risks:**
  - **Sacrificial-set-first rule** (10-button set first; BIS-34D only after everything is proven).
  - **USB-pulled / Pico-reset *while the set is powered at 48 V*** (Rung 3 only tests board-alone!).
  - **Turn-on inrush & ringer peak current waveform** (needs a safe scope capture, not just a DMM average).
  - **Set recovery after data blackout** (e.g., 48 V on, data absent for 10 s, then resumes — does it re-sync without power cycling?).
  - **Cable-length test** and **40 Hz data-to-audio buzz**.
  - **Driving A0–A8 from the AD3 AWG (into the SP-70) instead of the laptop headphone jack:** Avoids OS volume/EQ/AGC quirks and lets you use WaveForms' Network/Impedance Analyzer for swept `Z(f)` curves.

---

**5. How would you architect ten ports and the audio path?

**Ten-Port Data Architecture: Staggered TDM (2 PIO SMs total, ~8 GPIOs)
- Look at the timing budget: `600 µs TX + ~105 µs gap + ~600 µs RX ≈ 1.4–1.7 ms` per port out of `25.00 ms`.
- **Stagger the 10 ports at 2.50 ms intervals** (`t = 0.0, 2.5, 5.0, ..., 22.5 ms`). Every port still gets an exact 25.00 ms grid, with 0.8 ms guard time per slot, and **only one port is ever active at once**. (Even if the real 410 polls ports simultaneously, each station only sees its own wire pair and cannot tell.)
- **Hardware sharing:**
  - Every port has its own fault-protected RS-485 driver (`THVD2410`) and local window comparator (`TLV3202`).
  - All 10 drivers share one `D` (data) line; a 4-to-16 decoder (`74HCT154`) steers `DE` to the active port.
  - Two 16:1 digital muxes (`74HC4067` × 2, sharing the same 4 port-select pins) route the active port's `RX+` and `RX-` comparator outputs to **one RX PIO state machine**.
  - **Total MCU resource cost for all 10 ports: 2 PIO SMs (1 TX, 1 RX), 1 DMA channel, and 8 GPIOs** (4 port select, 1 global `DE`, 1 global `D`, 2 `RX`). It also eliminates simultaneous 10-port 5 V current spikes and inter-port cable crosstalk.

**MCU & Host Split
- **Console Adapter (1–2 ports):** No separate host needed. A single **RP2350 + W5500/RMII Ethernet** (or **ESP32-S3**) can run the 1–2 port station poller, the Rust engine, MQTT/Home Assistant, and single-line SIP/audio locally.
- **Mini 410 (10 ports + digital audio + SIP over Ethernet):**
  - **Real-time MCU (`RP2350` or `STM32`):** Owns the 25.00 ms TDM data polling, hardware watchdog, per-port power FETs/fault sensing, and codec I2C/SPI setup.
  - **Linux SoM (e.g., Raspberry Pi CM4/CM5 or similar Ethernet SoM):** Runs the Rust engine, SIP stack, digital audio mixer/conference bridge, and **software Line Echo Cancellation (LEC)**.
  - **MCU ↔ SoM link:** **SPI** (or binary CRC-framed UART at 1–2 Mbps), NOT USB CDC text lines. Data bandwidth is tiny (`10 ports × 40 polls/s × ~8 bytes ≈ 3.2 kB/s`).

**Audio Path Architecture
- **Conversation pair (pins 4–5, dry, 2-wire full-duplex):**
  - Because the pair is **dry**, skip high-voltage POTS SLICs. Use a small SMT **600:600 telecom transformer** (e.g., Bourns `LM-NP-1001-B1L` or similar, 1 kV+ isolation — isolates audio from any `-48 V` pin-3 fault) into a classic **2-op-amp Wheatstone-bridge 2-wire-to-4-wire hybrid** tuned to the complex impedance `Z(f)` measured on the bench.
  - **Budget for software LEC (e.g., WebRTC AEC/LEC or SpeexDSP) on the Linux SoM:** Real telephone hybrids only achieve ~15–25 dB trans-hybrid loss across different sets and cable lengths, which is enough to prevent ADC clipping but **not** enough to prevent noticeable echo over SIP latency.
  - **Codecs:** Modern **I2S/TDM linear PCM audio codecs** (16-bit, 8 kHz or 16 kHz) beat legacy single-channel µ-law telecom codecs (many of which are NRND) on cost, stock, and dynamic range.
    - *Console Adapter (1 port):* One stereo codec (e.g., `TLV320AIC3104` or `WM8960`) — Ch L for conversation pair (4–5), Ch R for paging pair (7–8).
    - *Mini 410 (10 ports):* Either **multi-channel TDM codecs** (e.g., TI `PCM3168A` or `TLV320AIC3104` × 5 on shared TDM8/TDM16 buses straight into the SoM's I2S/TDM interface).
- **Paging / speaker / hands-free pair (pins 7–8):**
  - Wait for bench results A0–A8 to confirm whether it is dry and half-duplex vs. full-duplex.
  - Electrically, use the same **transformer + op-amp interface** (or hybrid if full-duplex).
  - For Mini 410 BOM optimization, decide early whether you want **10 independent paging channels** (20 codec channels total — enables simultaneous independent announcements/intercom per station) or **1–2 shared paging/intercom codecs** switched to stations via analog muxes (cuts codec count in half, closer to how classic key systems work).

---

**6. How should hot-plug protection be designed for the PCB?

Design for **both** mechanisms: (a) pin 3 mating before pin 6 (forcing set return current through pins 1–2 at `-5 V` to `-8 V` for 50–70 ms), and (b) a **direct pin-to-pin short between pin 3 (`-48 V`) and adjacent pin 2 (data) or pin 4 (audio)** from a damaged cord or skewed plug.

1. **Per-port `-48 V` feed (Pin 3):**
   - **Per-port active current limiter / hot-swap FET (~120 mA limit)** + `22 Ω` surge resistor + MCU fault/enable control. One shorted station must never drag down the `-48 V` bus for the other 9 stations.
   - **Pin 3 to Pin 6 unidirectional TVS** (e.g., `SMAJ58A`, cathode to pin 6) + reverse clamp to absorb inductive unplug transients.
   - Solid, low-impedance **Pin 6 ground return** directly to the power ground plane (never daisy-chained through analog audio ground).

2. **Data pair (Pins 1–2) — protection OUTSIDE the local termination:**
   - Place **two 60 V telecom PTCs** (e.g., ~100 mA hold, ~10–15 Ω cold resistance, factored into your termination/series budget) — or **Bourns TBU** transient blocking units if budget allows (~$1.50–$2.50 each, trips in <1 µs) — **between the RJ45 jack and everything else** (including the 300 Ω local termination, otherwise a direct `-48 V` short across 300 Ω dissipates 7.7 W and burns the resistor).
   - Behind the PTCs, place an **asymmetric RS-485 TVS (`SM712`, `-7 V / +12 V` standoff, ~75 pF)** *(from memory, Littelfuse/Bourns SM712 datasheet)*. Why `-7 V` instead of `-0.3 V`? Because the real 410 clamped hot-plug transients around `-5 V` to `-7.7 V`; clamping at `-7 V` rides through normal hot-plug sneak currents cleanly without hard-shorting the set's internal interface, while still clamping a `-48 V` short hard enough to trip the PTC quickly.
   - Use a **±70 V fault-protected RS-485 driver (`THVD2410`)** and **`15k` (1206 pulse-rated) series resistors + `BAT54S` clamps** into the window comparator. Even before the PTC trips (or if the TVS fails open), neither the driver nor the comparator can be destroyed by `-48 V`.

3. **Audio pairs (Pins 4–5 and 7–8):**
   - **Galvanically isolated 600:600 transformers** (≥1 kV isolation) block common-mode `-48 V` faults from ever reaching the op-amps/codecs.
   - Protect the transformer primary against a *differential* `-48 V` fault (e.g., pin 4 shorted to pin 3 while pin 5 is loaded) with a **small 60 V PTC (50–100 mA)** in series with pin 4 (and pin 7) plus a **bidirectional 12–15 V TVS** across each primary winding.

4. **Confirm with the 20–30 passive 410 hot-plug captures:**
   - Measure **both voltage AND current** (e.g., via a small temporary 10 Ω sense resistor on the data wires, or by inferring from the 410's known clamping impedance) during those captures so you verify whether the sneak current is 20 mA or 150 mA and size the PTC hold/trip rating accurately.

## Reply to check 1 goals, sittings, exit criteria

**BLOCKER

1. **Rung 6: Unspecified 48 V adapter checks, missing GO gate, and earth-ground short risk.**
   Switching from a current-limited 30 V bench supply to a 48 V adapter has no **GO** gate and vague "(its checks first)". If the 48 V adapter is earth-referenced and pin 6 ties to USB/laptop/AD3 ground, generating -48 V can dead-short the adapter through earth. Also, path B's limiter (U3) was only short-tested at 30 V (~3.75 W), not 48 V (~6 W), and the stop rule (>80 mA idle) is ~4× normal idle (15–22 mA).
   *Fix:* Add a **GO** gate to rung 6. Explicitly verify open-circuit voltage, polarity, and isolation between adapter outputs and earth/USB GND (>1 MΩ, <1 V), then repeat rung 4b's short-circuit thermal check at 48 V before attaching a set. Tighten the idle stop rule to >35 mA.

2. **Rung 7: SW1 turn-on/off transients never scoped before connecting the unclamped board.**
   In S2 (rungs 5–6), pins 1–2 are checked only with a meter, which will miss 50–70 ms transients. Because the cause of the 410's -5 V (to -7.7 V / +10.8 V) hot-plug spikes is unknown and the bench data pair has no clamps, flipping SW1 in rung 7 risks hitting the transceiver with a power-sequencing transient.
   *Fix:* Add rung 6b in S2 (board disconnected): terminate pins 1–2 with a dummy 300 Ω load (and open) and capture SW1 turn-on and turn-off on the AD3 at 24 V and 48 V. Stop if either wire leaves 0–5 V.

3. **Rung 13: Re-running rungs 5–12 on other sets (including BIS-34D) after switching to path A.**
   Rung 13 switches from current-limited path B to path A with no **GO** gate, then tacks on "each other set model through rungs 5 to 12". That risks plugging the next set into path A at 48 V, omits per-set **GO** gates (violating G4), and unnecessarily repeats the unpowered-driver back-feed test (rung 11b) on the only BIS-34D.
   *Fix:* Add a **GO** gate before path A. Make per-model bring-up an explicit loop: revert to path B + 24 V, require a **GO** per set, run rungs 5–10 and 12, and skip rung 11b on the BIS-34D.

4. **Rung 4c: Reverse-polarising pins 3–6 on all four vintage sets.**
   Applying +5 V (pin 3 positive) across pins 3–6 on every set—including the BIS-34D before any set is brought up—risks reverse-biasing 1980s input electrolytic/tantalum capacitors if there is no series blocking diode. Normal polarity alone distinguishes a set's capacitive charge curve from a short or an Ethernet 3–6 transformer winding (~1–5 Ω DC).
   *Fix:* Measure normal polarity only (pin 3 negative w.r.t. pin 6), starting with the 10-button set. If you still want reverse-polarity data, test only the 10-button set and abort if voltage climbs past ~0.8 V.

---

**SHOULD FIX

5. **24 V operation (Section 7 exit criterion) is never tested under load or polling.**
   Rung 5 checks 24 V with data pins open (idle + self-test only), and rung 6 moves to 48 V before S3. A set may idle at 24 V yet fail polling, ringing, full lamps, or speakerphone—directly affecting the Console Adapter's power design.
   *Fix:* Add a 24 V polling + ring + lamps + speakerphone check in S4/S5 (at least on 10-button and BIS-34D).

6. **Rungs 14 and 16 lack stop rules and conflate variables.**
   Breadboard resistor swaps in rung 14 (including 1.86 V, above the 410's 1.45 V) can mis-drive the bus. In rung 16, lifting C1 (fast edges) into 30 m of 100 Ω Cat5e with 300 Ω termination invites reflections/overshoot; repeating rung 4 checks only pins 3–6, missing a rolled-cable swap between 1–2 and 7–8.
   *Fix:* Verify each rung 14 resistor pair and C1-lifted edges on the dummy 300 Ω load first. Split rung 16 into (a) C1 lifted on the short cord and (b) 30 m Cat5e after verifying all 8 pins' continuity/pairing, tested during ringing/speaker load (to capture pin-6 IR-drop common-mode shift). Apply rung 8's voltage stop bounds (<1.3 V / >3.5 V) to both.

7. **S6 (Audio): Stop rule (`>0.3 V peak`) will false-trip; missing DC check, earpiece level, and BIS-34D scope.**
   Standard 0 dBm telephony into 600 Ω is ~1.1 V peak; an open-circuit mic or speaker test will easily exceed 0.3 V peak. S6 also omits checking DC bias on 4–5 and 7–8 before connecting transformer `T1` (DC can saturate `T1`), omits handset earpiece level-vs-loudness on 4–5, and does not specify testing the BIS-34D (which Product 2 needs for speakerphone/hands-free).
   *Fix:* Make `0.3 V peak` the AD3 *stimulus cap* for impedance sweeps, not a stop on set output. Add a DC check (diff and to pin 6) on 4–5 and 7–8 before A0/A1, add earpiece drive level on 4–5, and run S6 on the BIS-34D.

8. **G1/G6 vs. rungs 12–13 mismatch, and missing 48 V inrush measurement.**
   G1 requires 1 hour of active lamps/keys/rings, but rung 13 says "one hour idle" (only 10 min active in rung 12). G6 claims to validate the 10-port timing design, yet nothing exercises 10-port scheduler/host load. For the 10-port Mini 410 bus, cold-start inrush on pins 3–6 at 48 V (path A) is never measured.
   *Fix:* Run scripted active traffic for the 1-hour soak with the 10-port scheduler active (9 virtual slots + 1 real) logging worst-case slot slack. Capture path-A startup inrush via a low-side shunt on pin 6.

9. **Rung 3/11b re-plug gap and S7 vs. S8 ordering.**
   Rung 3 tests USB pull on the bare board, not USB *re-plug* into a 2.35 V pre-biased bus before rung 11b does it live on a set. Also, S8 (soft driver) is labeled "optional" after S7 (bonus protocol/display hunt), even though Section 7 treats S8 as a PCB exit criterion and S7 is not in Section 7 at all.
   *Fix:* Add pre-biased USB re-plug to rung 3 and quantitative voltage bounds to rung 11b. Move S8 before S7 if it gates the PCB BOM, and defer S7 until PCB exit criteria are complete.

---

**NOTE

10. **Rung 1c wording:** State explicitly that 0.88 V / 0.78 V is *differential*, sweep both polarities around 2.35 V (live-set idle), and verify margin against the attenuated reply level measured on 30 m Cat5e in rung 16.
11. **AD3 input rating:** Never connect AD3 inputs directly to pin 3 (-48 V exceeds the AD3's ±25 V max input rating, from memory); measure supply current with the meter or a pin-6 low-side shunt.

---

**Checked and found right

- **Phase order (S0 → S1 → S2 → S3 → S4 → S5):** Software check against `atl_frames.py`, bare board on dummy 300 Ω, feed alone, then polls/engine/margins is solid.
- **Set order (10-button → BIS-10 → 34-button → BIS-34D):** Protects the sole BIS-34D well.
- **Rungs 3c + 4:** Marking negative on the real 410 with the exact cord/breakout, verifying polarity with a hard stop, and tug-testing terminals 3 and 6 is excellent practice.
- **Rungs 10–11 & A0/10b:** Explicit sound-stop procedure, blackout/host-kill recovery, characterizing `T1` alone, and benchmarking 40 Hz audio leakage against existing 410 captures are well targeted to both products.
- **Off-bench 410 session:** Capturing 20–30 hot-plugs and two jacks at once cleanly covers what a single-port bench cannot.

## Reply to check 2 circuit

**BLOCKER

1. **LED2 + 22k is on the wrong side of path A/B — breaks Rule 1 on path B and reverse-biases U3.**  
   When SW1 opens on path B (default at 48 V), the set's bulk capacitor holds terminal 3 at -48 V while LED2 + 22k pulls U3's ADJ/OUT toward 0 V (pin 6). That reverse-biases U3 (OUT above IN beyond the pass-transistor B-E breakdown, ~6–7 V, risking degradation), or leaves LED2 dark while terminal 3 is still live at -48 V.  
   **Fix:** Move LED2 + 22k across **J1 terminals 6 and 3** (anode to 6, cathode via 22k to 3). It then directly indicates live voltage at the set jack, bleeds the set's capacitor (~2 mA), and removes the reverse path on U3. Add a 1N4007 across U3 (anode to ADJ, cathode to IN) as standard reverse-protection insurance.

2. **Feed polarities unspecified and LM317HV tab is live at ~-47 V.**  
   In a positive-ground negative-leg feed, a backwards diode or regulator is a dead short. Also, a TO-220 LM317HV's metal tab is connected to **OUT** (datasheet, from memory), putting the heatsink at ~-47 V.  
   **Fix:** Document explicitly on the TB1 build sheet: **U3 IN → J1 terminal 3** (more positive), **U3 ADJ → D1/J2-minus side** (more negative), $R_s = 10\,\Omega$ OUT-to-ADJ; **D1** anode toward path A/B, cathode toward SW1/J2-minus; **D2** anode to terminal 3, cathode to terminal 6. Insulate U3's tab from the heatsink (silpad/mica + shoulder washer) or shroud the heatsink as live -48 V.

3. **Audio hookup risks exceeding AD3 input limits and saturating T1.**  
   Pins 4-5 are dry pair-to-pair, but neither 4-5 nor 7-8 have a measured DC offset to pin 6 when powered, and 7-8 are not confirmed DC-free across the pair. If a set references audio to -48 V (pin 3), AD3 Ch1+/Ch2+ will exceed their ±25 V input range (AD3 spec, from memory). Any DC across 7-8 will saturate the Triad SP-70 (0 mA DC rating, ~110–130 Ω DCR/winding, from memory) and load the set's bias.  
   **Fix:** Measure DC from pins 4, 5, 7, 8 to pin 6 and across 4-5 and 7-8 with the Fluke 117 first (on- and off-hook). If DC to pin 6 exceeds ±20 V, use 10× probes or AC-coupled/isolated probing. Put a DC-blocking cap (e.g., 10 µF non-polar) plus series resistor (22–100 Ω) in series with T1 secondary on pins 7-8. Start AD3 W1 at 0 V DC offset, ≥ 300 Hz (e.g., 1 kHz), and 100–200 mVrms so you don't blast the earpiece; ensure the fallback laptop headphone output only drives T1 primary.

---

**SHOULD FIX

4. **Path B dropout is understated, and a 125 mA limit can brownout-stall set start-up.**  
   Below 125 mA, U3 saturates into dropout (~1.6–1.8 V, LM317HV datasheet from memory) plus $I\cdot(10 + 12)\,\Omega$: path B drops ~2.0 V at 20 mA, **~3.2–3.5 V** at 70 mA, and **~4.5 V** at 125 mA (~4.0–5.3 V including D1). Charging the set's input capacitor at 125 mA won't harm the set, **but** if the set's internal DC-DC converter is constant-power and enters self-test (~3.4 W) around 20–25 V during a slow ramp, it will demand 140–170 mA and stall/hiccup in brownout.  
   **Fix:** Watch for voltage foldback on the scope; if a set stalls on path B, raise the limit to ~180–200 mA ($R_s = 6.2\text{–}6.8\,\Omega$, within LM317HV SOA at 48 V of ~0.2–0.4 A typical, from memory) or move to path A once DC sanity is confirmed at 24–30 V. Use **≥ 0.5 W** resistors for `Rs` (0.16 W at 125 mA) and the 12 Ω resistor (0.19 W), and verify the part is genuinely **LM317HV** (60 V max; plain LM317 is 40 V and will fail on a 48 V short).

5. **Receiver 2 MΩ hysteresis breaks exact gain match and sets a slightly high rising threshold.**  
   Adding 2 MΩ to (+) only reduces (+) gain from 0.5864 to 0.5750, introducing **+20 mV/V** common-mode trip drift. At 2.35 V idle, actual trip points are **0.886 V rising / 0.775 V falling** (0.111 V hysteresis), which leaves tighter margin if a set replies below ~1.2 V during low-voltage rungs.  
   **Fix:** Add a matching **2 MΩ from (-) to GND** on both comparators to restore exact gain match and zero CM drift (gives **0.831 V rising / 0.719 V falling**, 0.112 V hysteresis). If you want more low-reply margin, change the 270 kΩ legs to **330 kΩ** (0.68 V rising / 0.57 V falling).

6. **RS-485 candidate needs four hard selection constraints.**  
   **Fix:** Require: (a) **5 V** supply (3.3 V parts have $V_{OC}\approx 1.65\text{ V}$ and too little headroom) with 3.3 V-compatible `DE`/`DI`; (b) **≥ ±60 V** (better ±70 V, e.g., THVD1450/THVD1550, from memory) bus fault rating for -48 V + tolerance; (c) **1/8-UL (≥ 96 kΩ)** bus impedance, included in the Section 4.2 bias math (a 1-UL 12 kΩ part will swamp the weak 2.35 V bias); (d) if the 3-level line code returns to idle *inside* every 25 µs bit cell (RZ), verify `DE` enable/disable time $\le 0.5\text{–}1\,\mu\text{s}$ (some slew-limited parts take 2–10 µs). Note actual 5 V RS-485 $V_{OC}$ is typically ~2.2–2.5 V, close to 2.35 V; series resistors will land around ~100–130 Ω/leg.

---

**NOTE

7. **Common-mode bias math is off by 2× (benign).**  
   Because pins 1–2 are joined by 300 Ω inside the set, the measured 21.5 kΩ (pin 1 or 2 to pin 6) is the **pair's combined common-mode resistance**, while the bench loads *each* wire with 81.1 kΩ (U2a+U2b) || 150 kΩ (`Rb`) = 52.6 kΩ toward 2.13 V — i.e., **26.3 kΩ common-mode** (~8.3 µA total at 2.35 V, not 3 µA). Actual computed idle is **2.13 V** open (1.77 V on BIS without `Rb`) and **2.28 V** with a BIS set (still fine). Changing `Rb1`/`Rb2` to **120 kΩ** sets open idle to **2.36 V** (~0 µA net draw at 2.35 V).

8. **A -48 V data-wire slip destroys U1 even though U2 survives.**  
   Through 150 Ω, -48 V drives ~320 mA into U1's output clamp diodes (abs max ±50 mA, from memory). Acceptable given Rule 3/Rule 6, just don't expect the driver to survive it.

9. **Feed edge cases.**  
   On path B (125 mA limit), F1 (160 mA T) will never blow on a short (U3 thermal shutdown protects it; F1 covers a failed-short U3). On path A, Mean Well's 0.375 A hiccup may trip before F1 blows (still safe). Remember J2's outer barrel (`-P1J`, center-positive, from memory) is live at -48 V — never plug/unplug J2 energized — and verify the Korad's earth-GND post is not strapped to `+` or `-`.

---

**CHECKED AND FOUND RIGHT

- **Send levels & stiffness:** Ideal 3.13 / 1.56 V; with parallel SN74ACT244N $R_{on}$ (~5–9 Ω), **3.09 / 1.57 V** (1.52 V diff, 2.33 V mid) and **~160 Ω** differential source impedance (`343 || 300`) check out. SN74ACT244N TTL $V_{IH} = 2.0\text{ V}$ (from memory) guarantees 3.3 V pull-ups hold `/OE` high (don't substitute 74AC/74HC). C1 = 2.2 nF gives $\tau \approx 230\text{ ns}$, clean for 25 µs cells.
- **LM393 headroom, speed, and fault current:** 3.4 V wire → **2.48 V** at (-), safely below $V_{CC} - 2.0\text{ V} = 2.75\text{ V}$ over-temp at 4.75 V (datasheet, from memory). Response + 4.7 kΩ rise time is < 1 µs. Input current at -48 V is 0.7 mA, which LM393 survives (phase-inverts during fault).
- **LM317HV in negative leg & D2 polarity:** Floating two-terminal limiter orientation works cleanly in the negative leg; ~5.6 W short-circuit dissipation is within heatsinked TO-220 limits. Opening SW1 drives terminal 3 **positive** relative to terminal 6, so reverse D2 across 3–6 genuinely clamps set inductive flyback.
- **Audio transformer matching:** Triad SP-70 reflected DCR (~220 Ω) + R1 (22 Ω) ≈ 240 Ω, well matched to the 410's 190 Ω, with 1500 V isolation.

## Reply to check 3 firmware and host

**BLOCKER

1. **USB CDC blocking stalls polling and breaks the 1 s fallback vs. 100 ms watchdog**
   - In `embassy-usb` (and TinyUSB), writing to a CDC IN endpoint blocks/awaits when the host stops reading (USB pull, host suspend, closed terminal). If the polling loop awaits USB TX, a USB pull or suspend freezes polling and trips the 100 ms watchdog—resetting the Pico into silent/stopped mode before Stage B’s 1 s graceful fallback (alert-off, speaker-off, fillers) can execute.
   - **Fix:** Decouple polling from USB with a bounded non-blocking ring buffer (drop reports when full). Feed the watchdog solely from the poll/timer loop, never across USB awaits. Also specify what happens *after* Stage B’s 1 s fallback: stay on fillers indefinitely, or stop polling after sending alert-off/speaker-off?

2. **Command and report protocol gaps block Stage A bring-up and Stage B lockstep**
   - Reset starts stopped, yet there is no `START` command.
   - There is no `PORTS <mask>` enable mask: on the bench where select pins are unwired, transmitting on slots 1–9 would hit port 0 every 2.5 ms, and reporting empty slots would flood 360 `----` lines/s.
   - Stage B’s `WORD seq word` has no `seq` field specified in the report line and no `port` field (breaking the 1-to-10-port goal).
   - No `RESET`/`HANG` command exists to test the reset stop case reproducibly (Pico 2 W has no on-board reset button).
   - `PHASE on/off` is ambiguous (auto-toggle vs. forced 0/1).
   - **Fix:** Add `START` (and treat `WORD` while stopped as single-shot for safe first bring-up), `PORTS <mask>` (default port 0 only), `RESET`/`HANG`, `PHASE auto|0|1`, `port` + `seq` on both commands and reports, and explicit `MISS`/`FALLBACK`/`ECHO_ERR` report flags for the 1-hour test. Add `--no-inhibit` to `benchport` so the host-suspend rung can be tested.

---

**SHOULD FIX

3. **Software-paced slots and unsynchronised TX/RX SMs; `PERIOD us` collides with 10-slot division**
   - Pacing 2.50 ms slots from a low-priority async task adds jitter; starting TX and RX SMs separately from software skews gap measurements. Dividing `PERIOD` by 10 breaks below 17 ms (shorter than the 1.7 ms RX DMA window).
   - **Fix:** Have TX SM trigger RX SM via a PIO `IRQ` (zero skew). Pace slots from a hardware timer ISR, high-priority `InterruptExecutor`, or Core 1. Keep inter-slot spacing fixed at 2.50 ms and clamp `PERIOD` to `>= max(2000 us, active_slots * 2500 us)`.

4. **RX decoder needs turnaround blanking, edge re-sync, and a `RAWRX` snapshot buffer**
   - Releasing the TX driver onto a weakly biased bus can glitch the comparators before the reply starts (80–105 us). Sampling a 1980s set’s 24-bit NRZ reply at fixed 8-sample intervals without transition re-sync risks bit slip by bit 24 at ~2% clock error. Printing `RAWRX` from the live DMA buffer races with the next poll’s DMA.
   - **Fix:** Blank ~30–40 us after TX ends before searching for the reply edge; re-sync bit phase on transitions in the CPU decoder; freeze/double-buffer the 136-byte capture on `RAWRX`.

5. **Linux USB CDC-ACM pitfalls during the 1-hour lockstep run**
   - `ModemManager` probes newly plugged `/dev/ttyACM*` ports with AT commands; default `termios` mangles `\r`/`\n`; exact 64-byte USB bulk transfers require a Zero-Length Packet (ZLP); desktop Linux USB autosuspend or scheduler spikes can exceed ~15–22 ms slack across 144,000 polls.
   - **Fix:** Open `ttyACM` raw (`cfmakeraw`), add a udev rule to ignore the Pico in `ModemManager` and disable USB autosuspend, ensure ZLP handling in CDC TX, and run `benchport` at elevated priority while treating rare host misses as counted `MISS` events.

6. **CYW43439 Wi-Fi and onboard LED interference on Pico 2 W**
   - *(From memory of Pico 2 W hardware)*: CYW43439 uses a PIO SM + DMA, owns the onboard LED, and draws sharp ~150–300 mA TX bursts. Enabling it just for a blinky LED pulls in the radio stack and supply noise; in Stage C, sharing one executor with `embassy-net` will jitter polling.
   - **Fix:** Leave `cyw43` uninitialised (`WL_ON` low) in Stages A and B (use an RP2350 GPIO for any LED). Place Merlin TX/RX on **PIO1** from day one *(RP2350 has 3 PIO blocks, from memory)* so PIO0 remains free for `cyw43`, and isolate polling on Core 1 or a high-priority `InterruptExecutor`.

---

**NOTE

7. **Pinout and reset-state details:** *(From memory of RP2350 datasheet)* GPIOs reset isolated/input with pull-down enabled—ensure your bench driver-enable has a matching external pull resistor so watchdog resets never jam the bus. PIO `IN PINS, 2` requires the two comparator inputs on adjacent GPIOs.
8. **320 kHz sampling clock:** At 150 MHz sysclk *(RP2350 default, from memory)*, 320 kHz is 468.75 cycles—exact in PIO’s 16.8 fractional divider *(from memory)* with negligible 6.7 ns jitter. Using 400 kHz (375 cycles exact, 10 samples/cell, 170 bytes) eliminates fractional jitter altogether.
9. **Fastest route to Stage A (`embassy-rp` vs. C SDK / MicroPython):** Stay in **Rust `embassy-rp`**. RP2350 PIO, DMA, `embassy-usb`, and watchdog support are mature enough for Stage A, avoiding throwaway C/MicroPython code (MicroPython GC pauses conflict with 25 ms lockstep and 100 ms WDT) and reusing your `no_std` engine directly. Start from an `embassy/examples/rp2350` template, omit `cyw43`, and flash your **second Pico 2 W** with `debugprobe` for `probe-rs` + `defmt`—instant flashing (no BOOTSEL dance) and debug logs off the CDC channel.

---

**Checked and found right

- **PIO + DMA sizing:** 1 TX SM + 1 RX SM works cleanly (assuming idle is between frames via OE side-set; if mid-frame idle exists, shift 2 bits/cell). 320 kHz × 1.7 ms × 2 bits = 544 samples = 34 `u32` words (136 bytes)—trivial in RP2350’s 520 KB SRAM *(from memory)* and microseconds to decode at 150 MHz.
- **Slot & capture budget:** 600 us TX + 170 us max gap + 600 us RX = 1.37 ms fits comfortably in the 1.7 ms DMA window and 2.50 ms slot.
- **USB throughput & nominal latency:** 40–400 lines/s (~2–20 KB/s) is negligible for Full-Speed USB CDC; normal 1–3 ms Linux CDC round-trips fit well inside ~22 ms per-port slack.
- **Overall structure:** Unified 1-to-10-port slotting, self-echo verification on every poll, and deferring Wi-Fi to Stage C are sound.

## Reply to check 4 shopping list and revised circuit

**BLOCKER

1. **SW1 underrated for 48 V DC.** C&K 7101SYZQE is rated 28 V DC (from memory). Breaking 48 V DC—especially under a 125–375 mA fault—is outside spec and risks contact arcing/welding.
   - *Fix:* Use a switch explicitly rated $\ge 50\text{–}60\text{ V DC}$ (or wire both poles of a DPDT toggle in series to double the contact gap).

---

**SHOULD FIX

2. **U4 (SN65HVD1785P) missing DE pull-down and optimistic leg-resistor range.** Unlike U1’s active-low OE#, U4’s `DE` is active-high; leaving it without an external pull-down risks driving the bus during Rung 20’s reset/unplug tests. Also, extrapolating $V_{OC}\approx 3.5\text{ V}$ linearly from heavy-load RS-485 specs (54/100 Ω) likely underestimates unloaded drive at ~10 mA (a 5 V CMOS RS-485 driver is typically ~4.2–4.6 V lightly loaded, from memory), pushing the needed leg resistor toward **110–150 Ω** rather than 75–100 Ω.
   - *Fix:* Add a 4.7 kΩ or 10 kΩ pull-down from `DE` to GND (reusing U1’s pull-up) and tie `RE#` high. Keep 110/130/150 Ω (already on the list for Rung 14) handy for trimming, or add 120 Ω.

3. **Missing AC cord for GST18B48-P1J.** From memory, Mean Well’s `GST18B48-P1J` is indeed Class II with a 2-pin IEC320-C8 inlet (no earth), and B-series bricks ship *without* the mains cord.
   - *Fix:* Add a 2-prong IEC C7 (figure-8) cord if choosing the `B` version—or check US stock on Class II alternatives `GST25U48-P1J` (wall-plug, 0.52 A) or `GSM18U48/B48-P1J` (medical Class II, lower leakage, from memory).

4. **U3 overheating in Rung 6 short test, and F1 vs. 6.8 Ω mismatch.** At a 48 V dead short, U3 dissipates ~5.6 W (~8 W if $R_s = 6.8\ \Omega$). With a 21 K/W heatsink + insulator pad + TO-220 $R_{jc}$ (~4–5 K/W from memory; ~28 K/W total), U3 hits thermal shutdown in seconds and the heatsink exceeds 120 °C. Separately, $R_s = 6.8\ \Omega$ (~185 mA) exceeds F1’s 160 mA nominal rating (an IEC time-lag fuse holds 1.5× for ~1 h, from memory, but running above $I_n$ is poor margin).
   - *Fix:* Keep Rung 6’s 48 V short test to a few seconds (or use a ~10 K/W heatsink). If you ever fit 6.8 Ω, bump F1 to 200–250 mA T.

5. **Triad SP-70 breadboard footprint.** From memory, Triad SP-series PCB transformers use non-0.1" pin pitch (commonly 0.15" between adjacent pins) and will not drop cleanly into a standard breadboard.
   - *Fix:* Verify pin pitch from the datasheet; plan soldered jumper wires or a small perfboard, and leave center-tap pins unconnected.

6. **Rung 13 shunt placement and inrush threshold.** If board GND connects to J2+ while AD3/Pico connects to pin 6, the 1 Ω shunt gets bypassed. Also, switching 48 V through 22 Ω into a discharged set input capacitor can briefly spike to 1–2 A on a healthy set, tripping a blanket ">120 mA" stop.
   - *Fix:* Put the 1 Ω resistor strictly between J2+ and the J1-pin-6/board-GND star node. Distinguish sub-10 ms capacitive inrush from sustained >120 mA (Rung 4c will preview capacitance).

---

**NOTE

7. **Isolation check #4 & Class II Y-capacitor.** Ohming an unplugged adapter to a battery laptop tests two unconnected objects; instead verify laptop USB shell to mains earth is open. Class II adapters have a primary-to-secondary Y-cap (~1–2 nF) that reads open on ohms yet couples ~60 VAC at <100 µA—safe for hardware, but a potential source of 60 Hz hum in S6.
8. **Path B drop slightly understated.** D1 (~0.7 V) + LM317HV dropout (~1.5–2.2 V from memory) + $R_s$ + 12 Ω + F1 cold resistance (~3–4 Ω for Littelfuse 218 160 mA from memory) totals ~2.7–3.2 V at 20 mA and ~4.2–4.8 V at 70 mA (still within Rung 6’s 43–46 V idle window).
9. **Bench/list odds and ends.**
   - Zero spares on many 0.25 W resistor values (180 Ω, 22 kΩ, 4.7 kΩ, 68/150/270 kΩ, 1 MΩ, etc.); buy 10-packs at Digi-Key/Mouser.
   - `BK/HTB-22M-R` is panel-mount with exposed -48 V lugs; heat-shrink the lugs or buy an enclosed inline holder.
   - Do not use the 1 kΩ 2 W load at 48 V (2.3 W); fine at 24–30 V.
   - In S6 impedance sweeps, use a ~600–1000 Ω reference resistor (1 kΩ or four 150 Ωs already on hand) instead of 22 Ω for accuracy near 200–730 Ω.
   - Verify `THVD2410` rate: 250 kbps from memory (not 500 kbps), still ample for 40 kbps.

---

**Checked and found right

- **Earlier circuit fixes applied accurately:** Feed current direction, D1 reverse-polarity orientation, D2 inductive-kick freewheeling orientation, LED2 placement and 22 kΩ dissipation (~0.10 W in 0.25 W), U3 IN/OUT/ADJ and guard-diode polarity, LM317HV 60 V $V_{I-O}$ rating (from memory), and Path A/B assignment are all correct.
- **Receiver and bias math:** Nodal analysis confirms 0.83 V rising / 0.72 V falling (0.68 / 0.57 V with 330 kΩ), matched common-mode gain, max `(-)` pin ~2.43 V at a 3.4 V wire (safely under LM393’s $V_{cc}-1.5\text{ V}$ limit), ~80 kΩ load toward 0.56 V per wire, and ~2.34 V idle with 120 kΩ bias.
- **SN65HVD1785P suitability:** 250 kbps slew-limited edges (0.4–2.6 µs vs. 25 µs cells), 3.3 V-compatible thresholds ($V_{IH}\ge 2.0\text{ V}$, from memory), ~1–3 µs disable time vs. 80–105 µs reply gap, 1/8-unit-load bus impedance ($\ge 96\ \text{k}\Omega$), and ±70 V unpowered tolerance fit well; keeping `RE#` high and decoding three-level with LM393 is right.
- **Remaining ratings and cabling:** U1/Ru/Rd/Rt/Rung 14 math and 0.25 W ratings, Rf (5 W), $R_s$/12 Ω (1 W), 50 V bipolar caps, and T568A/B Cat5e pairing (exact match to Merlin’s 1-2, 3-6, 4-5, 7-8 pairs) all check out.

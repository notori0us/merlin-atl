#!/usr/bin/env python3
"""Synthesise the sounds of the Merlin 410 and its sets from the measured model.

Written for OPEN.md A-6 (with A-7, B-33). The model, its evidence and its limits are in
notes/analysis-2026-12-07/A-6_sound-synthesis.md; tools/sound_analysis.py measures the
recordings and compares them with what this file renders. Reads nothing from captures/
and writes only where you tell it to (never into captures/). Needs numpy:

    .venv/bin/python tools/synth_sounds.py describe CODE            decode an alert code, no audio
    .venv/bin/python tools/synth_sounds.py alert CODE -o FILE.wav   one alert word, 0x00..0xFF
            [--repeat N] [--steady S] [--timbre square|beep-take2] [--quiet-db DB]
    .venv/bin/python tools/synth_sounds.py tone NAME -o FILE.wav    dial | ringback | busy | error | beep
            [--seconds S]
    .venv/bin/python tools/synth_sounds.py dtmf DIGITS -o FILE.wav  0-9 * # (A-D: untested column)
            [--line A|B|C|D|nominal] [--on MS] [--off MS]
    .venv/bin/python tools/synth_sounds.py examples DIR             the example set (DIR must not be captures/)

What is modelled (tags as in CLAUDE.md; details and fit errors in the report):

Set ringer (alert words).
  Tones [M]: M 757.58 Hz, H 1077.6 Hz, L 538.8 Hz. As half-periods on a 4 us grid [I]:
  165, 116 and 232 ticks of 250 kHz (660, 464, 928 us).
  Warble [M]: the tone is switched fully on and off, half and half, not frequency
  shifted. One on+off period is 38 cycles of M (50.160 ms, 19.936 Hz), 54 cycles of H or
  27 cycles of L (50.112 ms, 19.955 Hz); every period starts the tone at the same phase.
  Frame [M for the recorded codes, I as a rule]: 12 periods of prefix, then three slots
  of 4 periods. Envelope, volume, prefix, suffix and modulation bits are read as the
  ring data word of US 4,477,697 (OPEN.md A-1) [I].
  Waveform: a band-limited square wave. THE REAL SOUNDER'S TIMBRE IS NOT REPRODUCED:
  the microphone recordings give the harmonics only through the room. --timbre
  beep-take2 shapes the spectrum to one recording of the steady beep (one microphone
  position, not the sounder's own response).

Control-unit tones on the audio pair [M]: 355.13, 434.05, 488.30, 651.07 Hz = 3906.25 Hz
  (x 1.000047) divided by 11, 9, 8, 6 [I]; square wave through a first-order low-pass
  at 1.84 kHz (fits harmonics 3, 5, 7 to 0.24 dB rms); cadences in units of 0.26298 s.

DTMF [M]: rows = clock / 115, 104, 94, 85; columns = clock / 66, 60, 54; the clock is
  80 kHz nominal and differs per line circuit (line C +0.255 %). Sine waves.
"""
import math
import os
import sys
import wave

import numpy as np

RATE = 48000

# ---------------------------------------------------------------- set ringer model
TICK = 4e-6                                  # [I] 250 kHz time base
HALF_TICKS = {"M": 165, "H": 116, "L": 232}  # [M] as frequencies, [I] as integers
GATE_HALFCYCLES = {"M": 38, "H": 54, "L": 27}  # tone half-cycles per on (or off) half
SPECIAL_TONE = "M"       # [?] the patent's "special" pitch is unknown; M is a placeholder
PREFIX_PERIODS = 12      # 12 warble periods of M = 601.9 ms
SLOT_PERIODS = 4         # 4 warble periods = 200.4 ms (L, H) or 200.6 ms (M)
BEEP_SECONDS = 0.587     # [M] unmodulated SHORT beep 0E / 0A (0.584-0.590 s, ten beeps)
QUIET_DB = -10.0         # [M] quiet forms are 9-13 dB down; one figure used here

RECORDED = {  # codes with a microphone recording (SOUNDS.md R1)
    0x8F, 0x2F, 0x8B, 0x97, 0x37, 0x93, 0x83, 0xA3, 0xC3, 0xE3, 0x03, 0x23, 0x43, 0x63,
    0x96, 0x92, 0x0E, 0x0A, 0x05, 0x01,
}

# one microphone position (take 2, beep 0E, mean of three beeps): level of harmonics
# 1, 3, 5, 7, 9 of 757.6 Hz in dB re the fundamental. Room and position are in it.
BEEP_TAKE2 = [(757.6, 0.0), (2272.7, -15.0), (3787.9, -28.7), (5303.0, -22.3), (6818.2, -35.0)]


def tone_hz(t):
    return 1.0 / (2 * HALF_TICKS[t] * TICK)


def period_s(t):
    """One warble period (on half + off half) of tone t."""
    return 2 * GATE_HALFCYCLES[t] * HALF_TICKS[t] * TICK


def decode(code):
    """Alert code -> dict(envelope, quiet, segments, notes). A segment is
    (tone or None, seconds, modulated). STEADY has one open-ended segment."""
    m = [(code >> i) & 1 for i in range(8)]
    env = ("OFF", "STEADY", "SHORT", "LONG")[m[0] | (m[1] << 1)]
    quiet = not m[2]
    d = m[3] | (m[4] << 1)                      # 0 none, 1 = D1, 2 = D2, 3 = D3
    notes = []
    pm = period_s("M")
    segs = []

    def prefix(tone, mod):
        per = period_s(tone) if tone else pm
        if d == 0:
            return [(None, PREFIX_PERIODS * pm, False)]
        if d == 1:
            return [(tone, PREFIX_PERIODS * per, mod)]
        if d == 2:
            return [(tone, 4 * per, mod), (None, PREFIX_PERIODS * pm - 4 * per, False)]
        return [(tone, 2 * per, mod), (None, 2 * per, False), (tone, 2 * per, mod),
                (None, PREFIX_PERIODS * pm - 6 * per, False)]

    if env == "OFF":
        notes.append("stop word: silence")
    elif env == "LONG":
        segs += prefix("M", True)
        if (m[5], m[6], m[7]) == (0, 0, 1):
            slots = "MMM"
        else:
            slots = "".join("H" if b else "L" for b in (m[5], m[6], m[7]))
        for s in slots:
            segs.append((s, SLOT_PERIODS * period_s(s), True))
        notes.append("LONG: prefix D%d, suffix %s" % (d, " ".join(slots)))
    else:
        sel = (m[5], m[6])
        tone = {(0, 0): "M", (0, 1): "L", (1, 0): "S", (1, 1): "H"}[sel]
        if tone == "S":
            notes.append("'special' pitch of the patent is unknown [?]: rendered as %s" % SPECIAL_TONE)
            tone = SPECIAL_TONE
        mod = bool(m[7])
        if env == "STEADY":
            segs.append((tone, None, mod))
            notes.append("STEADY: tone %s%s until the stop word" % (tone, ", warbled" if mod else ""))
        else:
            segs += prefix(tone, mod)
            if d == 1 and not mod:
                segs = [(tone, BEEP_SECONDS, False)]
            while segs and segs[-1][0] is None:
                segs.pop()
            notes.append("SHORT: prefix D%d only, tone %s%s" % (d, tone, ", warbled" if mod else ", steady"))
            if d == 0:
                notes.append("SHORT with no prefix: nothing to play under the model")
            if sel != (0, 0):
                notes.append("tone choice in SHORT taken from the patent's STEADY table: extra assumption")
    status = "matched to a recording" if code in RECORDED else "prediction"
    if env == "OFF":
        status = "stop word"
    return dict(code=code, envelope=env, quiet=quiet, segments=segs, notes=notes, status=status)


def describe(code):
    d = decode(code)
    out = ["alert 0x%02X: %s, %s volume, %s" % (code, d["envelope"], "lower" if d["quiet"] else "full", d["status"])]
    t = 0.0
    for tone, dur, mod in d["segments"]:
        if dur is None:
            out.append("  %7.1f ms  %s %.2f Hz%s until stopped" % (t * 1e3, tone, tone_hz(tone), " warbled" if mod else ""))
            break
        if tone is None:
            out.append("  %7.1f ms  silence %.1f ms" % (t * 1e3, dur * 1e3))
        else:
            out.append("  %7.1f ms  %s %.2f Hz for %.1f ms%s" % (
                t * 1e3, tone, tone_hz(tone), dur * 1e3,
                " warbled %.3f Hz (on %.2f ms, off %.2f ms)" % (1 / period_s(tone), period_s(tone) * 500, period_s(tone) * 500) if mod else " steady"))
        t += dur
    out += ["  note: " + n for n in d["notes"]]
    return "\n".join(out)


def _harmonic_gain(f, table):
    if table is None:
        return 1.0
    fs = [math.log(x[0]) for x in table]
    lf = math.log(f)
    db = float(np.interp(lf, fs, [x[1] for x in table]))
    return 10 ** (db / 20)


def square(f, n, rate=RATE, table=None, duty_phase=0.0):
    """n samples of a band-limited square wave (odd harmonics 1/k), starting on a rising edge."""
    t = np.arange(n) / rate + duty_phase
    y = np.zeros(n)
    k = 1
    while k * f < 0.45 * rate:
        g = _harmonic_gain(k * f, table) if table is not None else 1.0
        y += g * np.sin(2 * np.pi * k * f * t) / k
        k += 2
    return y * (4 / np.pi)


def ring_segment(tone, dur, mod, rate=RATE, table=None):
    n = int(round(dur * rate))
    if tone is None:
        return np.zeros(n)
    f = tone_hz(tone)
    if not mod:
        return square(f, n, rate, table)
    per = period_s(tone)
    y = np.zeros(n)
    k = 0
    while True:                      # every period restarts the tone: exactly periodic
        a = int(math.ceil(k * per * rate - 1e-9))
        if a >= n:
            break
        b = min(n, int(math.ceil((k * per + per / 2) * rate - 1e-9)))
        y[a:b] = square(f, b - a, rate, table, duty_phase=a / rate - k * per)
        k += 1
    return y


def render_alert(code, steady_seconds=1.0, timbre="square", quiet_db=QUIET_DB, rate=RATE, level=0.5):
    d = decode(code)
    table = BEEP_TAKE2 if timbre == "beep-take2" else None
    parts = []
    for tone, dur, mod in d["segments"]:
        parts.append(ring_segment(tone, steady_seconds if dur is None else dur, mod, rate, table))
    y = np.concatenate(parts) if parts else np.zeros(int(0.1 * rate))
    g = level * (10 ** (quiet_db / 20) if d["quiet"] else 1.0)
    return y * g / (4 / np.pi * 1.1)


# ---------------------------------------------------------------- control-unit tones
CU_CLOCK = 3906.25 * 1.000047            # [M] as the four frequencies, [I] as one clock
CU_DIV = {"dial": 11, "ringback": 9, "busy": 8, "beep": 6}
CU_MV = {"dial": 91.5, "ringback": 93.0, "busy": 95.0, "beep": 67.4, "error434": 93.5, "error651": 92.0}
CU_LOWPASS_HZ = 1840.0                   # [M] first-order fit to harmonics 3, 5, 7
CADENCE_UNIT = 0.26298                   # [M] s; ringback period = 16 units = 4.2077 s
BEEP_LEN = 0.320                         # [M] 0.317-0.323 s
VOLT_FULL_SCALE = 0.25                   # 250 mV on the pair = digital full scale


def cu_wave(div, n, mv, rate=RATE):
    """Square wave of CU_CLOCK / div through a first-order low-pass; mv = fundamental peak."""
    f = CU_CLOCK / div
    t = np.arange(n) / rate
    y = np.zeros(n)
    h1 = 1 / math.sqrt(1 + (f / CU_LOWPASS_HZ) ** 2)
    k = 1
    while k * f < 0.45 * rate:
        r = k * f / CU_LOWPASS_HZ
        y += np.sin(2 * np.pi * k * f * t - math.atan(r)) / (k * math.sqrt(1 + r * r))
        k += 2
    return y / h1 * (mv / 1000.0) / VOLT_FULL_SCALE


def render_tone(name, seconds=None, rate=RATE):
    u = CADENCE_UNIT
    if name == "dial":
        return cu_wave(11, int((seconds or 3.0) * rate), CU_MV["dial"], rate)
    if name == "beep":
        return cu_wave(6, int(BEEP_LEN * rate), CU_MV["beep"], rate)
    total = seconds or {"ringback": 3 * 16 * u, "busy": 8 * u * 2, "error": 12 * u}[name]
    n = int(total * rate)
    y = np.zeros(n)
    if name == "ringback":
        src = [cu_wave(9, n, CU_MV["ringback"], rate)]
    elif name == "busy":
        src = [cu_wave(8, n, CU_MV["busy"], rate)]
    elif name == "error":
        src = [cu_wave(9, n, CU_MV["error434"], rate), cu_wave(6, n, CU_MV["error651"], rate)]
    else:
        raise ValueError("unknown tone: %r" % name)
    k = 0
    while True:
        a = int(round(k * u * rate))
        if a >= n:
            break
        b = min(n, int(round((k + 1) * u * rate)))
        if name == "ringback" and k % 16 < 4:
            y[a:b] = src[0][a:b]
        elif name == "busy" and k % 4 < 2:
            y[a:b] = src[0][a:b]
        elif name == "error":
            y[a:b] = src[k % 2][a:b]
        k += 1
    return y


# ---------------------------------------------------------------- DTMF
DTMF_CLOCK = 80000.0                                        # [I] nominal
DTMF_LINE = {"nominal": 0.0, "A": -0.0009, "B": -0.0006, "C": 0.00255, "D": 0.00006}   # [M]
DTMF_ROW_DIV = [115, 104, 94, 85]                           # [M] ratios exact to 1e-5
DTMF_COL_DIV = [66, 60, 54, 49]                             # 49 (1633 Hz column) not observed [?]
DTMF_ROW_MV = [37.2, 39.4, 41.0, 42.9]                      # [M] line C, pins 4-5
DTMF_COL_MV = [53.0, 55.8, 56.0, 56.0]
DTMF_KEYS = ["123A", "456B", "789C", "*0#D"]


def dtmf_freqs(key, line="C"):
    for r, row in enumerate(DTMF_KEYS):
        c = row.find(key)
        if c >= 0:
            clk = DTMF_CLOCK * (1 + DTMF_LINE[line])
            return clk / DTMF_ROW_DIV[r], clk / DTMF_COL_DIV[c], DTMF_ROW_MV[r], DTMF_COL_MV[c]
    raise ValueError("not a DTMF key: %r" % key)


def render_dtmf(digits, line="C", on_ms=65, off_ms=40, rate=RATE):
    parts = []
    for k in digits:
        fl, fh, ml, mh = dtmf_freqs(k, line)
        t = np.arange(int(on_ms / 1000 * rate)) / rate
        y = (ml * np.sin(2 * np.pi * fl * t) + mh * np.sin(2 * np.pi * fh * t)) / 1000 / VOLT_FULL_SCALE
        parts += [y, np.zeros(int(off_ms / 1000 * rate))]
    return np.concatenate(parts)


# ---------------------------------------------------------------- output
def write_wav(path, y, rate=RATE):
    full = os.path.abspath(path)
    if os.sep + "captures" + os.sep in full + os.sep:
        sys.exit("refusing to write into captures/: synthesised sound is not evidence")
    y = np.clip(np.asarray(y), -1.0, 1.0)
    pad = np.zeros(int(0.05 * rate))        # 50 ms of silence before and after
    data = (np.concatenate([pad, y, pad]) * 32767).astype("<i2")
    with wave.open(full, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())


def examples(outdir):
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for code in sorted(RECORDED) + [0xD6, 0xBE, 0x1F, 0x0D, 0x85]:
        d = decode(code)
        name = "alert_%02X_%s.wav" % (code, "matched" if code in RECORDED else "PREDICTION")
        write_wav(os.path.join(outdir, name), render_alert(code))
        rows.append((name, d))
    write_wav(os.path.join(outdir, "alert_8F_matched_timbre-beep-take2.wav"), render_alert(0x8F, timbre="beep-take2"))
    y = np.concatenate([np.concatenate([render_alert(0x8F), np.zeros(int((5.125 - 24 * period_s("M")) * RATE))]) for _ in range(3)])
    write_wav(os.path.join(outdir, "alert_8F_matched_three-rings-5.125s.wav"), y)
    for t in ("dial", "ringback", "busy", "error", "beep"):
        write_wav(os.path.join(outdir, "tone_%s_matched.wav" % t), render_tone(t))
    write_wav(os.path.join(outdir, "dtmf_123456789star0hash_lineC_matched.wav"), render_dtmf("123456789*0#", "C", 200, 100))
    write_wav(os.path.join(outdir, "dtmf_5_lineA_matched.wav"), render_dtmf("5", "A", 500, 0))
    write_wav(os.path.join(outdir, "dtmf_stored-number-timing_1234567_lineC.wav"), render_dtmf("1234567", "C", 65, 40))
    for name, d in rows:
        print(name, "|", d["status"], "|", "; ".join(d["notes"]))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[1], argv[2:]

    def opt(name, default=None, conv=str):
        if name in args:
            i = args.index(name)
            v = conv(args[i + 1])
            del args[i:i + 2]
            return v
        return default

    out = opt("-o")
    if cmd == "describe":
        print(describe(int(args[0], 16)))
    elif cmd == "alert":
        rep, steady = opt("--repeat", 1, int), opt("--steady", 1.0, float)
        timbre, qdb = opt("--timbre", "square"), opt("--quiet-db", QUIET_DB, float)
        code = int(args[0], 16)
        print(describe(code))
        y = render_alert(code, steady, timbre, qdb)
        if rep > 1:
            gap = np.zeros(max(0, int(5.125 * RATE) - len(y)))
            y = np.concatenate([np.concatenate([y, gap])] * rep)
        write_wav(out or "alert_%02X.wav" % code, y)
    elif cmd == "tone":
        secs = opt("--seconds", None, float)
        write_wav(out or "tone_%s.wav" % args[0], render_tone(args[0], secs))
    elif cmd == "dtmf":
        line, on, off = opt("--line", "C"), opt("--on", 65, float), opt("--off", 40, float)
        for k in args[0]:
            print(k, "%.2f + %.2f Hz" % dtmf_freqs(k, line)[:2])
        write_wav(out or "dtmf.wav", render_dtmf(args[0], line, on, off))
    elif cmd == "examples":
        examples(args[0])
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

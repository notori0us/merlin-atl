#!/usr/bin/env python3
"""Measure the recorded sounds and compare them with tools/synth_sounds.py.

Written for OPEN.md A-6 / A-7 / B-33; the report that uses it is
notes/analysis-2026-12-07/A-6_sound-synthesis.md. Reads captures/ (microphone .wav,
audio-pair .npz) and writes nothing. Needs numpy; run from the project folder:

    .venv/bin/python tools/sound_analysis.py warble     warble period and carrier of every M, H, L segment
    .venv/bin/python tools/sound_analysis.py lines      20 Hz line pattern of the warble against on/off keying
    .venv/bin/python tools/sound_analysis.py beeps      steady beeps: frequency, harmonics, length
    .venv/bin/python tools/sound_analysis.py bursts     burst timing of the close BIS-10 recordings
    .venv/bin/python tools/sound_analysis.py cu         control-unit tones on the audio pair, divider fit
    .venv/bin/python tools/sound_analysis.py dtmf       DTMF per key, divider fit, per line
    .venv/bin/python tools/sound_analysis.py validate   every recorded alert code against its synthesis,
                                                        and the control (does it tell codes apart)
    .venv/bin/python tools/sound_analysis.py selftest   the estimators on synthesised sound (method check)
    .venv/bin/python tools/sound_analysis.py flips      inverted warble periods in the close BIS-10 file

Where the alert words are in each microphone file: the table TAKES below = data-pair
time of the word (tools/alert_grid.py --alerts on the paired .txt) + the clock offset
of captures/INDEX.md. Offsets are good to about 0.05 s, so sounds are aligned on their
own onset, not on the word.

Methods in one line each.
  warble period   fold the segment at trial periods (16x oversampled), take the period
                  with most power in the folded average; quality = that power / total.
  carrier         autocorrelation peaks at lags 1..12 carrier periods of the signal
                  ABOVE 1.5 kHz (harmonics; the fundamental band is pulled by the room:
                  on the steady beep, whose frequency is known, the fundamental band reads
                  -0.6 % and the harmonic band +0.01 %).
  slots           strongest of three bands per 50 ms (L 480-620, M 690-830, H 1020-1160).
  signature       per 50 ms frame the share of the three bands (or "quiet"), 24 frames from
                  the onset, plus warbled / steady from the sidebands of the strongest line.
  selftest        the same estimators on synthesised warbles, clean and through a crude
                  artificial reverberation: shows what the room can do to a carrier reading.
"""
import glob
import os
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import synth_sounds as syn  # noqa: E402

CAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "captures", "")

# take: microphone file id, clock offset (INDEX.md), [(data time of the word, code)]
TAKES = {
    "2": ("2026-12-06_224021", 2.87, [(10.261, "0E"), (15.386, "0E"), (20.511, "0E"), (25.635, "83"), (30.760, "83"),
                                      (43.159, "8F"), (48.284, "8F"), (54.459, "97"), (59.584, "97"), (64.708, "97")]),
    "3": ("2026-12-06_224934", 2.917, [(5.956, "05"), (13.931, "8F"), (30.305, "8B"), (103.351, "92")]),
    "4": ("2026-12-06_225745", 2.90, [(6.772, "8F"), (73.394, "96")]),
    "5": ("2026-12-06_230207", 2.958, [(2.095, "83"), (7.220, "A3"), (12.345, "C3"), (17.495, "E3"), (22.669, "03"),
                                       (27.819, "23"), (32.944, "43"), (38.069, "63"), (43.193, "83")]),
    "6": ("2026-12-06_230454", 3.00, [(6.150, "8F"), (18.424, "0A"), (32.849, "83"), (59.548, "8F"), (65.697, "97"),
                                      (70.822, "97"), (76.972, "93"), (86.196, "97")]),
    "7": ("2026-12-06_230946", 2.85, [(8.984, "05"), (14.059, "01")]),
    "9b": ("2026-12-06_233356", 4.40, [(2.774, "23"), (7.898, "23"), (22.298, "2F"), (27.398, "2F"), (32.522, "2F")]),
    "10b": ("2026-12-06_234457", 2.81, [(14.143, "37"), (19.267, "37"), (24.442, "37")]),
}
# take 5: only the second sending of each code is used (the first follows a key click);
# take 6: the last 97 has a noise in it; take 10b: line 12 rings nearby in ring 4.
STEADY_LEN = {"05": 0.93, "01": 1.07}      # held by hand: length is whatever the key was


# ------------------------------------------------------------------ helpers
def mic(idpat):
    f = glob.glob(CAP + idpat + "*mic-laptop*.wav")
    assert len(f) == 1, (idpat, f)
    with wave.open(f[0]) as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768, w.getframerate()


def pair(idpat):
    f = glob.glob(CAP + idpat + "*.npz")
    assert len(f) == 1, (idpat, f)
    d = np.load(f[0])
    x = d["ch1"].astype(float) - d["ch2"].astype(float)
    return x - x.mean(), float(d["rate"])


def bandpass(x, fs, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / fs)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def rms_env(x, fs, win):
    n = max(1, int(win * fs))
    return np.sqrt(np.convolve(x * x, np.ones(n) / n, "same"))


def upsample(s, up):
    n = len(s)
    S = np.fft.rfft(s)
    Su = np.zeros(n * up // 2 + 1, complex)
    Su[: len(S)] = S
    return np.fft.irfft(Su, n * up) * up


def fold(su, fu, P):
    L = int(P * fu)
    K = int(len(su) / (P * fu))
    idx = (np.arange(K)[:, None] * P * fu + np.arange(L)[None, :]).round().astype(int)
    return su[idx].mean(0), K


def fold_period(s, fs, P0=50.13e-3, span=120e-6, step=1e-6, up=16):
    """Period that maximises the power of the folded average; (P, quality, periods)."""
    su = upsample(s, up)
    fu = fs * up
    Ps = np.arange(P0 - span, P0 + span, step)
    pw = np.array([np.dot(*(fold(su, fu, P)[0],) * 2) for P in Ps])
    i = int(np.argmax(pw))
    d = 0.0
    if 0 < i < len(Ps) - 1:
        a, b, c = pw[i - 1: i + 2]
        d = 0.5 * (a - c) / (a - 2 * b + c)
    L = int(Ps[i] * fu)
    K = int(len(su) / (Ps[i] * fu))
    return Ps[i] + d * step, pw[i] * K / np.dot(su[: K * L], su[: K * L]), K


def carrier(s, fs, f0, nmax=12, up=16):
    """Carrier from autocorrelation peaks at lags 1..nmax periods (s already band-limited)."""
    su = upsample(s, up)
    fu = fs * up
    lagv = []
    for n in range(1, nmax + 1):
        c = int(round(n / f0 * fu))
        w = int(0.12 / f0 * fu)
        lags = np.arange(c - w, c + w + 1)
        r = np.array([np.dot(su[:-L], su[L:]) for L in lags])
        i = int(np.argmax(r))
        d = 0.0
        if 0 < i < len(r) - 1:
            a, b, cc = r[i - 1: i + 2]
            d = 0.5 * (a - cc) / (a - 2 * b + cc)
        lagv.append((lags[i] + d) / fu)
    return 1 / np.polyfit(np.arange(1, nmax + 1), lagv, 1)[0]


def peak_line(seg, fs, lo, hi, pad=16):
    w = np.hanning(len(seg))
    n = 1 << int(np.ceil(np.log2(len(seg) * pad)))
    S = np.abs(np.fft.rfft((seg - seg.mean()) * w, n)) * 2 / w.sum()
    f = np.fft.rfftfreq(n, 1 / fs)
    m = np.where((f > lo) & (f < hi))[0]
    i = m[np.argmax(S[m])]
    a, b, c = np.log(S[i - 1: i + 2])
    d = 0.5 * (a - c) / (a - 2 * b + c)
    return f[i] + d * (f[1] - f[0]), S[i]


def runs(mask, bridge=0, minlen=1):
    out = []
    s = None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            out.append([s, i])
            s = None
    if s is not None:
        out.append([s, len(mask)])
    merged = []
    for a, b in out:
        if merged and a - merged[-1][1] <= bridge:
            merged[-1][1] = b
        else:
            merged.append([a, b])
    return [(a, b) for a, b in merged if b - a >= minlen]


def word_segment(take, code, k, pre=0.15, post=1.75):
    """Microphone samples around the k-th word `code` of a take, and where the sound starts in them."""
    mid, off, evs = TAKES[take]
    x, fs = mic(mid)
    td = [e[0] for e in evs if e[1] == code][k]
    a = int((td + off - pre) * fs)
    seg = x[a: a + int((pre + post) * fs)]
    return seg, fs


def onset(seg, fs, lo=300, hi=9000):
    e = rms_env(bandpass(seg, fs, lo, hi), fs, 0.020)        # 20 ms: a key click does not count
    thr = 0.3 * np.percentile(e, 98)
    return max(0, int(np.argmax(e > thr)) - int(0.006 * fs))


def half_length(seg, fs):
    """Length of the loudest event between its first and last crossing of half its plateau (4 ms rms)."""
    e = rms_env(bandpass(seg, fs, 300, 9000), fs, 0.004)[:: int(0.001 * fs)]
    ev = runs(e > 0.2 * e.max(), bridge=45, minlen=50)
    a, b = max(ev, key=lambda r: r[1] - r[0])
    q = e[a:b]
    on = np.where(q > 0.5 * np.percentile(q, 75))[0]
    return (on[-1] - on[0]) / 1000


def bursts(seg, fs, win=0.030, lo=300, hi=9000):
    """Half-height bursts of the 30 ms rms (the 25 ms warble gaps are bridged): [(start s, length s)]."""
    e = rms_env(bandpass(seg, fs, lo, hi), fs, win)
    step = int(0.001 * fs)
    es = e[::step]
    thr = 0.5 * np.percentile(es[es > 0.25 * es.max()], 50)
    return [(a * 0.001, (b - a) * 0.001) for a, b in runs(es > thr, bridge=12, minlen=60)]


BANDS = {"L": (480, 620), "M": (690, 830), "H": (1020, 1160)}


def band_frames(seg, fs, n=24, frame=0.05):
    """Per 50 ms frame from sample 0: share of each band (L, M, H) in the frame, zeros if the
    frame is quiet (under 12 % of the median loud frame); array (n, 3) and the slot letters.
    Shares, not levels: the room changes the level of each pitch."""
    out = np.zeros((n, 3))
    for j, b in enumerate("LMH"):
        y = bandpass(seg, fs, *BANDS[b])
        for i in range(n):
            q = y[int(i * frame * fs): int((i + 1) * frame * fs)]
            out[i, j] = np.sqrt(np.mean(q * q)) if len(q) else 0.0
    tot = out.max(1)
    ref = np.median(tot[tot > 0.3 * tot.max()])
    letters = ""
    for i in range(n):
        if tot[i] < 0.12 * ref:
            out[i] = 0
            letters += "-"
        else:
            letters += "LMH"[int(np.argmax(out[i]))]
            out[i] = out[i] ** 2 / np.sum(out[i] ** 2)
    return out, letters


def sideband_share(seg, fs):
    """Warbled or steady: share of the power within 70 Hz of the strongest line (450-1200 Hz)
    that is NOT within 8 Hz of it, over the longest loud stretch. Steady tone: about 0."""
    e = rms_env(bandpass(seg, fs, 300, 9000), fs, 0.030)[:: int(0.001 * fs)]
    on = runs(e > 0.25 * e.max(), bridge=40, minlen=150)
    if not on:
        return 0.0
    a, b = max(on, key=lambda r: r[1] - r[0])
    q = seg[int((a + 20) * 0.001 * fs): int((b - 20) * 0.001 * fs)]
    w = np.hanning(len(q))
    S = np.abs(np.fft.rfft(q * w, 1 << 18)) ** 2
    f = np.fft.rfftfreq(1 << 18, 1 / fs)
    m = np.where((f > 450) & (f < 1200))[0]
    f0 = f[m[np.argmax(S[m])]]
    near = S[(abs(f - f0) < 8)].sum()
    wide = S[(abs(f - f0) < 70)].sum()
    return float(1 - near / wide)


def signature(seg, fs):
    fr, letters = band_frames(seg, fs)
    sb = sideband_share(seg[: int(1.25 * fs)], fs)
    return (fr, 1.0 if sb > 0.15 else 0.0, sb), letters


def sig_distance(a, b):
    """Share of the 24 frames that differ (0..1), plus 1 if one is warbled and the other steady."""
    return float(np.mean(np.abs(a[0] - b[0]).sum(1) / 2)) + abs(a[1] - b[1])


# ------------------------------------------------------------------ set ringer
WARBLE = {  # tone: [(take, code, k, from s after the word, to s)]
    "M": [("2", "8F", 0, .10, 1.15), ("2", "8F", 1, .10, 1.15), ("3", "8F", 0, .15, 1.2), ("4", "8F", 0, .10, 1.15),
          ("6", "8F", 0, .10, 1.15), ("6", "8F", 1, .10, 1.15), ("9b", "2F", 0, .10, .58), ("9b", "2F", 1, .10, .58),
          ("5", "83", 0, .70, 1.15), ("5", "83", 1, .70, 1.15)],
    "H": [("5", "E3", 0, .68, 1.17), ("9b", "23", 0, .68, .83), ("9b", "23", 1, .68, .83), ("9b", "2F", 0, .66, .81),
          ("9b", "2F", 1, .66, .81), ("9b", "2F", 2, .66, .81), ("10b", "37", 0, .68, .82), ("10b", "37", 1, .70, .85),
          ("10b", "37", 2, .69, .84)],
    "L": [("5", "03", 0, .66, 1.15), ("9b", "23", 1, .90, 1.20), ("9b", "2F", 0, .87, 1.17), ("9b", "2F", 1, .87, 1.17),
          ("9b", "2F", 2, .87, 1.17), ("10b", "37", 0, .88, 1.18), ("10b", "37", 1, .90, 1.20), ("10b", "37", 2, .89, 1.19)],
}


def take_slice(take, code, k, a, b, lo, hi):
    mid, off, evs = TAKES[take]
    x, fs = mic(mid)
    td = [e[0] for e in evs if e[1] == code][k] + off
    s = bandpass(x[int((td + a - 0.1) * fs): int((td + b + 0.1) * fs)], fs, lo, hi)
    return s[int(0.1 * fs): -int(0.1 * fs)], fs


def cmd_warble():
    print("tone take code #   period ms  (Hz)     quality periods | carrier Hz, band >1.5 kHz | band <2 kHz (room-biased)")
    for tone in "MHL":
        Ps, fh, fl = [], [], []
        for take, code, k, a, b in WARBLE[tone]:
            s, fs = take_slice(take, code, k, a, b, 300, 9000)
            P, q, K = fold_period(s, fs)
            f0 = syn.tone_hz(tone)
            c_hi = carrier(take_slice(take, code, k, a, b, 1500, 9000)[0], fs, f0)
            c_lo = carrier(take_slice(take, code, k, a, b, 250, 2000)[0], fs, f0)
            ok = q > 0.9
            if ok:
                Ps.append(P)
                fh.append(c_hi)
                fl.append(c_lo)
            print("%-4s %-4s %s  %d   %8.4f  %7.4f  %5.3f   %2d    | %8.2f                  | %8.2f%s" % (
                tone, take, code, k, P * 1e3, 1 / P, q, K, c_hi, c_lo, "" if ok else "   (left out: quality)"))
        Pm = syn.period_s(tone)
        print("  %s: period %.4f ms sd %.4f (n=%d); model %.4f ms (%+.0f ppm).  carrier >1.5 kHz: %.2f Hz sd %.2f; "
              "model %.2f Hz (%+.2f %%).  <2 kHz: %.2f sd %.2f" % (
                  tone, np.mean(Ps) * 1e3, np.std(Ps) * 1e3, len(Ps), Pm * 1e3, (np.mean(Ps) / Pm - 1) * 1e6,
                  np.mean(fh), np.std(fh), syn.tone_hz(tone), (np.mean(fh) / syn.tone_hz(tone) - 1) * 100,
                  np.mean(fl), np.std(fl)))
        print("     carrier cycles per period: %.3f" % (np.mean(Ps) * np.mean(fh)))
    print("\nclose recording, BIS-10 (2026-12-06_222723, eight outside rings):")
    x, fs = mic("2026-12-06_222723")
    for t0 in (3.25, 8.31, 13.47, 18.59):
        s = bandpass(x[int((t0) * fs): int((t0 + 1.35) * fs)], fs, 300, 9000)[int(0.1 * fs): int(1.15 * fs)]
        P, q, K = fold_period(s, fs)
        print("  ring at %.2f s: period %.4f ms, quality %.3f" % (t0, P * 1e3, q))


def cmd_lines():
    """Line pattern around the carrier, rms over recordings, against 100 % on/off keying at 50 %."""
    for tone in "MHL":
        P = {"M": 50.158e-3, "H": 50.1105e-3, "L": 50.1105e-3}[tone]
        k0 = int(round(syn.tone_hz(tone) * P))
        ks = np.arange(k0 - 7, k0 + 8)
        rows = []
        for take, code, k, a, b in WARBLE[tone]:
            s, fs = take_slice(take, code, k, a, b, 250, 9000)
            p, K = fold(upsample(s, 16), fs * 16, P)
            c = np.abs(np.fft.rfft(p))[ks]
            rows.append(c * c / np.sum(c * c))
        m = np.sqrt(np.mean(rows, 0))
        d = k0 - ks                                    # model: carrier exactly on line k0
        mod = np.where(d == 0, 0.5, np.where(d % 2 == 0, 1e-3, 1 / (np.pi * np.maximum(1, abs(d)))))
        print("%s  line number (x %.3f Hz): " % (tone, 1 / P) + " ".join("%4d" % k for k in ks))
        print("   measured, rms of %2d, dB:    " % len(rows) + " ".join("%4.0f" % (20 * np.log10(v / m.max())) for v in m))
        print("   on/off keying, 50 %, dB:     " + " ".join("%4.0f" % max(-60, 20 * np.log10(v / mod.max())) for v in mod))
    print("\nBIS-10 close recording (222723), first ring, M:")
    x, fs = mic("2026-12-06_222723")
    s = bandpass(x[int(3.25 * fs): int(4.6 * fs)], fs, 250, 9000)[int(0.1 * fs): int(1.15 * fs)]
    p, K = fold(upsample(s, 16), fs * 16, 50.154e-3)
    c = np.abs(np.fft.rfft(p))[31:46]
    print("   measured dB:                " + " ".join("%4.0f" % (20 * np.log10(v / c.max())) for v in c))
    e = rms_env(np.r_[p, p, p], fs * 16, 0.002)[len(p): 2 * len(p)]
    on = e > 0.5 * np.percentile(e, 90)
    print("   share of the period above half height: %.0f %% (reverberation fills part of the off half)" % (100 * on.mean()))


def cmd_beeps():
    print("steady beeps: frequency (whole beep, Hann window), harmonics 2..9 in dB re the fundamental, half-height length")
    for take, code, k, a, b in [("2", "0E", 0, .1, .55), ("2", "0E", 1, .1, .55), ("2", "0E", 2, .1, .5), ("6", "0A", 0, .15, .6),
                                ("3", "05", 0, .15, .9), ("7", "05", 0, .1, .85), ("7", "01", 0, .1, 1.0)]:
        mid, off, evs = TAKES[take]
        x, fs = mic(mid)
        td = [e[0] for e in evs if e[1] == code][k] + off
        seg = x[int((td + a) * fs): int((td + b) * fs)]
        f0, a0 = peak_line(seg, fs, 600, 900)
        hs = [20 * np.log10(peak_line(seg, fs, f0 * h - 15, f0 * h + 15)[1] / a0) for h in range(2, 10)]
        w, _ = word_segment(take, code, k)
        print("  take %-3s %s #%d  %.2f Hz   %s   length %.3f s" % (take, code, k, f0, " ".join("%4.0f" % h for h in hs), half_length(w, fs)))
    print("model: %.2f Hz; 0E / 0A length %.3f s" % (syn.tone_hz("M"), syn.BEEP_SECONDS))


def cmd_bursts():
    print("half-height bursts (4 ms rms), files with the set close to the microphone; labels from captures/INDEX.md")
    pm = syn.period_s("M")
    for mid, what in [("2026-12-06_222723", "BIS-10: 8F x8, 83 x3"), ("2026-12-06_223016", "BIS-10: 0E x4 (the 4th overlaps), 8F, 97 x3"),
                      ("2026-12-06_223735", "BIS-10: 0E x4"), ("2026-12-06_223345", "BIS-34D: 0E x3, 83 x2, 8F x2, 97 x3")]:
        x, fs = mic(mid)
        e = rms_env(bandpass(x, fs, 300, 9000), fs, 0.004)[:: int(0.001 * fs)]
        ev = runs(e > 10 * np.median(e), bridge=45, minlen=100)
        print(mid, "(" + what + ")")
        for a, b in ev:
            q = e[a:b]
            pl = np.percentile(q, 75)
            on = np.where(q > 0.5 * pl)[0]
            print("   %7.3f s   length %.4f s" % ((a + on[0]) / 1000, (on[-1] - on[0]) / 1000))
    print("model: warbled bursts end with their last on-half: 23.5 periods = %.4f s (8F), 11.5 = %.4f s (83, second part of 97),"
          " 3.5 = %.4f s (first part of 97); second part starts %.4f s after the first; steady beep %.3f s" % (
              23.5 * pm, 11.5 * pm, 3.5 * pm, 12 * pm, syn.BEEP_SECONDS))


# ------------------------------------------------------------------ control-unit tones
CU_FILES = ["2026-12-06_212551", "2026-12-06_212819", "2026-12-06_213658", "2026-12-06_213847", "2026-12-06_223736",
            "2026-12-06_234806", "2026-12-06_235254", "2026-12-06_013204", "2026-12-06_020015"]
CU_NAMES = {355: "dial", 434: "ringback", 488: "busy", 651: "beep"}


def cmd_cu():
    found = {k: [] for k in CU_NAMES}
    onsets = {}
    print("file              start s  length s   Hz        fundamental mV   harmonics 2 3 4 5 7 (% of fundamental)")
    for fid in CU_FILES:
        x, fs = pair(fid)
        y = bandpass(x, fs, 250, 6000)
        e = rms_env(y, fs, 0.002)
        step = int(0.0005 * fs)
        es = e[::step]
        for a, b in runs(es > 0.03, bridge=10, minlen=200):
            t0, t1 = a * 0.0005, b * 0.0005
            seg = y[int((t0 + 0.01) * fs): int(min(t1 - 0.01, t0 + 4) * fs)]
            f1, a1 = peak_line(seg, fs, 300, 700)
            key = int(round(f1))
            if key not in CU_NAMES or abs(f1 - key) > 0.5:
                continue
            hs = [peak_line(seg, fs, f1 * h - 10, f1 * h + 10)[1] / a1 for h in (2, 3, 4, 5, 7)]
            if hs[1] < 0.15:            # the gateway's pure tones are not ours
                continue
            found[key].append((f1, a1, hs, t1 - t0))
            onsets.setdefault((fid, key), []).append(t0)
            print("%s %8.3f  %7.4f  %8.3f   %6.1f          %s" % (fid, t0, t1 - t0, f1, a1 * 1e3, " ".join("%4.1f" % (100 * h) for h in hs)))
    print("\nA-7: one clock, dividers 11, 9, 8, 6")
    fm = {k: np.median([r[0] for r in v]) for k, v in found.items() if v}
    div = {355: 11, 434: 9, 488: 8, 651: 6}
    clk = np.mean([fm[k] * div[k] for k in fm])
    for k in sorted(fm):
        print("  %-8s measured %.3f Hz (n=%d)   3906.25/%d = %.3f (%+.0f ppm)   fitted clock %.3f/%d = %.3f (%+.0f ppm)" % (
            CU_NAMES[k], fm[k], len(found[k]), div[k], 3906.25 / div[k], (fm[k] / (3906.25 / div[k]) - 1) * 1e6,
            clk, div[k], clk / div[k], (fm[k] / (clk / div[k]) - 1) * 1e6))
    print("  fitted clock %.3f Hz = 3906.25 Hz %+.0f ppm" % (clk, (clk / 3906.25 - 1) * 1e6))
    best = (1e9, 0)
    for c in np.arange(1500.0, 20000.0, 0.25):       # any other clock with integer dividers?
        err = max(abs(c / round(c / fm[k]) / fm[k] - 1) for k in fm)
        if err < best[0] and abs(c / clk - round(c / clk)) > 0.01:
            best = (err, c)
    print("  best clock that is not a multiple of it, 1.5-20 kHz: %.2f Hz, worst error %.0f ppm" % (best[1], best[0] * 1e6))
    print("\nlow-pass fit: square wave through one RC stage, corner fc; harmonic h relative to the fundamental")
    best = (1e9, 0)
    for fc in np.arange(800, 6000, 10.0):
        e2 = []
        for k, v in found.items():
            for f1, a1, hs, _ in v:
                for h, m in zip((3, 5, 7), (hs[1], hs[3], hs[4])):
                    mod = (1 / h) * np.sqrt((1 + (f1 / fc) ** 2) / (1 + (h * f1 / fc) ** 2))
                    if hs[0] < 0.02:               # leave out bursts with speech or hum on them
                        e2.append(20 * np.log10(m / mod))
        r = np.sqrt(np.mean(np.square(e2)))
        if r < best[0]:
            best = (r, fc, max(abs(v) for v in e2))
    print("  fc = %.0f Hz, rms error %.2f dB, worst %.2f dB; even harmonics under %.1f %% (clean bursts)" % (
        best[1], best[0], best[2], 100 * max(max(r[2][0], r[2][2]) for v in found.values() for r in v if r[2][0] < 0.02)))
    print("\ncadence (onset to onset)")
    for (fid, key), ts in sorted(onsets.items()):
        ts = ts[1:]                    # the first burst of a run starts 2-24 ms late (and is that much shorter)
        if len(ts) > 2 and key in (434, 488):
            d = np.diff(ts)
            print("  %s %-8s %d onsets after the first, period %.4f s (sd %.4f); in 25.00 ms polls: %.2f" % (
                fid, CU_NAMES[key], len(ts), (ts[-1] - ts[0]) / (len(ts) - 1), d.std(), (ts[-1] - ts[0]) / (len(ts) - 1) / 0.025))
    # error tone
    x, fs = pair("2026-12-06_234806")
    y = bandpass(x[int(33.9 * fs): int(36.1 * fs)], fs, 300, 800)
    n = int(0.005 * fs)
    seq = []
    for k in range(len(y) // n - 3):
        seg = y[k * n: (k + 4) * n]
        f1, a1 = peak_line(seg, fs, 380, 720, pad=4)
        seq.append(0 if a1 < 0.03 else (1 if f1 < 540 else 2))
    ch = [(33.9 + (i + 2) * 0.005) for i in range(1, len(seq)) if seq[i] != seq[i - 1] and seq[i] and seq[i - 1]]
    print("  error tone (2026-12-06_234806): changes 434 <-> 651 at " + " ".join("%.3f" % t for t in ch))
    if len(ch) > 2:
        print("     mean interval %.4f s; model unit %.5f s" % ((ch[-1] - ch[0]) / (len(ch) - 1), syn.CADENCE_UNIT))
    for key, t0 in ((434, 34.04), (651, 34.30)):
        seg = bandpass(x[int(t0 * fs): int((t0 + 0.2) * fs)], fs, 250, 6000)
        f1, a1 = peak_line(seg, fs, key - 20, key + 20)
        print("     %d Hz part at %.2f s: %.2f Hz, %.1f mV, third harmonic %.1f %%" % (
            key, t0, f1, a1 * 1e3, 100 * peak_line(seg, fs, 3 * f1 - 15, 3 * f1 + 15)[1] / a1))


def cmd_dtmf():
    keys = "123456789*0#"
    rows = []
    print("line C, 2026-12-06_220146: key  low Hz  high Hz  low mV  high mV  high/low    nearest ratio of dividers")
    x, fs = pair("2026-12-06_220146")
    y = bandpass(x, fs, 650, 1700)
    es = rms_env(y, fs, 0.005)[:: int(0.0025 * fs)]
    bl = [(a, b) for a, b in runs(es > 0.02, bridge=4, minlen=40)]
    bl = [r for r in bl if r[0] * 0.0025 > 2.0][:12]
    for (a, b), key in zip(bl, keys):
        seg = bandpass(x[int((a * 0.0025 - 0.05) * fs): int((b * 0.0025 + 0.05) * fs)], fs, 300, 8000)[int(0.06 * fs): -int(0.06 * fs)]
        lo, hi = peak_line(seg, fs, 650, 1000), peak_line(seg, fs, 1150, 1700)
        r, c = [(i, row.find(key)) for i, row in enumerate(syn.DTMF_KEYS) if key in row][0]
        rows.append((key, r, c, lo[0], hi[0], lo[1], hi[1]))
        print("   %s   %7.2f  %7.2f   %5.1f   %5.1f   %.5f    %d/%d = %.5f" % (
            key, lo[0], hi[0], lo[1] * 1e3, hi[1] * 1e3, hi[0] / lo[0], syn.DTMF_ROW_DIV[r], syn.DTMF_COL_DIV[c],
            syn.DTMF_ROW_DIV[r] / syn.DTMF_COL_DIV[c]))
    nom_r, nom_c = [697, 770, 852, 941], [1209, 1336, 1477]
    print("\nper row and column (mean over keys): measured, error against nominal, implied clock = Hz x divider")
    clk = []
    for i in range(4):
        v = np.mean([q[3] for q in rows if q[1] == i])
        clk.append(v * syn.DTMF_ROW_DIV[i])
        print("   row %4d Hz: %.2f Hz  %+.2f %%   x %3d = %.1f Hz;   80 kHz/%d = %.2f Hz (%+.2f %% of nominal)" % (
            nom_r[i], v, (v / nom_r[i] - 1) * 100, syn.DTMF_ROW_DIV[i], clk[-1], syn.DTMF_ROW_DIV[i],
            80000 / syn.DTMF_ROW_DIV[i], (80000 / syn.DTMF_ROW_DIV[i] / nom_r[i] - 1) * 100))
    for i in range(3):
        v = np.mean([q[4] for q in rows if q[2] == i])
        clk.append(v * syn.DTMF_COL_DIV[i])
        print("   col %4d Hz: %.2f Hz  %+.2f %%   x %3d = %.1f Hz;   80 kHz/%d = %.2f Hz (%+.2f %% of nominal)" % (
            nom_c[i], v, (v / nom_c[i] - 1) * 100, syn.DTMF_COL_DIV[i], clk[-1], syn.DTMF_COL_DIV[i],
            80000 / syn.DTMF_COL_DIV[i], (80000 / syn.DTMF_COL_DIV[i] / nom_c[i] - 1) * 100))
    print("   implied clock: mean %.1f Hz (%+.3f %% of 80 kHz), spread of the seven %.0f ppm rms" % (
        np.mean(clk), (np.mean(clk) / 80000 - 1) * 100, np.std(clk) / np.mean(clk) * 1e6))
    print("   press to press on line C: low tone of keys 1, 2, 3 = " + ", ".join("%.2f" % q[3] for q in rows[:3]) +
          "; high tone of 1, 4, 7, * = " + ", ".join("%.2f" % q[4] for q in rows if q[2] == 0))
    print("\nkey 5 per line (2026-12-06_234806; line by order of pressing A, B, C, D) and purity")
    x, fs = pair("2026-12-06_234806")
    y = bandpass(x, fs, 650, 1700)
    es = rms_env(y, fs, 0.005)[:: int(0.0025 * fs)]
    n = 0
    for a, b in runs(es > 0.02, bridge=4, minlen=150):
        seg = bandpass(x[int((a * 0.0025 - 0.05) * fs): int((b * 0.0025 + 0.05) * fs)], fs, 300, 12000)[int(0.08 * fs): -int(0.08 * fs)]
        lo, hi = peak_line(seg, fs, 650, 1000), peak_line(seg, fs, 1150, 1700)
        if not (0.03 < lo[1] < 0.05):
            continue
        h2 = max(peak_line(seg, fs, 2 * lo[0] - 8, 2 * lo[0] + 8)[1] / lo[1], peak_line(seg, fs, 2 * hi[0] - 8, 2 * hi[0] + 8)[1] / hi[1])
        h3 = max(peak_line(seg, fs, 3 * lo[0] - 8, 3 * lo[0] + 8)[1] / lo[1], peak_line(seg, fs, 3 * hi[0] - 8, 3 * hi[0] + 8)[1] / hi[1])
        c = np.mean([lo[0] * 104, hi[0] * 60])
        print("   line %s  %.2f + %.2f Hz  ratio %.5f  clock %.0f Hz (%+.3f %% of 80 kHz)  2nd harmonic %.1f dB, 3rd %.1f dB" % (
            "ABCD"[n] if n < 4 else "?", lo[0], hi[0], hi[0] / lo[0], c, (c / 80000 - 1) * 100, 20 * np.log10(h2), 20 * np.log10(h3)))
        n += 1


# ------------------------------------------------------------------ validation
def synth_segment(code, fs, steady=1.0):
    d = syn.decode(int(code, 16))
    y = syn.render_alert(int(code, 16), steady_seconds=steady, rate=fs, quiet_db=0.0)
    lead = 0
    if d["segments"] and d["segments"][0][0] is None:        # leading silence: cut, like onset alignment
        lead = int(d["segments"][0][1] * fs)
    y = np.r_[y[lead:], np.zeros(int(1.9 * fs))]
    return y, lead / fs


def measure(seg, fs, code):
    """Features of a sound that starts at sample 0."""
    d = syn.decode(int(code, 16))
    out = {"bursts": bursts(seg[: int(1.5 * fs)], fs)}
    sig, letters = signature(seg, fs)
    out["sig"], out["letters"] = sig, letters
    out["mod"] = sig[2]
    # tones: one figure per tone letter, from frames where that band wins
    out["tone"] = {}
    for t in "LMH":
        idx = [i for i, c in enumerate(letters) if c == t]
        r = runs([c == t for c in letters], minlen=3)
        if not r:
            continue
        a, b = max(r, key=lambda q: q[1] - q[0])
        q = seg[int((a * 0.05 + 0.02) * fs): int((b * 0.05 - 0.01) * fs)]
        try:
            out["tone"][t] = carrier(bandpass(q, fs, 1500, 9000), fs, syn.tone_hz(t), nmax=10)
        except Exception:
            pass
        if (b - a) >= 4 and out["sig"][1] and "P" + t not in out:
            P, qual, K = fold_period(bandpass(q, fs, 300, 9000), fs)
            if qual > 0.85:
                out["P" + t] = P
    return out


def cmd_validate():
    codes = sorted({c for _, _, evs in TAKES.values() for _, c in evs})
    fs = 48000
    synth = {}
    for c in codes:
        y, lead = synth_segment(c, fs, STEADY_LEN.get(c, 1.0))
        synth[c] = (measure(y, fs, c), lead)
    print("1. each recording against the synthesis of its own code (sound aligned on its onset)")
    print("code take  onset   bursts recorded (start+length ms)      bursts synthesised         max |d| ms  slots rec / syn"
          "                                    frames  tones rec (syn) Hz             warble ms rec (syn)   sideband share rec/syn")
    recs = []
    agg = {}
    for take, (mid, off, evs) in TAKES.items():
        x, fs = mic(mid)
        seen = {}
        for td, code in evs:
            k = seen.get(code, 0)
            seen[code] = k + 1
            w, _ = word_segment(take, code, k)
            o = onset(w, fs)
            seg = w[o:]
            m = measure(seg, fs, code)
            s, lead = synth[code]
            recs.append((take, code, k, m))
            lat = o / fs - 0.15 - lead
            nb = min(len(m["bursts"]), len(s["bursts"]))
            dt = [abs(m["bursts"][i][0] - s["bursts"][i][0]) for i in range(nb)] + \
                 [abs(m["bursts"][i][1] - s["bursts"][i][1]) for i in range(nb)]
            if code in STEADY_LEN:
                dt = dt[:nb]                     # the length of a held beep is the key, not the model
            dmax = max(dt) * 1e3 if dt and len(m["bursts"]) == len(s["bursts"]) else float("nan")
            diff = sum(1 for a, b in zip(m["letters"], s["letters"]) if a != b)
            tones = " ".join("%s %.1f (%.1f)" % (t, f, syn.tone_hz(t)) for t, f in m["tone"].items())
            per = " ".join("%s %.3f (%.3f)" % (t[1], m[t] * 1e3, syn.period_s(t[1]) * 1e3) for t in ("PL", "PM", "PH") if t in m)
            fb = lambda bl: " ".join("%d+%d" % (a * 1e3, l * 1e3) for a, l in bl)
            print("%s   %-4s %+.3f   %-36s %-26s %6.0f      %s / %s  %2d    %-30s %-22s %.2f / %.2f" % (
                code, take, lat, fb(m["bursts"]), fb(s["bursts"]), dmax, m["letters"], s["letters"], diff, tones, per, m["mod"], s["mod"]))
            a = agg.setdefault(code, dict(n=0, dmax=[], diff=[], tone={}, per={}))
            a["n"] += 1
            a["dmax"].append(dmax)
            a["diff"].append(diff)
            for t, f in m["tone"].items():
                a["tone"].setdefault(t, []).append(f)
            for t in ("PL", "PM", "PH"):
                if t in m:
                    a["per"].setdefault(t[1], []).append(m[t])
    print("\n2. summary per code: n, worst burst-edge error ms, slot frames different (of 24), tone error %, warble-period error ppm")
    for code in codes:
        a = agg[code]
        te = " ".join("%s %+.2f" % (t, (np.mean(v) / syn.tone_hz(t) - 1) * 100) for t, v in sorted(a["tone"].items()))
        pe = " ".join("%s %+.0f" % (t, (np.mean(v) / syn.period_s(t) - 1) * 1e6) for t, v in sorted(a["per"].items()))
        print("  %s  n=%d  burst %5.0f   frames %s   tone %-28s period %s" % (
            code, a["n"], np.nanmax(a["dmax"]) if not np.all(np.isnan(a["dmax"])) else float("nan"),
            "/".join(str(d) for d in a["diff"]), te, pe))
    print("\n3. control: distance of each recording's signature to every synthesised code (share of the 24 frames that differ,"
          "\n   +1 if one is warbled and the other steady; own code first)."
          "\n   Codes that differ only in level (8F/8B, 97/93, 96/92, 0E/0A, 05/01) are one family: the method does not use level.")
    fam = {"8B": "8F", "93": "97", "92": "96", "0A": "0E", "01": "05"}
    fams = sorted({fam.get(c, c) for c in codes})
    ok = 0
    for take, code, k, m in recs:
        own = fam.get(code, code)
        dist = {c: sig_distance(m["sig"], synth[c][0]["sig"]) for c in fams}
        order = sorted(dist, key=dist.get)
        good = order[0] == own
        ok += good
        other = [c for c in order if c != own][0]
        print("   %s take %-4s own (%s) %.3f   nearest other %s %.3f   %s" % (
            code, take, own, dist[own], other, dist[other], "ok" if good else "WRONG: nearest is " + order[0]))
    print("   %d of %d recordings are nearest to their own code's synthesis (%d families)" % (ok, len(recs), len(fams)))


def cmd_flips():
    """Per warble period of each ring in the close BIS-10 file: the time shift (us) that best
    matches it to the ring's first period, and the correlation there. About +-660 us = inverted."""
    x, fs = mic("2026-12-06_222723")
    e = rms_env(bandpass(x, fs, 300, 9000), fs, 0.004)[:: int(0.001 * fs)]
    P, T = 50.155e-3, 1 / 757.58
    for a, b in runs(e > 10 * np.median(e), bridge=45, minlen=1000):
        t0 = a / 1000 + 0.004
        su = upsample(bandpass(x[int((t0 - 0.05) * fs): int((t0 + 1.35) * fs)], fs, 300, 9000)[int(0.052 * fs):], 16)
        fu = fs * 16
        Lp, W = int(P * fu), int(0.55 * T * fu)
        ref = su[W: Lp - W]
        out = []
        for k in range(23):
            st = int(round(k * P * fu))
            best = (-9.0, 0)
            for d in range(-W, W + 1, 4):
                q = su[st + W + d: st + W + d + len(ref)]
                c = np.dot(ref, q) / np.sqrt(np.dot(ref, ref) * np.dot(q, q))
                if c > best[0]:
                    best = (c, d)
            out.append("%+4.0f" % (best[1] / fu * 1e6) if abs(best[1] / fu) < 1e-4 else "[%+4.0f %.2f]" % (best[1] / fu * 1e6, best[0]))
        print("ring at %6.2f s: %s" % (t0, " ".join(out)))
    print("plain numbers: shift in us of a period that matches the first one; [shift correlation]: a period that only matches when shifted")


def cmd_selftest():
    fs = 48000
    rng = np.random.default_rng(1)
    ir = np.zeros(int(0.25 * fs))
    n = np.arange(len(ir))
    ir += 0.075 * rng.standard_normal(len(ir)) * np.exp(-n / (0.06 * fs))
    ir[0] = 1
    print("tone  signal   carrier >1.5 kHz   <2 kHz    model     period ms  quality")
    for tone, code, a, b in (("M", "8F", 0.1, 1.1), ("H", "E3", 0.65, 1.15), ("L", "03", 0.65, 1.15)):
        y = syn.render_alert(int(code, 16), rate=fs, quiet_db=0)
        for lab, z in (("clean ", y), ("reverb", np.convolve(y, ir)[: len(y)])):
            q = z[int(a * fs): int(b * fs)]
            P, qual, K = fold_period(bandpass(q, fs, 300, 9000), fs)
            print("%s     %s   %8.2f         %8.2f  %8.2f   %.4f    %.3f" % (
                tone, lab, carrier(bandpass(q, fs, 1500, 9000), fs, syn.tone_hz(tone)),
                carrier(bandpass(q, fs, 250, 2000), fs, syn.tone_hz(tone)), syn.tone_hz(tone), P * 1e3, qual))


def main(argv):
    cmds = dict(warble=cmd_warble, lines=cmd_lines, beeps=cmd_beeps, bursts=cmd_bursts, cu=cmd_cu, dtmf=cmd_dtmf, validate=cmd_validate, selftest=cmd_selftest, flips=cmd_flips)
    if len(argv) != 2 or argv[1] not in cmds:
        print(__doc__)
        return 0 if len(argv) > 1 and argv[1] in ("-h", "--help") else 2
    cmds[argv[1]]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

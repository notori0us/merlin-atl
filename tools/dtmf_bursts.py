#!/usr/bin/env python3
"""Tone bursts in the DTMF band of an audio-pair recording, with length and frequencies.

Input is the .npz written by capture_audio.py (raw volts of both wires). Needs numpy:

    .venv/bin/python tools/dtmf_bursts.py FILE.npz

Output, part 1: one line per burst of energy between 650 and 1700 Hz:

    start-end (s)  length (ms)  low: strongest line in 650-1000 Hz (Hz, mV peak)
                                high: strongest line in 1150-1700 Hz (Hz, mV peak)

Output, part 2 (indented): the times at which the whole signal (all frequencies) goes
above or below 8 mV rms, in 0.1 s steps ("loud" / "quiet").

How it works: brick-wall band-pass 650-1700 Hz over the whole file, rms in 2.5 ms
steps, burst = steps above 8 mV; gaps under 15 ms are bridged, bursts under 20 ms are
dropped. Frequencies come from a zero-padded FFT (2^18 points) of the unfiltered burst.

Limits:
- Nothing checks that a burst is a DTMF pair. The 434 Hz ringing tone is listed by its
  harmonics (low 868, high 1302), hook-switch thumps and the tail of a dial tone are
  listed too. Read the mV columns: a real key has both tones at tens of mV.
- A burst longer than 5.2 s is measured on its first 5.2 s.
- A recording that starts or ends inside a burst is handled since 2026-12-07 (before,
  a file that started loud printed the gaps and left out the bursts).
"""
import sys

USAGE = "usage: .venv/bin/python tools/dtmf_bursts.py FILE.npz   (--help for details)"


def segments(on, step, bridge, shortest):
    """(start, end) times in seconds of the runs of True in `on`, one entry per step.

    A run that is already on at the first step starts at 0; one still on at the last
    step ends at the end of the data. Gaps shorter than `bridge` s are bridged and runs
    shorter than `shortest` s dropped.
    """
    n = len(on)
    rises = [i for i in range(n) if on[i] and (i == 0 or not on[i - 1])]
    falls = [i for i in range(1, n) if not on[i] and on[i - 1]]
    if n and on[-1]:
        falls.append(n)
    segs = []
    for a, b in zip(rises, falls):
        if segs and a * step - segs[-1][1] < bridge:
            segs[-1][1] = b * step
        else:
            segs.append([a * step, b * step])
    return [(a, b) for a, b in segs if b - a >= shortest]


def main(argv):
    if len(argv) == 2 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) != 2:
        print(USAGE, file=sys.stderr)
        return 2
    if not argv[1].endswith(".npz"):
        print("%s: need the .npz of an audio-pair capture, not the .wav\n%s"
              % (argv[1], USAGE), file=sys.stderr)
        return 2
    import numpy as np

    d = np.load(argv[1])
    r = int(d["rate"])
    x = d["ch1"] - d["ch2"]
    x = x - x.mean()
    S = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / r)
    S[(f < 650) | (f > 1700)] = 0
    y = np.fft.irfft(S, len(x))
    w = int(0.0025 * r)
    e = np.array([y[i:i + w].std() for i in range(0, len(y) - w, w)])

    def pk(s, lo, hi):
        n = 1 << 18
        Sx = np.abs(np.fft.rfft(s * np.hanning(len(s)), n))
        ff = np.fft.rfftfreq(n, 1 / r)
        m = (ff > lo) & (ff < hi)
        i = Sx[m].argmax()
        return ff[m][i], Sx[m][i] * 4 / len(s) * 1000

    for a, b in segments(e > 0.008, 0.0025, 0.015, 0.02):
        s = x[int(a * r):int(b * r)]
        lo = pk(s, 650, 1000)
        hi = pk(s, 1150, 1700)
        print(f"{a:7.3f}-{b:7.3f} {1000 * (b - a):6.1f} ms  low {lo[0]:7.1f} Hz {lo[1]:5.1f} mV"
              f"  high {hi[0]:7.1f} Hz {hi[1]:5.1f} mV")
    w2 = int(0.1 * r)
    prev = None
    for i in range(0, len(x) - w2, w2):
        rms = x[i:i + w2].std() * 1000
        k = rms > 8
        if k != prev:
            print(f"  {i / r:5.1f}s {'loud' if k else 'quiet'} {rms:.0f} mV")
        prev = k
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

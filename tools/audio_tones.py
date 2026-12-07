#!/usr/bin/env python3
"""Tones present in an audio-pair recording, per 0.1 s window (frequency and level).

Input is the .npz written by capture_audio.py (raw volts of both wires; the
difference ch1 - ch2 is analysed). Needs numpy:

    .venv/bin/python tools/audio_tones.py FILE.npz

Output: a line each time the picture changes:

    time (s)  rms of the window (mV)  [(Hz, mV peak), ...] up to four strongest lines

A window is "loud" above 8 mV rms; lines under 4 mV are not listed; a new line is
printed only when the two strongest frequencies change or the signal crosses 8 mV.

Limits:
- The window is 0.1 s, so frequencies are multiples of 10 Hz (350, 440, 770, 1330).
  The exact figures in the notes (355.1, 434.1, 488.3, 651.1 Hz) came from long FFTs
  done by hand; dtmf_bursts.py gives sub-Hz figures, but only between 650 and 1700 Hz.
- Hook-switch thumps and DC steps show as "tones" at 0-30 Hz.
- Times are 0.1 s coarse; use dtmf_bursts.py for burst lengths.
"""
import sys

USAGE = "usage: .venv/bin/python tools/audio_tones.py FILE.npz   (--help for details)"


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
    w = int(0.1 * r)

    def peaks(seg, n=4):
        s = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) * 2 / (len(seg) / 2)
        f = np.fft.rfftfreq(len(seg), 1 / r)
        out = []
        s2 = s.copy()
        for _ in range(n):
            i = s2.argmax()
            if s2[i] < 0.004:
                break
            out.append((round(f[i]), round(s2[i] * 1000)))
            s2[max(0, i - 4):i + 5] = 0
        return out

    prev = None
    for i in range(0, len(x) - w, w):
        seg = x[i:i + w]
        rms = seg.std() * 1000
        p = peaks(seg) if rms > 8 else []
        key = (tuple(q[0] for q in p[:2]), rms > 8)
        if key != prev:
            print(f"{i / r:6.1f}s rms {rms:6.1f} mV  {p}")
        prev = key
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

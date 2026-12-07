#!/usr/bin/env python3
"""Tone pattern of each sound in a microphone .wav, for the Merlin set's ring tones.

Splits the recording into 50 ms steps and prints, per sound event, which band is
strongest in each step: L (480-620 Hz), M (690-800 Hz), H (1020-1160 Hz).
A 200 ms ring slot shows as four letters. Needs numpy:

    .venv/bin/python tools/mic_slots.py FILE.wav [THRESHOLD]

THRESHOLD is the rms level in the strongest band, as a fraction of full scale, above
which a step counts as sound (default 0.0015).

Output, one line per event: start (s), length (s), one letter per 50 ms step ("." is
a silent step inside the event), peak band level (x1000 of full scale).

How it works: the three bands are cut out of the whole file by FFT, rms per 50 ms
step; an event bridges a single silent step; events of one step are dropped. Steps in
the first 0.6 s are ignored (the start-up pop of the recording, as in mic_events.py;
before 2026-12-07 it showed as a false first line such as "0.00s  0.20s  LLLL").

Limits:
- Written for one question, the three 200 ms slots of the personalized rings. A
  steady 758 Hz beep and the warbled standard ring both read M; the 651 Hz announce
  beep lies between the bands.
- Step edges are 50 ms apart, so starts and lengths are 50 ms coarse and differ from
  mic_events.py (different threshold and window): 7.80 s / 0.65 s here against
  7.83 s / 585 ms there for the same sound.
- Another set ringing in the room covers the slots (takes 9 and 10b).
- If the noise floor is above the threshold the whole file is one event.
"""
import sys
import wave

USAGE = ("usage: .venv/bin/python tools/mic_slots.py FILE.wav [THRESHOLD, default 0.0015]"
         "   (--help for details)")
SKIP = 0.6      # seconds ignored at the start (recording pop)


def main(argv):
    if len(argv) == 2 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) not in (2, 3):
        print(USAGE, file=sys.stderr)
        return 2
    try:
        thr = float(argv[2]) if len(argv) > 2 else 0.0015
        w = wave.open(argv[1])
    except (ValueError, OSError, EOFError, wave.Error) as err:
        print("%s\n%s" % (err, USAGE), file=sys.stderr)
        return 2
    if w.getnchannels() != 1 or w.getsampwidth() != 2:
        print("%s: need a 16-bit mono .wav (this one: %d channel(s), %d-bit)"
              % (argv[1], w.getnchannels(), 8 * w.getsampwidth()), file=sys.stderr)
        return 2
    import numpy as np

    r = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768

    S = np.fft.rfft(x)
    ff = np.fft.rfftfreq(len(x), 1 / r)

    def band(lo, hi):
        T = S.copy()
        T[(ff < lo) | (ff > hi)] = 0
        return np.fft.irfft(T, len(x))

    B = {"L": band(480, 620), "M": band(690, 800), "H": band(1020, 1160)}
    win = int(0.05 * r)
    n = (len(x) - win) // win
    E = {k: np.array([v[i * win:(i + 1) * win].std() for i in range(n)])
         for k, v in B.items()}
    first = int(round(SKIP / 0.05))
    s = "".join(
        max(E, key=lambda k: E[k][i])
        if i >= first and max(E[k][i] for k in E) > thr else "."
        for i in range(n)
    )
    i = 0
    while i < n:
        if s[i] != ".":
            j = i
            while j < n and (s[j] != "." or (j + 1 < n and s[j + 1] != ".")):
                j += 1
            if j - i >= 2:
                peak = max(max(E[k][i:j]) for k in E) * 1000
                print(f"{i * 0.05:7.2f}s {0.05 * (j - i):5.2f}s  {s[i:j]}  peak {peak:.1f}")
            i = j
        else:
            i += 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Sound events in a microphone recording: start, length, level and spectrum of each.

Input is a 16-bit mono .wav (the laptop microphone, recorded with
`pw-record --rate 48000 --channels 1 FILE.wav`, input level 0.30). Needs numpy:

    .venv/bin/python tools/mic_events.py FILE.wav [THRESHOLD [MIN_MS]]

THRESHOLD is the rms level, as a fraction of full scale, above which a 5 ms window
counts as sound. Default 0.004; the notes mostly used 0.003 for quiet beeps.
MIN_MS is the shortest event that is printed. Default 40, which hides key clicks
(25-35 ms each, two per key press about 70 ms apart): give 15 to list them, for
example to align the recording with a data-pair file (tools/README.md).

Output, one line per event:

    start (s)  length (ms)  rms (x1000 of full scale)  pk (peak, 1.00 = full scale)
    [(Hz, relative height), ...]   the six strongest spectral lines above 100 Hz,
                                   only for events longer than 150 ms

How it works: the first 0.6 s is skipped (the start-up pop of the recording; times are
file times all the same), rms per 5 ms window, gaps under 30 ms are bridged, events
under MIN_MS dropped. Times are multiples of 5 ms, printed to 10 ms.

Limits:
- Lengths depend on the threshold (one reminder ring: 585 ms at 0.004, 605 ms at
  0.003). State the threshold with any length you quote.
- An event longer than 2.73 s (at 48 kHz) has its spectrum taken from its first 2.73 s.
- Levels are relative to full scale and to the microphone position; compare only
  within one recording. "pk 1.00" means the recording clipped there.
- If the noise floor is above the threshold the whole file is one event: raise it.
- An event that is already sounding at 0.6 s, or still sounding at the end of the
  file, is reported since 2026-12-07 with the file edge as its start or end (before,
  the first case inverted every event and the second dropped the last one).
- Run on an AD3 audio-pair .wav the levels are relative to that file's own peak
  (capture_audio.py normalises); use audio_tones.py on the .npz for volts.
"""
import sys
import wave

USAGE = ("usage: .venv/bin/python tools/mic_events.py FILE.wav "
         "[THRESHOLD, default 0.004 [MIN_MS, default 40]]   (--help for details)")
SKIP = 0.6      # seconds skipped at the start (recording pop)
STEP = 0.005    # window, seconds


def runs(on, bridge):
    """[first, end) index pairs of the runs of True in `on`, bridging gaps < bridge.

    A run that is on at index 0 starts at 0; one still on at the end ends at len(on).
    """
    n = len(on)
    rises = [i for i in range(n) if on[i] and (i == 0 or not on[i - 1])]
    falls = [i for i in range(1, n) if not on[i] and on[i - 1]]
    if n and on[-1]:
        falls.append(n)
    segs = []
    for a, b in zip(rises, falls):
        if segs and a - segs[-1][1] < bridge:
            segs[-1][1] = b
        else:
            segs.append([a, b])
    return segs


def main(argv):
    if len(argv) == 2 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) not in (2, 3, 4):
        print(USAGE, file=sys.stderr)
        return 2
    try:
        thr = float(argv[2]) if len(argv) > 2 else 0.004
        shortest = float(argv[3]) / 1000 / STEP if len(argv) > 3 else 8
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
    x = x[int(SKIP * r):]
    win = int(STEP * r)
    e = np.array([x[i:i + win].std() for i in range(0, len(x) - win, win)])

    def spec(s, k=6, sep=12):
        Sx = np.abs(np.fft.rfft(s * np.hanning(len(s)), 1 << 17))
        fq = np.fft.rfftfreq(1 << 17, 1 / r)
        Sx[fq < 100] = 0
        mx = Sx.max()
        out = []
        for _ in range(k):
            i = Sx.argmax()
            out.append((round(float(fq[i])), round(float(Sx[i] / mx), 2)))
            Sx[(fq > fq[i] - sep) & (fq < fq[i] + sep)] = 0
        return out

    for a, b in runs(e > thr, 6):
        if b - a < shortest:
            continue
        s = x[a * win:b * win]
        print(f"{SKIP + a * STEP:6.2f} {5 * (b - a):5d} ms rms {s.std() * 1000:5.1f} "
              f"pk {abs(s).max():.2f} {spec(s) if b - a > 30 else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

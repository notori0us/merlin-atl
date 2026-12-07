#!/usr/bin/env python3
"""Record an analog pair (voice pairs 4-5 or 7-8) with the Analog Discovery 3.

Hookup: AD3 ground -> pin 6, scope 1+ -> one wire of the pair, scope 2+ -> the other,
1- and 2- -> pin 6. Nothing on pin 3 (-48 V).

    capture_audio.py NAME [--seconds 10] [--rate 50000] [--range 5]

Writes into captures/ (next to tools/):

    <date>_<time>_<NAME>.wav   the difference ch1-ch2, 16-bit mono, peak-normalised
    <date>_<time>_<NAME>.npz   raw volts: ch1, ch2, rate (numpy)
    <date>_<time>_<NAME>.png   overview plot (if matplotlib is installed)

and prints DC level, RMS and the strongest frequencies per second of recording.
WaveForms must not be holding the device.

Notes (2026-12-07, see tools/README.md):
- Run with .venv/bin/python (needs numpy) and ALWAYS pass --range 50: the default
  --range 5 clips on these pairs (capture 2026-12-06_013704 is unusable for it).
- The .wav is peak-normalised, so its level means nothing; volts are in the .npz.
- The printed per-second table is not saved, and the .npz does not record the pins,
  the range or the lost/corrupt counts: put the pins in NAME.
- <date>_<time> is taken before the AD3 is opened and a fixed 2 s settling wait, as
  in capture_atl.py.
- This tool drives hardware: run it only in a bench session with Chris.
"""
import argparse
import datetime
import os
import sys
import wave

ADEPT = "/usr/lib/digilent/adept"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("name")
    ap.add_argument("--seconds", type=float, default=10.0)
    ap.add_argument("--rate", type=float, default=50000.0)
    ap.add_argument("--range", type=float, default=5.0, dest="vrange",
                    help="input range, volts peak-to-peak (5 = low range, 50 = high)")
    a = ap.parse_args()

    if ADEPT not in os.environ.get("LD_LIBRARY_PATH", "").split(":"):
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = ADEPT + ":" + env.get("LD_LIBRARY_PATH", "")
        os.execve(sys.executable, [sys.executable] + sys.argv, env)

    import numpy as np
    import capture_atl

    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    outdir = os.path.join(os.path.dirname(HERE), "captures")
    base = os.path.join(outdir, "%s_%s" % (stamp, a.name))

    v1, v2, lost, corrupt, rate = capture_atl.record(a.seconds, a.rate, a.vrange, 0.0)
    v1 = np.asarray(v1)
    v2 = np.asarray(v2)
    d = v1 - v2
    np.savez_compressed(base + ".npz", ch1=v1.astype("f4"), ch2=v2.astype("f4"), rate=rate)

    print("# %s  %s  %.1f s at %.0f S/s  range %g Vpp  lost %d corrupt %d" % (
        stamp, a.name, a.seconds, rate, a.vrange, lost, corrupt))
    for nm, v in (("ch1", v1), ("ch2", v2), ("diff", d)):
        print("# %-4s mean %+.4f V  min %+.4f  max %+.4f  rms(ac) %.4f V" % (
            nm, v.mean(), v.min(), v.max(), (v - v.mean()).std()))

    n = int(rate)
    print("# per second: diff rms (mV), common-mode rms (mV), top frequencies of diff (Hz)")
    cm = (v1 + v2) / 2
    for s in range(int(len(d) // n)):
        seg = d[s * n:(s + 1) * n]
        seg = seg - seg.mean()
        c = cm[s * n:(s + 1) * n]
        spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
        f = np.fft.rfftfreq(len(seg), 1 / rate)
        spec[f < 40] = 0
        top = [int(round(f[i])) for i in np.argsort(spec)[-3:][::-1]]
        print("#  %3d  %8.2f  %8.2f  %s" % (s, seg.std() * 1000, (c - c.mean()).std() * 1000, top))

    ac = d - d.mean()
    peak = float(np.abs(ac).max()) or 1.0
    with wave.open(base + ".wav", "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(int(rate))
        w.writeframes((ac / peak * 32000).astype("<i2").tobytes())
    print("# wav peak-normalised: full scale = %.4f V" % peak)

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        t = np.arange(len(d)) / rate
        fig, ax = plt.subplots(3, 1, figsize=(12, 8), sharex=True)
        ax[0].plot(t, v1, lw=0.3, label="ch1")
        ax[0].plot(t, v2, lw=0.3, label="ch2")
        ax[0].set_ylabel("V vs pin 6")
        ax[0].legend(loc="upper right")
        ax[1].plot(t, d, lw=0.3, color="k")
        ax[1].set_ylabel("ch1 - ch2 (V)")
        ax[2].specgram(ac, NFFT=1024, Fs=rate, noverlap=512)
        ax[2].set_ylim(0, 5000)
        ax[2].set_ylabel("Hz")
        ax[2].set_xlabel("s")
        fig.suptitle("%s  %s" % (stamp, a.name))
        fig.tight_layout()
        fig.savefig(base + ".png", dpi=110)
        print("# wrote %s.png" % os.path.relpath(base))
    except ImportError:
        print("# matplotlib not installed: no png")
    print("# wrote %s.wav and .npz" % os.path.relpath(base))


if __name__ == "__main__":
    main()

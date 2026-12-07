#!/usr/bin/env python3
"""Decode AT&T Merlin ATL control-pair captures (US 4,454,383 framing).

Input: a CSV of samples (time, ch1[, ch2]): either a WaveForms scope export or the
burst-window .csv that capture_atl.py writes into captures/. Output: one line per poll:

    t_ms  dt_ms  C dddd cc  S dddd cc  [flags]

C = control frame (unit -> set), S = status frame (set -> unit); dddd = first
16 bits, cc = last 8 bits, B1 first = MSB. Polarity is as probed; use --invert
if the leads are swapped (which lead is "T" is not yet known).

    python3 tools/decode_atl.py capture.csv.zst --ch diff [--invert] [--thr 0.8] [--uniq]

A .csv.zst (how captures/ keeps the raw files since 2026-12-07) is read directly; a
plain .csv works too.
    python3 tools/decode_atl.py --selftest

--ch diff (ch1 - ch2) is REQUIRED for this project's captures: both wires are probed
against pin 6, and the default --ch 1 decodes one wire alone and prints garbage
(every poll "111...1 len=64"). With --ch diff --uniq the output equals the .txt that
capture_atl.py stored next to the .csv, so re-running is needed only to try another
threshold. This module is also the library capture_atl.py decodes with (decode,
report, fmt): do not change what those return without re-checking a capture.

Flags: len=N (frame is not 24 bits; then the bits are printed raw, not as hex),
undef=N (N bits between the thresholds), bit=X us (bit clock off by more than 3 %),
no-reply (no status frame followed), C-crc! / S-crc! (check field wrong).

Known artefacts (see tools/README.md): a burst cut off by the end of the recording
prints as a short bit string that can look like a hex word ("C 0001  S -  len=4");
when a control frame is damaged, the set's reply appears as a line of its own about
0.7 ms later with the status word in the C column ("C 0042 2b  S -  no-reply").
"""
import argparse
import random
import sys
from collections import Counter

BIT = 25e-6          # nominal 40 kb/s
GAP_SAME = 0.5 * BIT  # quiet shorter than this is a bit transition, not a gap
GAP_PAIR = 8 * BIT    # status frame starts ~3 bit times after control frame


def crc8(data16):
    """Check field: CRC-8 poly 0x9B, init 0xFF, xorout 0xFF, MSB first.
    Solved 2026-12-04 from three captured frames + the patent example 0x0005->0x14."""
    c = 0xFF
    for b in (data16 >> 8, data16 & 0xFF):
        c ^= b
        for _ in range(8):
            c = ((c << 1) ^ 0x9B) & 0xFF if c & 0x80 else (c << 1) & 0xFF
    return c ^ 0xFF


def crc_ok(bits):
    """True/False for a clean 24-bit frame, None if it cannot be checked."""
    if len(bits) != 24 or "?" in bits:
        return None
    return crc8(int(bits[:16], 2)) == int(bits[16:], 2)


def open_text(path):
    """Open a sample file for reading as text; a .zst file is decompressed on the fly
    (standard library compression.zstd, Python 3.14 or later)."""
    if path.endswith(".zst"):
        from compression import zstd
        return zstd.open(path, "rt")
    return open(path)


def read_csv(path, ch):
    t, v = [], []
    with open_text(path) as f:
        for line in f:
            if not line or line[0] not in "-+0123456789.":
                continue
            p = line.split(",")
            try:
                if ch == "diff":
                    val = float(p[1]) - float(p[2])
                else:
                    val = float(p[int(ch)])
                t.append(float(p[0]))
                v.append(val)
            except (ValueError, IndexError):
                continue
    return t, v


def bursts(t, v, thr):
    """Yield (i_start, i_end) index ranges where the line is driven."""
    start = last = None
    for i, x in enumerate(v):
        if x > thr or x < -thr:
            if start is None:
                start = i
            elif t[i] - t[last] > GAP_SAME:
                yield start, last
                start = i
            last = i
    if start is not None:
        yield start, last


def decode_burst(t, v, a, b, thr):
    """Return (t_start, bits string, note). Bit clock is fitted to the burst."""
    dt = (t[b] - t[a]) / max(b - a, 1)
    dur = t[b] - t[a] + dt
    n = round(dur / BIT)
    if n < 1:
        return t[a], "", "runt"
    per = dur / n
    bits, bad = [], 0
    for k in range(n):
        i = a + int((k + 0.5) * per / dt)
        i = min(i, b)
        x = v[i]
        if x > thr:
            bits.append("1")
        elif x < -thr:
            bits.append("0")
        else:
            bits.append("?")
            bad += 1
    note = ""
    if n != 24:
        note += " len=%d" % n
    if bad:
        note += " undef=%d" % bad
    if abs(per - BIT) / BIT > 0.03:
        note += " bit=%.2fus" % (per * 1e6)
    return t[a], "".join(bits), note


def fmt(bits):
    if len(bits) == 24 and "?" not in bits:
        return "%04x %02x" % (int(bits[:16], 2), int(bits[16:], 2))
    return bits or "-"


def decode(t, v, thr=0.8, invert=False):
    """Return list of polls: (t, control_bits, status_bits, note)."""
    if invert:
        v = [-x for x in v]
    fr = [decode_burst(t, v, a, b, thr) + (t[b],) for a, b in bursts(t, v, thr)]
    polls, i = [], 0
    while i < len(fr):
        t0, cb, note, tend = fr[i]
        sb = ""
        if i + 1 < len(fr) and fr[i + 1][0] - tend < GAP_PAIR:
            sb, note = fr[i + 1][1], note + fr[i + 1][2]
            i += 1
        else:
            note += " no-reply"
        if crc_ok(cb) is False:
            note += " C-crc!"
        if sb and crc_ok(sb) is False:
            note += " S-crc!"
        polls.append((t0, cb, sb, note))
        i += 1
    return polls


def report(polls, uniq):
    prev = None
    cu, su = Counter(), Counter()
    for t0, cb, sb, note in polls:
        d = "%7.2f" % ((t0 - prev) * 1e3) if prev is not None else "      -"
        print("%10.3f %s  C %s  S %s %s" % (t0 * 1e3, d, fmt(cb), fmt(sb), note))
        prev = t0
        cu[fmt(cb)] += 1
        su[fmt(sb)] += 1
    if uniq:
        for name, c in (("control", cu), ("status", su)):
            print("\n# unique %s frames: %d" % (name, len(c)))
            for k, n in c.most_common():
                print("#  %6d  %s" % (n, k))


def synth(frames, fs=1e6, period=25.3e-3, clock_err=0.01, seed=1):
    """Build a fake capture: list of (control_bits, status_bits)."""
    rnd = random.Random(seed)
    t, v = [], []
    n_total = int(len(frames) * period * fs) + 2000
    v = [rnd.gauss(0.03, 0.05) for _ in range(n_total)]
    t = [i / fs for i in range(n_total)]
    slew = 4e-6

    def put(t0, bits, per):
        prev = 0.0
        for k, ch in enumerate(bits):
            lvl = 1.4 if ch == "1" else -1.4
            i0, i1 = int((t0 + k * per) * fs), int((t0 + (k + 1) * per) * fs)
            for i in range(i0, i1):
                frac = min(1.0, (t[i] - (t0 + k * per)) / slew)
                v[i] = prev + (lvl - prev) * frac + rnd.gauss(0, 0.05)
            prev = lvl
        return t0 + len(bits) * per

    for n, (cb, sb) in enumerate(frames):
        t0 = 1e-3 + n * period
        tend = put(t0, cb, BIT)
        if sb:
            put(tend + 3 * BIT, sb, BIT * (1 + clock_err))
    return t, v


def selftest():
    rnd = random.Random(7)
    frames = [("000000000000010100010100", "111111110000000010101010")]
    for _ in range(40):
        frames.append(("".join(rnd.choice("01") for _ in range(24)),
                       "".join(rnd.choice("01") for _ in range(24))))
    frames.append(("101010101010101010101010", ""))  # port with no set
    t, v = synth(frames)
    got = decode(t, v)
    ok = len(got) == len(frames) and all(
        g[1] == f[0] and g[2] == f[1] for g, f in zip(got, frames))
    inv = decode(t, v, invert=True)
    flip = str.maketrans("01", "10")
    ok = ok and all(g[1] == f[0].translate(flip) for g, f in zip(inv, frames))
    report(got[:3] + got[-1:], False)
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--ch", default="1", help="1, 2 or diff (ch1-ch2)")
    ap.add_argument("--thr", type=float, default=0.8)
    ap.add_argument("--invert", action="store_true")
    ap.add_argument("--uniq", action="store_true", help="summarise unique frames")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.csv:
        ap.error("need a CSV file or --selftest")
    if a.ch != "diff":
        with open_text(a.csv) as f:
            if "ch1=pin1 ch2=pin2" in f.readline():
                print("decode_atl.py: this is a capture_atl.py file (two wires against "
                      "pin 6); use --ch diff, --ch %s gives garbage" % a.ch, file=sys.stderr)
    t, v = read_csv(a.csv, a.ch)
    if len(t) < 2:
        sys.exit("no samples parsed from %s" % a.csv)
    steps = sorted(t[i + 1] - t[i] for i in range(min(len(t) - 1, 20000)))
    fs = 1 / steps[len(steps) // 2]
    print("# %d samples, %.3f MS/s, %.1f ms" % (len(t), fs / 1e6, (t[-1] - t[0]) * 1e3))
    if fs < 4e5:
        print("# WARNING: under 10 samples per bit; capture at >= 1 MS/s")
    report(decode(t, v, a.thr, a.invert), a.uniq)
    return 0


if __name__ == "__main__":
    sys.exit(main())

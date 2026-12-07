#!/usr/bin/env python3
"""Cut a time window out of a raw data-pair capture and show what is on the wire.

    python3 tools/raw_window.py captures/<id>_<label>.csv.zst T0:T1 [T0:T1 ...] [--samples] [--thr 0.8]

T0, T1 in milliseconds, the time scale of the decoded .txt. The file is streamed
(a .csv.zst is decompressed on the fly, nothing but the windows is kept), so a
149 MB capture costs seconds and no memory. Reading stops after the last window.

For every burst (line driven, |pin1 - pin2| above half the threshold) in a window it
prints, independently of decode_atl.py:

    start time, length in us and in bit times
    trace : one character per sample (2.5 us at 400 kS/s): '#' above +thr (bit 1),
            '_' below -thr (bit 0), '+' / '-' between half and full threshold,
            '.' quiet (inside half the threshold)
    bits  : read on the NOMINAL 25 us grid from the first driven sample, each bit the
            median of the middle 60 % of its cell (decode_atl.py fits the clock to the
            burst length and takes one sample; this does neither); '?' = between
            the thresholds
    word, check byte, CRC verdict when the burst is 24 clean bits
    cells : median differential voltage of each of the first 4 and last 2 bit cells,
            and the median of pin 1 and pin 2 against pin 6 over the whole burst half
            that is high and the half that is low (levels of the driver)

--samples prints every sample of the window instead (ms, pin1, pin2, difference).
--brief prints one line per burst: start (ms), quiet time before it (us), length in
bit times, word and check byte with the CRC verdict (or the raw bits), the weakest
bit cell (smallest |median pin1 - pin2| of any cell, volts), and the four driver levels (pin 1 and pin 2 during a 1, pin 1 and pin 2 during a 0, volts against
pin 6). Use it to compare a suspect frame with its neighbours. It streams, so
`FILE 0:1e9 --brief --thr 0.3` lists every burst of a whole capture.

It never touches hardware. Written 2026-12-07 for the flag-bit census (OPEN.md A-4b).
"""
import sys

BIT = 25e-6


def crc8(data16):
    c = 0xFF
    for b in (data16 >> 8, data16 & 0xFF):
        c ^= b
        for _ in range(8):
            c = ((c << 1) ^ 0x9B) & 0xFF if c & 0x80 else (c << 1) & 0xFF
    return c ^ 0xFF


def open_text(path):
    if path.endswith(".zst"):
        from compression import zstd
        return zstd.open(path, "rt")
    return open(path)


def read_windows(path, wins):
    """Return one list of (t, ch1, ch2) per window; wins = sorted [(t0, t1)] in s."""
    out = [[] for _ in wins]
    k = 0
    with open_text(path) as f:
        for line in f:
            if line[0] not in "-+0123456789.":
                continue
            c = line.find(",")
            t = float(line[:c])
            while k < len(wins) and t > wins[k][1]:
                k += 1
            if k == len(wins):
                break
            if t < wins[k][0]:
                continue
            p = line.split(",")
            out[k].append((t, float(p[1]), float(p[2])))
    return out


def med(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else float("nan")


def find_bursts(s, thr):
    """Index ranges where |diff| > thr/2, joined across quiet gaps under half a bit."""
    half = thr / 2
    res, start, last = [], None, None
    for i, (t, a, b) in enumerate(s):
        if abs(a - b) > half:
            if start is None:
                start = i
            elif t - s[last][0] > 0.5 * BIT:
                res.append((start, last))
                start = i
            last = i
    if start is not None:
        res.append((start, last))
    return res


def read_burst(s, a, b, thr):
    """(duration s, bits on the nominal grid, levels or None, weakest cell in V) for
    one burst. Weakest cell = the smallest |median differential| of any bit cell."""
    dt = (s[b][0] - s[a][0]) / max(b - a, 1) if b > a else 2.5e-6
    dur = s[b][0] - s[a][0] + dt
    bits, weak = [], 9.9
    for k in range(max(1, round(dur / BIT))):
        lo = s[a][0] + (k + 0.2) * BIT
        hi = s[a][0] + (k + 0.8) * BIT
        m = med([s[i][1] - s[i][2] for i in range(a, b + 1) if lo <= s[i][0] <= hi])
        bits.append("1" if m > thr else "0" if m < -thr else "?")
        if abs(m) < weak:
            weak = abs(m)
    hi = [(x[1], x[2]) for x in s[a:b + 1] if x[1] - x[2] > thr]
    lo = [(x[1], x[2]) for x in s[a:b + 1] if x[1] - x[2] < -thr]
    lev = None
    if hi and lo:
        lev = (med([x[0] for x in hi]), med([x[1] for x in hi]),
               med([x[0] for x in lo]), med([x[1] for x in lo]))
    return dur, "".join(bits), lev, weak


def brief_burst(s, a, b, thr, quiet):
    dur, bits, lev, weak = read_burst(s, a, b, thr)
    if len(bits) == 24 and "?" not in bits:
        w, c = int(bits[:16], 2), int(bits[16:], 2)
        word = "%04x %02x %s" % (w, c, "ok " if crc8(w) == c else "BAD")
    else:
        word = bits
    print("%12.4f %9s %6.2f  %-11s %.2f  %s" % (
        s[a][0] * 1e3, "-" if quiet is None else "%.1f" % (quiet * 1e6), dur / BIT, word, weak,
        "%.2f %.2f  %.2f %.2f" % lev if lev else ""))


def brief_stream(path, t0, t1, thr):
    """--brief without holding the window in memory: one burst at a time."""
    half = thr / 2
    cur, prev_end, n_drv = [], None, 0      # n_drv: samples of cur up to the last driven one

    def flush():
        nonlocal cur, prev_end, n_drv
        if n_drv:
            brief_burst(cur, 0, n_drv - 1, thr,
                        None if prev_end is None else cur[0][0] - prev_end)
            prev_end = cur[n_drv - 1][0]
        cur, n_drv = [], 0

    with open_text(path) as f:
        for line in f:
            if line[0] not in "-+0123456789.":
                continue
            p = line.split(",")
            t = float(p[0])
            if t < t0:
                continue
            if t > t1:
                break
            a, b = float(p[1]), float(p[2])
            if n_drv and t - cur[n_drv - 1][0] > 0.5 * BIT:
                flush()
            if abs(a - b) > half:
                cur.append((t, a, b))
                n_drv = len(cur)
            elif n_drv:
                cur.append((t, a, b))       # a dip inside a burst: kept if the burst goes on
    flush()


def show_burst(s, a, b, thr):
    dt = (s[b][0] - s[a][0]) / max(b - a, 1) if b > a else 2.5e-6
    dur = s[b][0] - s[a][0] + dt
    n = max(1, round(dur / BIT))
    tr = []
    for i in range(a, b + 1):
        d = s[i][1] - s[i][2]
        tr.append("#" if d > thr else "_" if d < -thr else
                  "+" if d > thr / 2 else "-" if d < -thr / 2 else ".")
    bits, cells = [], []
    for k in range(n):
        lo = s[a][0] + (k + 0.2) * BIT
        hi = s[a][0] + (k + 0.8) * BIT
        xs = [s[i][1] - s[i][2] for i in range(a, b + 1) if lo <= s[i][0] <= hi]
        m = med(xs)
        cells.append(m)
        bits.append("1" if m > thr else "0" if m < -thr else "?")
    bits = "".join(bits)
    verdict = ""
    if n == 24 and "?" not in bits:
        w, c = int(bits[:16], 2), int(bits[16:], 2)
        verdict = "  word %04x check %02x  CRC %s" % (
            w, c, "ok" if crc8(w) == c else "WRONG (expect %02x)" % crc8(w))
    print("  burst at %.4f ms, %.1f us = %.2f bit times -> %d bits%s"
          % (s[a][0] * 1e3, dur * 1e6, dur / BIT, n, verdict))
    print("    bits  " + bits)
    per = max(1, round(BIT / dt))
    print("    trace " + " ".join("".join(tr[i:i + per]) for i in range(0, len(tr), per)))
    print("    cells first 4: %s   last 2: %s  (V, pin1 - pin2)"
          % (" ".join("%+.2f" % x for x in cells[:4]), " ".join("%+.2f" % x for x in cells[-2:])))
    hi = [(x[1], x[2]) for x in s[a:b + 1] if x[1] - x[2] > thr]
    lo = [(x[1], x[2]) for x in s[a:b + 1] if x[1] - x[2] < -thr]
    if hi and lo:
        print("    levels: bit 1 pin1 %.2f pin2 %.2f; bit 0 pin1 %.2f pin2 %.2f (V against pin 6)"
              % (med([x[0] for x in hi]), med([x[1] for x in hi]),
                 med([x[0] for x in lo]), med([x[1] for x in lo])))


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    opts = sys.argv[1:]
    if len(args) < 2 or "--help" in opts or "-h" in opts:
        print(__doc__)
        return 0 if ("--help" in opts or "-h" in opts) else 2
    thr = 0.8
    if "--thr" in opts:
        thr = float(opts[opts.index("--thr") + 1])
        args = [x for x in args if x != opts[opts.index("--thr") + 1]]
    path = args[0]
    try:
        wins = sorted((float(x.split(":")[0]) / 1e3, float(x.split(":")[1]) / 1e3) for x in args[1:])
    except (ValueError, IndexError):
        print(__doc__)
        return 2
    if "--brief" in opts:
        for t0, t1 in wins:
            print("== window %.3f to %.3f ms" % (t0 * 1e3, t1 * 1e3))
            print("#   start_ms  quiet_us   bits  word ck crc weak  1:pin1 pin2  0:pin1 pin2")
            brief_stream(path, t0, t1, thr)
        return 0
    for (t0, t1), s in zip(wins, read_windows(path, wins)):
        print("== window %.3f to %.3f ms: %d samples" % (t0 * 1e3, t1 * 1e3, len(s)))
        if "--samples" in opts:
            for t, a, b in s:
                print("%12.4f %6.3f %6.3f %+6.3f" % (t * 1e3, a, b, a - b))
            continue
        prev_end = None
        for a, b in find_bursts(s, thr):
            if prev_end is not None:
                print("  quiet for %.1f us" % ((s[a][0] - prev_end) * 1e6))
            show_burst(s, a, b, thr)
            prev_end = s[b][0]
    return 0


if __name__ == "__main__":
    sys.exit(main())

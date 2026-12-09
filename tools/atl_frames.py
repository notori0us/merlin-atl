#!/usr/bin/env python3
"""Build the control-word streams a signal generator would play to a set. No hardware.

Rung 0 of DRIVE-AD3-DRAFT.md (a draft, not agreed): this file touches no device. It
turns a list of control words into the two output voltages (W1 to pin 1, W2 to pin 2),
decodes those samples again with decode_atl.decode() and writes the word file only if
every word comes back. A driver that plays such a file does not exist yet.

    python3 tools/atl_frames.py replay captures/NAME.txt [--out FILE.words]
    python3 tools/atl_frames.py filler --polls 400 [--no-phase] [--out FILE.words]

replay: the control column of a decoded capture, one word per 25 ms poll, as the 410
sent it (lamps, alerts and all). Lines the decoder flagged are not sent: a damaged
control frame becomes the filler 0100, the stray reply line after it is dropped, and
a missing poll is filled with 0100. Each of these is counted in the summary.
filler: 0100, with the phase bit (1100) for 20 polls in every 40 unless --no-phase.

Word file: comment lines starting with '#', then one 4-digit hex word per poll.
Levels: idle both outputs at --idle (2.35 V); a 1 is W1 = idle + amp, W2 = idle - amp;
the wire gets half the difference into the set's 300 ohm with 150 ohm in each lead,
so --amp 1.45 copies the 410 (PROTOCOL.md 2.1). 400 kS/s, 10 samples per bit.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode_atl import crc8, decode  # noqa: E402

FS = 400_000            # samples per second, the rate the captures use
PER_BIT = 10            # 25 us
PER_POLL = 10_000       # 25.00 ms
FILLER = 0x0100
LINE = re.compile(r"^\s*([\d.]+)\s+(\S+)\s+C (\S+)(?: (\S+))?\s+S (.*)$")


def frame_bits(word):
    return format(word, "016b") + format(crc8(word), "08b")


def poll_samples(word, amp, idle):
    """(w1, w2) for one poll: 24 bits, then idle. Lists of PER_POLL volts."""
    w1, w2 = [], []
    for b in frame_bits(word):
        s = amp if b == "1" else -amp
        w1 += [idle + s] * PER_BIT
        w2 += [idle - s] * PER_BIT
    pad = [idle] * (PER_POLL - len(w1))
    return w1 + pad, w2 + pad


def check(words, amp, idle):
    """Decode the samples of every poll; return the list of mismatches."""
    bad, lo, hi = [], idle, idle
    t, v = [], []
    margin = 40                      # idle samples kept around each frame
    for n, w in enumerate(words):
        w1, w2 = poll_samples(w, amp, idle)
        lo, hi = min(lo, min(w1), min(w2)), max(hi, max(w1), max(w2))
        base = n * PER_POLL
        if n == 0:
            t += [(base - margin + i) / FS for i in range(margin)]
            v += [0.0] * margin
        k = 24 * PER_BIT + margin
        t += [(base + i) / FS for i in range(k)]
        v += [(a - b) / 2 for a, b in zip(w1[:k], w2[:k])]   # what the wire gets
    got = decode(t, v)
    if len(got) != len(words):
        bad.append("decoded %d polls, script has %d" % (len(got), len(words)))
    prev = None
    for n, (g, w) in enumerate(zip(got, words)):
        t0, cb = g[0], g[1]
        if cb != frame_bits(w):
            bad.append("poll %d: sent %04x, decoded %s" % (n, w, cb))
        if prev is not None and abs((t0 - prev) - PER_POLL / FS) > 1e-6:
            bad.append("poll %d: period %.4f ms" % (n, (t0 - prev) * 1e3))
        prev = t0
    return bad, lo, hi


def words_from_txt(path):
    """Control words of a decoded capture, on the 25 ms grid. Returns (words, notes)."""
    words, notes = [], {"damaged -> 0100": 0, "stray line dropped": 0,
                        "missing poll -> 0100": 0}
    prev_t = None
    for line in open(path):
        m = LINE.match(line)
        if not m:
            continue
        t_ms, cw, cc = float(m.group(1)), m.group(3), m.group(4)
        flags = m.group(5)
        if prev_t is not None:
            gap = t_ms - prev_t
            if gap < 12.5:                       # the reply of a damaged frame
                notes["stray line dropped"] += 1
                continue
            for _ in range(round(gap / 25.0) - 1):
                words.append(FILLER)
                notes["missing poll -> 0100"] += 1
        prev_t = t_ms
        ok = (cc is not None and re.fullmatch(r"[0-9a-f]{4}", cw)
              and "crc!" not in flags.replace("S-crc!", "") and "len=" not in flags
              and crc8(int(cw, 16)) == int(cc, 16))
        if ok:
            words.append(int(cw, 16))
        else:
            words.append(FILLER)
            notes["damaged -> 0100"] += 1
    return words, notes


def filler_words(polls, phase):
    return [0x1100 if phase and (n // 20) % 2 else FILLER for n in range(polls)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=["replay", "filler"])
    ap.add_argument("txt", nargs="?", help="decoded capture (replay)")
    ap.add_argument("--polls", type=int, default=400)
    ap.add_argument("--no-phase", action="store_true")
    ap.add_argument("--amp", type=float, default=1.45)
    ap.add_argument("--idle", type=float, default=2.35)
    ap.add_argument("--out")
    a = ap.parse_args()

    if a.mode == "replay":
        if not a.txt:
            ap.error("replay needs a decoded capture .txt")
        words, notes = words_from_txt(a.txt)
        source = "replay of " + os.path.basename(a.txt)
    else:
        words, notes = filler_words(a.polls, not a.no_phase), {}
        source = "filler, %d polls%s" % (a.polls, "" if not a.no_phase else ", no phase bit")
    if not words:
        sys.exit("no control words found")

    bad, lo, hi = check(words, a.amp, a.idle)
    print("%s: %d polls = %.1f s, %d different words" % (
        source, len(words), len(words) * 0.025, len(set(words))))
    for k, n in notes.items():
        print("  %-22s %d" % (k, n))
    print("  outputs %.2f to %.2f V, wire +/-%.2f V around %.2f V" % (lo, hi, a.amp, a.idle))
    if lo < 0 or hi > 4.5:
        bad.append("an output leaves 0 to 4.5 V")
    if bad:
        print("CHECK FAILED, nothing written:")
        for b in bad[:20]:
            print("  " + b)
        return 1
    print("  check: every word decodes back, period 25.000 ms")
    if a.out:
        with open(a.out, "w") as f:
            f.write("# %s\n# amp %.3f V, idle %.3f V, %d S/s, checked by atl_frames.py\n"
                    % (source, a.amp, a.idle, FS))
            f.write("\n".join("%04x" % w for w in words) + "\n")
        print("  wrote " + a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

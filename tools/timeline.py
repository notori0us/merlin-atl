#!/usr/bin/env python3
"""Timeline of a decoded data-pair capture: one line per change, plus every alert word.

Input is a decoded capture (captures/<id>_<label>.txt, written by capture_atl.py in
the format of decode_atl.py). Needs only the standard library: run with python3.

    python3 tools/timeline.py [--hide-scan] FILE.txt [T0 [T1]]
    python3 tools/timeline.py --alerts FILE.txt [FILE.txt ...] [T0 [T1]]

Default output, one line per poll in which something happened (time in seconds):

    S old->new          the set's status word changed ("-" = no reply)
    C AA=V (was W)      control word wrote value V to address AA (lamps 81-8A, 91-9C,
                        A1-AC, 8E, 8F; audio control 18; 19, 80, 90, A0), and it differs
                        from the last value written there ("-" = first write in the file)
    C ALERT XY          alert word 0x00XY (ring, beep); EVERY one is printed, also repeats
    C alert 00 (was XY) the first 0x0000 word after an alert, unless the next poll is
                        another alert (the control unit sends 0x0000 one poll before
                        every alert word; that one is not printed)
    C top bits WWWW     control word with any of bits 15-13 set
    C? ... / S? ...     a frame that is not 24 clean bits (plug transient, glitch,
                        burst cut off by the end of the recording): not used as data
    ?? stray burst ...  a decoder line less than 5 ms after the previous one: a piece
                        of the same poll (usually the set's reply after a damaged
                        control frame), not a poll of its own: not used as data

T0 T1 (seconds) limit what is printed; lamps and status are tracked from the start of
the file, so the window does not open with a false "(was -)" scan.
--hide-scan drops the items that are the first write of 0 to an address ("=0 (was
-)": the first lamp scan, and 80 / 90 / A0 = 0 on first entering program mode) and
nothing else. Use it in place of the old `| grep -v "=0 (was -)"`, which deleted the
whole line and with it any status change that shared the line.
--alerts prints only the alert words: time, seconds since the previous alert word,
code, and a note ("00" lines are the first 0x0000 after an alert, with the seconds
since that alert: the length of a signal beep, or when ringing stopped). It replaces
the awk one-liner that used to be in CLAUDE.md. With several files every line starts
with the capture id, so `timeline.py --alerts captures/*.txt | awk '$4=="0A"'` finds
a code in all captures.

Limits: no key, lamp or alert names (look them up in PROTOCOL.md); bit 12 (the phase
clock) is ignored; fillers (address 10) are never printed.
"""
import argparse
import os
import re
import sys

HEX4 = re.compile(r"[0-9a-f]{4}\Z")
HEX2 = re.compile(r"[0-9a-f]{2}\Z")
STRAY_MS = 5.0   # a line this soon after the previous one is not a new poll (polls: 25 ms)


def parse(path):
    """Return the polls of a decoded capture as dicts, in file order.

    Keys: t (s), dt (ms or None), c / s (int for a clean 24-bit frame, None otherwise),
    craw / sraw (the text as decoded), flags (len=, undef=, bit=, no-reply, crc notes),
    stray (True if the line follows the previous one by less than STRAY_MS).
    """
    polls = []
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            p = line.split()
            if len(p) < 5 or "C" not in p or "S" not in p:
                continue
            try:
                t = float(p[0]) / 1000
            except ValueError:
                continue
            try:
                dt = float(p[1])
            except ValueError:
                dt = None
            ci, si = p.index("C"), p.index("S")
            ctok, stok = p[ci + 1:si], p[si + 1:]
            c = craw = s = sraw = None
            if len(ctok) == 2 and HEX4.match(ctok[0]) and HEX2.match(ctok[1]):
                c = int(ctok[0], 16)
            craw = " ".join(ctok) or "-"
            if len(stok) >= 2 and HEX4.match(stok[0]) and HEX2.match(stok[1]):
                s, sraw, flags = int(stok[0], 16), stok[0], stok[2:]
            else:
                sraw, flags = (stok[0] if stok else "-"), stok[1:]
            polls.append(dict(t=t, dt=dt, c=c, craw=craw, s=s, sraw=sraw,
                              flags=" ".join(flags),
                              stray=dt is not None and dt < STRAY_MS))
    return polls


def is_alert(w):
    """Clean control word of the alert family 0x00XY (bit 12 ignored), XY != 00."""
    return w is not None and (w & 0xEF00) == 0 and (w & 0xFF) != 0


def is_zero(w):
    return w is not None and (w & 0xEFFF) == 0


def events(polls):
    """Yield (t, [items]) per poll with something to report; items are (kind, text).

    kind: "S" status, "C" address write, "A" alert, "Z" alert zero word, "X" other.
    """
    real = [p for p in polls if not p["stray"]]
    nxt = {id(p): (real[i + 1] if i + 1 < len(real) else None)
           for i, p in enumerate(real)}
    last_s = None          # status as text, None before the first poll
    lamps = {}
    last_alert = None      # None before any alert-family word, else the last code
    prev_c = None          # control word of the previous real poll
    for p in polls:
        out = []
        if p["stray"]:
            out.append(("X", ("?? stray burst +%.2f ms, not a poll: C %s S %s %s" % (
                p["dt"], p["craw"], p["sraw"], p["flags"])).rstrip()))
            yield p["t"], out
            continue
        c = p["c"]
        # status: tracked on real polls only; junk is shown but does not change state
        if p["s"] is not None or (p["sraw"] == "-" and c is not None):
            if p["sraw"] != last_s:
                out.append(("S", "S %s->%s" % (last_s, p["sraw"])))
                last_s = p["sraw"]
        elif p["sraw"] != "-":
            out.append(("X", "S? " + p["sraw"]))
        # control word
        if c is None:
            out.append(("X", ("C? %s %s" % (p["craw"], p["flags"])).rstrip()))
        elif "C-crc!" in p["flags"]:
            out.append(("X", "C? %04x C-crc!" % c))
        else:
            if c >> 13:
                out.append(("X", "C top bits %04x" % c))
            addr, val = (c >> 4) & 0xFF, c & 0xF
            if is_alert(c) or is_zero(c):
                code = c & 0xFF
                if code:
                    # every genuine alert word in the captures follows a 0x0000 word
                    note = "" if is_zero(prev_c) else (
                        " (no 0000 one poll before: check the raw lines)")
                    out.append(("A", "C ALERT %02X%s" % (code, note)))
                    last_alert = code
                else:
                    n = nxt[id(p)]
                    if last_alert != 0 and not (n and is_alert(n["c"])) and not c >> 13:
                        out.append(("Z", "C alert 00 (was %s)" % (
                            "-" if last_alert is None else "%02X" % last_alert)))
                    if last_alert is None or not (n and is_alert(n["c"])):
                        last_alert = 0
            elif not (addr == 0x10 and val == 0):
                if lamps.get(addr) != val:
                    out.append(("C", "C %02X=%X (was %s)" % (
                        addr, val, "%X" % lamps[addr] if addr in lamps else "-")))
                    lamps[addr] = val
        if "S-crc!" in p["flags"]:
            out.append(("X", "S-crc!"))
        prev_c = c
        if out:
            yield p["t"], out


def timeline(path, t0, t1, hide_scan):
    for t, out in events(parse(path)):
        if not t0 <= t <= t1:
            continue
        if hide_scan:
            out = [o for o in out if not o[1].endswith("=0 (was -)")
                   and o[1] != "C alert 00 (was -)"]
        if out:
            print("%8.3f  %s" % (t, "; ".join(text for _, text in out)))


def alerts(path, t0, t1, prefix=""):
    """List alert words: time, seconds since the previous alert word, code, note."""
    prev_t = None
    last = None     # (code, t) of the last alert, for the stop line
    n = 0
    for t, out in events(parse(path)):
        for kind, text in out:
            if kind == "A":
                code = text.split()[2]
                note = text.split("(", 1)[1].rstrip(")") if "(" in text else ""
                if t0 <= t <= t1:
                    d = "%8.3f" % (t - prev_t) if prev_t is not None else "       -"
                    print(("%s%9.3f %s  %s  %s" % (prefix, t, d, code, note)).rstrip())
                    n += 1
                prev_t, last = t, (code, t)
            elif kind == "Z" and last is not None and t0 <= t <= t1:
                print("%s%9.3f %8.3f  00  first 0000 after %s" % (
                    prefix, t, t - last[1], last[0]))
    return n


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
        usage="timeline.py [--hide-scan] FILE.txt [T0 [T1]]\n"
              "       timeline.py --alerts FILE.txt [FILE.txt ...] [T0 [T1]]")
    ap.add_argument("args", nargs="+", metavar="FILE.txt [T0 [T1]]",
                    help="decoded capture(s); optional start and end time in seconds")
    ap.add_argument("--alerts", action="store_true", help="list alert words only")
    ap.add_argument("--hide-scan", action="store_true",
                    help='drop the "=0 (was -)" items (first write of 0 to an address)')
    a = ap.parse_args()
    files, nums = [], []
    for x in a.args:
        try:
            nums.append(float(x))
        except ValueError:
            files.append(x)
    if not files or len(nums) > 2 or (len(files) > 1 and not a.alerts):
        ap.error("give one decoded .txt file (several only with --alerts) and at most T0 T1")
    for f in files:
        if not os.path.isfile(f):
            ap.error("no such file: %s" % f)
        if f.endswith((".csv", ".csv.zst")):
            ap.error("%s is the raw sample file; give the decoded .txt" % f)
    t0 = nums[0] if nums else 0.0
    t1 = nums[1] if len(nums) > 1 else 1e9
    if a.alerts:
        many = len(files) > 1
        print("#%s     t_s   +prev_s code note" % (" capture id       " if many else ""))
        for f in files:
            # with several files each line starts with the capture id, so grep works
            n = alerts(f, t0, t1, os.path.basename(f)[:17] + " " if many else "")
            if n == 0 and not many:
                print("# no alert words")
        return 0
    timeline(files[0], t0, t1, a.hide_scan)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)

#!/usr/bin/env python3
"""Census of the top bits (15 and 14) of control and status words, for OPEN.md A-2 / A-4b.

    python3 tools/flag_census.py [captures/*.txt]            the census from the decoded files
    python3 tools/flag_census.py --raw DIR [captures/*.txt]  the same, plus the raw-level tables

Without file arguments it reads every captures/*.txt. It prints, in this order:

  1. every decoded line that carries a 24-bit word with bit 15 or 14 set, in either
     column, grouped into runs of consecutive lines, each run with the three lines
     before and after it (decoder artefacts included) and a bucket:
       power-up     0x9000 run, nothing answers
       unplug       run of unanswered flagged words after a set stopped answering
       plug-in      within 3 lines of the first reply after a stretch without replies
       answered     everything else (the cases A-2 is about)
     A "lone burst" line (less than 5 ms after the line before; the set's reply printed
     in the C column, see tools/README.md section 3) is read as a status word.
  2. every attach (first reply after 2 or more clean polls without one) with its first
     status word, to show how many first replies are flagged.
  3. every irregular line (len=, undef=, bit=, crc flags, a lone burst, a poll that is
     not 25.00 +/- 0.03 ms after the one before), sorted into: edge of the recording,
     transient (within 6 lines of a clean poll that nobody answered, or of a gap over
     30 ms: plug-in, unplug, power-up), mid-stream (a set is answering throughout); and whether a flagged word follows within 3 polls.
  4. totals.

--raw DIR adds what the decoded files cannot show. DIR holds one listing per capture,
named <id>.txt, made from the raw samples with a 0.3 V threshold:

    mkdir -p DIR
    for f in captures/*.csv.zst; do b=$(basename $f); \\
      python3 tools/raw_window.py $f 0:1e9 --brief --thr 0.3 > DIR/${b:0:17}.txt; done

(about 5 minutes on one core for all 124 captures; they can run in parallel). From
these it prints: the bursts that are still not a clean 24-bit frame with a good check
byte; the answered control frames by weakest bit cell and what followed each class;
the flagged exchanges with the weakness of the frame before; the reply delays.

Reads files only. Written 2026-12-07.
"""
import glob
import os
import re
import sys
from collections import Counter, defaultdict

HEX4 = re.compile(r"^[0-9a-f]{4}$")
HEX2 = re.compile(r"^[0-9a-f]{2}$")


def parse(line):
    """-> dict(t, dt, c, cc, s, sc, flags). c/s = word text; cc/sc = check byte or None
    (None means the column is raw bits or '-')."""
    t = line.split()
    d = dict(t=float(t[0]), dt=None if t[1] == "-" else float(t[1]))
    assert t[2] == "C", line
    i = 3
    d["c"] = t[i]
    i += 1
    d["cc"] = None
    if t[i] != "S":
        d["cc"] = t[i]
        i += 1
    assert t[i] == "S", line
    i += 1
    d["s"] = t[i]
    i += 1
    d["sc"] = None
    if i < len(t) and HEX2.match(t[i]) and HEX4.match(d["s"]):
        d["sc"] = t[i]
        i += 1
    d["flags"] = t[i:]
    return d


def load(path):
    rows = []
    for n, line in enumerate(open(path), 1):
        if line.startswith("#") or not line.strip():
            continue
        d = parse(line)
        d["n"], d["text"] = n, line.rstrip()
        # a lone burst right after another line is the set's reply, not a control word
        d["stray"] = d["dt"] is not None and d["dt"] < 5.0
        d["junk"] = any(f.startswith(("len=", "undef=", "bit=", "C-crc", "S-crc")) for f in d["flags"])
        d["cw"] = int(d["c"], 16) if d["cc"] and not d["stray"] else None
        d["sw"] = int(d["s"], 16) if d["sc"] else (int(d["c"], 16) if d["cc"] and d["stray"] else None)
        d["answered"] = d["s"] != "-" or d["stray"]
        rows.append(d)
    return rows


def top(w):
    return 0 if w is None else w >> 14


def cid_of(path):
    return os.path.basename(path)[:17]


def census(paths):
    tot = Counter()
    for path in paths:
        cid = cid_of(path)
        rows = load(path)
        tot["lines"] += len(rows)
        tot["captures"] += 1
        flagged = [i for i, r in enumerate(rows) if top(r["cw"]) or top(r["sw"])]
        # attach points: first reply after 2 or more clean polls without one
        attach = []
        for i, r in enumerate(rows):
            if i >= 2 and all(rows[j]["s"] == "-" and not rows[j]["junk"] for j in range(i - 2, i)):
                nxt = rows[i + 1] if i + 1 < len(rows) else None
                if r["sc"] or (r["junk"] and r["s"] != "-" and nxt and nxt["stray"] and nxt["sw"] is not None):
                    attach.append(i)
        # --- 1. runs
        runs = []
        for i in flagged:
            if runs and i - runs[-1][-1] <= 1:
                runs[-1].append(i)
            else:
                runs.append([i])
        for run in runs:
            a, b = run[0], run[-1]
            rr = [rows[i] for i in run]
            if all(r["cw"] is not None and (r["cw"] & 0xEFFF) == 0x8000 and r["s"] == "-" for r in rr):
                bucket = "power-up"
            elif all(r["s"] == "-" and not r["stray"] for r in rr) and len(rr) >= 8:
                bucket = "unplug"
            elif any(abs(i - k) <= 3 for i in run for k in attach) or \
                    any(rows[j]["s"] == "-" and not rows[j]["stray"] and not rows[j]["junk"]
                        for j in range(max(0, a - 3), a)):
                bucket = "plug-in"
            else:
                bucket = "answered"
            tot["runs " + bucket] += 1
            for r in rr:
                tot["lines " + bucket] += 1
                if top(r["cw"]):
                    tot["C top=%s %s" % (format(top(r["cw"]), "02b"), bucket)] += 1
                if top(r["sw"]):
                    tot["S top=%s %s" % (format(top(r["sw"]), "02b"), bucket)] += 1
            print("\n[%s] %s  lines %d-%d  (%d flagged line%s)" % (
                bucket, cid, rows[a]["n"], rows[b]["n"], len(run), "" if len(run) == 1 else "s"))
            for j in range(max(0, a - 3), min(len(rows), b + 4)):
                r = rows[j]
                mark = ">" if j in run else " "
                print("  %s %5d %s" % (mark, r["n"], r["text"]))
        # --- 2. attaches
        for i in attach:
            r = rows[i]
            tot["attaches"] += 1
            first_sw = r["sw"]
            if first_sw is None:            # damaged first poll: the reply is the lone burst after it
                first_sw = rows[i + 1]["sw"]
            if top(first_sw):
                tot["attaches with a flagged first reply"] += 1
            ATT.append("%s line %5d  t %10.3f ms  C %-8s first reply %s%s" % (
                cid, r["n"], r["t"], r["c"], "%04x" % first_sw if first_sw is not None else r["s"],
                "  <- flagged" if top(first_sw) else ""))
        # --- 3. irregular lines
        change = set()      # lines where the port changes state, or the 410 pauses
        for i in range(len(rows)):
            if rows[i]["s"] == "-" and not rows[i]["stray"] and not rows[i]["junk"]:
                change.add(i)               # a clean poll that nobody answered
            if rows[i]["dt"] is not None and rows[i]["dt"] > 30.0:
                change.add(i)
        for i, r in enumerate(rows):
            odd = r["junk"] or r["stray"] or (r["dt"] is not None and abs(r["dt"] - 25.0) > 0.03)
            if not odd:
                continue
            if i == 0 or i == len(rows) - 1 or (i == 1 and (rows[0]["junk"] or rows[0]["s"] == "-")):
                kind = "edge"
            elif any(abs(i - k) <= 6 for k in change):
                kind = "transient"
            else:
                kind = "mid-stream"
            after = any(top(rows[j]["cw"]) or top(rows[j]["sw"])
                        for j in range(i, min(len(rows), i + 4)))
            tot["irregular lines " + kind] += 1
            if kind == "mid-stream":
                tot["irregular mid-stream lines, flag within 3 polls: %s" % ("yes" if after else "no")] += 1
            ODD.append("%-10s %s %5d %s%s" % (kind, cid, r["n"], r["text"][:120],
                                             "   <- flag within 3 polls" if after else ""))
    return tot


ATT, ODD = [], []


# ---------------------------------------------------------------- raw listings

def raw_load(path):
    out = []
    for line in open(path):
        if line[0] in "#=" or not line.strip():
            continue
        t = line.split()
        b = dict(t=float(t[0]), q=None if t[1] == "-" else float(t[1]), n=float(t[2]))
        if len(t) > 5 and t[5] in ("ok", "BAD"):
            b.update(w=int(t[3], 16), ok=t[5] == "ok", bits=None)
            rest = t[6:]
        else:
            b.update(w=None, ok=False, bits=t[3])
            rest = t[4:]
        b["weak"] = float(rest[0]) if rest else 0.0
        out.append(b)
    return out


def raw_polls(bursts):
    """Pair a burst with the next one when under 250 us of quiet lies between."""
    polls, i = [], 0
    while i < len(bursts):
        c, s = bursts[i], None
        if i + 1 < len(bursts) and bursts[i + 1]["q"] is not None and bursts[i + 1]["q"] < 250:
            s = bursts[i + 1]
            i += 1
        polls.append((c, s))
        i += 1
    return polls


def wtxt(b):
    if b is None:
        return "-"
    return "%04x" % b["w"] if b["ok"] else b["bits"][:30]


def raw_tables(rawdir):
    files = sorted(glob.glob(os.path.join(rawdir, "*.txt")))
    print("\n\n=== 5. raw listings (%s, %d captures, threshold as listed there) ===" % (rawdir, len(files)))
    nb = 0
    notclean, flagged, gaps = [], [], Counter()
    bins = [(0, 0.5), (0.5, 0.65), (0.65, 0.8), (0.8, 0.9), (0.9, 1.0), (1.0, 1.1), (1.1, 99)]
    tab = defaultdict(lambda: [0, 0, 0, 0])
    weaklist = []
    for path in files:
        cid = os.path.basename(path)[:-4]
        bursts = raw_load(path)
        nb += len(bursts)
        polls = raw_polls(bursts)
        for k, (c, s) in enumerate(polls):
            for who, x in (("C", c), ("S", s)):
                if x is not None and not x["ok"]:
                    notclean.append("%s %s %12.3f ms  %5.1f bit times  %s  weakest %.2f V" % (
                        cid, who, x["t"], x["n"], x["bits"][:40] if x["bits"] else "CRC wrong", x["weak"]))
            if s is not None and s["ok"]:
                gaps[bool(s["w"] & 0xC000), s["q"]] += 1
            c24 = c["ok"] or (c["bits"] is not None and len(c["bits"]) == 24)
            nxt = polls[k + 1][0] if k + 1 < len(polls) else None
            nxt15 = nxt is not None and ((nxt["ok"] and nxt["w"] & 0x8000) or
                                         (nxt["bits"] is not None and len(nxt["bits"]) == 24 and nxt["bits"][0] in "1?"))
            c15 = (c["ok"] and c["w"] & 0x8000) or (c["bits"] is not None and len(c["bits"]) == 24 and c["bits"][0] in "1?")
            if c24 and s is not None:
                for b in bins:
                    if b[0] <= c["weak"] < b[1]:
                        break
                r = tab[b]
                r[0] += 1
                if s["ok"] and s["w"] & 0x8000:
                    r[1] += 1
                if s["ok"] and s["w"] & 0x4000:
                    r[2] += 1
                if nxt15:
                    r[3] += 1
                if c["weak"] < 0.8:
                    weaklist.append("%s %12.3f ms  C %-24s weakest %.2f V  S %s after %s us  next C %s" % (
                        cid, c["t"], wtxt(c), c["weak"], wtxt(s), s["q"], wtxt(nxt)))
            if s is not None and (c15 or (s["ok"] and s["w"] & 0xC000)):
                pc, ps = polls[k - 1] if k else (None, None)
                flagged.append("%s %12.3f ms  C %-24s weakest %.2f  S %s after %5.1f us | poll before: C %s weakest %.2f, S %s%s" % (
                    cid, c["t"], wtxt(c), c["weak"], wtxt(s), s["q"], wtxt(pc), pc["weak"] if pc else 0,
                    wtxt(ps), " weakest %.2f after %s us" % (ps["weak"], ps["q"]) if ps else ""))
    print("bursts: %d" % nb)
    print("\n5a. bursts that are not a clean 24-bit frame with a good check byte: %d" % len(notclean))
    for x in notclean:
        print("  " + x)
    print("\n5b. answered control frames (24 bits) by weakest bit cell |pin1 - pin2|:")
    print("  weakest cell (V)    frames   reply has S15   reply has S14   next control word has C15")
    for b in bins:
        r = tab[b]
        print("  %4.2f - %-5s      %8d   %8d        %8d        %8d" % (
            b[0], "%.2f" % b[1] if b[1] < 99 else "up", r[0], r[1], r[2], r[3]))
    print("\n5c. answered control frames with a cell under 0.8 V (the decoder's threshold): %d" % len(weaklist))
    for x in weaklist:
        print("  " + x)
    print("\n5d. answered exchanges with a top bit in either word (raw reading):")
    for x in flagged:
        print("  " + x)
    print("\n5e. quiet time between control frame and reply (us): count")
    for fl in (False, True):
        g = sorted((q, n) for (f, q), n in gaps.items() if f == fl)
        tot = sum(n for q, n in g)
        if fl:
            print("  flagged replies (%d): %s" % (tot, ", ".join("%.1f: %d" % x for x in g)))
        else:
            lo = min(q for q, n in g)
            hi = max(q for q, n in g)
            over = sum(n for q, n in g if q > 105)
            print("  unflagged replies (%d): %.1f to %.1f us; above 105 us: %d" % (tot, lo, hi, over))


def main():
    args = sys.argv[1:]
    if "--help" in args or "-h" in args:
        print(__doc__)
        return 0
    rawdir = None
    if "--raw" in args:
        k = args.index("--raw")
        if k + 1 >= len(args):
            print(__doc__)
            return 2
        rawdir = args[k + 1]
        del args[k:k + 2]
    paths = sorted(args) if args else sorted(glob.glob("captures/*.txt"))
    paths = [p for p in paths if p.endswith(".txt") and not p.endswith("INDEX.txt")]
    if not paths:
        print("no decoded captures found; run from the project folder")
        return 2
    print("=== 1. lines with bit 15 or 14 set in a decoded word ('>' marks them) ===")
    tot = census(paths)
    print("\n\n=== 2. attaches: first reply after 2 or more clean polls without one ===")
    for x in ATT:
        print("  " + x)
    print("\n\n=== 3. irregular decoder lines ===")
    for x in ODD:
        print("  " + x)
    print("\n\n=== 4. totals ===")
    for k in sorted(tot):
        print("  %-60s %d" % (k, tot[k]))
    if rawdir:
        raw_tables(rawdir)
    return 0


if __name__ == "__main__":
    sys.exit(main())

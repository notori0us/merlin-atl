"""How does the lamp scan move in time? (OPEN.md A-21)

Follows the scan order (PROTOCOL.md 4.1) through decoded captures and reports every
place where the gap between two consecutive scan words is not 2 polls per slot.

    python3 tools/scan_gaps.py                      all captures: counts by (extra polls, command words between)
    python3 tools/scan_gaps.py 2026-12-06_163143    one capture: every deviation with its time

Written 2026-12-08 while building the emulators; a first look, not a finished study.
Reads captures/*.txt, writes nothing. Run from the project folder.
"""
import sys, glob, os, collections
sys.path.insert(0, "tools"); sys.path.insert(0, ".")
import timeline
from emu import words as W
SCAN = W.SCAN
def slotname(x): return "--" if x is None else ("00" if x == "ZERO" else "%02X" % x)
def analyse(path, verbose):
    polls = [p for p in timeline.parse(path) if not p["stray"]]
    pos = None; last_i = None; out = []
    stat = None
    last_change = None
    for i, p in enumerate(polls):
        s = p["s"]
        if s is not None and s != stat:
            last_change = i; stat = s
        c = p["c"]
        if c is None or c & 0xC000: pos = None; continue
        addr, val = W.split(c & 0xEFFF)
        w = "ZERO" if (c & 0xEFFF) == 0 else (addr if addr >= 0x18 and addr != 0x10 else None)
        if w is None: continue      # filler or alert
        if pos is None:
            if w in SCAN and w == 0x19: pos = SCAN.index(0x19); last_i = i
            continue
        # find w ahead in the scan within 6 slots
        for k in range(1, 7):
            if SCAN[(pos + k) % 44] == w:
                gap = i - last_i
                extra = gap - 2 * k
                # was anything non-scan in between?
                between = polls[last_i + 1:i]
                nonfill = sum(1 for q in between if q["c"] is not None and (q["c"] & 0xEFFF) != 0x0100)
                if extra != 0:
                    out.append((i, extra, k, nonfill, None if last_change is None else i - last_change))
                pos = (pos + k) % 44; last_i = i
                break
    return out, len(polls)
tot = collections.Counter()
files = sorted(glob.glob("captures/*.txt"))
sel = sys.argv[1:] 
for f in files:
    if sel and not any(x in f for x in sel): continue
    try: out, n = analyse(f, bool(sel))
    except Exception as e: continue
    for i, extra, k, nonfill, since in out:
        tot[(extra, nonfill)] += 1
        if sel: print("%8.3f s  extra %+d polls over %d slots, %d non-filler words between, status change %s polls before" % (i*0.025, extra, k, nonfill, since))
if not sel:
    for (extra, nf), c in sorted(tot.items(), key=lambda x: -x[1])[:40]: print("extra %+3d polls, %2d words between: %d" % (extra, nf, c))

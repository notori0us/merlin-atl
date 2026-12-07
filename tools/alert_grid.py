#!/usr/bin/env python3
"""Alert words, non-scan 0x0000 words and the 41-poll (1.025 s) tick grid of a capture.

Written for the timing study OPEN.md A-3 / A-4 (notes/analysis-2026-12-07/
A-3_timing-study.md). Reads decoded captures (captures/<id>_<label>.txt); needs only
the standard library and tools/timeline.py. Touches no hardware.

    python3 tools/alert_grid.py --alerts  FILE.txt [...]   every alert word with its phases
    python3 tools/alert_grid.py --zeros   FILE.txt [...]   every 0x0000 that is neither the
                                                           scan's own nor the one before an alert
    python3 tools/alert_grid.py --starts  FILE.txt [...]   first alert of each ring run against
                                                           the lamp word that announced the call
    python3 tools/alert_grid.py --gaps    FILE.txt [...]   repeat gaps of ringing alerts
    python3 tools/alert_grid.py --summary FILE.txt [...]   counts and residual histograms
    python3 tools/alert_grid.py --events  FILE.txt [T0 [T1]]   timeline.py events plus the
                                                           non-scan zeros, with poll index,
                                                           tick phase, phase-bit and scan position
    python3 tools/alert_grid.py --words   FILE.txt N0 N1   non-filler control words by poll index

Terms.
  n        poll index: counted from TIME, not from lines (n += round(dt / 25 ms); "stray
           burst" lines are skipped and their time is added to the next line), so a lost
           or split line does not shift it. Timestamps are per capture: never compare n
           or a phase between two captures.
  m205     n mod 205 (the 5.125 s ring period); x 0.025 = time mod 5.125 s.
  m41      (n of the 0x0000 word) mod 41: phase on the 1.025 s tick grid. For an alert
           the 0x0000 one poll before it is used, so an alert and a lone zero on the
           same tick print the same m41.
  class    R  alert of a ringing / reminding kind that no key at this set caused
           K  alert caused by a key at that instant: 05, 01, D6, BE, and a type-03
              reminder sent while the Speaker key (4C) is down. Control group: these
              should NOT sit on the grid
           L  lone zero: a 0x0000 that is not followed by an alert and is not in the
              scan's own slot (between 8F=x and 18=x)
           E  event zero: a lone zero followed within two polls by a lamp word that
              sets a lamp 81-8A to 4 (it opens the lamp block of an arriving transfer,
              a returning transfer or an intercom ring). Not used as a grid reference
           S  stop zero: the first lone zero after a signal beep 05 / 01 (sent when the
              signalling key is released). Not used as a grid reference
           Q  doubtful zero: touches the scan's slot on one side only (a second zero
              next to the scan's, or a scan zero whose neighbour was displaced)
  res      residual: polls from the previous grid observation (R or L) to this one,
           minus the nearest multiple of 41. "k" is that multiple (ticks between).
           On a common grid res is near 0; unrelated events give -20..+20 evenly.
  phpos    polls since the phase bit (bit 12) last toggled (0-19)
  scan     polls since the last 19=0 word (the last word of a lamp scan pass)
"""
import argparse
import os
import sys
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline as TL  # noqa: E402

TICK = 41
RING = 205
ONCE = (0x8B, 0x93, 0x0A)          # subdued ring forms, ring choice 4 (type 0B, 13, 0A)


def cid(path):
    return os.path.basename(path)[:17]


def load(path):
    """Real polls (stray lines dropped) with n, ph, phpos, scan added."""
    out, n, acc, first = [], 0, 0.0, True
    for p in TL.parse(path):
        if p["dt"] is not None:
            acc += p["dt"]
        if p["stray"]:
            continue
        if not first:
            n += int(round(acc / 25.0))
        first, acc = False, 0.0
        p["n"] = n
        out.append(p)
    lastph = tog = s19 = None
    for p in out:
        c = p["c"]
        if c is not None and not c >> 13:
            ph = (c >> 12) & 1
            if lastph is not None and ph != lastph:
                tog = p["n"]
            lastph = ph
            p["ph"] = ph
            if (c & 0x0FF0) == 0x0190:
                s19 = p["n"]
        else:
            p["ph"] = None
        p["phpos"] = None if tog is None else p["n"] - tog
        p["scan"] = None if s19 is None else p["n"] - s19
    return out


def _cmd(c):
    return c is not None and (c & 0xEFFF) != 0x0100


def observations(P):
    """[(n_zero, class, code, poll)] for every alert (n of its 0x0000) and every
    non-scan zero. Alert-looking words without a 0x0000 one poll before are class X."""
    byn = {p["n"]: p for p in P}
    out = []
    for i, p in enumerate(P):
        c = p["c"]
        if c is None or c >> 13:
            continue
        if TL.is_alert(c):
            code = c & 0xFF
            pz = byn.get(p["n"] - 1)
            if pz is None or not TL.is_zero(pz["c"]):
                out.append((p["n"], "X", code, p))
            elif code in (0x05, 0x01, 0xD6, 0xBE) or (
                    (code & 0x1F) == 0x03 and p["s"] is not None and (p["s"] & 0xFF) == 0x4C):
                out.append((p["n"] - 1, "K", code, p))
            else:
                out.append((p["n"] - 1, "R", code, p))
        elif TL.is_zero(c):
            nx = byn.get(p["n"] + 1)
            if nx is not None and TL.is_alert(nx["c"]):
                continue
            nxt = [q for q in P[i + 1:i + 6] if _cmd(q["c"])]
            prv = [q for q in P[max(0, i - 6):i] if _cmd(q["c"])]
            n18 = bool(nxt) and (nxt[0]["c"] & 0x0FF0) == 0x0180
            p8f = bool(prv) and (prv[-1]["c"] & 0x0FF0) == 0x08F0
            if n18 and p8f:
                continue                       # the scan's own zero
            kl = "Q" if (n18 or p8f) else "L"
            if kl == "L":
                # event zeros: not timed by the tick
                nx2 = [q for q in P[i + 1:i + 3] if _cmd(q["c"])]
                if nx2 and 0x81 <= (nx2[0]["c"] >> 4) & 0xFF <= 0x8A and (nx2[0]["c"] & 0xF) == 4 \
                        and not nx2[0]["c"] >> 13:
                    kl = "E"
                else:
                    last = [o for o in out if o[1] in ("R", "K", "L", "S", "E")]
                    if last and last[-1][1] == "K" and last[-1][2] in (0x05, 0x01):
                        kl = "S"
            out.append((p["n"], kl, 0, p))
    return out


def with_residuals(O):
    """Add (k, res, n_ref) against the previous R or L observation."""
    ref, out = None, []
    for n, kl, code, p in O:
        if ref is None:
            out.append((n, kl, code, p, None, None, None))
        else:
            d = n - ref
            k = int(round(d / TICK))
            out.append((n, kl, code, p, k, d - TICK * k, ref))
        if kl in ("R", "L"):
            ref = n
    return out


def zero_note(P, idx, O, j):
    """Why a lone zero may be there: context flags."""
    n, kl, code, p = O[j]
    i = idx[n]
    notes = []
    if n < 60 or any(q["c"] is not None and q["c"] >> 13 for q in P[max(0, i - 3):i + 4]):
        notes.append("start-up / flagged words")
    for q0, q1 in zip(P[max(0, i - 46):i], P[max(0, i - 45):i + 1]):
        if q0["s"] is not None and q1["s"] is not None and (q1["s"] & 0x100) and not (q0["s"] & 0x100):
            notes.append("off hook %d polls before" % (n - q1["n"]))
            break
    prevA = [o for o in O[:j] if o[1] in ("R", "K")]
    if prevA:
        an, akl, acode, ap = prevA[-1]
        d = n - an
        between = [o for o in O[:j] if o[1] in ("L", "Q", "E", "S") and o[0] > an]
        if acode in (0x05, 0x01) and not between:
            notes.append("first zero after %02X (+%d polls)" % (acode, d))
        elif akl == "R" and 198 <= d <= 212:
            notes.append("one ring period (+%d polls) after %02X" % (d, acode))
        elif akl == "R" and d < 198 and not between:
            notes.append("+%d polls after last %02X" % (d, acode))
    nxt = [q for q in P[i + 1:i + 4] if _cmd(q["c"])]
    if nxt and nxt[0]["n"] - n <= 2:
        c = nxt[0]["c"]
        a, v = (c >> 4) & 0xFF, c & 0xF
        if 0x81 <= a <= 0x8A and v in (4, 6):
            notes.append("followed at once by %02X=%X" % (a, v))
    return "; ".join(notes)


def lamp_changes(P):
    """[(n, addr, value, old)] for every write that changes a remembered value."""
    lam, out = {}, []
    for p in P:
        c = p["c"]
        if c is None or c >> 13 or TL.is_alert(c) or TL.is_zero(c):
            continue
        a, v = (c >> 4) & 0xFF, c & 0xF
        if a == 0x10:
            continue
        if lam.get(a) != v:
            out.append((p["n"], a, v, lam.get(a)))
            lam[a] = v
    return out


def cmd_alerts(files):
    print("# capture id        t_s      n  code cl m205 (=s mod 5.125) m41  gap_polls  k  res  phpos scan status")
    for f in files:
        P = load(f)
        prev = None
        for n, kl, code, p, k, res, ref in with_residuals(observations(P)):
            if kl not in ("R", "K", "X"):
                continue
            na = p["n"]
            gap = "" if prev is None else "%d" % (na - prev)
            print("%s %9.3f %6d  %02X  %s  %3d (%5.3f)        %2d  %9s %3s %4s  %5s %4s %s" % (
                cid(f), p["t"], na, code, kl, na % RING, (na % RING) * 0.025, n % TICK, gap,
                "" if k is None else k, "" if res is None else "%+d" % res,
                p["phpos"], p["scan"], p["sraw"]))
            if kl != "X":
                prev = na


def cmd_zeros(files):
    print("# capture id        t_s      n  cl m41   k  res  phpos scan  note")
    for f in files:
        P = load(f)
        idx = {p["n"]: i for i, p in enumerate(P)}
        O = observations(P)
        W = with_residuals(O)
        for j, (n, kl, code, p, k, res, ref) in enumerate(W):
            if kl not in ("L", "Q", "E", "S"):
                continue
            print("%s %9.3f %6d  %s  %2d  %3s %4s  %5s %4s  %s" % (
                cid(f), p["t"], n, kl, n % TICK, "" if k is None else k,
                "" if res is None else "%+d" % res, p["phpos"], p["scan"], zero_note(P, idx, O, j)))


def runs(O):
    """Split the R alerts into runs: a new run starts when the previous R alert is not
    190-220 polls earlier."""
    out, prev = [], None
    for n, kl, code, p in O:
        if kl != "R":
            continue
        if prev is None or not 190 <= n - prev <= 220:
            out.append([])
        out[-1].append((n, code, p))
        prev = n
    return out


def cmd_starts(files):
    print("# first alert of each run. lamp = first change of a lamp 81-8A to 4 or 6 in the 45 polls before")
    print("# the alert (or 10 after). delay = alert word minus lamp word. k / res: against the previous grid")
    print("# observation of the capture (an earlier run or a lone zero), so independent of this run.")
    print("# capture id        t_s      n code m41  lamp_word   delay_s   k  res  run_len")
    for f in files:
        P = load(f)
        L = lamp_changes(P)
        O = observations(P)
        W = {o[0]: o for o in with_residuals(O)}
        for run in runs(O):
            n, code, p = run[0]
            na = p["n"]
            cand = [x for x in L if na - 45 <= x[0] <= na + 10 and 0x81 <= x[1] <= 0x8A and x[2] in (4, 6)]
            if cand:
                ln, a, v, old = cand[0]
                lamp = "%02X=%X @%d" % (a, v, ln)
                delay = "%+.3f" % ((na - ln) * 0.025)
            else:
                lamp, delay = "-", "-"
            _, _, _, _, k, res, ref = W[n]
            print("%s %9.3f %6d  %02X  %2d  %-11s %7s  %3s %4s  %d" % (
                cid(f), p["t"], na, code, n % TICK, lamp, delay,
                "" if k is None else k, "" if res is None else "%+d" % res, len(run)))


def cmd_gaps(files):
    print("# repeat gaps inside runs. first = first gap of its run. status = status-word changes in the gap,")
    print("# lamps = lamp-value changes in the gap (both at the tapped set only)")
    print("# capture id        t_s  codes  gap first status lamps phpos scan")
    h = defaultdict(Counter)
    for f in files:
        P = load(f)
        idx = {p["n"]: i for i, p in enumerate(P)}
        L = lamp_changes(P)
        for run in runs(observations(P)):
            for j, ((n1, c1, p1), (n2, c2, p2)) in enumerate(zip(run, run[1:])):
                seg = P[idx[p1["n"]]:idx[p2["n"]] + 1]
                sch = sum(1 for a, b in zip(seg, seg[1:]) if a["sraw"] != b["sraw"])
                lch = sum(1 for x in L if p1["n"] < x[0] < p2["n"])
                h[(j == 0, sch == 0 and lch == 0)][n2 - n1] += 1
                print("%s %9.3f %02X-%02X  %3d  %d  %3d %3d  %5s %4s" % (
                    cid(f), p1["t"], c1, c2, n2 - n1, j == 0, sch, lch, p1["phpos"], p1["scan"]))
    print("# histogram of gaps (polls: count)")
    for (first, quiet), c in sorted(h.items()):
        tot = sum(c.values())
        print("# first gap of run=%d, nothing else at this set=%d: %s  n=%d mean=%.2f" % (
            first, quiet, " ".join("%d:%d" % kv for kv in sorted(c.items())), tot,
            sum(k * v for k, v in c.items()) / tot))


def cmd_summary(files):
    cnt, H = Counter(), defaultdict(Counter)
    codes = Counter()
    for f in files:
        P = load(f)
        for p in P:
            if p["c"] is not None and TL.is_zero(p["c"]) and not p["c"] >> 13:
                cnt["all 0x0000 words"] += 1
        for n, kl, code, p, k, res, ref in with_residuals(observations(P)):
            cnt[kl] += 1
            if kl in ("R", "K"):
                codes["%02X" % code] += 1
            if res is not None:
                H[kl][res] += 1
    print("captures read: %d" % len(files))
    print("0x0000 words in all: %d" % cnt["all 0x0000 words"])
    print("alert words preceded by 0x0000 one poll earlier: %d (R %d, K %d)" % (
        cnt["R"] + cnt["K"], cnt["R"], cnt["K"]))
    print("alert-looking words without it (class X, decoder artefacts): %d" % cnt["X"])
    print("0x0000 before an alert: %d; lone (L): %d; before a lamp block (E): %d; signal stop (S): %d; "
          "doubtful, next to the scan slot (Q): %d; scan's own: %d" % (
              cnt["R"] + cnt["K"], cnt["L"], cnt["E"], cnt["S"], cnt["Q"],
              cnt["all 0x0000 words"] - cnt["R"] - cnt["K"] - cnt["L"] - cnt["Q"] - cnt["E"] - cnt["S"]))
    print("alert codes: " + " ".join("%s:%d" % kv for kv in sorted(codes.items())))
    print("residual against the previous grid observation, polls: count  (uniform would put %.0f %% in -2..+3)" % (600 / 41))
    for kl in "RLESQK":
        tot = sum(H[kl].values())
        if not tot:
            continue
        near = sum(v for r, v in H[kl].items() if -2 <= r <= 3)
        print("  %s n=%d, in -2..+3: %d (%.0f %%)" % (kl, tot, near, 100 * near / tot))
        print("     " + " ".join("%+d:%d" % (r, H[kl][r]) for r in range(-20, 21) if H[kl][r]))


def cmd_events(path, t0, t1):
    P = load(path)
    byt = {p["t"]: p for p in P}
    rows = []
    for t, out in TL.events(TL.parse(path)):
        txt = "; ".join(x for _, x in out if not x.endswith("=0 (was -)"))
        if txt:
            rows.append((t, txt))
    for n, kl, code, p in observations(P):
        if kl in ("L", "Q", "E", "S"):
            rows.append((p["t"], "0x0000 not in the scan slot (%s)" % kl))
    for t, txt in sorted(rows):
        if not t0 <= t <= t1:
            continue
        p = byt.get(t)
        if p is None:
            print("%9.3f %s" % (t, txt))
        else:
            print("%9.3f n=%5d m41=%2d phpos=%s scan=%s  %s" % (
                t, p["n"], p["n"] % TICK, p["phpos"], p["scan"], txt))


def cmd_words(path, n0, n1):
    for p in load(path):
        if n0 <= p["n"] <= n1 and (p["c"] is None or (p["c"] & 0xEFFF) != 0x0100):
            print("%9.3f n=%5d scan=%s  C %s  S %s" % (
                p["t"], p["n"], p["scan"], "%04x" % p["c"] if p["c"] is not None else p["craw"], p["sraw"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    for m in ("alerts", "zeros", "starts", "gaps", "summary", "events", "words"):
        g.add_argument("--" + m, action="store_true")
    ap.add_argument("args", nargs="+")
    a = ap.parse_args()
    files = [x for x in a.args if x.endswith(".txt")]
    nums = [float(x) for x in a.args if not x.endswith(".txt")]
    if not files or any(not os.path.isfile(f) for f in files):
        ap.error("give decoded .txt captures")
    files.sort()
    if a.alerts:
        cmd_alerts(files)
    elif a.zeros:
        cmd_zeros(files)
    elif a.starts:
        cmd_starts(files)
    elif a.gaps:
        cmd_gaps(files)
    elif a.summary:
        cmd_summary(files)
    elif a.events:
        cmd_events(files[0], nums[0] if nums else 0.0, nums[1] if len(nums) > 1 else 1e9)
    elif a.words:
        if len(nums) != 2:
            ap.error("--words FILE.txt N0 N1")
        cmd_words(files[0], int(nums[0]), int(nums[1]))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)

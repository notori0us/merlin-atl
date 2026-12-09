"""Replay harness: feed the status words of a real capture to the control unit core and
compare what it sends with what the real 410 sent.

    python3 -m emu.replay                         # every captures/*.txt, one line each
    python3 -m emu.replay ID [ID ...]             # chosen captures (id or file name)
    python3 -m emu.replay --detail ID             # the differences, event by event
    python3 -m emu.replay --score emu/REPLAY-SCORE.md    # write the scoreboard

Method. The capture is read with the parser of `tools/timeline.py`. The emulated
control unit gets the capture's status word poll by poll; its words are logged in the
capture format and both logs go through `timeline.events()`. Compared are the events
that tool prints: every change of a lamp or of address 18 and every alert word.
Fillers, the scan's rewrites and 0x0000 words are not compared.

What the harness takes from the capture besides the status words, because a capture
starts in the middle of the 410's life and taps one port:

- the start state: lamp picture of the first scan pass, phase bit, scan position;
- the station's programming where the capture shows it later (ring choice from the
  first ring, ring options and Voice Announcement Disable from the first entry into
  program mode);
- the phase of the free-running clocks (the 1.025 s tick, the hold-reminder beat),
  fitted: every phase is tried and the best kept;
- the outside world, inferred from the capture's own lamp words (a line lamp going
  to 6 or 4 unprovoked = a call arrives; back to 0 = the caller gave up; a held lamp
  8 to 0 = the far end hung up), and likewise what another station did to a line
  (lamp to 1 = it took the line, to 5 = it holds it, 1 or 5 to 0 = it let go). The
  word that reveals such an event is therefore matched by construction; what follows
  it (the marker moving, alerts, the reply to the next key) is not.

Of another station's doing only that much can be read from one port: its intercom
calls, transfers and pages cannot, so those captures come out partial. A match within TIGHT polls counts as matched,
within LOOSE polls as "late/early" (the lamp scan carried it), else missing or extra.

Standard library only.
"""
import argparse
import glob
import io
import os
import re
import sys
from collections import Counter

from . import words as W
from .bench import log_line
from .cu import ControlUnit, ICOM, HOLD_BEAT_NUM, HOLD_BEAT_DEN, TICK_POLLS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import timeline  # noqa: E402  (tools/timeline.py: the one parser of decoded captures)

TIGHT = 6        # polls: lamp and audio words (the documents give ranges of 2 to 4 polls)
TIGHT_ALERT = 8  # polls: the real tick slips late by 1 to 3 polls now and then
LOOSE = 88       # polls: one pass of the lamp scan
QUIET = 12       # polls without a status change before a lamp word counts as unprovoked
OTHER = 99       # a station that is not on the tap (as a user of a line)
OTHER_STATION = 19   # the caller, when the tapped set has no lamp that names it
STATION_EVENTS = ("station busy", "station idle", "announce", "page", "intercom rings",
                  "intercom ends", "signal", "signal end")


def index_station(ident):
    try:
        with open(os.path.join(ROOT, "captures", "INDEX.md")) as f:
            for row in f:
                if row.startswith("| `%s`" % ident):
                    m = re.search(r"\| line (1\d)\b", row)
                    return int(m.group(1)) if m else None
    except OSError:
        pass
    return None


def find(ident):
    if os.path.isfile(ident):
        return ident
    hits = sorted(glob.glob(os.path.join(ROOT, "captures", ident + "*.txt")))
    if not hits:
        raise SystemExit("no decoded capture matches %r" % ident)
    return hits[0]


class Capture:
    def __init__(self, path):
        self.path = path
        self.id = os.path.basename(path)[:17]
        polls = [p for p in timeline.parse(path) if not p["stray"]]
        # A capture that starts or ends inside a burst has a junk first or last line.
        while polls and (polls[0]["c"] is None or (
                polls[0]["s"] is None and polls[0]["c"] in (W.IDLE_PLAIN, W.IDLE_DISPLAY))):
            polls.pop(0)                 # also the reply-only first line (artefact 3)
        while polls and polls[-1]["c"] is None:
            polls.pop()
        self.polls = polls
        self.status = []
        last = None
        self.gaps = 0
        for p in polls:
            if p["s"] is not None:
                last = p["s"]
                self.status.append(last)
            elif p["c"] is not None and p["sraw"] == "-":
                self.status.append(None)             # the set really did not answer
            else:
                self.status.append(last)             # decoder artefact: keep the last word
            if p["dt"] is not None and p["dt"] > 37.5:
                self.gaps += 1
        # a lone unanswered poll in the first or last three lines is the edge of the
        # recording, not an unplugged set
        for i in list(range(min(3, len(self.status)))) + list(range(max(0, len(self.status) - 3), len(self.status))):
            if self.status[i] is None:
                near = [x for x in self.status[max(0, i - 3):i + 4] if x is not None]
                if near:
                    self.status[i] = near[0]
        self.index = {p["t"]: i for i, p in enumerate(polls)}
        self.unanswered = sum(1 for s in self.status if s is None)

    def events(self):
        return _events(timeline.events(self.polls), self.index)


def _events(ev, index=None):
    """timeline events -> [(poll index, key)] for lamp / audio changes and alert words."""
    out = []
    for t, items in ev:
        i = index[t] if index is not None else round(t * 1000 / W.POLL_MS)
        for kind, text in items:
            if kind == "C":
                if text.endswith("=0 (was -)"):
                    continue
                out.append((i, text.split()[1]))
            elif kind == "A" and "no 0000" not in text:
                # an alert-looking word without the 0x0000 before it is a decoder
                # artefact (tools/README.md section 3)
                out.append((i, "ALERT " + text.split()[2]))
    return out


def start_state(cap):
    """What the capture's first scan pass says about the 410's state at sample 0."""
    st = cap.status
    first = next((s for s in st if s is not None), None)
    info = dict(first=first, assumed=[])
    if first is None:
        return info
    # polls before the stimulus starts
    stop = len(st)
    for i, s in enumerate(st):
        if s != first:
            stop = i + 2
            break
    stop = min(stop, 100)
    pic = {}
    scan_ref = None
    for i, p in enumerate(cap.polls[:stop]):
        c = p["c"]
        if c is None or c & 0xC000:
            continue
        addr, val = W.split(c)
        if addr in W.LAMP_ADDRS or addr == W.ADDR_SPEAKER:
            pic.setdefault(addr, val)
            if scan_ref is None and addr in W.SCAN and addr in W.LAMP_ADDRS:
                scan_ref = (i, W.SCAN.index(addr))
    if stop < 88:
        info["assumed"].append("stimulus starts %.1f s in: lamps not yet scanned are taken as 0" % (stop * 0.025))
    phase_flip = None
    prev = None
    for i, p in enumerate(cap.polls[:60]):
        if p["c"] is None:
            continue
        b = (p["c"] >> 12) & 1
        if prev is not None and b != prev:
            phase_flip = (i, b)
            break
        prev = b
    info.update(pic=pic, scan_ref=scan_ref, phase_flip=phase_flip)
    # Which jack the tap was on: `captures/INDEX.md` says. Without a row: station 10
    # if its lamp for its own number (93) is seen lit, else 11.
    own93 = any(p["c"] is not None and (p["c"] & 0xEFFF) == 0x0931 for p in cap.polls)
    info["station"] = index_station(cap.id) or (10 if own93 else 11)
    # [M] Seq B.2: on some days the Auto Dial 10 button of station 10 was reprogrammed
    # and no 93 word was sent
    info["own93"] = own93
    info["program"] = programming(cap)
    return info


def programming(cap):
    """The station's programming, which no lamp shows outside program mode: read from
    the capture where it first becomes visible. Ring choice: bits 7-5 of the first
    ring-type alert. Ring options and Voice Announcement Disable: the lamps of the
    first entry into program mode."""
    prog = dict(ring=None, opts={}, announce=None)
    p_at = None
    cleared = None
    prev = None
    for i, p in enumerate(cap.polls):
        s = cap.status[i]
        if s is not None:
            if s & W.S_P and (prev is None or not prev & W.S_P) and p_at is None:
                p_at = i
            prev = s
        c = p["c"]
        if c is None or c & 0xC000:
            continue
        addr, val = W.split(c)
        if W.is_alert(c) and prog["ring"] is None and (c & 0x1F) in (0x0F, 0x0B, 0x17, 0x13, 0x03):
            prog["ring"] = (c & 0xFF) >> 5
        if p_at is not None and i > p_at:
            if addr == 0xA0:
                cleared = i                       # the picture follows the clear words
            if addr == W.L_INTERCOM and prog["announce"] is None and cleared is not None \
                    and i - cleared < 6:
                prog["announce"] = val == 1
            if addr in W.LINE_LAMPS and i - p_at < 100 and val in (6, 0xD, 4):
                prog["opts"].setdefault(W.LINE_LAMPS.index(addr), {6: "ring", 0xD: "delayed", 4: "none"}[val])
    return prog


def station_lamps(num):
    """Lamp address -> station, for the factory Auto Dial buttons of the tapped set."""
    from .cu import factory_buttons
    return {W.KEY_TO_LAMP[k]: f[1] for k, f in factory_buttons(num).items()
            if f[0] == "auto" and f[1] != num}


def programmed_station_lamps(cap, num):
    """Auto Dial buttons for stations that were programmed on the day: a feature lamp
    that takes the value 8 can only be one (B R7). Which station it names cannot be
    read from one port: each gets a stand-in number."""
    known = station_lamps(num)
    fixed = set(W.LINE_LAMPS) | {W.L_INTERCOM, W.L_INTERCOM2, W.L_SPEAKER, W.L_MESSAGE}
    out = {}
    free = [n for n in (19, 18, 17, 16) if n != num and n not in known.values()]
    for p in cap.polls:
        c = p["c"]
        if c is None or c & 0xC000 or W.is_alert(c):
            continue
        a, v = W.split(c)
        if v == 8 and a in W.LAMP_ADDRS and a not in fixed and a not in known and a not in out and free:
            out[a] = free.pop(0)
    return out


def world_events(cap, num=11):
    """Outside-world events read off the capture's own line lamps (see module text)."""
    out = []
    lamp = {}
    step3 = {}
    elsewhere = set()
    stl = station_lamps(num)
    stl.update(programmed_station_lamps(cap, num))
    st_lamps = {}
    spk = W.SPK_OFF
    icom = None
    signal = None
    fallback = OTHER_STATION if num != OTHER_STATION else 18

    def ahead(i, n, want=8):
        """The station whose lamp here takes this value in the next polls: the caller."""
        for q in cap.polls[i:i + n]:
            if q["c"] is not None and not q["c"] & 0xC000:
                a, v = W.split(q["c"])
                if a in stl and v == want:
                    return stl[a]
        return fallback if want == 8 else None

    last_change = -10 ** 6
    p_since = -10 ** 6
    prev_s = None
    hook_since = -10 ** 6
    for i, p in enumerate(cap.polls):
        s = cap.status[i]
        if s != prev_s:
            if s is not None and prev_s is not None and (s ^ prev_s) & W.S_P:
                p_since = i
            if s is not None and prev_s is not None and (s ^ prev_s) & W.S_OFFHOOK:
                hook_since = i
            last_change = i
            prev_s = s
        c = p["c"]
        if c is None or c & 0xC000:
            continue
        addr, val = W.split(c)
        at_p = s is not None and s & W.S_P
        quiet = i - last_change >= QUIET and i - hook_since >= QUIET
        normal = not (at_p or i - p_since < 100)
        if W.is_alert(c):
            # [M] Seq D.7: a signal beep from another station, as long as its key is down
            if (c & 0xFF) in (0x05, 0x01) and quiet and normal and signal is None:
                signal = ahead(i, 8)
                out.append((i - 2, "signal", signal))
            continue
        if W.is_zero(c):
            if signal is not None:
                out.append((i - 1, "signal end", signal))     # the first 0x0000 after the beep
                signal = None
            continue
        if addr in stl:
            was = st_lamps.get(addr, 0)
            st_lamps[addr] = val
            if normal and quiet and was != val:
                if val == 1 and was == 0:
                    out.append((i - 1, "station busy", stl[addr]))
                elif val == 0 and was == 1:
                    out.append((i - 1, "station idle", stl[addr]))
            continue
        if addr == W.ADDR_SPEAKER:
            was = spk
            spk = val
            if normal and quiet and was == W.SPK_OFF and val in (W.SPK_ANNOUNCE, W.SPK_PAGE):
                caller = ahead(i, 8)
                out.append((i - 1, "announce" if val == W.SPK_ANNOUNCE else "page", caller))
                icom = caller
            elif normal and quiet and val == W.SPK_OFF and was in (W.SPK_ANNOUNCE, W.SPK_PAGE) \
                    and icom is not None:
                out.append((i - 1, "intercom ends", (icom, ahead(i, 6, 0) == icom)))
                icom = None
            continue
        if addr in (W.L_INTERCOM, W.L_INTERCOM2):
            was = lamp.get(addr, 0)
            lamp[addr] = val
            if normal and quiet and was != val:
                near = any(q["c"] is not None and ((q["c"] >> 4) & 0xFF) == W.ADDR_SPEAKER
                           for q in cap.polls[max(0, i - 3):i + 1])
                if val == 4 and was in (0, 2) and icom is None and spk == W.SPK_OFF and not near:
                    icom = fallback
                    out.append((i - 1, "intercom rings", icom))   # [M] Seq D.3
                elif val in (0, 2) and was in (4, 6) and icom is not None and spk == W.SPK_OFF \
                        and not near:
                    out.append((i - 1, "intercom ends", (icom, ahead(i, 6, 0) == icom)))
                    icom = None
            continue
        if addr not in W.LINE_LAMPS:
            continue
        was = lamp.get(addr)
        lamp[addr] = val
        if was is None or was == val:
            continue
        if not normal:
            continue                          # program mode: 6 and 4 are ring options
        line = W.LINE_LAMPS.index(addr)
        ringing_now = [e for e in out if e[2] == line]
        is_ringing = bool(ringing_now) and ringing_now[-1][1] == "ring"
        if val in (6, 4) and was in (0, 2) and quiet and not is_ringing:
            out.append((i - 1, "ring", line))
        elif val == 0 and was in (6, 4) and quiet and is_ringing:
            out.append((i - 1, "gone", line))
        elif val == 0 and was == 8 and quiet:
            out.append((i - 1, "disconnect", line))
        elif val == 4 and was == 8 and quiet:
            # an unanswered transfer comes back: the moment is taken from the capture,
            # because the timer's spread at one setting is not explained (Seq C.6)
            out.append((i - 1, "transfer returns", line))
        elif val == 3 and was in (2, 6) and quiet:
            step3[line] = i                       # 83=3,1: another station takes the marker line
        elif val == 1 and quiet and (was in (0, 2, 4, 5, 6, 8) or step3.get(line) == i - 1):
            out.append(((step3[line] if step3.get(line) == i - 1 else i) - 1, "other takes", line))
            elsewhere.add(line)
        elif val == 4 and was == 5 and quiet and line in elsewhere:
            out.append((i - 1, "transfer arrives", line))    # [M] Seq C.5: 5, then 4, 0, 6
        elif val == 5 and quiet and was in (0, 1, 2):
            out.append((i - 1, "other holds", line))
            elsewhere.add(line)
        elif val == 0 and was in (1, 5) and quiet and line in elsewhere:
            out.append((i - 1, "other frees", line))
            elsewhere.discard(line)
        elif val in (1, 3, 8) and is_ringing:
            out.append((i, "answered", line))     # bookkeeping only, nothing injected
    return [e for e in out if e[1] != "answered"]


def alive(cu, n):
    """A station that is not on the tap, made to look plugged in."""
    g = cu.st[n]
    if g.link != "up":
        g.link = "up"
        g.closing = True          # it never answers; no flagged polls for it
        g.status = W.IDLE_PLAIN
    return g


def ghost_station(cu, s, what, arg):
    """Another station's doing, as far as the tapped set is told of it."""
    if what == "station busy":
        alive(cu, arg).offhook = True
        cu._sync_busy()
    elif what == "station idle":
        alive(cu, arg).offhook = False
        cu._sync_busy()
    elif what in ("announce", "page", "intercom rings"):
        g = alive(cu, arg)
        g.offhook = True
        g.active = ICOM
        # whether this set takes announcements is its programming; the capture shows it
        s.announce_ok = what != "intercom rings"
        cu._call(g, s, page=(what == "page"))
    elif what == "intercom ends":
        g = alive(cu, arg[0])
        if arg[1]:
            g.offhook = False     # its lamp goes to 0 with the end: it hung up
        g.active = None
        cu._end_out(g)
        cu._sync_busy()
    elif what == "signal":
        cu._signal(alive(cu, arg), s.number, None)
    elif what == "signal end":
        cu._signal_end(alive(cu, arg))


def ghost(cu, s, what, line):
    """Another station, not on the tap, takes, holds, frees or transfers a line."""
    if what in STATION_EVENTS:
        return ghost_station(cu, s, what, line)
    ln = cu.lines[line]
    if what == "transfer arrives":
        ln.xfer = dict(sender=OTHER, target=s.number, at=set(), since=cu.n, ret=None)
        cu._transfer_ring(s, line, announced=s.spk_leg)
        return
    if what == "transfer returns":
        if ln.xfer is not None:
            cu._transfer_returns(line)
        return
    if what == "other takes":
        if ln.holder is not None and ln.holder != OTHER:
            holder = cu.st.get(ln.holder)
            ln.holder = None
            if holder is not None:
                cu._end_hold_series_if_done(holder)
        ln.ringing = False
        ln.holder = None
        ln.xfer = None
        ln.users.add(OTHER)
    elif what == "other holds":
        ln.ringing = False
        ln.users.discard(OTHER)
        ln.holder = OTHER
    else:
        ln.users.discard(OTHER)
        if ln.holder == OTHER:
            ln.holder = None
    for s in cu.up():
        s.delayed.pop(line, None)
        cu._refresh(s)


def run(cap, info, world, tick_phase=0, hold_phase=0):
    """One emulator run over the capture. Returns (events, notes)."""
    num = info["station"]
    # the other jacks exist and are empty: no other set is emulated
    cu = ControlUnit(cold=False, tick_phase=tick_phase, hold_phase=hold_phase)
    s = cu.st[num]
    first = info["first"]
    pic = dict(info["pic"])
    # port already up, scan aligned with the capture
    s.link = "up"
    s.status = first
    s.picture = pic
    for lamp, st in programmed_station_lamps(cap, num).items():
        s.buttons[W.LAMP_TO_KEY[lamp]] = ("auto", st)
    if num == 10 and not info["own93"]:
        for k in [k for k, f in s.buttons.items() if f == ("auto", 10)]:
            del s.buttons[k]
    n0 = 0
    if info["scan_ref"]:
        k, idx = info["scan_ref"]
        n0 = k & 1
        evens = (n0 + k + 1) // 2 - (n0 + 1) // 2
        s.scan_pos = (idx - evens) % len(W.SCAN)
    cu.n = n0 - 1
    if info["phase_flip"]:
        k, b = info["phase_flip"]            # the bit became b at capture poll k
        want = (n0 + k) // W.PHASE_POLLS & 1
        cu.phase_offset = (0 if want == b else W.PHASE_POLLS) - (n0 + k) % W.PHASE_POLLS
    # station state from the picture
    s.offhook = bool(first & W.S_OFFHOOK)
    s.speaker = pic.get(W.ADDR_SPEAKER, W.SPK_OFF) == W.SPK_CALL
    if first & W.S_P:
        s.mode = "program"
        inv = {6: "ring", 0xD: "delayed", 4: "none"}
        for i in s.lines:
            s.ring_opt[i] = inv.get(pic.get(s.line_lamp(i)), "ring")
        s.announce_ok = pic.get(W.L_INTERCOM, 1) == 1
    else:
        for i in s.lines:
            v = pic.get(s.line_lamp(i), 0)
            ln = cu.lines[i]
            if v in (2, 6):
                s.selected = i
            if v in (6, 4):
                ln.ringing, ln.ring_since = True, -1
            elif v in (3, 0xF, 7):
                ln.users.add(num)
                s.active = s.selected = i
            elif v == 1:
                ln.users.add(OTHER)
            elif v == 5:
                ln.holder = OTHER
            elif v in (8, 0xA):
                ln.holder = num
                s.hold_beats = 0
                if v == 0xA:
                    s.selected = i
        if pic.get(W.L_INTERCOM) == 2:
            s.selected = ICOM
            s.explicit = True
        elif pic.get(W.L_INTERCOM) == 3:
            s.selected = s.active = ICOM
        if s.selected is None and not s.offhook and not any(pic.get(a) for a in W.LINE_LAMPS) \
                and not all(a in pic for a in W.LINE_LAMPS):
            # the stimulus began before the scan reached the line lamps: rule R4
            s.selected = cu._marker_target(s)
            if s.selected not in (None, ICOM):
                s.paint(s.line_lamp(s.selected), 2)
    prog = info["program"]
    if not first & W.S_P:
        if prog["ring"] is not None:
            s.ring_choice = prog["ring"]
        if prog["announce"] is not None:
            s.announce_ok = prog["announce"]
        s.ring_opt.update(prog["opts"])
    s.lift_pending = False
    wq = sorted(world, key=lambda w: w[0])
    if any(w[1] == "transfer returns" for w in wq):
        cu.transfer_return = 0          # the capture says when; the emulator's own timer is off
    rows = []
    fn = {"ring": cu.line_ring, "gone": cu.line_caller_gone, "disconnect": cu.line_disconnect}
    for i, status in enumerate(cap.status):
        while wq and wq[0][0] <= i:
            _, what, line = wq.pop(0)
            if what in fn:
                fn[what](line)
            else:
                ghost(cu, s, what, line)
        w = cu.send().get(num)
        cu.receive({num: status})
        rows.append((i, w, status))
    buf = io.StringIO()
    for i, w, status in rows:
        if w is not None:
            buf.write(log_line(i * W.POLL_MS, W.POLL_MS, w, status) + "\n")
    tmp = _parse_text(buf.getvalue())
    return _events(timeline.events(tmp)), cu.notes


def _parse_text(text):
    """timeline.parse wants a path; give it the same dicts from text."""
    polls = []
    for line in text.splitlines():
        p = line.split()
        t = float(p[0]) / 1000
        c = int(p[3], 16)
        s = int(p[6], 16) if p[6] != "-" else None
        polls.append(dict(t=t, dt=W.POLL_MS, c=c, craw=p[3], s=s, sraw=p[6] if s is not None else "-",
                          flags="" if s is not None else "no-reply", stray=False))
    return polls


def match(cap_ev, emu_ev):
    """Pair events of equal key. Returns (pairs tight, pairs loose, missing, extra)."""
    used = [False] * len(emu_ev)
    tight, loose, missing = [], [], []
    left = []
    for ci, (i, key) in enumerate(cap_ev):
        tol = TIGHT_ALERT if key.startswith("ALERT") else TIGHT
        best = None
        for j, (k, key2) in enumerate(emu_ev):
            if used[j] or key2 != key:
                continue
            if k - i > tol:
                break
            if abs(k - i) <= tol and (best is None or abs(k - i) < abs(emu_ev[best][0] - i)):
                best = j
        if best is None:
            left.append((i, key))
        else:
            used[best] = True
            tight.append((i, key, emu_ev[best][0] - i))
    for i, key in left:
        best = None
        for j, (k, key2) in enumerate(emu_ev):
            if used[j] or key2 != key or abs(k - i) > LOOSE:
                continue
            if best is None or abs(k - i) < abs(emu_ev[best][0] - i):
                best = j
        if best is None:
            missing.append((i, key))
        else:
            used[best] = True
            loose.append((i, key, emu_ev[best][0] - i))
    extra = [e for j, e in enumerate(emu_ev) if not used[j]]
    return tight, loose, missing, extra


def replay(path, use_world=True):
    cap = Capture(path)
    res = dict(id=cap.id, path=path, polls=len(cap.polls), skip=None)
    if len(cap.polls) < 100:
        res["skip"] = "shorter than 2.5 s"
        return res
    info = start_state(cap)
    if info["first"] is None:
        res["skip"] = "no set answering"
        return res
    if cap.unanswered or cap.gaps:
        # power-up, plug and unplug captures: the harness starts with a port that is
        # up and has no way to place the control unit's own start in the capture.
        res["skip"] = "link events (%d unanswered polls, %d gaps): covered by emu/test_emu.py" % (
            cap.unanswered, cap.gaps)
        return res
    world = world_events(cap, info["station"]) if use_world else []
    cap_ev = cap.events()
    has_alert = any(k.startswith("ALERT") for _, k in cap_ev)
    has_hold = any(k in ("ALERT 96", "ALERT 92") for _, k in cap_ev)

    def score(tp, hp):
        ev, notes = run(cap, info, world, tp, hp)
        t, l, m, x = match(cap_ev, ev)
        return (len(t), -len(m) - len(x), -sum(abs(d) for _, _, d in t)), (t, l, m, x, notes, ev)

    best_tp, best = 0, score(0, 0)
    if has_alert:
        for tp in range(1, TICK_POLLS):
            sc = score(tp, 0)
            if sc[0] > best[0]:
                best_tp, best = tp, sc
    best_hp = 0
    if has_hold:
        for hp in range(1, HOLD_BEAT_NUM // HOLD_BEAT_DEN + 1):
            sc = score(best_tp, hp)
            if sc[0] > best[0]:
                best_hp, best = hp, sc
    t, l, m, x, notes, ev = best[1]
    res.update(station=info["station"], first=info["first"], assumed=info["assumed"],
               world=world, tick_phase=best_tp if has_alert else None,
               hold_phase=best_hp if has_hold else None,
               events=len(cap_ev), tight=t, loose=l, missing=m, extra=x, notes=notes)
    return res


def verdict(r):
    if r["skip"]:
        return "skip"
    if not r["missing"] and not r["extra"]:
        return "same" if not r["loose"] else "same*"
    return "differs"


def line(r):
    if r["skip"]:
        return "%-17s  skip     %s" % (r["id"], r["skip"])
    n = r["events"]
    return "%-17s  %-7s  events %3d  matched %3d  late/early %2d  missing %2d  extra %2d  world %d%s" % (
        r["id"], verdict(r), n, len(r["tight"]), len(r["loose"]), len(r["missing"]),
        len(r["extra"]), len(r["world"]), "  notes %d" % len(r["notes"]) if r["notes"] else "")


def detail(r):
    out = [line(r)]
    if r["skip"]:
        return "\n".join(out)
    out.append("  station %d, first status %04x%s" % (
        r["station"], r["first"], "; " + "; ".join(r["assumed"]) if r["assumed"] else ""))
    if r["tick_phase"] is not None:
        out.append("  tick phase fitted: %d of 41 polls" % r["tick_phase"])
    if r["hold_phase"] is not None:
        out.append("  hold-beat phase fitted: %d polls" % r["hold_phase"])
    for i, what, ln in r["world"]:
        if what in STATION_EVENTS:
            out.append("  world (inferred) %8.3f s  %s: station %s" % (
                i * 0.025, what, ln[0] if isinstance(ln, tuple) else ln))
        else:
            out.append("  world (inferred) %8.3f s  %s on Line %s" % (i * 0.025, what, "ABCD"[ln]))
    d = Counter(dt for _, _, dt in r["tight"])
    if d:
        out.append("  matched, emulator minus 410 in polls: " +
                   ", ".join("%+d: %d" % (k, v) for k, v in sorted(d.items())))
    rows = [(i, "late/early by %+d polls" % dt, key) for i, key, dt in r["loose"]]
    rows += [(i, "MISSING (410 sent it, emulator did not)", key) for i, key in r["missing"]]
    rows += [(i, "EXTRA (emulator only)", key) for i, key in r["extra"]]
    for i, what, key in sorted(rows):
        out.append("  %8.3f s  %-10s %s" % (i * 0.025, key, what))
    seen = set()
    for n, st, text in r["notes"]:
        if text not in seen:
            seen.add(text)
            out.append("  note %8.3f s  %s" % (n * 0.025, text))
    return "\n".join(out)


def scoreboard(results):
    v = Counter(verdict(r) for r in results)
    tot = sum(r["events"] for r in results if not r["skip"])
    tight = sum(len(r["tight"]) for r in results if not r["skip"])
    loose = sum(len(r["loose"]) for r in results if not r["skip"])
    out = ["# Replay scoreboard", "",
           "Written by `python3 -m emu.replay --score`; do not edit. Method and limits: the",
           "docstring of `emu/replay.py`. \"same\" = every lamp, audio and alert event of the",
           "capture is reproduced within %d polls (alerts %d) and the emulator sends nothing" % (TIGHT, TIGHT_ALERT),
           "else; \"same*\" = some of them only within one scan pass; \"differs\" = the rest.", "",
           "| Captures | same | same* | differs | skipped |", "|---|---|---|---|---|",
           "| %d | %d | %d | %d | %d |" % (len(results), v["same"], v["same*"], v["differs"], v["skip"]), "",
           "Events in the replayed captures: %d; reproduced within tolerance: %d; within one" % (tot, tight),
           "scan pass: %d." % loose, "",
           "| Capture | Verdict | Events | Matched | Late/early | Missing | Extra | World events inferred | Emulator notes |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        if r["skip"]:
            out.append("| `%s` | skip | | | | | | | %s |" % (r["id"], r["skip"]))
            continue
        notes = sorted(set(t for _, _, t in r["notes"]))
        out.append("| `%s` | %s | %d | %d | %d | %d | %d | %d | %s |" % (
            r["id"], verdict(r), r["events"], len(r["tight"]), len(r["loose"]), len(r["missing"]),
            len(r["extra"]), len(r["world"]), "; ".join(notes)))
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="capture ids or files; default: every captures/*.txt")
    ap.add_argument("--detail", action="store_true", help="print every difference")
    ap.add_argument("--no-world", action="store_true", help="do not infer outside-world events")
    ap.add_argument("--score", metavar="FILE", help="write the scoreboard as Markdown")
    a = ap.parse_args(argv)
    paths = [find(i) for i in a.ids] or sorted(glob.glob(os.path.join(ROOT, "captures", "*.txt")))
    results = []
    for p in paths:
        r = replay(p, not a.no_world)
        results.append(r)
        print(detail(r) if a.detail else line(r))
        sys.stdout.flush()
    if len(results) > 1:
        v = Counter(verdict(r) for r in results)
        print("# %d captures: same %d, same* %d, differs %d, skipped %d" % (
            len(results), v["same"], v["same*"], v["differs"], v["skip"]))
    if a.score:
        with open(a.score, "w") as f:
            f.write(scoreboard(results))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)

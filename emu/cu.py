"""Control unit core: the Merlin 410's logic as a state machine advanced one poll at a time.

    cu = ControlUnit()
    words = cu.send()            # {station: control word} for this poll, or {} (no poll)
    cu.receive(replies)          # {station: status word or None} answering those words

Nothing here reads a clock: time is the poll counter `cu.n` (one poll = 25 ms). The
set and the control unit exchange only 16-bit words; the one other way in is the
outside world (a line starts ringing, the caller gives up, the far end disconnects),
which on the real unit arrives at the line jacks.

Every rule cites `PROTOCOL.md` (P), `BEHAVIOUR.md` (B) or `BEHAVIOUR-SEQUENCES.md`
(Seq) and carries its tag: [M] measured, [M1] measured once, [I] inference, [D]
documentation, [?] unknown. Where the documents give a range, the constant chosen is
inside the range and says so. What is not modelled is refused aloud through
`cu.notes`, never guessed silently. See `emu/README.md` for the list.

Standard library only.
"""
from collections import deque

from . import words as W

# ------------------------------------------------------------------ timing, in polls
TICK_POLLS = 41            # [M] P 4.4 rule 2: free-running tick of 1.025 s
RING_TICKS = 5             # [M] ring repeats every fifth tick (5.125 s). The slip of
#                            1 to 3 polls ([M], cause [I]) is not modelled.
HOLD_BEAT_NUM, HOLD_BEAT_DEN = 2513, 12   # [M] grid of 2513/12 polls (5.234 s), P 4.4
HOLD_BEATS = 12            # [I] reminder on the twelfth beat after Hold (B R10)
DELAYED_RING_POLLS = 356   # [M1] marker back 8.9 s after arrival (Seq B.6)

D_KEY = 2                  # [M] key -> lamp word: 50 ms typical (25 and 75 also seen), B R1
D_LIFT = 5                 # [M] 125 to 175 ms after the off-hook report; 125 chosen
ONHOOK_HOLD = 8            # [?] on hook must last: 50 ms is ignored, 200 ms ends the
#                            call, between is unmeasured (B R9). 200 ms chosen.
D_HANGUP = 9               # [M] lamp word 200 to 225 ms after the on-hook report
D_HOLD = 4                 # [M] first word 75 to 100 ms after the Hold key (Seq C.1)
D_SPEAKER_ON = 7           # [M] 175 ms in 2026-12-04_235829 (Seq B.4)
D_SPEAKER_OFF = 5          # [M] 125 ms, same capture
D_PROGRAM_IN = 4           # [M] first word 100 ms after bit 10 in 2026-12-06_230208
D_PROGRAM_OUT = 3          # [M] about 75 ms (Seq F.1)
D_PROGRAM_KEY = 3          # [M] 75 ms (Seq F.2, F.3)
D_ATTACH = 2               # [M] within 50 ms of the first reply (P 3.3)
SCAN_CATCH_UP = 2          # [I from M] after a burst of commands the scan sends at most
#                            two or three words back to back and stays behind by the
#                            rest; the rule is not worked out (OPEN.md A-21)
FLAGGED_POLLS = 12         # [M] 12 seen twice, 10 decoded once (P 3.3)

# Power-on, counted from the first 0x0000 (P 3.3, Seq A.1)
BOOT_PAUSE = 26            # [M] 0.65 to 0.68 s without polls
BOOT_1918_EMPTY = 198      # [M] 19=0, 18=5 once, 4.95 s after the 0x0000
BOOT_1918_SET = 220        # [M] about 1 s before the attach, two of three captures
BOOT_ATTACH = 258          # [M] first lamp words 6.45, 6.52, 6.74 s after the 0x0000

RING_STEP = {4: 5, 5: 6, 6: 7, 7: 0, 0: 1, 1: 2, 2: 3, 3: 4}     # [M] Seq F.3
OPT_STEP = {"ring": "delayed", "delayed": "none", "none": "ring"}  # [M] Seq F.2
OPT_LAMP = {"ring": 6, "delayed": 0xD, "none": 4}                 # [M] B R11

D_TRANSFER = 4             # [M] 100 ms in 2026-12-06_003027 (Seq C.5)
D_CONF = 6                 # [M1] 150 ms: conference add and hold in 2026-12-06_182657
D_CONF_RETRIEVE = 7        # [M1] 175 ms, same capture
D_DIAL = 3                 # [M] 50 to 75 ms after the last digit (Seq C.15, D.2)
D_AUTODIAL = 10            # [M] 250 to 275 ms after the press (Seq E.2)
D_SPEED = 7                # [M1] 175 ms after the third key (Seq E.3)
PICKUP_NOTHING = 168       # [M1] 4.2 s (Seq C.15)
ANNOUNCED_LINE_POLLS = 24  # [M] the line lamp goes 6 0.4 to 1.5 s later (Seq C.7); 0.6 s chosen
# [M] Transfer Return, polls after the last digit, by count (Seq C.6): 1: 0.65 s;
# 3: 12.7 to 18.4 s (15.4 chosen); 5: 21.95 s. The others are interpolated [I].
RETURN_POLLS = {1: 26, 2: 320, 3: 615, 4: 745, 5: 878, 6: 1083, 7: 1288, 8: 1493, 9: 1698}

ICOM, ICOM2 = "icom", "icom2"   # the two Intercom appearances (keys 69 and 61)
ICOMS = (ICOM, ICOM2)
IC_LAMP = {ICOM: W.L_INTERCOM, ICOM2: W.L_INTERCOM2}
IC_KEY = {W.K_INTERCOM: ICOM, W.K_INTERCOM2: ICOM2}


def factory_buttons(number):
    """Key code -> feature, as the box leaves the factory [D] (Administration Manual
    pp. 20-22 as copied into PROTOCOL.md 5.2). Lines and Intercom are not in here."""
    b = {0x72: ("privacy",)}
    if number == 10:
        for i in range(10):
            b[W.LAMP_TO_KEY[0x93 + i]] = ("auto", 10 + i)
            b[W.LAMP_TO_KEY[0xA3 + i]] = ("auto", 20 + i)
        b[0x7C] = ("sendmsg",)          # also Administer, in program mode
        b[0x74] = ("outside", "")
    else:
        b[0x70] = ("auto", 10)
        b[0x71] = ("outside", "")
        b[0x60] = ("outside", "")
    b[0x64] = ("last",)
    b[0x5C] = ("saved",)
    return b


FEATURE_NAMES = {"privacy": "Privacy", "dnd": "Do Not Disturb", "autoanswer": "Auto Answer",
                 "sendmsg": "Send Message / Administer", "last": "Last Number",
                 "saved": "Saved Number", "pickup": "Call Pickup", "page": "Loudspeaker Page"}


def feature_label(f):
    if f is None:
        return ""
    if f[0] == "auto":
        return "Auto Dial %d" % f[1]
    if f[0] == "outside":
        return "Outside Auto Dial" + (" " + f[1] if f[1] else "")
    if f[0] == "speed":
        return "Speed Dial " + f[1]
    return FEATURE_NAMES[f[0]]


class Leg:
    """One intercom call from a caller to one station (a page has one per member)."""

    def __init__(self, caller, target, ap, how, since):
        self.caller, self.target, self.ap = caller, target, ap
        self.how = how            # announce | page | ring
        self.state = "alert"      # alert | talk
        self.since = since
        self.line = None          # announced transfer: the line that comes with it


class Line:
    def __init__(self, index):
        self.index = index
        self.name = "ABCD"[index] if index < 4 else str(index)
        self.ringing = False
        self.ring_since = None      # poll of arrival (newest ringing call takes the marker)
        self.users = set()          # station numbers with the line in use
        self.holder = None          # station number holding it
        self.xfer = None            # a transfer under way: dict(sender, target, at, since, ret)

    @property
    def idle(self):
        return not (self.ringing or self.users or self.holder is not None)

    def describe(self):
        if self.ringing:
            return "ringing"
        if self.users:
            return "in use at " + ", ".join(str(u) for u in sorted(self.users))
        if self.holder is not None:
            return "held by %d" % self.holder
        return "idle"


class Station:
    """One station port: link state, word queue, lamp picture and the station's state."""

    def __init__(self, number, n_lines):
        self.number = number
        # ---- programming (kept by the control unit; B part 1). Factory defaults.
        self.lines = list(range(n_lines))             # lines assigned
        self.order = list(range(n_lines))             # [M] selection order A, B, C, D
        self.ring_opt = {i: "ring" for i in range(n_lines)}
        self.ring_choice = W.DEFAULT_RING
        self.announce_ok = True                       # Voice Announcement Disable off
        self.buttons = factory_buttons(number)        # key -> feature
        self.dnd = self.privacy = self.autoanswer = False
        self.message = False                          # message light lit by the attendant
        self.restriction = 3                          # as lamp 81 shows it: 3 none, 2 outward, 6 toll
        self.button_free = None                       # None | "ring" | "noring" (Seq B.14)
        self.speed = {}                               # Personal Speed Dial: "#01" -> digits
        # ---- link
        self.link = "empty"         # empty | up
        self.status = None          # last status word received (None = no reply)
        self.wait_t = False         # answering with T/P at T: fillers until T is left
        self.flag_left = 0          # flagged repeats still to send
        self.last_word = W.FILLER   # previous word sent, without top bits
        self.queue = deque()        # words to send, one per poll, ahead of the scan
        self.scan_pos = 0
        self.scan_owed = 0
        self.picture = {}           # address -> value the control unit holds for this set
        # ---- station state
        self.offhook = False        # debounced
        self.onhook_since = None
        self.speaker = False
        self.mode = "normal"        # normal | program
        self.selected = None        # line index, ICOM or None
        self.explicit = False       # the user put the marker there
        self.active = None          # line index, ICOM or None
        self.delayed = {}           # line index -> poll at which a Delayed Ring call starts ringing
        self.hold_beats = None      # beats since Hold, None = no reminder series
        self.reset_call_state()
        self.prog = dict(target=None, buf="", order=None, order_done=False, number=None,
                         first=False, admin_seq=None)     # program-mode entry state
        self.adm = dict(sel=None, group=None, buf="", speed=None)
        # ---- alerts
        self.run = None             # ticks since the first alert of the current run
        self.once = None            # a once-only alert code waiting for the next tick
        self.zero_in = None         # ticks until a lone 0x0000
        self.audio = "silent"       # what the conversation pair carries (words do not say)
        self.src = "scan"           # where the last word came from: queue | scan | flag

    def reset_call_state(self):
        self.prefix = None          # conference | drop | sendmsg: a silent key waiting for the next
        self.dial = ""              # digits collected on Intercom, or a # code on hook
        self.dialled = False        # the intercom number is complete
        self.out = []               # intercom legs this station placed
        self.inc = []               # intercom legs arriving here
        self.spk_leg = None         # the leg that has this set's speaker (18=1 or 3)
        self.xfer = None            # line parked by Transfer, waiting for the station number
        self.request = None         # Line Request on this line (Seq B.10)
        self.signal = None          # (station, key) being signalled while the key is down
        self.sig_from = set()       # stations signalling this one
        self.conf_held = set()      # lines of a conference on hold
        self.waiting = None         # line this station waits on, kept out by Privacy
        self.tone = None            # control-unit tone on the conversation pair, for the screen
        self.page_lamp = None       # Loudspeaker Page button lamp lit
        self.line_digits = ""       # digits dialled on the line in use (for restrictions)

    @property
    def autodial(self):
        """Auto Dial buttons for stations double as station lamps (B R7): lamp -> station."""
        return {W.KEY_TO_LAMP[k]: f[1] for k, f in self.buttons.items() if f[0] == "auto"}

    def key_of(self, kind):
        for k, f in self.buttons.items():
            if f[0] == kind:
                return k
        return None

    # -- word queue and lamp picture
    def _dark(self, addr):
        # [M1] Seq B.13, B.14: a line the station has no button for, and every line of
        # a button-free station, never gets a lamp word other than 0
        if addr not in W.LINE_LAMPS or self.mode != "normal":
            return False
        return self.button_free is not None or W.LINE_LAMPS.index(addr) not in self.lines

    def push(self, addr, val):
        """Send a word now (ahead of the scan) and remember the value."""
        if self._dark(addr):
            if self.picture.get(addr, 0) == 0:
                return
            val = 0
        self.picture[addr] = val
        self.queue.append(W.cword(addr, val))

    def paint(self, addr, val):
        """Change the picture only: the lamp scan will carry it."""
        self.picture[addr] = 0 if self._dark(addr) else val

    def lamp(self, addr):
        return self.picture.get(addr, 0)

    def push_alert(self, code):
        # [M] P 4.4 rule 3: every alert word is preceded one poll earlier by 0x0000
        self.queue.append(W.ZERO)
        self.queue.append(W.alert_word(code))

    def line_lamp(self, i):
        return W.LINE_LAMPS[i]


from .intercom import Intercom      # noqa: E402  (they use the constants above)
from .program import Programming    # noqa: E402


class ControlUnit(Intercom, Programming):
    def __init__(self, stations=range(10, 20), n_lines=4, cold=True,
                 tick_phase=0, hold_phase=0):
        """cold=True: start with the power-on sequence. cold=False: already running,
        every port empty (for tests and the replay harness)."""
        self.n = -1                      # index of the poll being sent
        self.lines = [Line(i) for i in range(n_lines)]
        self.st = {s: Station(s, n_lines) for s in stations}
        self.tick_phase = tick_phase     # the tick is one clock for all stations: [?]
        self.hold_phase = hold_phase
        self.phase_offset = 0
        self.actions = []                # (due poll, sequence, callable)
        self._seq = 0
        self.notes = []                  # (poll, station or None, text): refusals, guesses
        self.boot = 0 if cold else None  # poll index of the power-on 0x0000
        self.present_at_boot = set()
        self._hold_beat_k = 0
        # ---- system programming (administration, Seq G) and the option switches (K.1)
        self.groups = {70 + i: [] for i in range(10)}
        self.groups[70] = [11, 12, 13]   # [D + M] factory group 70; the others [?], left empty
        self.transfer_return = 3         # [D] factory count
        self.speed = {}                  # System Speed Dial: "#60" -> digits
        self.admin_allowed = True        # option switch 1 down
        self.toll_area_code = True       # option switch 6 up, as on the bench

    # ------------------------------------------------------------------ small helpers
    def note(self, station, text):
        self.notes.append((self.n, station, text))

    def at(self, due, fn):
        self._seq += 1
        self.actions.append((due, self._seq, fn))

    def phase(self):
        return ((self.n + self.phase_offset) // W.PHASE_POLLS) & 1

    def up(self):
        return [s for s in self.st.values() if s.link == "up"]

    # ------------------------------------------------------------------ one poll: send
    def send(self):
        self.n += 1
        n = self.n
        out = {}
        if self.boot is not None:
            b = n - self.boot
            if b == 0:
                for s in self.st.values():
                    s.last_word = W.ZERO
                    out[s.number] = W.ZERO
                return out
            if b <= BOOT_PAUSE:
                return {}                               # [M] 0.65 s with no polls at all
            if b == BOOT_PAUSE + 1:
                for s in self.st.values():
                    s.last_word = W.ZERO
                    out[s.number] = W.ZERO | (W.C_PHASE if self.phase() else 0)
                    # [M] no set: the word is repeated twelve times with bit 15
                    s.boot_flag = 0 if s.number in self.present_at_boot else FLAGGED_POLLS
                return out
            if b == BOOT_ATTACH:
                self.boot = None
                for s in self.st.values():
                    if s.status is not None and s.link == "empty":
                        self._first_reply(s, s.status, delay=0)
        # due actions (they queue words)
        if self.actions:
            due = sorted(a for a in self.actions if a[0] <= n)
            if due:
                self.actions = [a for a in self.actions if a[0] > n]
                for _, _, fn in due:
                    fn()
        self._timers()
        for s in self.st.values():
            out[s.number] = self._word_for(s) | (W.C_PHASE if self.phase() else 0)
        return out

    def _word_for(self, s):
        if self.boot is not None:
            b = self.n - self.boot
            if getattr(s, "boot_flag", 0):
                s.boot_flag -= 1
                return W.ZERO | W.C_UNANSWERED
            due = BOOT_1918_SET if s.number in self.present_at_boot else BOOT_1918_EMPTY
            if b == due:
                return W.cword(W.ADDR_19, 0)
            if b == due + 1:
                return W.cword(W.ADDR_SPEAKER, W.SPK_OFF)
            return W.FILLER
        if s.flag_left:
            # [M] P 3.4: the previous address and value again, with bit 15
            s.flag_left -= 1
            if s.flag_left == 0:
                self._give_up(s)
            s.src = "flag"
            return s.last_word | W.C_UNANSWERED
        s.src = "scan"
        if s.queue:
            w = s.queue.popleft()
            s.src = "queue"
            if s.link == "up" and (self.n & 1) == 0:
                s.scan_owed = min(s.scan_owed + 1, SCAN_CATCH_UP)   # a scan slot went by unused
        elif s.link != "up" or s.wait_t:
            w = W.FILLER                          # [M] an empty jack gets fillers only
        else:
            if (self.n & 1) == 0:
                s.scan_owed += 1
            if s.scan_owed:
                # [M] P 4: every other poll is a filler at idle; after a burst of
                # commands the scan catches up by leaving out fillers.
                s.scan_owed -= 1
                w = self._scan_word(s)
            else:
                w = W.FILLER
        s.last_word = w
        return w

    def _scan_word(self, s):
        slot = W.SCAN[s.scan_pos]
        s.scan_pos = (s.scan_pos + 1) % len(W.SCAN)
        if slot is None:
            return W.FILLER
        if slot == "ZERO":
            return W.ZERO
        if slot == W.ADDR_SPEAKER:
            return W.cword(slot, s.picture.get(slot, W.SPK_OFF))
        return W.cword(slot, s.picture.get(slot, 0))

    # ------------------------------------------------------------------ one poll: receive
    def receive(self, replies):
        for num, s in self.st.items():
            self._status(s, replies.get(num))

    def _status(self, s, status):
        n = self.n
        prev = s.status
        s.status = status
        if self.boot is not None:
            if self.n == self.boot and status is not None:
                self.present_at_boot.add(s.number)
            return                                   # [M] fillers until the attach
        if s.link == "empty":
            if status is not None:
                self._first_reply(s, status, delay=D_ATTACH)
            return
        if status is None:
            if not s.flag_left and not getattr(s, "closing", False):
                s.flag_left = FLAGGED_POLLS          # [M] P 3.3
            return
        if s.flag_left:
            # [?] a set that answers again inside the flagged run: never captured.
            s.flag_left = 0
            self.note(s.number, "reply returned during the flagged polls: behaviour unknown [?], run cancelled")
        if s.wait_t:
            if not status & W.S_T:
                s.wait_t = False                     # [M1] attach 50 ms after T is left
                self.at(n + D_ATTACH, lambda: self._attach(s))
            return
        was = prev if prev is not None else status
        # hook switch (B R9): a single off-hook poll is acted on; on hook must last
        if status & W.S_OFFHOOK:
            s.onhook_since = None
            if not s.offhook and not getattr(s, "lift_pending", False):
                s.lift_pending = True
                self.at(n + D_LIFT, lambda: self._lift(s))
        else:
            if (s.offhook or getattr(s, "lift_pending", False)) and s.onhook_since is None:
                s.onhook_since = n
            if s.onhook_since is not None and n - s.onhook_since == ONHOOK_HOLD - 1:
                self.at(s.onhook_since + D_HANGUP, lambda: self._hangup(s))
                s.onhook_since = None
        # T/P switch: bit 10 is program mode; bit 11 (T) is ignored at all times [M]
        if (status & W.S_P) and not (was & W.S_P):
            self.at(n + D_PROGRAM_IN, lambda: self._program_in(s))
        elif (was & W.S_P) and not (status & W.S_P):
            self.at(n + D_PROGRAM_OUT, lambda: self._program_out(s))
        # keys are levels; a new code is a press
        key = W.key_of(status)
        if s.signal is not None and key != s.signal[1]:
            self.at(n + D_KEY, lambda: self._signal_end(s))   # [M] the beep lasts as long as the key
        if key is not None and key != W.key_of(was):
            self._key(s, key)

    # ------------------------------------------------------------------ port life cycle
    def _first_reply(self, s, status, delay):
        s.link = "up"
        s.closing = False
        s.flag_left = 0
        s.status = status
        if status & W.S_T:
            s.wait_t = True       # [M1] Seq A.2: fillers only while the switch stays at T
            return
        self.at(self.n + delay, lambda: self._attach(s))

    def _attach(self, s):
        """[M] P 3.3: 80=0, 90=0, A0=0, 0x0000, the marker, 18=5, 19=0, then the scan."""
        s.queue.clear()
        s.picture = {}
        s.offhook = False
        s.lift_pending = False
        s.onhook_since = None
        s.speaker = False
        s.mode = "normal"
        s.active = None
        s.selected = None
        s.explicit = False
        s.run = s.once = s.zero_in = None
        s.reset_call_state()
        for a in W.CLEAR_BLOCKS:
            s.queue.append(W.cword(a, 0))
        s.queue.append(W.ZERO)
        s.queue.append(W.FILLER)          # [M] one filler here in 2026-12-05_133529
        for lamp, t in s.autodial.items():
            if t == s.number:
                s.push(lamp, 0)           # [M] 93=0 seen on jack 10
        for i in range(len(self.lines)):  # lines already ringing, held or busy elsewhere
            v = self._line_lamp_value(s, i)
            if v:
                s.paint(s.line_lamp(i), v)
        self._paint_features(s)
        self._reselect(s)
        s.push(W.ADDR_SPEAKER, W.SPK_OFF)
        s.queue.append(W.cword(W.ADDR_19, 0))
        s.scan_pos = W.SCAN_START_AFTER_ATTACH
        s.scan_owed = 0
        self._sync_busy()
        st = s.status or 0
        if st & W.S_OFFHOOK:
            s.lift_pending = True
            self.at(self.n + D_LIFT, lambda: self._lift(s))
        if st & W.S_P:
            self._program_in(s)           # [M1] at P: the program picture follows at once

    def _give_up(self, s):
        """[M] P 3.3: after the flagged polls, three more scan words, 19=0, 18=5, fillers."""
        s.closing = True
        for _ in range(3):
            w = W.FILLER
            while w == W.FILLER:
                w = self._scan_word(s)
            s.queue.append(w)
        s.queue.append(W.cword(W.ADDR_19, 0))
        s.queue.append(W.cword(W.ADDR_SPEAKER, W.SPK_OFF))
        s.link = "empty"
        # [?] what the 410 does with the calls of a set that vanished is not captured.
        # Chosen: the station lets go of everything, as after a hang-up.
        self.note(s.number, "set stopped answering: its calls are released [?] (not captured)")
        self._drop_station(s)

    def _drop_station(self, s):
        self._end_out(s)
        for leg in list(s.inc):
            self._end_leg(leg, gone=True)
        for i, ln in enumerate(self.lines):
            if s.number in ln.users:
                self._leave(s, i)
            if ln.holder == s.number:
                ln.holder = None
                ln.xfer = None
            elif ln.xfer and s.number in ln.xfer["at"]:
                ln.xfer["at"].discard(s.number)
        s.offhook = s.speaker = False
        s.active = s.selected = None
        s.hold_beats = None
        s.mode = "normal"
        s.reset_call_state()
        self._refresh_others(s)
        self._sync_busy()

    # ------------------------------------------------------------------ lamps (B R3, R4)
    def _line_lamp_value(self, s, i, selected=None):
        ln = self.lines[i]
        if selected is None:
            selected = s.selected == i
        if s.mode == "program":
            return OPT_LAMP[s.ring_opt[i]] if i in s.lines else 0
        if s.number in ln.users:
            return 0xF if len(ln.users) > 1 else 3      # [M] Seq C.14: F while bridged
        if ln.users:
            return 3 if s.request == i else 1           # [M1] Seq B.10: Line Request shows 3
        if ln.holder is not None:
            if ln.xfer and s.number in ln.xfer["at"]:
                return 6 if selected else 4             # [M] a transfer ringing here
            if ln.holder == s.number:
                # [M] Seq C.2: held here and selected with the handset down
                return 0xA if (selected and not s.offhook and not s.speaker) else 8
            return 5
        if ln.ringing:
            return 6 if selected else 4
        return 2 if selected else 0

    def _line_lamp_value_unselected(self, s, i):
        return self._line_lamp_value(s, i, selected=False)

    def _audible(self, s, i):
        """Does the call ringing on line i ring (and claim the marker) at this station?"""
        ln = self.lines[i]
        if ln.xfer and s.number in ln.xfer["at"]:
            return True               # [M1] Seq B.13: even without a button for the line
        if not ln.ringing or i not in s.lines:
            return False
        if s.dnd or s.button_free == "noring":
            return False              # [M1] Seq B.6: Do Not Disturb = No Ring on every line
        opt = s.ring_opt[i]
        if opt == "none":
            return False
        if opt == "delayed" and self.n < s.delayed.get(i, 0):
            return False
        return True

    def _since(self, i):
        ln = self.lines[i]
        return ln.xfer["since"] if ln.xfer else ln.ring_since

    def _marker_target(self, s):
        if s.mode != "normal":
            return None
        if s.active is not None:
            return s.active
        if s.offhook or s.speaker:
            return None            # [M1] Seq F.1: off hook with nothing: no selected line
        # [M] the newest call ringing here has the marker; an arriving intercom call
        # takes it like a ringing line (Seq D.2)
        ringing = [(self._since(i), 0, i) for i in range(len(self.lines)) if self._audible(s, i)]
        ringing += [(leg.since, 1, leg.ap) for leg in s.inc if leg.state == "alert"]
        if ringing:
            return max(ringing, key=lambda r: r[:2])[2]
        if s.explicit:
            if s.selected in ICOMS:
                return s.selected
            if s.selected is not None:
                ln = self.lines[s.selected]
                if ln.idle or ln.holder == s.number or ln.ringing or s.request == s.selected:
                    return s.selected
        s.explicit = False
        for i in s.order:          # [M] first idle line of the selection order
            if i in s.lines and self.lines[i].idle:
                return i
        if not s.order:
            return ICOM            # [M] Seq B.16: empty selection order
        return None                # [M1] Seq B.12: every line busy, no marker

    def _lamp_of(self, s, sel):
        return IC_LAMP[sel] if sel in ICOMS else s.line_lamp(sel)

    def _sel_value(self, s, sel):
        if sel in ICOMS:
            if s.active == sel:
                return 3
            if self._inc_on(s, sel) is not None:
                return 6 if s.selected == sel else 4     # [M] Seq D.2, D.3
            return 2 if s.selected == sel else 0
        return self._line_lamp_value(s, sel)

    def _reselect(self, s):
        """Move the marker to where rule R4 puts it; old lamp first, then the new one."""
        if s.link != "up" or s.mode != "normal":
            return
        new = self._marker_target(s)
        old = s.selected
        if new == old:
            return
        s.selected = new
        for sel in (old, new):
            if sel is not None:
                v = self._sel_value(s, sel)
                if s.lamp(self._lamp_of(s, sel)) != v:
                    s.push(self._lamp_of(s, sel), v)

    def _refresh(self, s):
        """After another station or the outside world changed the lines: bring this
        station's line lamps to the state of the lines, then settle the marker."""
        if s.link != "up" or s.mode != "normal":
            return
        sel = s.selected
        lost = False
        if sel is not None and sel not in ICOMS and s.active != sel:
            ln = self.lines[sel]
            lost = not (ln.idle or ln.holder == s.number or self._audible(s, sel)
                        or s.request == sel)
        for i in range(len(self.lines)):
            a = s.line_lamp(i)
            have = s.lamp(a)
            if s.request == i and self.lines[i].idle:
                # [M1] Seq B.10: the line is free: alert 96 once, lamp 3 -> 2
                if not getattr(s, "request_told", False):
                    s.push_alert(W.A_HOLD_REMINDER)
                s.request = None
                s.request_told = False
                if i == sel:
                    s.push(a, 2)
                    continue
            if i == sel and not lost:
                # still selected; a call that ended there goes through 0 first
                if self.lines[i].idle and have not in (0, 2):
                    s.push(a, 0)
                continue
            if s.number in self.lines[i].users:
                continue                  # its own legs are written where they change
            want = self._line_lamp_value_unselected(s, i)
            if i == sel and have in (2, 6) and want == 1:
                # [M] Seq B.7: 83=3,1, then the next line 2; the same from a ringing 6
                # (2026-12-06_153912, 2026-12-06_160151)
                s.push(a, 3)
            if have != want:
                s.push(a, want)
        if lost:
            s.selected = None
            s.explicit = False
        new = self._marker_target(s)
        if new != s.selected:
            old, s.selected = s.selected, new
            if old is not None:
                v = self._sel_value(s, old)
                if s.lamp(self._lamp_of(s, old)) != v:
                    s.push(self._lamp_of(s, old), v)
        if s.selected is not None:
            a = self._lamp_of(s, s.selected)
            v = self._sel_value(s, s.selected)
            if s.lamp(a) != v:
                s.push(a, v)

    def _refresh_others(self, actor):
        for s in self.up():
            if s is not actor:
                self._refresh(s)

    def _busy(self, s):
        # [M] B R7: off hook or on the speaker; [M1] Seq G.1: all through administration
        return s.link == "up" and (s.offhook or s.speaker or s.mode == "admin")

    def _station_lamp(self, v, tnum):
        """Value of v's Auto Dial lamp for station tnum (B R7)."""
        t = self.st.get(tnum)
        if t is None:
            return 0
        if tnum in v.sig_from:
            return 8                      # [M] Seq D.7: being signalled by it
        for leg in v.inc:
            if leg.caller is t and leg.state == "alert" and leg.how != "ring":
                return 8                  # [M] Seq D.2, D.5: its voice is on this set's speaker
        busy = self._busy(t)
        if v.number == 10 and t.message:
            return 3 if busy else 2       # [M] Seq D.10: message sent (red)
        return 1 if busy else 0

    def _sync_station_lamps(self, v):
        if v.link != "up" or v.mode != "normal":
            return
        for lamp, target in v.autodial.items():
            val = self._station_lamp(v, target)
            if v.lamp(lamp) != val:
                v.push(lamp, val)

    def _sync_busy(self):
        for v in self.up():
            self._sync_station_lamps(v)

    def _paint_features(self, s):
        """The lamps of the toggle buttons and the Message lamp, left to the scan."""
        for kind, on in (("dnd", s.dnd), ("privacy", s.privacy), ("autoanswer", s.autoanswer)):
            k = s.key_of(kind)
            if k is not None and on:
                s.paint(W.KEY_TO_LAMP[k], 1)
        if s.message:
            s.paint(W.L_MESSAGE, 1)

    # ------------------------------------------------------------------ hook switch
    def _lift(self, s):
        s.lift_pending = False
        if s.link != "up" or s.offhook:
            return
        s.offhook = True
        s.zero_in = 0            # [M] lone 0x0000 on the first tick after a lift (B R6)
        s.dial = ""
        if s.mode != "normal":
            self.note(s.number, "lift in program mode: not modelled")
            return
        if s.speaker:
            # [M] Seq B.4: handset lifted during a speaker call: 18=5, 8E=0, no key
            s.speaker = False
            s.push(W.ADDR_SPEAKER, W.SPK_OFF)
            s.push(W.L_SPEAKER, 0)
            return
        self._sync_busy()        # [M] Seq B.2: 93=1 just before the line lamp
        if s.selected is None:
            return               # [M1] Seq B.12: no selected line, no reply at all
        self._take(s, s.selected)

    def _hangup(self, s):
        if s.link != "up" or not s.offhook:
            return
        s.offhook = False
        if s.speaker and s.active is not None:
            # [M1] Seq B.4: 18=5 and, one poll later, 18=4; the call stays on the speaker
            s.push(W.ADDR_SPEAKER, W.SPK_OFF)
            s.push(W.ADDR_SPEAKER, W.SPK_CALL)
            return
        self._going_idle(s)
        self._release(s, keep_selected=True)
        if s.status is not None and s.status & W.S_P and s.mode == "normal":
            self._program_in(s)

    def _going_idle(self, s):
        """What the others are sent when this station stops being busy, in the order
        captured: the Line Request alert (B.10), the end of its announce (D.2), then
        its station lamp."""
        for v in self.up():
            if v.request is not None and self.lines[v.request].users == {s.number}:
                v.push_alert(W.A_HOLD_REMINDER)       # [M1] alert 96 once
                v.request_told = True
        self._end_out(s)
        self._sync_busy()

    # ------------------------------------------------------------------ taking and releasing
    def _leave(self, s, i):
        """The station stops using line i (its own lamp is the caller's business)."""
        ln = self.lines[i]
        ln.users.discard(s.number)
        if len(ln.users) == 1:
            u = self.st.get(next(iter(ln.users)))
            if u is not None and u.link == "up":
                u.push(u.line_lamp(i), 6)             # [M] Seq C.14: F -> 6 -> 3
                u.push(u.line_lamp(i), 3)

    def _legs(self, s):
        return [i for i, ln in enumerate(self.lines) if s.number in ln.users]

    def _take(self, s, target):
        """[M] B R3: 2 -> 3 or 6 -> 3; from 0, 4, 5 or 8 through 1 to 3."""
        s.prefix = None
        s.request = None
        s.waiting = None
        if target in ICOMS:
            a = IC_LAMP[target]
            leg = self._inc_on(s, target)
            if leg is not None:
                self._answer(s, leg)
                return
            if s.lamp(a) != 2:
                s.push(a, 1)     # [M] B R8: taken off hook: 1, then 3
            s.push(a, 3)
            s.active = s.selected = target
            s.explicit = True
            s.dial = ""
            s.dialled = False
            self._audio(s)
            return
        ln = self.lines[target]
        a = s.line_lamp(target)
        if target in s.conf_held and len(s.conf_held) > 1:
            self._conf_retrieve(s)
            return
        if ln.users and s.number not in ln.users:
            # Seq C.14: a second station joins the call
            if any(self.st[u].privacy for u in ln.users if u in self.st):
                s.waiting = target           # [M1] nothing sent; the blocked station hears silence
                s.audio = "silence (Privacy on at the station using Line %s)" % ln.name
                return
            self.note(s.number, "joining a call: the joining set's words are not captured [?]; lamp 3 chosen")
            for u in ln.users:
                v = self.st.get(u)
                if v is not None and v.link == "up" and len(ln.users) == 1:
                    v.push(v.line_lamp(target), 6)   # [M] 3 -> 6 -> F
                    v.push(v.line_lamp(target), 0xF)
            ln.users.add(s.number)
            s.push(a, 3)
            s.active = s.selected = target
            self._audio(s)
            return
        if s.lamp(a) not in (2, 6, 0xA):
            s.push(a, 1)
        s.push(a, 3)
        was_holder = ln.holder
        ln.ringing = False
        ln.holder = None
        ln.xfer = None
        ln.users.add(s.number)
        s.conf_held.discard(target)
        s.active = s.selected = target
        s.line_digits = ""
        if s.xfer == target:
            s.xfer = None
        self._end_hold_series_if_done(s)
        if was_holder is not None and was_holder != s.number and was_holder in self.st:
            h = self.st[was_holder]
            h.conf_held.discard(target)
            if h.xfer == target:
                h.xfer = None
            self._end_hold_series_if_done(h)
        for o in self.st.values():
            o.delayed.pop(target, None)
        self._refresh_others(s)
        self._audio(s)

    def _drop_active(self, s):
        """Let go of what the station is on, with no hold: lamp 3 -> 2 -> its rest value.
        The marker is the caller's business."""
        act = s.active
        s.active = None
        s.prefix = None
        if act is None:
            return
        if act in ICOMS:
            self._leave_intercom(s, act)
            s.push(IC_LAMP[act], 2)          # [M] B R8: 3 -> 2 -> 0
            s.push(IC_LAMP[act], 0)
        else:
            for i in self._legs(s):
                self._leave(s, i)
                a = s.line_lamp(i)
                s.push(a, 2)                 # [M] Seq B.8: 3 -> 2 -> 0
                s.push(a, self._line_lamp_value_unselected(s, i))
        s.selected = None

    def _release(self, s, keep_selected):
        """End the station's part in its active call and settle the marker."""
        act = s.active
        s.active = None
        s.prefix = None
        s.waiting = None
        s.dial = ""
        s.tone = None
        if s.xfer is not None:
            # Transfer pressed, no station dialled: the call stays as a held call
            x = self.lines[s.xfer].xfer
            if x is not None and x["target"] is None:
                self.lines[s.xfer].xfer = None
            s.xfer = None
        legs = self._legs(s)
        if act in ICOMS:
            # [M] B R8: released: 3, 2, 0, then the marker lamp 2
            self._leave_intercom(s, act)
            s.push(IC_LAMP[act], 2)
            s.push(IC_LAMP[act], 0)
            s.selected = None
            s.explicit = False
            self._reselect(s)
        elif len(legs) > 1:
            # [M1] Seq C.11: 83=1, 83=0, 85=1, 83=2, 85=0
            for i in legs:
                self._leave(s, i)
            for i in legs[:-1]:
                s.push(s.line_lamp(i), 1)
                s.push(s.line_lamp(i), self._line_lamp_value_unselected(s, i))
            last = legs[-1]
            s.push(s.line_lamp(last), 1)
            s.selected = None
            s.explicit = False
            self._refresh_others(s)
            self._reselect(s)
            s.push(s.line_lamp(last), self._line_lamp_value(s, last))
        elif act is not None:
            ln = self.lines[act]
            self._leave(s, act)
            a = s.line_lamp(act)
            s.push(a, 2)                       # [M] 3 -> 2
            if keep_selected and ln.idle:
                s.selected = act
            else:
                s.push(a, self._line_lamp_value_unselected(s, act))   # [M] 3 -> 2 -> 0
                s.selected = None
                s.explicit = False
            self._refresh_others(s)
            self._reselect(s)
        else:
            self._end_out(s)
            self._refresh(s)                   # [M] holder hangs up: next idle line gets 2
        self._audio(s)

    def _audio(self, s):
        """What the conversation pair carries. Not on the data pair: a note for the screen."""
        s.tone = None
        if s.active in ICOMS:
            leg = self._inc_on(s, s.active) or (s.out[0] if s.out else None)
            if leg is not None and leg.state == "talk":
                other = leg.caller if leg.target is s else leg.target
                s.audio = "intercom call with station %d" % other.number
            elif not s.dialled:
                s.audio = "intercom dial tone"
                s.tone = "dial"
        elif s.active is not None:
            legs = self._legs(s)
            s.audio = " + ".join("Line %s" % self.lines[i].name for i in legs) or "silent"
        else:
            s.audio = "silent"

    # ------------------------------------------------------------------ keys
    def _key(self, s, key):
        n = self.n
        if s.mode != "normal" or (s.status & W.S_P):
            if s.mode != "normal":
                # [M] line button: one word 75 ms after the key; Intercom: 50 ms;
                # Speaker: 0x0000 after 50 ms and the alert word after 75 ms
                slow = key in W.LINE_KEYS or s.mode == "admin" or key == s.key_of("sendmsg")
                self.at(n + (D_PROGRAM_KEY if slow else D_KEY),
                        lambda: self._program_key(s, key))
            return
        if key in W.LINE_KEYS:
            i = W.LINE_KEYS.index(key)
            d = D_KEY
            if s.prefix == "conference":
                d = D_CONF
            elif i in s.conf_held and len(s.conf_held) > 1:
                d = D_CONF_RETRIEVE
            self.at(n + d, lambda: self._line_key(s, i))
        elif key in IC_KEY:
            self.at(n + D_KEY, lambda: self._intercom_key(s, IC_KEY[key]))
        elif key == W.K_HOLD:
            self.at(n + (D_CONF if len(self._legs(s)) > 1 else D_HOLD), lambda: self._hold(s))
        elif key == W.K_SPEAKER:
            on = not s.speaker
            self.at(n + (D_SPEAKER_ON if on and not s.offhook else D_SPEAKER_OFF),
                    lambda: self._speaker_key(s))
        elif key in W.DIALPAD.values():
            d = [k for k, v in W.DIALPAD.items() if v == key][0]
            self._digit(s, d)
        elif key == W.K_TRANSFER:
            self.at(n + D_TRANSFER, lambda: self._transfer_key(s))
        elif key in (W.K_CONFERENCE, W.K_DROP):
            # [M] Seq C.10, C.11, C.13: no word; the next line button acts
            if s.active is not None and s.active not in ICOMS:
                s.prefix = "conference" if key == W.K_CONFERENCE else "drop"
            elif s.active in ICOMS:
                self.note(s.number, "Conference / Drop on an intercom call: not captured [?]; nothing done")
        elif key == W.K_MESSAGE:
            self.at(n + D_KEY, lambda: self._message_key(s))
        elif key == W.K_RECALL:
            # [M] Seq B.15: no word; a timed flash goes to the line
            if s.active is not None and s.active not in ICOMS:
                s.audio = "Line %s, flash sent (Recall)" % self.lines[s.active].name
                s.line_digits = ""
        elif key in s.buttons:
            self.at(n + D_KEY, lambda: self._feature_key(s, key))
        else:
            self.note(s.number, "key %02X: no feature on that button; no word sent" % key)

    def _digit(self, s, d):
        """[M] B R2: digits draw no word."""
        if s.active in ICOMS:
            self._icom_digit(s, d)
        elif s.active is not None:
            s.line_digits += d
            name = self.lines[s.active].name
            if self._withheld(s):
                s.audio = "Line %s, digit %s withheld (call restriction)" % (name, d)
            else:
                s.audio = "Line %s, DTMF %s" % (name, d)
        elif s.xfer is not None and (s.offhook or s.speaker):
            self._icom_digit(s, d)             # Seq C.5: Transfer + station number
        elif not (s.offhook or s.speaker):
            # [M1] Seq E.3: a speed-dial code dialled on hook starts a speaker call
            s.dial = d if d == "#" else (s.dial + d if s.dial.startswith("#") else "")
            if len(s.dial) == 3:
                code, s.dial = s.dial, ""
                number = self.speed.get(code) or s.speed.get(code)
                if number:
                    self.at(self.n + D_SPEED, lambda: self._speaker_dial(s, number))

    def _withheld(self, s):
        """[M] Seq I: the restriction only keeps the digit from the line."""
        d = s.line_digits
        if s.restriction == 2:
            return True
        if s.restriction == 6:
            if len(d) == 1:
                return d in "01"
            if len(d) == 2 and self.toll_area_code:
                return d[1] in "01"
        return False

    def _line_key(self, s, i):
        if s.link != "up" or s.mode != "normal":
            return
        prefix, s.prefix = s.prefix, None
        if i not in s.lines and not (self.lines[i].xfer and s.number in self.lines[i].xfer["at"]):
            return               # [M1] Seq B.13: silent
        ln = self.lines[i]
        a = s.line_lamp(i)
        legs = self._legs(s)
        if prefix == "drop" and i in legs:
            # [M] Seq C.13: a leg 3 -> 1 -> 0; the only line 3 -> 2 -> 0
            self._leave(s, i)
            s.push(a, 1 if len(legs) > 1 else 2)
            s.push(a, self._line_lamp_value_unselected(s, i))
            if len(legs) > 1:
                if s.active == i:
                    s.active = s.selected = [j for j in legs if j != i][0]
            else:
                s.active = s.selected = None
            self._refresh_others(s)
            self._audio(s)
            return
        if prefix == "conference" and legs:
            if i in legs:
                return           # [M1] already in the conference: nothing
            if ln.holder == s.number:
                s.push(a, 0xA)   # [M1] Seq C.11: 8 -> A -> 3
            elif ln.idle:
                if s.lamp(a) != 2:
                    s.push(a, 2) # [M] a free line: 2, then 3
            elif ln.users:
                self.note(s.number, "Conference with a line in use elsewhere: not captured [?]; nothing done")
                return
            else:
                self.note(s.number, "Conference with a ringing line or one held elsewhere: not captured [?]; 1, 3 chosen")
                s.push(a, 1)
            s.push(a, 3)
            ln.ringing = False
            ln.holder = None
            ln.xfer = None
            ln.users.add(s.number)
            s.conf_held.discard(i)
            self._end_hold_series_if_done(s)
            self._refresh_others(s)
            self._audio(s)
            return
        if i in legs:
            return
        if s.offhook or s.speaker:
            # [M] Seq B.8, C.2: the current line is released, not held; the new one taken
            if len(legs) > 1:
                self.note(s.number, "another line button during a conference: not captured [?]; the conference is released")
            self._drop_active(s)
            self._refresh_others(s)
            self._take(s, i)
            return
        # on hook
        if s.selected == i:
            return
        old = s.selected
        s.selected = i
        s.explicit = True
        s.request = i if ln.users else None     # [M1] Seq B.10 Line Request
        s.request_told = False
        if s.request is not None:
            self.note(s.number, "Line Request on Line %s: cancelling it is not captured [?]" % ln.name)
        if old is not None:
            s.push(self._lamp_of(s, old), self._sel_value(s, old))   # [M] old lamp 0 ...
        s.push(a, self._line_lamp_value(s, i))                       # ... new lamp 2 (A if held here)

    def _intercom_key(self, s, ap=ICOM):
        if s.link != "up" or s.mode != "normal" or s.active == ap:
            return
        if s.offhook or s.speaker:
            # [M] Seq B.8: the line is released with no hold (83=3,2,0), Intercom taken (81=1,3)
            self._drop_active(s)
            self._take(s, ap)
            self._refresh_others(s)
            return
        if s.selected == ap:
            return
        old = s.selected
        s.selected = ap
        s.explicit = True
        s.request = None
        if old is not None:
            s.push(self._lamp_of(s, old), self._sel_value(s, old))   # [M] 83=0 (4 if ringing)
        s.push(IC_LAMP[ap], self._sel_value(s, ap))                  # [M] 81=2

    def _hold(self, s):
        if s.link != "up" or s.mode != "normal":
            return
        s.prefix = None
        if s.active is None:
            return               # nothing to hold: silent
        if s.active in ICOMS:
            self.note(s.number, "Hold on Intercom: not captured [?]; nothing done")
            return
        legs = self._legs(s)
        if len(legs) > 1:
            # [M] Seq C.12: 83=7, 85=7, 83=3, 85=3, 83=1; the scan brings the 8s
            for v in (7, 3):
                for i in legs:
                    s.push(s.line_lamp(i), v)
            s.push(s.line_lamp(legs[0]), 1)
            for i in legs:
                s.paint(s.line_lamp(i), 8)
            s.conf_held = set(legs)
        else:
            a = s.line_lamp(legs[0])
            for v in (7, 3, 1, 8):   # [M] Seq C.1: 3 -> 7 -> 3 -> 1 -> 8
                s.push(a, v)
        for i in legs:
            self.lines[i].users.discard(s.number)
            self.lines[i].holder = s.number
        s.active = None
        s.selected = None
        s.explicit = False
        if s.speaker:
            self.note(s.number, "Hold on a speaker call: the speaker words are not captured [?]; none sent")
        if s.hold_beats is None:
            s.hold_beats = 0     # [M] one series per station; a second Hold does not restart it
        self._refresh_others(s)
        self._audio(s)

    def _conf_retrieve(self, s):
        """[M1] Seq C.12: one line button brings the whole conference back: 85=1, 83=1,
        83=3, 85=3 (in 2026-12-06_182657 after the button of Line A)."""
        legs = sorted(s.conf_held)
        for i in reversed(legs):
            s.push(s.line_lamp(i), 1)
        for i in legs:
            s.push(s.line_lamp(i), 3)
            self.lines[i].holder = None
            self.lines[i].users.add(s.number)
        s.conf_held = set()
        s.active = s.selected = legs[0]
        self._end_hold_series_if_done(s)
        self._refresh_others(s)
        self._audio(s)

    def _end_hold_series_if_done(self, s):
        if not any(ln.holder == s.number and not (ln.xfer and s.number in ln.xfer["at"])
                   for ln in self.lines):
            s.hold_beats = None  # [M] retrieving the call and holding again restarts it

    def _speaker_key(self, s):
        if s.link != "up" or s.mode != "normal":
            return
        if not s.speaker:
            if s.offhook:
                # [M1] Seq B.4: Speaker during a handset call: 18=4, 8E=1, lamp unchanged
                s.speaker = True
                s.push(W.ADDR_SPEAKER, W.SPK_CALL)
                s.push(W.L_SPEAKER, 1)
                return
            if s.selected is None:
                self.note(s.number, "Speaker on hook with no selected line: not captured [?]; nothing sent")
                return
            # [M] Seq B.4: 18=4, (93=1), 8E=1, line lamp 2 -> 3
            s.speaker = True
            s.push(W.ADDR_SPEAKER, W.SPK_CALL)
            self._sync_busy()
            if s.spk_leg is None:
                s.push(W.L_SPEAKER, 1)
            self._take(s, s.selected)
        else:
            s.speaker = False
            s.push(W.ADDR_SPEAKER, W.SPK_OFF)
            s.push(W.L_SPEAKER, 0)
            if not s.offhook:
                self._going_idle(s)           # [M] 18=5, 8E=0, 93=0, line lamp 2
                self._release(s, keep_selected=True)

    def _speaker_dial(self, s, number):
        """[M] Seq E.2, E.3: an Outside Auto Dial button or a speed-dial code used on
        hook: the control unit switches the speaker on and takes the selected line."""
        if s.link != "up" or s.mode != "normal" or s.offhook or s.speaker:
            return
        if s.selected is None or s.selected in ICOMS:
            self.note(s.number, "Auto Dial on hook with no line selected: not captured [?]; nothing sent")
            return
        s.speaker = True
        s.push(W.ADDR_SPEAKER, W.SPK_CALL)
        s.push(W.L_SPEAKER, 1)
        self._sync_busy()
        self._take(s, s.selected)
        s.audio += ", dialling %s (first digit 3.3 s after the line is taken [M])" % number

    # ------------------------------------------------------------------ transfer (Seq C.5 to C.8)
    def _transfer_key(self, s):
        if s.link != "up" or s.mode != "normal":
            return
        legs = self._legs(s)
        if s.active is None or s.active in ICOMS or len(legs) != 1:
            if s.active is not None:
                self.note(s.number, "Transfer on an intercom call or a conference: not captured [?]; nothing done")
            return               # [M1] Seq C.10: idle, or a second press: no word
        i = legs[0]
        ln = self.lines[i]
        if len(ln.users) > 1:
            self.note(s.number, "Transfer of a bridged call: not captured [?]; nothing done")
            return
        a = s.line_lamp(i)
        for v in (7, 5, 8):      # [M] 3 -> 7 -> 5 -> 8: parked like a held call
            s.push(a, v)
        ln.users.discard(s.number)
        ln.holder = s.number
        ln.xfer = dict(sender=s.number, target=None, at=set(), since=self.n, ret=None)
        s.active = s.selected = None
        s.explicit = False
        s.xfer = i
        s.dial = ""
        s.dialled = False
        if s.hold_beats is None:
            s.hold_beats = 0     # [M1] alert 96 after a minute when Transfer Return is off
        self._refresh_others(s)  # [M] 1 -> 5 at the sets that have the line
        s.audio = "transfer: dial the station (what the sender hears here is not recorded [?])"

    def _transfer_to(self, s, tnum, leg=None):
        """The station number is complete. leg: the announce that goes with it (C.7)."""
        i = s.xfer
        s.xfer = None
        ln = self.lines[i]
        x = ln.xfer
        t = self.st.get(tnum)
        if x is None or ln.holder != s.number:
            return
        if t is s:
            s.audio = "busy tone"
            s.tone = "busy"
            x["target"] = None
            ln.xfer = None       # [?] not captured; the call stays held at the sender
            return
        x["target"] = tnum
        x["since"] = self.n + 1
        if self.transfer_return:
            x["ret"] = self.n + RETURN_POLLS[self.transfer_return]
        if t is None or t.link != "up" or t.dnd or t.mode != "normal":
            # [M] Seq C.8: Do Not Disturb: parked, not rung; delivered when it goes off.
            # [?] a jack with no set, or a number the 410 has no jack for: taken the same
            return
        self._transfer_ring(t, i, announced=leg)

    def _transfer_ring(self, t, i, announced=None):
        """[M] Seq C.5: line lamp 4, the marker's lamp 0, line lamp 6, alert 97 on the tick."""
        ln = self.lines[i]
        ln.xfer["at"].add(t.number)
        t.run = None             # [M1] Seq C.9: each arrival restarts the count
        a = t.line_lamp(i)
        if t.link != "up" or t.mode != "normal":
            return
        if t.offhook or t.speaker:
            self.note(t.number, "transfer arriving at a busy station: not captured [?]; lamp 4 and one quiet ring chosen")
            t.push(a, 4)
            t.once = W.with_ring(W.A_RING_TRANSFER_Q, t.ring_choice)
            return
        t.push(a, 4)
        if announced is not None:
            # [M] Seq C.7: 81 back to 4 and, 0.4 to 1.5 s later, the line lamp 6
            ap = announced.ap
            if t.selected == ap:
                t.selected = None
                t.push(IC_LAMP[ap], 4)
            if announced.how == "ring":
                t.selected = i
                t.explicit = False
                t.push(a, 6)
            else:
                t.once = W.with_ring(W.A_RING_TRANSFER_Q, t.ring_choice)   # [M] 93 once
                self.at(self.n + ANNOUNCED_LINE_POLLS, lambda: self._refresh(t))
            return
        old = t.selected
        if old is not None and old != i:
            t.selected = None
            t.push(self._lamp_of(t, old), self._sel_value(t, old))
        t.selected = i
        t.explicit = False
        t.push(a, 6)

    def _transfer_returns(self, i):
        """[M] Seq C.6: the unanswered transfer rings at the sender as well."""
        ln = self.lines[i]
        x = ln.xfer
        x["ret"] = None
        s = self.st.get(x["sender"])
        if s is None or s.link != "up" or s.number in x["at"]:
            return
        x["since"] = self.n
        self._transfer_ring(s, i)
        # [?] whether the hold reminder still runs for a returned transfer: stopped here
        self._end_hold_series_if_done(s)

    # ------------------------------------------------------------------ timers and alerts
    def _timers(self):
        n = self.n
        # Delayed Ring running out
        for s in self.up():
            for i, due in list(s.delayed.items()):
                if n >= due:
                    del s.delayed[i]
                    if self.lines[i].ringing and s.mode == "normal" and not s.offhook and not s.speaker:
                        self._refresh(s)      # [M1] marker comes back: 85=0, 83=6
        # the 1.025 s tick (B R6)
        for i, ln in enumerate(self.lines):
            if ln.xfer and ln.xfer["ret"] is not None and n >= ln.xfer["ret"]:
                self._transfer_returns(i)
        if (n - self.tick_phase) % TICK_POLLS == 0:
            for s in self.up():
                self._tick(s)
        # the hold-reminder beat [M] grid, [I] mechanism
        nxt = self.hold_phase + (self._hold_beat_k * HOLD_BEAT_NUM) // HOLD_BEAT_DEN
        if n >= nxt:
            self._hold_beat_k += 1
            for s in self.up():
                if s.hold_beats is not None:
                    s.hold_beats += 1
                    if s.hold_beats % HOLD_BEATS == 0:
                        # [M] 96 on hook, [M1] 92 off hook; no lamp change
                        s.push_alert(W.A_HOLD_REMINDER_Q if (s.offhook or s.speaker)
                                     else W.A_HOLD_REMINDER)

    def _wanted_ring(self, s):
        if s.mode == "program":
            return W.with_ring(W.A_REMINDER_PROGRAM, s.ring_choice)
        if s.mode != "normal":
            return None               # [M] Seq G.1: no reminder in administration
        if s.offhook or s.speaker:
            return None
        if s.spk_leg is not None:
            return None               # [M] Seq C.7: no ring while the announce is on
        lines = [i for i in range(len(self.lines)) if self._audible(s, i)]
        if any(self.lines[i].xfer for i in lines):
            return W.with_ring(W.A_RING_TRANSFER, s.ring_choice)  # [M] 97, ring choice in it
        if lines:
            return W.with_ring(W.A_RING_OUTSIDE, s.ring_choice)   # [M] one stream for all lines
        if any(leg.how == "ring" and leg.state == "alert" for leg in s.inc):
            return 0x0E               # [M] Seq D.3 intercom ring
        return None

    def _tick(self, s):
        sent = False
        want = self._wanted_ring(s)
        if s.once is not None:
            s.push_alert(s.once)
            s.once = None
            s.zero_in = RING_TICKS    # [M] a lone 0x0000 where the repeat would have been
            sent = True
        elif want is not None:
            # [M] first alert of a run on the next tick, repeats every fifth tick;
            # [M1] a run that begins while another's count is running continues it
            s.run = 0 if s.run is None else s.run + 1
            if s.run % RING_TICKS == 0:
                s.push_alert(want)
                sent = True
        else:
            s.run = None
        if s.zero_in is not None:
            if s.zero_in <= 0:
                if not sent:
                    s.queue.append(W.ZERO)
                s.zero_in = None
            else:
                s.zero_in -= 1

    # ------------------------------------------------------------------ the outside world
    def line_ring(self, i):
        """A call starts ringing on line i (what the line jack would detect)."""
        ln = self.lines[i]
        if not ln.idle:
            self.note(None, "Line %s is %s: a new call cannot arrive on it" % (ln.name, ln.describe()))
            return False
        ln.ringing = True
        ln.ring_since = self.n
        for s in self.up():
            if i not in s.lines or s.mode != "normal":
                continue
            a = s.line_lamp(i)
            # [M1] Seq B.6: Do Not Disturb handles the call like No Ring
            opt = "none" if (s.dnd or s.button_free == "noring") else s.ring_opt[i]
            busy_here = s.offhook or s.speaker
            if busy_here:
                # [M] Seq B.9 call waiting: lamp 4, alert 8B once
                s.push(a, 4)
                if opt != "none":
                    s.once = W.with_ring(W.A_RING_OUTSIDE_Q, s.ring_choice)
                continue
            if opt == "ring":
                if s.selected == i:
                    s.push(a, 6)                         # [M] 2 -> 6
                else:
                    old = s.selected
                    s.push(a, 4)                         # [M] 85=4, 83=0, 85=6
                    if old is not None:
                        s.selected = None
                        s.push(self._lamp_of(s, old), self._sel_value(s, old))
                    s.selected = i
                    s.explicit = False
                    s.push(a, 6)
            else:
                # [M1] Seq B.6: 6 for one poll, then 4, and the marker moves on
                if opt == "delayed":
                    s.delayed[i] = self.n + DELAYED_RING_POLLS
                if s.selected == i:
                    s.push(a, 6)
                    s.push(a, 4)
                    s.selected = None
                    s.explicit = False
                    self._reselect(s)
                else:
                    s.push(a, 4)   # [I] not captured for a line that was not selected
        return True

    def line_caller_gone(self, i):
        """The caller gives up: [M] line lamp 0, marker back to its idle place."""
        ln = self.lines[i]
        if not ln.ringing:
            return False
        ln.ringing = False
        for s in self.up():
            s.delayed.pop(i, None)
            if s.once is not None and not any(self.lines[j].ringing for j in s.lines):
                s.once = None
            self._refresh(s)
        return True

    def line_disconnect(self, i):
        """The far end hangs up. [M1] Seq C.4: a held call is released (8 -> 0, marker
        home, no alert). A call in use is not touched: nothing was seen on the data
        pair for it, and what the 410 does on the line side is not captured [?]."""
        ln = self.lines[i]
        if ln.holder is None:
            self.note(None, "Line %s: far end gone; only a held call reacts (Automatic Hold Release)" % ln.name)
            return False
        holder = self.st.get(ln.holder)
        ln.holder = None
        ln.xfer = None
        if holder is not None:
            holder.conf_held.discard(i)
            if holder.xfer == i:
                holder.xfer = None
            self._end_hold_series_if_done(holder)
        for s in self.up():
            self._refresh(s)
        return True

    # ------------------------------------------------------------------ programming kept
    STATION_KEEPS = ("lines", "order", "ring_opt", "ring_choice", "announce_ok", "buttons",
                     "dnd", "privacy", "autoanswer", "message", "restriction", "button_free",
                     "speed")
    SYSTEM_KEEPS = ("groups", "transfer_return", "speed", "admin_allowed", "toll_area_code")

    def adopt(self, old):
        """Take over the programming of another control unit (the same box before a
        power cycle): a healthy 410 keeps it (`BEHAVIOUR.md` 4)."""
        import copy
        for k in self.SYSTEM_KEEPS:
            setattr(self, k, copy.deepcopy(getattr(old, k)))
        for num, s in self.st.items():
            if num in old.st:
                for k in self.STATION_KEEPS:
                    setattr(s, k, copy.deepcopy(getattr(old.st[num], k)))

    def programming(self):
        """The programming as plain data (JSON-ready), for saving."""
        st = {}
        for num, s in self.st.items():
            st[str(num)] = dict(
                lines=s.lines, order=s.order, ring_opt={str(k): v for k, v in s.ring_opt.items()},
                ring_choice=s.ring_choice, announce_ok=s.announce_ok,
                buttons={"%02X" % k: list(f) for k, f in s.buttons.items()},
                dnd=s.dnd, privacy=s.privacy, autoanswer=s.autoanswer, message=s.message,
                restriction=s.restriction, button_free=s.button_free, speed=s.speed)
        return dict(stations=st, groups={str(g): m for g, m in self.groups.items()},
                    transfer_return=self.transfer_return, speed=self.speed,
                    admin_allowed=self.admin_allowed, toll_area_code=self.toll_area_code)

    def load_programming(self, d):
        for num, v in d.get("stations", {}).items():
            s = self.st.get(int(num))
            if s is None:
                continue
            s.lines = [int(i) for i in v["lines"]]
            s.order = [int(i) for i in v["order"]]
            s.ring_opt = {int(k): o for k, o in v["ring_opt"].items()}
            s.buttons = {int(k, 16): tuple(f) for k, f in v["buttons"].items()}
            for k in ("ring_choice", "announce_ok", "dnd", "privacy", "autoanswer", "message",
                      "restriction", "button_free", "speed"):
                setattr(s, k, v[k])
        self.groups = {int(g): list(m) for g, m in d["groups"].items()}
        for k in ("transfer_return", "speed", "admin_allowed", "toll_area_code"):
            setattr(self, k, d[k])

    # ------------------------------------------------------------------ for the screen
    def snapshot(self):
        return dict(
            poll=self.n,
            system=dict(groups={str(g): m for g, m in self.groups.items() if m},
                        transfer_return=self.transfer_return, speed=dict(self.speed),
                        admin_allowed=self.admin_allowed, toll_area_code=self.toll_area_code),
            lines=[dict(name=ln.name, state=ln.describe()) for ln in self.lines],
            stations={num: dict(link=s.link, mode=s.mode, offhook=s.offhook, speaker=s.speaker,
                                src=s.src,
                                selected=("Intercom" if s.selected == ICOM else
                                          None if s.selected is None else "Line " + self.lines[s.selected].name),
                                audio=s.audio, tone=s.tone, ring_choice=s.ring_choice,
                                buttons={"%02X" % W.KEY_TO_LAMP[k]: feature_label(f)
                                         for k, f in s.buttons.items()},
                                lines=[self.lines[i].name for i in sorted(s.lines)],
                                order=[self.lines[i].name for i in s.order],
                                dnd=s.dnd, privacy=s.privacy, autoanswer=s.autoanswer,
                                message=s.message, restriction=s.restriction,
                                button_free=s.button_free,
                                speed={k: v for k, v in s.speed.items()},
                                ring_opt={self.lines[i].name: s.ring_opt[i] for i in s.lines},
                                announce_ok=s.announce_ok)
                      for num, s in self.st.items()})

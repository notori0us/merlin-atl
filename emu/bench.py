"""The wire between the control unit core and the set models, and the word log.

`Bench.step()` is one 25 ms poll: the control unit sends a word to every port, each
plugged set answers. Every exchange is logged per port in the format of a decoded
capture (`tools/README.md` section 3), so `tools/timeline.py` and the other tools read
emulator output like a real capture.

Standard library only.
"""
from . import words as W
from .cu import ControlUnit
from .setmodel import SetModel


def log_line(t_ms, dt_ms, c, s):
    """One poll in the decoded-capture format."""
    dt = "%7.2f" % dt_ms if dt_ms is not None else "      -"
    if s is None:
        return "%10.3f %s  C %04x %02x  S -  no-reply" % (t_ms, dt, c, W.crc8(c))
    return "%10.3f %s  C %04x %02x  S %04x %02x " % (t_ms, dt, c, W.crc8(c), s, W.crc8(s))


def log_header(ident, label, seconds):
    return ("# %s  %s  %.2f s  EMULATOR OUTPUT, not a capture: words only, no samples\n"
            "# written by emu/bench.py; check bytes computed, timing ideal (25.000 ms)"
            % (ident, label, seconds))


class Bench:
    def __init__(self, sets=None, cold=True, keep_log=True, **cu_args):
        """sets: {station number: model name}."""
        self.cu = ControlUnit(cold=cold, **cu_args)
        self.sets = {num: SetModel(model) for num, model in (sets or {10: "10btn"}).items()}
        self.keep_log = keep_log
        self.log = {num: [] for num in self.cu.st}   # per port: (poll, control, status)
        self.script = []                              # (poll, callable)

    def step(self):
        words = self.cu.send()
        n = self.cu.n
        for due, fn in [x for x in self.script if x[0] <= n]:
            fn()
        self.script = [x for x in self.script if x[0] > n]
        replies = {}
        for num, w in words.items():
            st = self.sets.get(num)
            replies[num] = st.reply(w) if st else None
            if self.keep_log:
                self.log[num].append((n, w, replies[num]))
        self.cu.receive(replies)
        return words, replies

    def run(self, polls):
        for _ in range(polls):
            self.step()

    def run_s(self, seconds):
        self.run(round(seconds * 1000 / W.POLL_MS))

    # -- scripted inputs with human timing (DESIGN S5)
    def at(self, poll, fn):
        self.script.append((poll, fn))

    def press(self, station, key, polls=6):
        """Hold a key for some polls (150 ms default; [M] 75 to 225 ms is typical)."""
        st = self.sets[station]
        st.key = key
        self.at(self.cu.n + 1 + polls, lambda: setattr(st, "key", None) if st.key == key else None)

    # -- the log
    def text(self, station, label="emulator"):
        rows = self.log[station]
        out = [log_header("emu", "station %d %s" % (station, label), len(rows) * W.POLL_MS / 1000)]
        prev = None
        for n, c, s in rows:
            t = n * W.POLL_MS
            out.append(log_line(t, None if prev is None else t - prev, c, s))
            prev = t
        return "\n".join(out) + "\n"

    def write(self, station, path, label="emulator"):
        with open(path, "w") as f:
            f.write(self.text(station, label))

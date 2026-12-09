"""The emulators on screen: one browser tab per station, one for the outside world.

    python3 -m emu.server                       # stations 10 (BIS-34D) and 11 (10-button)
    python3 -m emu.server --sets 10:bis34d,11:10btn,12:bis10 --port 8410 --warm

Then open http://127.0.0.1:8410/ . The process runs the control unit core and the set
models in real time (one poll every 25 ms) and serves the pages in `emu/web/`. The
browser only reports inputs and draws what the set model holds. It listens on
127.0.0.1 only. Standard library only; the alert sounds are rendered on demand by
`tools/synth_sounds.py` with the project's `.venv` and cached in a temporary folder.
"""
import argparse
import json
import os
import queue
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import faces
from . import words as W
from .bench import Bench, log_header, log_line
from .setmodel import MODELS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WEB = os.path.join(HERE, "web")
MIN_KEY_POLLS = 3      # [M] a 75 ms press (three polls) is the shortest seen acted on
LOG_KEEP = 20000       # polls kept per station for the log download (500 s)


class World:
    def __init__(self, sets, warm, state=None):
        self.lock = threading.Lock()
        self.sets_cfg = dict(sets)
        self.warm = warm
        self.subs = []                 # (station or "all", queue)
        self.sound_dir = tempfile.mkdtemp(prefix="merlin-emu-sounds-")
        self.sound_lock = threading.Lock()
        self.state = state             # file the programming is kept in, or None
        self.saved = None
        self.reset()
        if state and os.path.exists(state):
            with open(state) as f:
                self.bench.cu.load_programming(json.load(f))

    def reset(self, factory=False):
        """Power-cycle the control unit. Programming is kept across it, as on a
        healthy 410 (`BEHAVIOUR.md` 4); factory=True forgets it."""
        old = getattr(self, "bench", None)
        self.bench = Bench(self.sets_cfg, cold=not self.warm, keep_log=False)
        if old is not None and not factory:
            self.bench.cu.adopt(old.cu)
        self.last = {num: {} for num in self.bench.cu.st}     # last value written per address
        self.key_down = {}                                     # station -> poll of key down
        self.key_release = {}                                  # station -> key waiting to be released
        self.tail = {num: [] for num in self.bench.cu.st}
        self.last_change = {}                                  # station -> last word that changed something
        self.notes_sent = 0

    # -- one poll
    def step(self):
        with self.lock:
            b = self.bench
            # hold a clicked key for at least MIN_KEY_POLLS polls
            for num in list(self.key_release):
                if b.cu.n - self.key_down.get(num, 0) >= MIN_KEY_POLLS:
                    st = b.sets[num]
                    if st.key == self.key_release[num]:
                        st.key = None
                    del self.key_release[num]
            words, replies = b.step()
            n = b.cu.n
            if self.state and n % 80 == 0:
                text = json.dumps(b.cu.programming(), indent=1, sort_keys=True)
                if text != self.saved:
                    self.saved = text
                    with open(self.state + ".tmp", "w") as f:
                        f.write(text + "\n")
                    os.replace(self.state + ".tmp", self.state)
            snap = b.cu.snapshot()
            notes = b.cu.notes[self.notes_sent:]
            self.notes_sent = len(b.cu.notes)
            msgs = {}
            for num, w in words.items():
                s = replies.get(num)
                self.tail[num].append((n, w, s))
                if len(self.tail[num]) > LOG_KEEP:
                    del self.tail[num][:1000]
                kind = self._kind(num, w, snap["stations"][num]["src"])
                if kind in ("change", "alert"):
                    self.last_change[num] = "%.1f s  %s" % (n * W.POLL_MS / 1000, faces.control_text(w, num))
                msgs[num] = dict(n=n, c="%04x" % w, s=None if s is None else "%04x" % s,
                                 kind=kind, ct=faces.control_text(w, num),
                                 st=faces.status_text(s, num),
                                 set=b.sets[num].snapshot() if num in b.sets else None,
                                 cu=snap["stations"][num])
            panel = dict(n=n, polling=bool(words), lines=snap["lines"], system=snap["system"],
                         stations={num: dict(cu=snap["stations"][num],
                                             set=(b.sets[num].snapshot() if num in b.sets else None),
                                             c=self.last_change.get(num, ""))
                                   for num in b.cu.st},
                         notes=[dict(n=p, station=st, text=t) for p, st, t in notes])
        for who, q in list(self.subs):
            try:
                if who == "all":
                    q.put_nowait(panel)
                elif who in msgs:
                    q.put_nowait(msgs[who])
            except queue.Full:
                pass

    def _kind(self, num, w, src):
        """filler | scan (rewrites what was there) | change | alert | zero | flag."""
        if w & 0xC000:
            return "flag"
        addr, val = W.split(w)
        if addr < 0x10:
            if w & 0xFF:
                return "alert"
            return "scan" if src == "scan" else "zero"
        if addr == W.ADDR_FILLER:
            return "filler"
        last = self.last[num]
        if addr in W.CLEAR_BLOCKS:
            for a in list(last):
                if a & 0xF0 == addr:
                    last[a] = 0
            return "change"
        same = last.get(addr, 0 if addr != W.ADDR_SPEAKER else W.SPK_OFF) == val
        last[addr] = val
        return "scan" if same else "change"

    def run(self):
        nxt = time.monotonic()
        while True:
            self.step()
            nxt += W.POLL_MS / 1000
            d = nxt - time.monotonic()
            if d > 0:
                time.sleep(d)
            elif d < -0.5:
                nxt = time.monotonic()     # the laptop slept: do not replay the gap

    # -- inputs from the pages
    def set_input(self, d):
        with self.lock:
            b = self.bench
            num = int(d["station"])
            st = b.sets.get(num)
            if st is None:
                return "no set on station %d" % num
            what = d.get("what")
            if what == "hook":
                st.offhook = bool(d["value"])
            elif what == "tp":
                st.tp = d["value"] if d["value"] in ("P", "T") else ""
            elif what == "keydown":
                st.key = int(d["key"])
                self.key_down[num] = b.cu.n
                self.key_release.pop(num, None)
            elif what == "keyup":
                if st.key == int(d["key"]):
                    self.key_release[num] = st.key
            else:
                return "unknown input"
        return "ok"

    def world_input(self, d):
        act = d.get("action")
        if act in ("power", "factory"):
            with self.lock:
                self.reset(factory=(act == "factory"))
            return "ok"
        if act == "switch":
            # the option switches (Seq K.1): read when used, moving one sends nothing
            with self.lock:
                if d.get("name") in ("admin_allowed", "toll_area_code"):
                    setattr(self.bench.cu, d["name"], bool(d.get("value")))
                    return "ok"
            return "unknown switch"
        with self.lock:
            b = self.bench
            cu = b.cu
            if act in ("ring", "gone", "disconnect"):
                i = int(d["line"])
                fn = {"ring": cu.line_ring, "gone": cu.line_caller_gone,
                      "disconnect": cu.line_disconnect}[act]
                return "ok" if fn(i) else "nothing to do"
            num = int(d["station"])
            if act == "unplug" and num in b.sets:
                b.sets[num].unplug()
            elif act == "plug":
                model = d.get("model") or (b.sets[num].model if num in b.sets else "10btn")
                if model not in MODELS:
                    return "unknown model"
                from .setmodel import SetModel
                b.sets[num] = SetModel(model)
                self.sets_cfg[num] = model
            else:
                return "unknown action"
        return "ok"

    def log_text(self, num):
        with self.lock:
            rows = list(self.tail[num])
        out = [log_header("emu", "station %d live session" % num, len(rows) * W.POLL_MS / 1000)]
        prev = None
        for n, c, s in rows:
            t = n * W.POLL_MS
            out.append(log_line(t, None if prev is None else t - prev, c, s))
            prev = t
        return "\n".join(out) + "\n"

    def sound(self, code, steady, tone=None):
        """Render an alert code or a control-unit tone with tools/synth_sounds.py (the
        one recipe, SOUNDS.md R8)."""
        if tone is not None:
            name = "tone_%s.wav" % tone
        else:
            name = "alert_%02X%s.wav" % (code, "_steady" if steady else "")
        path = os.path.join(self.sound_dir, name)
        with self.sound_lock:
            if not os.path.exists(path):
                py = os.path.join(ROOT, ".venv", "bin", "python")
                tool = os.path.join(ROOT, "tools", "synth_sounds.py")
                if tone is not None:
                    cmd = [py, tool, "tone", tone, "-o", path]
                    if tone != "beep":
                        cmd += ["--seconds", "12.623"]   # 48 cadence units: every cadence fits [M]
                else:
                    cmd = [py, tool, "alert", "%02X" % code, "-o", path]
                if tone is None and steady:
                    cmd += ["--steady", "20"]
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=60,
                                   env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
                if r.returncode != 0 or not os.path.exists(path):
                    return None
        with open(path, "rb") as f:
            return f.read()


TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
         ".css": "text/css; charset=utf-8"}


def make_handler(world):
    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="text/plain; charset=utf-8"):
            if isinstance(body, str):
                body = body.encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            u = urlparse(self.path)
            q = parse_qs(u.query)
            p = u.path
            if p == "/":
                p = "/index.html"
            if p == "/meta":
                with world.lock:
                    b = world.bench
                    data = dict(sets={num: faces.face(num, s.model) for num, s in b.sets.items()},
                                stations=sorted(b.cu.st), models={k: v[2] for k, v in MODELS.items()},
                                lines=[ln.name for ln in b.cu.lines])
                return self._send(200, json.dumps(data), "application/json")
            if p == "/events":
                return self._events(q.get("station", ["all"])[0])
            if p == "/log":
                num = int(q.get("station", ["10"])[0])
                if num not in world.tail:
                    return self._send(404, "no such station")
                return self._send(200, world.log_text(num))
            if p.startswith("/sound/tone/"):
                tone = p.split("/")[-1].split(".")[0]
                if tone not in ("dial", "ringback", "busy", "error", "beep"):
                    return self._send(404, "no such tone")
                data = world.sound(0, False, tone=tone)
                if data is None:
                    return self._send(503, "synthesiser not available (.venv with numpy needed)")
                return self._send(200, data, "audio/wav")
            if p.startswith("/sound/alert/"):
                try:
                    code = int(p.split("/")[-1].split(".")[0], 16) & 0xFF
                except ValueError:
                    return self._send(404, "bad code")
                data = world.sound(code, "steady" in q)
                if data is None:
                    return self._send(503, "synthesiser not available (.venv with numpy needed)")
                return self._send(200, data, "audio/wav")
            name = os.path.basename(p)
            path = os.path.join(WEB, name)
            ext = os.path.splitext(name)[1]
            if ext in TYPES and os.path.isfile(path):
                with open(path, "rb") as f:
                    return self._send(200, f.read(), TYPES[ext])
            self._send(404, "not found")

        def _events(self, who):
            who = "all" if who == "all" else int(who)
            qu = queue.Queue(maxsize=400)
            world.subs.append((who, qu))
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Connection", "close")
            self.end_headers()
            try:
                while True:
                    msg = qu.get()
                    self.wfile.write(b"data: " + json.dumps(msg).encode() + b"\n\n")
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            finally:
                world.subs.remove((who, qu))
                self.close_connection = True

        def do_POST(self):
            # same-machine pages only: refuse a request another site made the browser send
            origin = self.headers.get("Origin")
            if origin and urlparse(origin).netloc != self.headers.get("Host"):
                return self._send(403, "cross-origin request refused")
            try:
                d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                if self.path == "/input":
                    return self._send(200, world.set_input(d))
                if self.path == "/world":
                    return self._send(200, world.world_input(d))
            except (ValueError, KeyError, TypeError) as e:
                return self._send(400, "bad request: %s" % e)
            self._send(404, "not found")
    return H


def parse_sets(text):
    sets = {}
    for part in text.split(","):
        num, _, model = part.partition(":")
        model = model or "10btn"
        if model not in MODELS:
            raise SystemExit("unknown set model %r (known: %s)" % (model, ", ".join(MODELS)))
        sets[int(num)] = model
    return sets


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sets", default="10:bis34d,11:10btn",
                    help="station:model pairs; models: " + ", ".join(MODELS))
    ap.add_argument("--port", type=int, default=8410)
    ap.add_argument("--warm", action="store_true",
                    help="skip the 6.45 s power-on sequence of the control unit")
    ap.add_argument("--state", metavar="FILE",
                    help="keep the programming in this JSON file across restarts of the emulator")
    a = ap.parse_args(argv)
    world = World(parse_sets(a.sets), a.warm, a.state)
    threading.Thread(target=world.run, daemon=True).start()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(world))
    srv.daemon_threads = True
    print("Merlin emulators on http://127.0.0.1:%d/  (Ctrl-C to stop)" % a.port)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

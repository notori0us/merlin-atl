"""Tests of the emulators against the sequences written in the documents.

    python3 -m unittest emu.test_emu            # from the project folder

Each test names the section it checks: P = PROTOCOL.md, B = BEHAVIOUR.md,
Seq = BEHAVIOUR-SEQUENCES.md. The last class replays a few real captures.
"""
import glob
import os
import sys
import unittest

from . import words as W
from .bench import Bench
from .cu import TICK_POLLS, RING_TICKS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B_, C, D = W.LINE_KEYS


def changes(bench, station, since=0):
    """[(poll, text)]: lamp and audio words that change a value, alert words, and
    lone 0x0000 words that are not the scan's own."""
    out = []
    last = {}
    rows = bench.log[station]
    for k, (n, c, s) in enumerate(rows):
        if c is None:
            continue
        addr, val = W.split(c)
        if c & 0xC000:
            text = "flag %04x" % c
        elif addr < 0x10:
            text = "ALERT %02X" % (c & 0xFF) if c & 0xFF else None
        elif addr == W.ADDR_FILLER:
            continue
        elif addr in W.CLEAR_BLOCKS:
            for a in list(last):
                if a & 0xF0 == addr:
                    last[a] = 0
            text = "%02X=%X" % (addr, val)
        else:
            if last.get(addr, 0) == val:
                continue
            last[addr] = val
            text = "%02X=%X" % (addr, val)
        if text and n >= since:
            out.append((n, text))
    return out


def texts(bench, station, since=0, drop=("19=0", "80=0", "90=0", "A0=0")):
    return [t for _, t in changes(bench, station, since) if t not in drop]


def warm(sets=None, **kw):
    b = Bench(sets or {11: "10btn"}, cold=False, **kw)
    b.run(120)             # attach and one scan pass
    return b


class Words(unittest.TestCase):
    def test_crc_vectors(self):                      # P 3.1
        for word, crc in [(0x0100, 0x58), (0x1100, 0xA3), (0x0000, 0x4E), (0x1000, 0xB5),
                          (0x0005, 0x14), (0x0043, 0xB0), (0x0042, 0x2B), (0x008F, 0xAB),
                          (0x8100, 0x77), (0x9100, 0x8C)]:
            self.assertEqual(W.crc8(word), crc, hex(word))

    def test_scan_shape(self):                       # P 4.1
        self.assertEqual(len(W.SCAN), 44)
        self.assertEqual(W.SCAN[:3], [0xA1, 0xA2, 0xA3])
        self.assertEqual(W.SCAN[24:34], [0x8A, 0x88, 0x86, 0x84, 0x82, 0x89, 0x87, 0x85, 0x83, 0x81])


class Link(unittest.TestCase):
    def test_power_on_no_set(self):                  # P 3.3, Seq A.1
        b = Bench({11: "10btn"}, cold=True)
        b.run(260)
        log = b.log[10]                              # jack 10 is empty
        self.assertEqual(log[0][1], 0x0000)
        self.assertEqual(log[1][0], 27)              # 0.65 s with no polls at all
        self.assertEqual(log[1][1], 0x1000)
        self.assertEqual([w for _, w, _ in log[2:14]], [0x9000] * 12)
        rest = [(n, w & 0xEFFF) for n, w, _ in log[14:]]
        self.assertEqual([(n, w) for n, w in rest if w != W.FILLER], [(198, 0x0190), (199, 0x0185)])

    def test_power_on_with_set(self):                # P 3.3: first lamp words 6.45 s on
        b = Bench({10: "bis34d"}, cold=True)
        b.run(400)
        log = b.log[10]
        self.assertTrue(all(not w & 0x8000 for _, w, _ in log))
        first = [(n, t) for n, t in changes(b, 10) if t not in ("19=0", "18=5")]
        self.assertEqual(first[0], (258, "80=0"))
        self.assertEqual([t for _, t in first[:4]], ["80=0", "90=0", "A0=0", "83=2"])

    def test_attach_sequence(self):                  # P 3.3, Seq A.2
        b = Bench({11: "10btn"}, cold=False)
        b.run(12)
        words = [w & 0xEFFF for _, w, _ in b.log[11]]
        # first reply at poll 0; the sequence starts within 50 ms
        seq = [w for w in words[2:12]]
        self.assertEqual(seq[:4], [0x0800, 0x0900, 0x0A00, 0x0000])
        self.assertIn(0x0832, seq)                   # the marker, 83=2
        self.assertEqual(seq[seq.index(0x0832) + 1:seq.index(0x0832) + 3], [0x0185, 0x0190])
        nxt = [w for w in words[seq.index(0x0832) + 5:] if w != W.FILLER]
        self.assertEqual(nxt[0], 0x0A10)             # the scan goes on at A1

    def test_scan_and_phase(self):                   # P 4, 4.1
        b = warm()
        start = b.cu.n + 1
        b.run(88 * 3)
        rows = [(n, w) for n, w, _ in b.log[11] if n >= start]
        for n, w in rows:
            self.assertEqual((w >> 12) & 1, (n // 20) & 1)        # 1 Hz square wave
        cmds = [(n, w & 0xEFFF) for n, w in rows if (w & 0xEFFF) != W.FILLER]
        self.assertEqual(len(cmds), 39 * 3)                        # 39 words per 2.2 s pass
        a1 = [n for n, w in cmds if w >> 4 == 0xA1]
        self.assertEqual([y - x for x, y in zip(a1, a1[1:])], [88, 88])
        order = [w >> 4 for n, w in cmds if a1[0] <= n < a1[1]]
        want = [x for x in W.SCAN if x is not None and x != "ZERO"]
        self.assertEqual([x for x in order if x != 0], want)
        self.assertTrue(all(n % 2 == cmds[0][0] % 2 for n, _ in cmds))   # every other poll

    def test_unplug(self):                           # P 3.3, Seq A.3
        b = warm()
        n0 = b.cu.n
        b.sets[11].unplug()
        b.run(60)
        rows = [(n, w) for n, w, s in b.log[11] if n > n0]
        flagged = [w for n, w in rows if w & 0x8000]
        self.assertEqual(len(flagged), 12)
        last_answered = b.log[11][n0][1] & 0x0FFF if b.log[11][n0][0] == n0 else None
        self.assertEqual(len({w & 0x0FFF for w in flagged}), 1)   # one word repeated
        after = [w & 0xEFFF for n, w in rows[13:] if (w & 0xEFFF) != W.FILLER]
        self.assertEqual(after[3:5], [0x0190, 0x0185])            # 19=0, 18=5
        self.assertEqual(len(after), 5)                           # then fillers only
        self.assertEqual(b.cu.st[11].link, "empty")
        self.assertIsNotNone(last_answered)

    def test_plug_in_at_t(self):                     # Seq A.2 [M1]
        b = Bench({10: "bis34d"}, cold=False)
        b.run(10)
        from .setmodel import SetModel
        st = SetModel("10btn")
        st.tp = "T"
        b.sets[11] = st
        b.run(100)
        self.assertEqual(texts(b, 11, drop=()), [])               # fillers only at T
        n0 = b.cu.n
        st.tp = ""
        b.run(10)
        ch = changes(b, 11)
        self.assertEqual(ch[0], (n0 + 1 + 2, "80=0"))             # 50 ms after T is left

    def test_plug_in_at_p(self):                     # Seq A.2 [M1]
        b = Bench({10: "bis34d"}, cold=False)
        b.run(10)
        from .setmodel import SetModel
        st = SetModel("10btn")
        st.tp = "P"
        b.sets[11] = st
        b.run(80)
        t = texts(b, 11)
        self.assertIn("81=1", t)
        self.assertIn("83=6", t)
        self.assertIn("ALERT 83", t)


class Calls(unittest.TestCase):
    def test_lift_and_hang_up(self):                 # Seq B.2
        b = warm({10: "bis34d"})
        n = b.cu.n + 1
        b.sets[10].offhook = True
        b.run(40)
        self.assertEqual(changes(b, 10, n)[:2], [(n + 5, "93=1"), (n + 6, "83=3")])
        n = b.cu.n + 1
        b.sets[10].offhook = False
        b.run(40)
        self.assertEqual(changes(b, 10, n), [(n + 9, "93=0"), (n + 10, "83=2")])

    def test_ordinary_station_has_no_own_lamp(self):  # Seq B.2
        b = warm()
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(20)
        self.assertEqual(changes(b, 11, n), [(n + 5, "83=3")])

    def test_hook_debounce(self):                    # B R9, Seq J
        b = warm()
        b.sets[11].offhook = True
        b.run(40)
        n = b.cu.n + 1
        b.sets[11].offhook = False                   # 50 ms on hook: ignored
        b.run(2)
        b.sets[11].offhook = True
        b.run(40)
        self.assertEqual(texts(b, 11, n), [])
        n = b.cu.n + 1
        b.sets[11].offhook = False                   # 200 ms: ends the call
        b.run(8)
        b.sets[11].offhook = True
        b.run(40)
        self.assertEqual(texts(b, 11, n)[:2], ["83=2", "83=3"])

    def test_one_poll_lift(self):                    # B R9: 25 ms off hook is acted on
        b = warm()
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(1)
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["83=3", "83=2"])

    def test_select_line(self):                      # Seq B.1
        b = warm()
        n = b.cu.n + 1
        b.press(11, D)
        b.run(20)
        self.assertEqual(changes(b, 11, n), [(n + 2, "83=0"), (n + 3, "89=2")])

    def test_speakerphone(self):                     # Seq B.4
        b = warm({10: "bis34d"})
        n = b.cu.n + 1
        b.press(10, W.K_SPEAKER)
        b.run(40)
        self.assertEqual(texts(b, 10, n), ["18=4", "93=1", "8E=1", "83=3"])
        n = b.cu.n + 1
        b.press(10, W.K_SPEAKER)
        b.run(40)
        self.assertEqual(texts(b, 10, n), ["18=5", "8E=0", "93=0", "83=2"])

    def test_speaker_with_handset(self):             # Seq B.4 [M1]
        b = warm()
        b.sets[11].offhook = True
        b.run(40)
        n = b.cu.n + 1
        b.press(11, W.K_SPEAKER)
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["18=4", "8E=1"])
        n = b.cu.n + 1
        b.sets[11].offhook = False                   # call stays on the speaker
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["18=5", "18=4"])
        n = b.cu.n + 1
        b.sets[11].offhook = True                    # handset lifted on a speaker call
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["18=5", "8E=0"])

    def test_intercom_select_and_release(self):      # B R8, Seq B.8
        b = warm()
        n = b.cu.n + 1
        b.press(11, W.K_INTERCOM)
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["83=0", "81=2"])
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["81=3"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["81=2", "81=0", "83=2"])


class Ringing(unittest.TestCase):
    def test_ring_on_selected_line(self):            # Seq B.5, B R6
        b = warm()
        n = b.cu.n + 1
        b.cu.line_ring(0)
        b.run(TICK_POLLS * 12)
        ch = changes(b, 11, n)
        self.assertEqual(ch[0], (n, "83=6"))
        rings = [p for p, t in ch if t == "ALERT 8F"]
        self.assertLessEqual(rings[0] - n, TICK_POLLS + 1)        # on the next tick
        self.assertEqual([y - x for x, y in zip(rings, rings[1:])],
                         [TICK_POLLS * RING_TICKS] * (len(rings) - 1))
        log = {p: w for p, w, _ in b.log[11]}
        for p in rings:                                           # P 4.4 rule 3
            self.assertTrue(W.is_zero(log[p - 1]))

    def test_ring_on_other_line_then_caller_gives_up(self):       # Seq B.5
        b = warm()
        n = b.cu.n + 1
        b.cu.line_ring(1)
        b.run(4)
        self.assertEqual(texts(b, 11, n)[:3], ["85=4", "83=0", "85=6"])
        b.run(100)
        n = b.cu.n + 1
        b.cu.line_caller_gone(1)
        b.run(TICK_POLLS * 6)
        self.assertEqual(texts(b, 11, n), ["85=0", "83=2"])       # and no more rings

    def test_answer(self):                           # Seq B.5
        b = warm()
        b.cu.line_ring(0)
        b.run(60)
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(TICK_POLLS * 6)
        ch = changes(b, 11, n)
        self.assertEqual(ch[0], (n + 5, "83=3"))
        self.assertNotIn("ALERT 8F", [t for _, t in ch])
        # a lone 0x0000 on the first tick after the lift
        zeros = [p for p, w, _ in b.log[11] if p > n and W.is_zero(w) and b.cu.st[11].src]
        self.assertTrue(any((p - b.cu.tick_phase) % TICK_POLLS <= 2 for p in zeros))

    def test_call_waiting(self):                     # Seq B.9
        b = warm()
        b.sets[11].offhook = True
        b.run(60)
        n = b.cu.n + 1
        b.cu.line_ring(1)
        b.run(TICK_POLLS * 12)
        t = texts(b, 11, n)
        self.assertEqual(t, ["85=4", "ALERT 8B"])                 # once, nothing more

    def test_delayed_ring(self):                     # Seq B.6 [M1]
        b = warm()
        b.cu.st[11].ring_opt[0] = "delayed"
        n = b.cu.n + 1
        b.cu.line_ring(0)
        b.run(500)
        ch = changes(b, 11, n)
        self.assertEqual([t for _, t in ch[:3]], ["83=6", "83=4", "85=2"])
        self.assertEqual([t for _, t in ch[3:5]], ["85=0", "83=6"])
        self.assertAlmostEqual((ch[3][0] - n) * 0.025, 8.9, delta=0.1)
        self.assertEqual(ch[5][1], "ALERT 8F")
        self.assertLess((ch[5][0] - ch[4][0]), TICK_POLLS + 2)

    def test_no_ring(self):                          # Seq B.6 [M1]
        b = warm()
        b.cu.st[11].ring_opt[0] = "none"
        n = b.cu.n + 1
        b.cu.line_ring(0)
        b.run(600)
        self.assertEqual(texts(b, 11, n), ["83=6", "83=4", "85=2"])
        n = b.cu.n + 1
        b.cu.line_caller_gone(0)
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["83=0", "85=0", "83=2"])


class Hold(unittest.TestCase):
    def setUp(self):
        self.b = warm({10: "bis34d", 11: "10btn"})
        b = self.b
        b.sets[11].offhook = True
        b.run(40)
        self.n = b.cu.n + 1
        b.press(11, W.K_HOLD)
        b.run(40)

    def test_hold_words(self):                       # Seq C.1
        b, n = self.b, self.n
        self.assertEqual(changes(b, 11, n),
                         [(n + 4, "83=7"), (n + 5, "83=3"), (n + 6, "83=1"), (n + 7, "83=8")])
        self.assertIn("83=5", texts(b, 10, n))                   # Seq C.2: every other station

    def test_holder_hangs_up_and_retrieves(self):    # Seq C.1, C.2
        b = self.b
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["85=2"])
        n = b.cu.n + 1
        b.press(11, A)                               # held line's button, handset down
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["85=0", "83=A"])
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["83=3"])

    def test_retrieve_after_seizing_another_line(self):   # Seq C.2
        b = self.b
        b.sets[11].offhook = False
        b.run(40)
        b.sets[11].offhook = True
        b.run(40)
        n = b.cu.n + 1
        b.press(11, A)
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["85=2", "85=0", "83=1", "83=3"])

    def test_reminder(self):                         # P 4.4, B R10
        b, n = self.b, self.n
        b.sets[11].offhook = False
        b.run(6000)
        rem = [p for p, t in changes(b, 11, n) if t == "ALERT 96"]
        self.assertTrue(57.9 <= (rem[0] - n) * 0.025 <= 62.9, (rem[0] - n) * 0.025)
        self.assertTrue(all(2512 <= y - x <= 2514 for x, y in zip(rem, rem[1:])))
        self.assertGreaterEqual(len(rem), 2)

    def test_reminder_off_hook_is_quiet(self):       # Seq C.3 [M1]
        b, n = self.b, self.n
        b.run(2600)
        self.assertIn("ALERT 92", texts(b, 11, n))

    def test_far_end_hangs_up(self):                 # Seq C.4 [M1]
        b = self.b
        b.sets[11].offhook = False
        b.run(40)
        n = b.cu.n + 1
        b.cu.line_disconnect(0)
        b.run(3000)
        self.assertEqual(texts(b, 11, n), ["83=0", "85=0", "83=2"])   # and no reminder


class TwoStations(unittest.TestCase):
    def test_other_station_takes_the_selected_line(self):   # Seq B.7
        b = warm({10: "bis34d", 11: "10btn"})
        n = b.cu.n + 1
        b.sets[10].offhook = True
        b.run(40)
        # [M] 2026-12-06_153709: the station lamp (Auto Dial 10 on 86) comes first
        self.assertEqual(texts(b, 11, n), ["86=1", "83=3", "83=1", "85=2"])
        n = b.cu.n + 1
        b.sets[10].offhook = False
        b.run(40)
        # the line words are [M]; that 86=0 precedes them is [I]
        self.assertEqual(texts(b, 11, n), ["86=0", "83=0", "85=0", "83=2"])

    def test_attendant_sees_station_busy(self):      # B R7, Seq B.7
        b = warm({10: "bis34d", 11: "10btn"})
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(40)
        self.assertEqual(texts(b, 10, n), ["94=1", "83=3", "83=1", "85=2"])

    def test_other_station_takes_a_held_call(self):  # Seq C.2
        b = warm({10: "bis34d", 11: "10btn"})
        b.sets[11].offhook = True
        b.run(40)
        b.press(11, W.K_HOLD)
        b.run(40)
        b.sets[10].offhook = True                    # seizes Line B
        b.run(40)
        n = b.cu.n + 1
        b.press(10, A)
        b.run(20)
        self.assertEqual(texts(b, 10, n), ["85=2", "85=0", "83=1", "83=3"])
        self.assertIn("83=1", texts(b, 11, n))       # the holder's lamp goes 8 -> 1


class Program(unittest.TestCase):
    def test_program_mode(self):                     # B R11, Seq F.1 to F.4
        b = warm()
        n = b.cu.n + 1
        b.sets[11].tp = "P"
        b.run(TICK_POLLS * 7)
        t = texts(b, 11, n, drop=())
        i = t.index("80=0")
        self.assertEqual(t[i:i + 6], ["80=0", "90=0", "A0=0", "81=1", "83=6", "85=6"])
        rem = [p for p, x in changes(b, 11, n) if x == "ALERT 83"]
        self.assertEqual(rem[1] - rem[0], TICK_POLLS * RING_TICKS)
        n = b.cu.n + 1
        b.press(11, A)
        b.run(20)
        self.assertEqual(changes(b, 11, n), [(n + 3, "83=D")])
        b.press(11, A)
        b.run(20)
        b.press(11, A)
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["83=D", "83=4", "83=6"])
        n = b.cu.n + 1
        b.press(11, W.K_SPEAKER)                     # ring 4 -> 5: reminder word at once
        b.run(6)
        self.assertEqual(changes(b, 11, n), [(n + 3, "ALERT A3")])
        n = b.cu.n + 1
        b.press(11, W.K_INTERCOM)
        b.run(20)
        self.assertEqual(texts(b, 11, n)[0], "81=0")
        n = b.cu.n + 1
        b.sets[11].tp = "T"                          # overshoot through T: ignored
        b.run(6)
        b.sets[11].tp = ""
        b.run(TICK_POLLS * 12)
        t = texts(b, 11, n, drop=())
        self.assertEqual(t[:3], ["80=0", "90=0", "A0=0"])
        self.assertIn("83=2", t)
        self.assertNotIn("ALERT A3", [x for p, x in changes(b, 11, n + TICK_POLLS * 5)])
        self.assertEqual(b.cu.st[11].ring_choice, 5)             # kept by the control unit


def key(b, st, k, hold=6, after=12):
    b.press(st, k, hold)
    b.run(hold + after)


def dial(b, st, digits):
    for d in digits:
        key(b, st, W.DIALPAD[d], 5, 6)


def three():
    return warm({10: "bis34d", 11: "10btn", 12: "10btn"})


def icom_call(b, frm, number):
    b.sets[frm].offhook = True
    b.run(20)
    key(b, frm, W.K_INTERCOM)
    n = b.cu.n + 1
    dial(b, frm, number)
    b.run(20)
    return n


AD11 = W.LAMP_TO_KEY[0x94]          # the attendant's Auto Dial 11 button


class IntercomCalls(unittest.TestCase):
    def test_voice_announce_and_caller_hangs_up(self):   # Seq D.2
        b = three()
        n = icom_call(b, 10, "11")
        self.assertEqual(texts(b, 11, n), ["18=1", "81=4", "8E=1", "86=8", "83=0", "81=6"])
        self.assertEqual(texts(b, 10, n), [])            # the caller is sent nothing
        self.assertEqual(b.cu.st[10].tone, "beep")
        n = b.cu.n + 1
        b.sets[10].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["18=5", "86=0", "81=2", "81=0", "8E=0", "83=2"])

    def test_answer_by_lifting(self):                    # Seq D.2
        b = three()
        icom_call(b, 10, "11")
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(30)
        self.assertEqual(texts(b, 11, n), ["18=5", "81=3", "8E=0", "86=1"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["81=2", "81=0", "83=2"])

    def test_announcement_disabled_rings(self):          # Seq D.3
        b = three()
        b.cu.st[11].announce_ok = False
        n = icom_call(b, 10, "11")
        b.run(TICK_POLLS * (RING_TICKS + 1))
        self.assertEqual(texts(b, 11, n), ["81=4", "83=0", "81=6", "ALERT 0E", "ALERT 0E"])
        self.assertEqual(b.cu.st[10].tone, "ringback")
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(30)
        self.assertEqual(texts(b, 11, n), ["81=3"])

    def test_announce_to_a_set_on_a_line(self):          # Seq D.2 [M1]
        b = three()
        b.sets[11].offhook = True
        b.run(30)
        n = icom_call(b, 10, "11")
        self.assertEqual(texts(b, 11, n), ["18=1", "81=4", "8E=1", "86=8"])
        n = b.cu.n + 1
        b.sets[10].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["18=5", "86=0", "81=0", "8E=0"])

    def test_busy_and_error_tones(self):                 # Seq D.8
        b = three()
        b.cu.st[11].dnd = True
        n = icom_call(b, 10, "11")
        self.assertEqual(b.cu.st[10].tone, "busy")
        self.assertEqual(texts(b, 11, n), [])
        b.sets[10].offhook = False
        b.run(40)
        icom_call(b, 10, "15")                           # a jack with no set
        self.assertEqual(b.cu.st[10].tone, "busy")
        b.sets[10].offhook = False
        b.run(40)
        icom_call(b, 10, "5")
        self.assertEqual(b.cu.st[10].tone, "error")

    def test_group_page(self):                           # Seq D.5
        b = three()
        n = icom_call(b, 10, "70")
        for st in (11, 12):
            self.assertEqual(texts(b, st, n), ["18=3", "81=4", "8E=1", "86=8", "83=0", "81=6"])
        n = b.cu.n + 1
        b.sets[11].offhook = True                        # answering a page
        b.run(30)
        self.assertEqual(texts(b, 11, n), ["18=5", "81=3", "8E=0", "86=1"])

    def test_manual_signaling(self):                     # Seq D.7
        b = three()
        n = b.cu.n + 1
        b.press(10, AD11, 20)
        b.run(60)
        self.assertEqual(texts(b, 11, n), ["ALERT 05", "86=8", "86=0"])
        self.assertEqual(texts(b, 10, n), [])
        zeros = [k for k, c, s in b.log[11] if k >= n and W.is_zero(c) and b.cu.st[11].src != ""]
        self.assertGreaterEqual(len(zeros), 2)           # one before the alert, one at release
        b.sets[11].offhook = True
        b.run(30)
        n = b.cu.n + 1
        b.press(10, AD11, 10)
        b.run(40)
        self.assertIn("ALERT 01", texts(b, 11, n))       # the subdued beep off hook

    def test_messages(self):                             # Seq D.10
        b = three()
        n = b.cu.n + 1
        key(b, 10, 0x7C)
        key(b, 10, AD11)
        self.assertEqual(texts(b, 10, n), ["94=2"])
        self.assertEqual(texts(b, 11, n), ["8F=1"])
        n = b.cu.n + 1
        key(b, 11, W.K_MESSAGE)
        self.assertEqual(texts(b, 11, n), ["8F=0"])
        self.assertEqual(texts(b, 10, n), ["94=0"])

    def test_call_pickup(self):                          # Seq C.15
        b = three()
        b.cu.st[12].ring_opt[0] = "none"                 # rings at 10 and 11 only
        b.cu.line_ring(0)
        b.run(50)
        b.sets[12].offhook = True                        # takes Line B, its selected line
        b.run(30)
        key(b, 12, W.K_INTERCOM)
        n = b.cu.n + 1
        dial(b, 12, "#310")
        b.run(20)
        self.assertEqual(texts(b, 12, n), ["81=2", "81=0", "83=1", "83=3"])


class Transfers(unittest.TestCase):
    def start(self):
        b = three()
        b.cu.line_ring(0)
        b.run(50)
        b.sets[11].offhook = True
        b.run(30)
        return b

    def test_plain_transfer_and_return(self):            # Seq C.5, C.6
        b = self.start()
        n = b.cu.n + 1
        key(b, 11, W.K_TRANSFER)
        self.assertEqual(texts(b, 11, n), ["83=7", "83=5", "83=8"])
        self.assertEqual(texts(b, 12, n), ["83=5"])
        n = b.cu.n + 1
        dial(b, 11, "12")
        last_digit = b.cu.n
        b.run(60)
        self.assertEqual(texts(b, 11, n), [])
        self.assertEqual(texts(b, 12, n), ["83=4", "85=0", "83=6", "ALERT 97"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["85=2"])      # marker moves on, the line stays 8
        n = b.cu.n + 1
        b.run(700)
        got = changes(b, 11, n)
        self.assertEqual([t for _, t in got], ["83=4", "85=0", "83=6", "ALERT 97"])
        back = (got[0][0] - last_digit) * 0.025
        self.assertTrue(12.7 <= back <= 18.4, back)      # [M] range at count 3
        n = b.cu.n + 1
        b.sets[12].offhook = True
        b.run(30)
        self.assertEqual(texts(b, 12, n), ["83=3"])
        # from a ringing 6 through 3 to 1, as an outside call answered elsewhere [I]
        self.assertEqual(texts(b, 11, n), ["83=3", "83=1", "85=2"])

    def test_sender_takes_it_back(self):                 # Seq C.5
        b = self.start()
        key(b, 11, W.K_TRANSFER)
        dial(b, 11, "12")
        b.run(60)
        n = b.cu.n + 1
        key(b, 11, A)
        self.assertEqual(texts(b, 11, n), ["83=1", "83=3"])
        self.assertEqual(texts(b, 12, n), ["83=3", "83=1", "85=2"])
        m = b.cu.n + 1
        b.run(TICK_POLLS * (RING_TICKS + 1))
        self.assertNotIn("ALERT 97", texts(b, 12, m))

    def test_announced_transfer(self):                   # Seq C.7
        b = self.start()
        n = b.cu.n + 1
        key(b, 11, W.K_TRANSFER)
        key(b, 11, W.K_INTERCOM)
        dial(b, 11, "12")
        b.run(80)
        self.assertEqual(texts(b, 12, n), ["83=5", "18=1", "81=4", "8E=1", "85=0", "81=6",
                                           "83=4", "81=4", "83=6", "ALERT 93"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(100)
        self.assertEqual(texts(b, 12, n), ["18=5", "81=0", "8E=0", "ALERT 97"])
        n = b.cu.n + 1
        b.sets[12].offhook = True
        b.run(30)
        self.assertEqual(texts(b, 12, n), ["83=3"])      # the lift takes the outside caller

    def test_transfer_to_do_not_disturb(self):           # Seq C.8
        b = self.start()
        b.cu.st[12].buttons[0x60] = ("dnd",)
        key(b, 12, 0x60)
        key(b, 11, W.K_TRANSFER)
        n = b.cu.n + 1
        dial(b, 11, "12")
        b.run(60)
        self.assertEqual(texts(b, 12, n), [])            # parked, not rung
        key(b, 12, 0x60)                                 # Do Not Disturb off: delivered
        self.assertEqual(texts(b, 12, n)[:4], ["84=0", "83=4", "85=0", "83=6"])


class Conference(unittest.TestCase):
    def test_conference_hold_retrieve_hang_up(self):     # Seq C.11, C.12
        b = warm()
        b.sets[11].offhook = True
        b.run(30)
        n = b.cu.n + 1
        key(b, 11, W.K_CONFERENCE)
        key(b, 11, B_)
        self.assertEqual(texts(b, 11, n), ["85=2", "85=3"])
        n = b.cu.n + 1
        key(b, 11, W.K_HOLD)
        b.run(100)
        self.assertEqual(texts(b, 11, n), ["83=7", "85=7", "83=3", "85=3", "83=1", "85=8", "83=8"])
        n = b.cu.n + 1
        key(b, 11, A)
        self.assertEqual(texts(b, 11, n), ["85=1", "83=1", "83=3", "85=3"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["83=1", "83=0", "85=1", "83=2", "85=0"])

    def test_conference_with_a_held_line_and_drop(self): # Seq C.11, C.13
        b = warm()
        b.sets[11].offhook = True
        b.run(30)
        key(b, 11, W.K_HOLD)
        key(b, 11, B_)
        n = b.cu.n + 1
        key(b, 11, W.K_CONFERENCE)
        key(b, 11, A)
        self.assertEqual(texts(b, 11, n), ["83=A", "83=3"])
        n = b.cu.n + 1
        key(b, 11, W.K_DROP)
        key(b, 11, A)
        self.assertEqual(texts(b, 11, n), ["83=1", "83=0"])
        n = b.cu.n + 1
        key(b, 11, W.K_DROP)
        key(b, 11, B_)
        self.assertEqual(texts(b, 11, n), ["85=2", "85=0"])

    def test_bridging_and_privacy(self):                 # Seq C.14
        b = three()
        b.sets[11].offhook = True
        b.run(30)
        b.sets[12].offhook = True
        b.run(30)
        n = b.cu.n + 1
        key(b, 12, A)
        self.assertEqual(texts(b, 11, n), ["85=0", "83=6", "83=F"])   # 12 lets go of Line B first
        n = b.cu.n + 1
        b.sets[12].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), ["83=6", "83=3"])
        key(b, 11, 0x72)                                 # Privacy on
        b.sets[12].offhook = True
        b.run(30)
        n = b.cu.n + 1
        key(b, 12, A)
        self.assertEqual(texts(b, 11, n), ["85=0"])      # kept out: nothing for Line A
        key(b, 11, 0x72)                                 # off: let in at once
        self.assertEqual(texts(b, 11, n), ["85=0", "8A=0", "83=6", "83=F"])

    def test_line_request(self):                         # Seq B.10
        b = three()
        b.sets[11].offhook = True
        b.run(30)
        n = b.cu.n + 1
        key(b, 12, A)
        self.assertEqual(texts(b, 12, n), ["85=0", "83=3"])
        n = b.cu.n + 1
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 12, n), ["ALERT 96", "83=2"])


class Buttons(unittest.TestCase):
    def program(self, b, st, keys):
        b.sets[st].tp = "P"
        b.run(60)
        n = b.cu.n + 1
        for k in keys:
            if isinstance(k, str):
                dial(b, st, k)
            else:
                key(b, st, k)
        got = [t for t in texts(b, st, n) if not t.startswith("ALERT")]
        b.sets[st].tp = ""
        b.run(120)
        return got

    def test_programming_is_silent_and_takes(self):      # Seq F.5, F.6, E.2
        b = warm()
        self.assertEqual(self.program(b, 11, [0x71, "*905551212", 0x60, "*71"]), [])
        s = b.cu.st[11]
        self.assertEqual(s.buttons[0x71], ("outside", "5551212"))
        self.assertEqual(s.buttons[0x60], ("dnd",))
        n = b.cu.n + 1
        key(b, 11, 0x60)
        self.assertEqual(texts(b, 11, n), ["84=1"])
        key(b, 11, 0x60)
        n = b.cu.n + 1
        key(b, 11, 0x71)                                 # Outside Auto Dial on hook
        self.assertEqual(texts(b, 11, n), ["18=4", "8E=1", "83=3"])

    def test_a_feature_lives_on_one_button(self):        # Seq F.5 [I]
        b = warm()
        self.program(b, 11, [0x60, "*72"])
        self.assertEqual(b.cu.st[11].buttons[0x60], ("privacy",))
        self.assertNotIn(0x72, b.cu.st[11].buttons)

    def test_line_selection_order(self):                 # Seq F.7, B.16
        b = warm()
        self.assertEqual(self.program(b, 11, ["**", B_, A, C, D]), [])
        self.assertEqual(b.cu.st[11].order, [1, 0, 2, 3])
        self.assertEqual(b.sets[11].lamps.get(0x85), 2)
        self.program(b, 11, ["**"])
        self.assertEqual(b.cu.st[11].order, [])
        self.assertEqual(b.sets[11].lamps.get(0x81), 2)  # Intercom selected

    def test_do_not_disturb_is_no_ring(self):            # Seq B.6
        b = warm()
        b.cu.st[11].dnd = True
        n = b.cu.n + 1
        b.cu.line_ring(0)
        b.run(TICK_POLLS * 3)
        self.assertEqual(texts(b, 11, n), ["83=6", "83=4", "85=2"])

    def test_restriction_withholds_digits_only(self):    # Seq I
        b = warm()
        b.cu.st[11].restriction = 6
        b.sets[11].offhook = True
        b.run(30)
        n = b.cu.n + 1
        dial(b, 11, "1")
        self.assertEqual(texts(b, 11, n), [])
        self.assertIn("withheld", b.cu.st[11].audio)

    def test_system_speed_dial_on_hook(self):            # Seq E.3
        b = warm()
        b.cu.speed["#60"] = "101"
        n = b.cu.n + 1
        dial(b, 11, "#60")
        b.run(20)
        self.assertEqual(texts(b, 11, n), ["18=4", "8E=1", "83=3"])


class Administration(unittest.TestCase):
    def enter(self, b):
        b.sets[10].tp = "P"
        b.run(100)
        n = b.cu.n + 1
        key(b, 10, 0x7C)
        b.run(100)
        return n

    def test_enter_select_restrict_leave(self):          # Seq G.1, G.2, G.5, G.10
        b = three()
        n = self.enter(b)
        self.assertEqual(texts(b, 10, n), ["81=3", "A1=2", "83=4", "85=4", "87=4", "89=4",
                                           "83=0", "89=0", "87=0", "85=0", "81=2"])
        self.assertEqual(texts(b, 11, n), ["86=1"])      # the attendant shows as busy
        m = b.cu.n + 1
        b.run(TICK_POLLS * (RING_TICKS + 1))
        self.assertEqual(texts(b, 10, m), [])            # the reminder stops
        n = b.cu.n + 1
        key(b, 10, AD11)
        self.assertEqual(texts(b, 10, n), ["94=1", "83=1", "85=1", "87=1", "89=1", "81=3"])
        n = b.cu.n + 1
        for want in ("81=2", "81=6", "81=3"):
            key(b, 10, W.K_INTERCOM)
            self.assertEqual(texts(b, 10, n)[-1], want)
        b.sets[10].tp = ""
        b.run(150)
        self.assertEqual(b.sets[10].lamps.get(0x83), 2)
        self.assertFalse(b.sets[10].lamps.get(0x94))
        self.assertFalse(b.sets[10].lamps.get(0xA1))

    def test_administer_must_be_the_first_key(self):     # Seq G.1
        b = three()
        b.sets[10].tp = "P"
        b.run(100)
        key(b, 10, W.DIALPAD["5"])
        n = b.cu.n + 1
        key(b, 10, 0x7C)
        self.assertEqual([t for t in texts(b, 10, n) if not t.startswith("ALERT")], [])
        self.assertEqual(b.cu.st[10].mode, "program")

    def test_switch_1_up_refuses(self):                  # Seq G.1 [M1]
        b = three()
        b.cu.admin_allowed = False
        self.enter(b)
        self.assertEqual(b.cu.st[10].mode, "program")

    def test_line_assignment_and_refusal(self):          # Seq G.3
        b = three()
        b.sets[11].offhook = True                        # station 11 is using Line A
        b.run(30)
        self.enter(b)
        key(b, 10, AD11)
        n = b.cu.n + 1
        key(b, 10, A)
        self.assertEqual(texts(b, 10, n), ["ALERT D6"])
        n = b.cu.n + 1
        key(b, 10, B_)
        self.assertEqual(texts(b, 10, n), ["85=0"])
        self.assertEqual(b.cu.st[11].lines, [0, 2, 3])
        key(b, 10, B_)
        self.assertEqual(texts(b, 10, n), ["85=0", "85=1"])
        self.assertEqual(b.cu.st[11].order, [0, 2, 3])   # missing from the order until ** is redone

    def test_paging_group_and_transfer_return(self):     # Seq G.7, G.4
        b = three()
        self.enter(b)
        n = b.cu.n + 1
        dial(b, 10, "*70")
        self.assertEqual(texts(b, 10, n), ["94=1", "95=1", "96=1"])
        n = b.cu.n + 1
        key(b, 10, W.LAMP_TO_KEY[0x96])                  # 13 out
        key(b, 10, W.LAMP_TO_KEY[0x97])                  # 14 in
        key(b, 10, W.LAMP_TO_KEY[0x98])                  # a fourth: refused silently
        self.assertEqual(texts(b, 10, n), ["96=0", "97=1"])
        self.assertEqual(b.cu.groups[70], [11, 12, 14])
        n = b.cu.n + 1
        key(b, 10, 0x7C)
        self.assertEqual(texts(b, 10, n), ["94=0", "95=0", "97=0"])
        dial(b, 10, "*25")
        self.assertEqual(b.cu.transfer_return, 5)
        dial(b, 10, "#60*90101")
        self.assertEqual(b.cu.speed["#60"], "101")

    def test_button_free(self):                          # Seq G.6, B.14
        b = three()
        self.enter(b)
        key(b, 10, AD11)
        n = b.cu.n + 1
        dial(b, 10, "*31")
        self.assertEqual(texts(b, 10, n), ["94=8"])
        self.assertEqual(texts(b, 11, n), ["83=0"])
        n = b.cu.n + 1
        b.sets[11].offhook = True
        b.run(30)
        b.sets[11].offhook = False
        b.run(40)
        self.assertEqual(texts(b, 11, n), [])            # no word; the line is taken inside
        n = b.cu.n + 1
        dial(b, 10, "*34")
        self.assertEqual(texts(b, 10, n), ["94=1"])
        self.assertEqual(texts(b, 11, n), ["83=2"])

    def test_programming_survives_a_power_cycle(self):   # B 4
        b = three()
        b.cu.st[11].ring_choice = 1
        b.cu.transfer_return = 5
        from .cu import ControlUnit
        new = ControlUnit(cold=True)
        new.adopt(b.cu)
        self.assertEqual(new.st[11].ring_choice, 1)
        self.assertEqual(new.transfer_return, 5)
        import json
        third = ControlUnit(cold=True)
        third.load_programming(json.loads(json.dumps(b.cu.programming())))
        self.assertEqual(third.programming(), b.cu.programming())
        self.assertEqual(third.st[10].buttons, b.cu.st[10].buttons)


class Invariants(unittest.TestCase):
    def test_long_session(self):
        """Every alert follows a 0x0000 (P 4.4 rule 3); the set model understands every
        word; the log reads as a decoded capture."""
        b = Bench({10: "bis34d", 11: "10btn"}, cold=True)
        s10, s11 = b.sets[10], b.sets[11]
        plan = [(300, lambda: b.cu.line_ring(0)), (420, lambda: setattr(s10, "offhook", True)),
                (500, lambda: b.press(10, W.K_HOLD)), (560, lambda: b.cu.line_ring(1)),
                (700, lambda: setattr(s11, "offhook", True)), (760, lambda: b.press(11, W.K_SPEAKER)),
                (800, lambda: setattr(s10, "offhook", False)), (900, lambda: setattr(s11, "tp", "P")),
                (1000, lambda: b.press(10, A)), (1100, lambda: setattr(s10, "offhook", True)),
                (1300, lambda: setattr(s11, "offhook", False)), (1400, lambda: b.press(11, W.K_SPEAKER)),
                (1500, lambda: setattr(s10, "tp", "P")), (1700, lambda: setattr(s10, "offhook", False)),
                (1800, lambda: b.press(10, W.K_SPEAKER)), (2000, lambda: setattr(s10, "tp", "")),
                (2100, lambda: s11.unplug())]
        for p, fn in plan:
            b.at(p, fn)
        b.run(4500)
        for num in (10, 11):
            words = [w for _, w, _ in b.log[num]]
            for prev, w in zip(words, words[1:]):
                if W.is_alert(w) and not w & 0x8000:
                    self.assertTrue(W.is_zero(prev), "%04x before %04x" % (prev, w))
        self.assertEqual(s10.unknown, [])
        self.assertEqual(s11.unknown, [])
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import timeline
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(b.text(10))
        try:
            polls = timeline.parse(f.name)
        finally:
            os.unlink(f.name)
        self.assertEqual(len(polls), len(b.log[10]))
        self.assertTrue(all(p["c"] is not None for p in polls))


SAME = ["2026-12-04_235829", "2026-12-06_183326", "2026-12-06_181731", "2026-12-06_185941",
        "2026-12-06_192704", "2026-12-07_201449"]


@unittest.skipUnless(glob.glob(os.path.join(ROOT, "captures", SAME[0] + "*.txt")), "captures not present")
class Replay(unittest.TestCase):
    def test_captures_still_reproduced(self):
        from . import replay
        for ident in SAME:
            r = replay.replay(replay.find(ident))
            self.assertEqual((ident, replay.verdict(r)), (ident, "same"), replay.detail(r))


if __name__ == "__main__":
    unittest.main()

"""Program mode at a set (T/P at P) and administration at the attendant set.

A mix-in of `cu.ControlUnit`; the rules are `BEHAVIOUR.md` R11 and
`BEHAVIOUR-SEQUENCES.md` sections F and G. Nearly everything keyed in these modes is
silent on the data pair [M]: the result shows only when the button or the setting is
used. What the 410 does with an entry it does not accept cannot be seen either, so
the parser here simply forgets a code it does not know.

Standard library only.
"""
from . import cu as C
from . import words as W

DIGIT = {v: k for k, v in W.DIALPAD.items()}
BUTTON_CODES = {"*66": ("page",), "*70": ("autoanswer",), "*71": ("dnd",), "*72": ("privacy",),
                "*85": ("pickup",), "*73": ("last",), "*74": ("saved",)}
ONE_BUTTON_ONLY = ("page", "autoanswer", "dnd", "privacy", "pickup", "last", "saved", "sendmsg")
RESTRICT_STEP = {3: 2, 2: 6, 6: 3}       # [M] Seq G.5
GROUP_SIZE = 3                            # [M] Seq G.7: a fourth member is refused silently


class Programming:
    # ------------------------------------------------------------------ program mode (B R11)
    def _program_in(self, s):
        if s.link != "up" or s.mode != "normal":
            return
        if not (s.status is not None and s.status & W.S_P):
            return
        if s.offhook or s.speaker or s.active is not None:
            self.note(s.number, "T/P to P during a call: [M1] words, meaning [?]; not modelled, waits for the hang-up")
            return
        self._end_out(s)
        s.mode = "program"
        s.selected = None
        s.explicit = False
        s.request = None
        s.prog = dict(target=None, buf="", order=None, order_done=False, number=None,
                      first=True, admin_seq="")
        # [M] 2026-12-06_230208: 19=0, 18=5, then the three clear words
        s.queue.append(W.cword(W.ADDR_19, 0))
        s.push(W.ADDR_SPEAKER, W.SPK_OFF)
        for a in W.CLEAR_BLOCKS:
            s.queue.append(W.cword(a, 0))
        s.picture = {W.ADDR_SPEAKER: W.SPK_OFF}
        s.push(W.L_INTERCOM, 1 if s.announce_ok else 0)   # [M] Seq F.4
        # [M] every line lamp shows its ring option. In two captures the first two
        # went out at once and the rest came with the scan; the rule is [?].
        for k, i in enumerate(sorted(s.lines)):
            if k < 2:
                s.push(s.line_lamp(i), C.OPT_LAMP[s.ring_opt[i]])
            else:
                s.paint(s.line_lamp(i), C.OPT_LAMP[s.ring_opt[i]])

    def _program_out(self, s):
        if s.mode == "normal":
            return
        if s.status is not None and s.status & W.S_P:
            return               # chattering contact: still at P
        was = s.mode
        if was == "program" and s.prog["order"] is not None:
            s.order = list(s.prog["order"])       # [M] Seq F.7: the new selection order
        s.mode = "normal"
        for a in W.CLEAR_BLOCKS:   # [M] the three clear words again
            s.queue.append(W.cword(a, 0))
        # [M] the normal picture follows with the scan, within 0.3 to 2 s
        s.picture = {W.ADDR_SPEAKER: W.SPK_OFF}
        s.selected = self._marker_target(s)
        for i in range(len(self.lines)):
            v = self._line_lamp_value(s, i)
            if v:
                s.paint(s.line_lamp(i), v)
        for ap in C.ICOMS:
            v = self._sel_value(s, ap)
            if v:
                s.paint(C.IC_LAMP[ap], v)
        for lamp, target in s.autodial.items():     # [M] back 0.7 to 0.9 s after exit
            v = self._station_lamp(s, target)
            if v:
                s.paint(lamp, v)
        self._paint_features(s)
        if was == "admin":
            self._sync_busy()                       # the others see the attendant free again

    def _program_key(self, s, key):
        if s.mode == "admin":
            return self._admin_key(s, key)
        if s.mode != "program":
            return
        p = s.prog
        first, p["first"] = p["first"], False
        d = DIGIT.get(key)
        f = s.buttons.get(key)
        if s.number == 10:
            # [M] Seq G.1: Administer or #01, and it must be the first key after P
            seq = (p["admin_seq"] + d) if (d and p["admin_seq"] is not None) else None
            p["admin_seq"] = seq if (seq and "#01".startswith(seq)) else None
            if (first and f and f[0] == "sendmsg") or seq == "#01":
                if self.admin_allowed:
                    self._admin_in(s)
                return           # [M1] option switch 1 at Normal: ignored, no word
        if key in W.LINE_KEYS:
            i = W.LINE_KEYS.index(key)
            if i not in s.lines:
                return
            if p["order"] is not None and not p["order_done"]:
                # [M] Seq F.7: after ** the line buttons give the order; no word
                if i not in p["order"]:
                    p["order"].append(i)
                    if len(p["order"]) >= len(s.lines):
                        p["order_done"] = True
                    return
                p["order_done"] = True   # [M1] a repeated line ends the entry; cause [?]
            s.ring_opt[i] = C.OPT_STEP[s.ring_opt[i]]
            s.push(s.line_lamp(i), C.OPT_LAMP[s.ring_opt[i]])
        elif key == W.K_SPEAKER:
            # [M] Seq F.3: one extra reminder word at once in the new ring
            s.ring_choice = C.RING_STEP[s.ring_choice]
            s.push_alert(W.with_ring(W.A_REMINDER_PROGRAM, s.ring_choice))
        elif key == W.K_INTERCOM:
            s.announce_ok = not s.announce_ok
            s.push(W.L_INTERCOM, 1 if s.announce_ok else 0)
        elif key in (W.K_HOLD, W.K_DROP):
            # [D] User's Guide p. 13: inside a number Hold stores a pause, Drop a stop
            self._number_char(s, "p" if key == W.K_HOLD else "s")
        elif d is not None:
            self._program_digit(s, d)
        elif key in W.KEY_TO_LAMP and key != W.K_INTERCOM2:
            p["target"], p["buf"], p["number"] = key, "", None    # [M] Seq F.5: silent
        # [M] B R11: everything else is silent

    def _number_char(self, s, ch):
        p = s.prog
        if p["number"] is None:
            return False
        kind, where = p["number"]
        if kind == "button":
            s.buttons[where] = ("outside", s.buttons[where][1] + ch)
        else:
            s.speed[where] += ch
        return True

    def _program_digit(self, s, d):
        p = s.prog
        if self._number_char(s, d):
            return
        buf = p["buf"] + d
        key = p["target"]
        if key is None:
            if buf == "**":
                p["order"], p["order_done"], buf = [], False, ""
            elif len(buf) == 6:
                # [M1] Seq E.4: Personal Speed Dial: #01 to #22, *90, the number
                if buf[0] == "#" and buf[1:3].isdigit() and 1 <= int(buf[1:3]) <= 22 and buf[3:] == "*90":
                    s.speed[buf[:3]] = ""
                    p["number"] = ("speed", buf[:3])
                buf = ""
            elif buf[0] not in "*#":
                buf = ""
        else:
            feat = None
            if buf in BUTTON_CODES:
                feat = BUTTON_CODES[buf]
            elif len(buf) == 4 and buf.startswith("*6"):
                if buf[2:].isdigit() and 10 <= int(buf[2:]) <= 29:
                    feat = ("auto", int(buf[2:]))
                else:
                    buf = ""
            elif buf == "*90":
                feat = ("outside", "")
            elif len(buf) == 6 and buf.startswith("*95#"):
                feat = ("speed", buf[3:])
            elif len(buf) >= 6 or buf[0] != "*":
                buf = ""
            if feat is not None:
                self._assign(s, key, feat)
                p["number"] = ("button", key) if feat[0] == "outside" else None
                p["target"], buf = None, ""
        p["buf"] = buf

    def _assign(self, s, key, feat):
        """[I] Seq F.5: a feature lives on one button; a button whose feature moved
        away is blank. Takes effect at once."""
        if feat[0] in ONE_BUTTON_ONLY:
            for k in [k for k, f in s.buttons.items() if f[0] == feat[0] and k != key]:
                del s.buttons[k]
        s.buttons[key] = feat

    # ------------------------------------------------------------------ administration (Seq G)
    def _adm_lamp(self, s, tnum):
        for lamp, t in s.autodial.items():
            if t == tnum:
                return lamp
        return None

    def _admin_in(self, s):
        """[M] 81=3 (81=2 at once if announcements are disabled here), A1=2, the line
        lamps 4 and then 0, 81=2; the last ones come with the scan."""
        s.mode = "admin"
        s.adm = dict(sel=None, group=None, buf="", speed=None)
        k = s.key_of("sendmsg")
        s.push(W.L_INTERCOM, 3 if s.announce_ok else 2)
        s.push(W.KEY_TO_LAMP[k] if k is not None else 0xA1, 2)
        ls = sorted(s.lines)
        for i in ls:
            s.push(s.line_lamp(i), 4)
        for k2, i in enumerate(ls):
            (s.push if k2 == 0 else s.paint)(s.line_lamp(i), 0)
        s.paint(W.L_INTERCOM, 2)
        self._sync_busy()        # [M1] the others see the attendant as busy throughout

    def _admin_key(self, s, key):
        a = s.adm
        d = DIGIT.get(key)
        f = s.buttons.get(key)
        if d is not None:
            return self._admin_digit(s, d)
        a["buf"], a["speed"] = "", None
        if key in W.LINE_KEYS:
            self._adm_line(s, W.LINE_KEYS.index(key))
        elif key == W.K_INTERCOM:
            if a["sel"] is not None:           # [M] Seq G.5: Restrict steps 3 -> 2 -> 6 -> 3
                t = self.st[a["sel"]]
                t.restriction = RESTRICT_STEP[t.restriction]
                s.push(W.L_INTERCOM, t.restriction)
        elif f and f[0] == "auto":
            if a["group"] is not None:
                self._adm_member(s, f[1])
            else:
                self._adm_select(s, f[1])
        elif f and f[0] == "sendmsg":
            self._adm_close_group(s)           # [M] Administer closes the group, change kept

    def _adm_select(self, s, tnum):
        """[M] Seq G.2: the station's lamp 1, its lines 1, 81 = its restriction."""
        a = s.adm
        if tnum not in self.st:
            self.note(s.number, "station %d: no such jack on a 410; selecting it is not captured [?]" % tnum)
            return
        self._adm_close_group(s)
        old = a["sel"]
        if old is not None and old != tnum:
            lamp = self._adm_lamp(s, old)
            if lamp is not None:
                s.push(lamp, 0)
        a["sel"] = tnum
        t = self.st[tnum]
        lamp = self._adm_lamp(s, tnum)
        if lamp is not None:
            s.push(lamp, 1)
        for i in range(len(self.lines)):
            v = 1 if i in t.lines else 0
            if s.lamp(s.line_lamp(i)) != v:
                s.push(s.line_lamp(i), v)
        s.push(W.L_INTERCOM, t.restriction)

    def _adm_clear(self, s):
        """[M1] Seq G.4, G.7: 81=2, the station's lamp 0, the line lamps 0."""
        a = s.adm
        if a["sel"] is None:
            return
        s.push(W.L_INTERCOM, 2)
        lamp = self._adm_lamp(s, a["sel"])
        if lamp is not None:
            s.push(lamp, 0)
        for i in range(len(self.lines)):
            if s.lamp(s.line_lamp(i)):
                s.push(s.line_lamp(i), 0)
        a["sel"] = None

    def _adm_line(self, s, i):
        """[M] Seq G.3: a line button toggles that line for the selected station."""
        a = s.adm
        if a["sel"] is None or a["group"] is not None:
            return               # [M] no station selected: nothing
        t = self.st[a["sel"]]
        ln = self.lines[i]
        live = t.link == "up" and t.mode == "normal"
        if i in t.lines:
            if t.number in ln.users or ln.holder == t.number:
                s.push_alert(0xD6)   # [M] the one audible refusal; fixed code, no lamp change
                return
            if live:
                if t.lamp(t.line_lamp(i)):
                    t.push(t.line_lamp(i), 0)
            t.lines.remove(i)
            if i in t.order:
                t.order.remove(i)
            if live and t.selected == i:
                t.selected = None
                t.explicit = False
                self._reselect(t)
            s.push(s.line_lamp(i), 0)
        else:
            # [M] a line given back is missing from the selection order until ** is redone
            t.lines.append(i)
            t.lines.sort()
            t.ring_opt.setdefault(i, "ring")
            if live:
                self._refresh(t)
            s.push(s.line_lamp(i), 1)

    def _adm_member(self, s, tnum):
        """[M] Seq G.7: a member's button removes it, another station's adds it."""
        g = self.groups[s.adm["group"]]
        lamp = self._adm_lamp(s, tnum)
        if tnum in g:
            g.remove(tnum)
            if lamp is not None:
                s.push(lamp, 0)
        elif len(g) < GROUP_SIZE:
            g.append(tnum)
            if lamp is not None:
                s.push(lamp, 1)

    def _adm_close_group(self, s):
        a = s.adm
        if a["group"] is None:
            return
        for m in self.groups[a["group"]]:
            lamp = self._adm_lamp(s, m)
            if lamp is not None:
                s.push(lamp, 0)
        a["group"] = None

    def _admin_digit(self, s, d):
        a = s.adm
        if a["speed"] is not None and d.isdigit():
            self.speed[a["speed"]] += d        # [M] Seq G.8: silent
            return
        a["speed"] = None
        buf = a["buf"] + d
        if buf[0] in "12":
            if len(buf) == 2:
                if buf.isdigit() and a["group"] is None:
                    self._adm_select(s, int(buf))
                buf = ""
        elif buf[0] == "*":
            if len(buf) == 3:
                self._admin_code(s, buf)
                buf = ""
        elif buf[0] == "#":
            if len(buf) == 6:
                if buf[1:3].isdigit() and 60 <= int(buf[1:3]) <= 99 and buf[3:] == "*90":
                    self.speed[buf[:3]] = ""
                    a["speed"] = buf[:3]
                buf = ""
        else:
            buf = ""
        a["buf"] = buf

    def _admin_code(self, s, code):
        a = s.adm
        n = code[2]
        if not n.isdigit():
            return
        if code in ("*31", "*32", "*34"):
            # [M1] Seq G.6: the station's lamp shows the setting: 8, 4 or 1
            if a["sel"] is None:
                return
            t = self.st[a["sel"]]
            self._set_button_free(t, {"1": "ring", "2": "noring", "4": None}[n])
            lamp = self._adm_lamp(s, t.number)
            if lamp is not None:
                s.push(lamp, {"1": 8, "2": 4, "4": 1}[n])
        elif code[1] == "7":
            # [M] Seq G.7: the selection is cleared, then the members' lamps go to 1
            self._adm_clear(s)
            self._adm_close_group(s)
            a["group"] = 70 + int(n)
            for m in self.groups[a["group"]]:
                lamp = self._adm_lamp(s, m)
                if lamp is not None:
                    s.push(lamp, 1)
        elif code[1] == "2":
            # [M1] Seq G.4: with a station selected the entry only clears the selection
            if a["sel"] is not None:
                self._adm_clear(s)
            else:
                self.transfer_return = int(n)
        elif code == "*99" or code[1] == "4":
            self.note(s.number, "%s (System Reset / square operation): not modelled, nothing changed" % code)

    def _set_button_free(self, t, mode):
        """[M1] Seq B.14: the marker lamp goes out and every line lamp stays dark."""
        live = t.link == "up" and t.mode == "normal"
        if mode and t.button_free is None and live:
            for i in range(len(self.lines)):
                if t.lamp(t.line_lamp(i)):
                    t.push(t.line_lamp(i), 0)
        was, t.button_free = t.button_free, mode
        if not mode and was and live:
            self._refresh(t)     # [M1] *34 puts the marker lamp back

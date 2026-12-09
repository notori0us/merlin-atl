"""Intercom calls, pages, signalling, messages and the feature buttons.

A mix-in of `cu.ControlUnit`; the rules are `BEHAVIOUR-SEQUENCES.md` sections C.15, D
and E. An intercom call is a `Leg` from the caller to one station (a page has one leg
per member). The caller's set is sent nothing after the digits [M]: what it hears
(beep, ringing, busy or error tone) is audio from the control unit, kept here as
`station.audio` and `station.tone` for the screen.

Standard library only.
"""
from . import cu as C
from . import words as W

A_ICOM_RING = 0x0E         # [M] Seq D.3, set on hook, every fifth tick
A_ICOM_RING_Q = 0x0A       # [M] set off hook, or its speaker taken: once
A_SIGNAL = 0x05            # [M] Seq D.7, lasts as long as the key
A_SIGNAL_Q = 0x01          # [M] target off hook
TOGGLES = ("dnd", "privacy", "autoanswer")


class Intercom:
    # ------------------------------------------------------------------ legs
    def _inc_on(self, s, ap):
        for leg in s.inc:
            if leg.ap == ap:
                return leg
        return None

    def _free_ap(self, t):
        for ap in C.ICOMS:       # [M1] Seq D.4: a second caller gets the second appearance
            if t.active != ap and self._inc_on(t, ap) is None:
                return ap
        return None

    def _icom_digit(self, s, d):
        if s.dialled:
            return
        s.dial += d
        s.tone = None            # [M] the dial tone stops at the first digit
        s.audio = "dialling %s" % s.dial
        b = s.dial
        n = self.n
        plain_transfer = s.active is None

        def done(audio=None, tone=None):
            s.dialled = True
            if audio:
                s.audio, s.tone = audio, tone

        if b[0] in "12":
            if len(b) == 2:
                done()
                self.at(n + C.D_DIAL, lambda: self._dial_station(s, int(b)))
        elif plain_transfer:
            done("error tone [I]: not a station number", "error")
        elif b == "6":
            # [M1] Seq D.6: accepted with no paging equipment; no word
            done("loudspeaker page: open to the paging output")
        elif b[0] == "7":
            if len(b) == 2:
                done()
                self.at(n + C.D_DIAL, lambda: self._page(s, int(b)))
        elif b[0] == "#":
            if len(b) >= 2 and b[1] != "3":
                done("error tone [I]", "error")
                self.note(s.number, "code %s on Intercom: not modelled (only #3, Call Pickup)" % b[:2])
            elif len(b) == 4:
                done()
                if b[2:].isdigit():
                    self.at(n + C.D_DIAL, lambda: self._pickup(s, int(b[2:])))
        else:
            done("error tone", "error")     # [M1] Seq D.8: at once on the impossible digit

    def _dial_station(self, s, tnum):
        if s.link != "up":
            return
        if s.active is None:
            if s.xfer is not None and (s.offhook or s.speaker):
                self._transfer_to(s, tnum)          # Seq C.5
                s.audio = "silent (transferred to %d)" % tnum
            return
        if s.active not in C.ICOMS:
            return
        t = self.st.get(tnum)
        leg = self._call(s, t) if t is not None else None
        if leg is None:
            # [M1] Seq D.8: Do Not Disturb, a jack with no set, the caller's own number
            s.audio, s.tone = "busy tone", "busy"
        elif leg.how == "ring":
            s.audio, s.tone = "intercom ringing tone (station %d)" % tnum, "ringback"
        else:
            s.audio, s.tone = "announce beep, then open to station %d" % tnum, "beep"
        if s.xfer is not None:
            if leg is not None:
                leg.line = s.xfer
            self._transfer_to(s, tnum, leg=leg)     # Seq C.7 announced transfer

    def _call(self, s, t, page=False):
        """Start a leg to station t; None when it cannot be reached (the caller gets busy tone)."""
        if t is s or t.link != "up" or t.dnd or t.mode != "normal":
            return None
        ap = self._free_ap(t)
        if ap is None:
            return None
        speaker_free = t.spk_leg is None and not t.speaker
        if page:
            if not speaker_free:
                return None                # [?] a member whose speaker is taken: left out
            how = "page"
        else:
            how = "announce" if (t.announce_ok and speaker_free) else "ring"
        leg = C.Leg(s, t, ap, how, self.n)
        s.out.append(leg)
        t.inc.append(leg)
        lamp = C.IC_LAMP[ap]
        if how == "ring":
            # [M] Seq D.3: 81=4, the marker's lamp 0, 81=6, then alert 0E on the tick;
            # off hook: 81=4 and alert 0A once. No change of 18.
            t.push(lamp, 4)
            if t.offhook or t.speaker or t.spk_leg is not None:
                t.once = A_ICOM_RING_Q
        else:
            # [M] Seq D.2, D.5: 18=1 (page: 3), 81=4, 8E=1, the caller's lamp 8,
            # the marker's lamp 0, 81=6. No alert word.
            t.spk_leg = leg
            t.push(W.ADDR_SPEAKER, W.SPK_PAGE if page else W.SPK_ANNOUNCE)
            t.push(lamp, 4)
            t.push(W.L_SPEAKER, 1)
            self._sync_station_lamps(t)
        self._reselect(t)
        return leg

    def _page(self, s, group):
        if s.link != "up" or s.active not in C.ICOMS:
            return
        legs = []
        for m in self.groups.get(group, []):
            t = self.st.get(m)
            if t is not None:
                leg = self._call(s, t, page=True)
                if leg is not None:
                    legs.append(leg)
        if legs:
            # [M1] Seq D.5: no tone at all for the pager
            s.audio = "page to group %d: stations %s" % (group, ", ".join(str(g.target.number) for g in legs))
        else:
            s.audio, s.tone = "busy tone [I]: the page reaches nobody", "busy"

    def _answer(self, t, leg):
        """[M] Seq D.2: lifting answers: 18=5, 81=3, 8E=0, the caller's lamp 8 -> 1."""
        lamp = C.IC_LAMP[leg.ap]
        spoke = t.spk_leg is leg
        if spoke and not t.speaker:
            t.push(W.ADDR_SPEAKER, W.SPK_OFF)
        t.push(lamp, 3)
        if spoke:
            t.spk_leg = None
            if not t.speaker:
                t.push(W.L_SPEAKER, 0)
        leg.state = "talk"
        t.active = t.selected = leg.ap
        t.explicit = True
        t.dialled = True
        if t.once == A_ICOM_RING_Q:
            t.once = None
        for other in list(leg.caller.out):
            if other is not leg:
                self._end_leg(other)        # [I] a page answered: the other members are let go
        self._sync_station_lamps(t)
        self._audio(t)
        self._audio(leg.caller)

    def _end_leg(self, leg, gone=False):
        """The caller leaves (or, gone=True, the called set vanished)."""
        t, c = leg.target, leg.caller
        if leg in c.out:
            c.out.remove(leg)
        if leg in t.inc:
            t.inc.remove(leg)
        spoke = t.spk_leg is leg
        if spoke:
            t.spk_leg = None
        if gone or t.link != "up":
            return
        if leg.state == "talk":
            # [?] what the party left behind is sent: not captured; nothing here
            t.audio = "silent (station %d hung up)" % c.number
            return
        if t.mode != "normal":
            return
        lamp = C.IC_LAMP[leg.ap]
        # [M] Seq D.2: 18=5, the caller's lamp, 81=2 then 0, 8E=0, the marker's lamp 2;
        # with the set off hook on a line: 18=5, 81=0, 8E=0
        if spoke and not t.speaker:
            t.push(W.ADDR_SPEAKER, W.SPK_OFF)
        self._sync_station_lamps(t)
        if t.selected == leg.ap and t.active != leg.ap:
            t.push(lamp, 2)
            t.push(lamp, 0)
            t.selected = None
            t.explicit = False
        elif t.lamp(lamp):
            t.push(lamp, 0)
        if spoke and not t.speaker:
            t.push(W.L_SPEAKER, 0)
        if t.once == A_ICOM_RING_Q:
            t.once = None
        self._reselect(t)

    def _end_out(self, s):
        for leg in list(s.out):
            self._end_leg(leg)

    def _leave_intercom(self, s, ap):
        """The station lets go of an Intercom appearance (its own lamp is the caller's business)."""
        self._end_out(s)
        leg = self._inc_on(s, ap)
        if leg is not None and leg.state == "talk":
            s.inc.remove(leg)
            if leg in leg.caller.out:
                leg.caller.out.remove(leg)
            leg.caller.audio = "silent (station %d hung up)" % s.number
        if s.page_lamp is not None:
            s.push(s.page_lamp, 0)         # [M1] Seq D.6: back to 0 when the call ends
            s.page_lamp = None
        s.dial = ""
        s.dialled = False

    # ------------------------------------------------------------------ Call Pickup (Seq C.15)
    def _pickup(self, s, tnum):
        if s.link != "up" or s.active not in C.ICOMS:
            return
        t = self.st.get(tnum)
        found = None
        if t is not None:
            c = [(self._since(i), i) for i in range(len(self.lines)) if self._audible(t, i)]
            if c:
                found = max(c)[1]
        if found is None:
            # [M1] with nothing to pick up: 81=3,2,0 about 4.2 s later, left on no line
            self.at(self.n + C.PICKUP_NOTHING, lambda: self._pickup_fail(s))
            return
        ap = s.active
        s.active = None
        self._leave_intercom(s, ap)
        s.push(C.IC_LAMP[ap], 2)           # [M] 81=3,2,0 and the line's lamp 4 -> 1 -> 3
        s.push(C.IC_LAMP[ap], 0)
        s.selected = None
        self._take(s, found)

    def _pickup_fail(self, s):
        if s.link != "up" or s.active not in C.ICOMS or not s.dial.startswith("#3"):
            return
        ap = s.active
        s.active = None
        self._leave_intercom(s, ap)
        s.push(C.IC_LAMP[ap], 2)
        s.push(C.IC_LAMP[ap], 0)
        s.selected = None
        s.explicit = False
        self._audio(s)

    # ------------------------------------------------------------------ programmed buttons
    def _feature_key(self, s, key):
        if s.link != "up" or s.mode != "normal":
            return
        f = s.buttons.get(key)
        if f is None:
            return
        kind = f[0]
        lamp = W.KEY_TO_LAMP[key]
        prefix, s.prefix = s.prefix, (s.prefix if kind == "sendmsg" else None)
        if kind == "auto":
            if prefix == "sendmsg":
                self._send_message(s, f[1])
            elif s.active in C.ICOMS and not s.dialled and not s.dial:
                # [M1, Chris] Seq D.9: with Intercom live the button places the call
                s.dial = str(f[1])
                s.dialled = True
                self._dial_station(s, f[1])
            elif s.xfer is not None and s.active is None:
                self.note(s.number, "Auto Dial button after Transfer: not captured [?]; taken as the station number")
                s.dialled = True
                self._dial_station(s, f[1])
            else:
                self._signal(s, f[1], key)
        elif kind in TOGGLES:
            # [M] Seq F.6: the button's lamp 1 or 0 within 50 ms; kept by the control unit
            on = not getattr(s, kind)
            setattr(s, kind, on)
            s.push(lamp, 1 if on else 0)
            if kind == "dnd":
                if on:
                    self._refresh(s)       # [?] calls already ringing here: they stop ringing
                else:
                    for i, ln in enumerate(self.lines):
                        x = ln.xfer        # [M] Seq C.8: a parked transfer is delivered now
                        if x and x["target"] == s.number and s.number not in x["at"]:
                            self._transfer_ring(s, i)
            elif kind == "privacy" and not on:
                for v in self.up():        # [M1] Seq C.14: the waiting station is let in at once
                    if v.waiting is not None and s.number in self.lines[v.waiting].users:
                        self._take(v, v.waiting)
        elif kind == "sendmsg":
            if s.number == 10:
                s.prefix = "sendmsg"       # [M] Seq D.10: no word; the next Auto Dial button acts
        elif kind == "outside":
            if not f[1]:
                self.note(s.number, "Outside Auto Dial button with no number stored: nothing sent")
            elif s.active is not None and s.active not in C.ICOMS:
                s.audio = "Line %s, dialling %s" % (self.lines[s.active].name, f[1])   # [M] no word
            elif not (s.offhook or s.speaker):
                self.at(self.n + C.D_AUTODIAL - C.D_KEY, lambda: self._speaker_dial(s, f[1]))
        elif kind == "pickup":
            if s.active in C.ICOMS and not s.dial:
                s.dial = "#3"              # [M] Seq C.15: in place of the #3; no word, no lamp
                s.tone = None
        elif kind == "page":
            # [M1] Seq D.6: only with Intercom live: the button's own lamp 1
            if s.active in C.ICOMS and not s.dialled and not s.dial:
                s.dialled = True
                s.page_lamp = lamp
                s.push(lamp, 1)
                s.tone = None
                s.audio = "loudspeaker page: open to the paging output"
        elif kind in ("last", "saved"):
            # [M] Seq E.1: key code only, no word; the number goes to the line
            if s.active is not None and s.active not in C.ICOMS:
                s.audio = "Line %s, %s number redialled" % (self.lines[s.active].name, kind)
        elif kind == "speed":
            pass                           # [?] Seq E.3: such a button did nothing on the bench

    def _signal(self, s, tnum, key):
        """[M] Seq D.7 Manual Signaling: 0x0000, alert 05 (01 off hook), the sender's
        lamp 8; on release 0x0000 and the lamp back. Nothing is sent to the sender."""
        t = self.st.get(tnum)
        if t is None or t.link != "up":
            return
        t.push_alert(A_SIGNAL_Q if (t.offhook or t.speaker) else A_SIGNAL)
        t.sig_from.add(s.number)
        self._sync_station_lamps(t)
        s.signal = (tnum, key)
        if W.key_of(s.status or 0) != key:
            self._signal_end(s)            # released before the beep began

    def _signal_end(self, s):
        if s.signal is None:
            return
        t = self.st.get(s.signal[0])
        s.signal = None
        if t is None:
            return
        t.sig_from.discard(s.number)
        if t.link == "up":
            t.queue.append(W.ZERO)
            self._sync_station_lamps(t)

    # ------------------------------------------------------------------ messages (Seq D.10)
    def _send_message(self, s, tnum):
        t = self.st.get(tnum)
        if t is None:
            return
        t.message = not t.message
        self._sync_station_lamps(s)        # [M] the attendant's lamp 2 (3 if busy), or back
        if t.link == "up" and t.mode == "normal":
            t.push(W.L_MESSAGE, 1 if t.message else 0)   # [M] 8F=1, no alert

    def _message_key(self, s):
        if s.link != "up" or s.mode != "normal" or not s.message:
            return                         # [M] no message waiting: nothing
        s.message = False
        s.push(W.L_MESSAGE, 0)             # [M] 8F=0 within 50 ms; the attendant's lamp clears
        att = self.st.get(10)
        if att is not None:
            self._sync_station_lamps(att)

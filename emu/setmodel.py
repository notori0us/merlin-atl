"""Set model: a voice terminal as the data pair sees it.

It turns inputs (hook, T/P switch, one key) into the status word and control words
into lamp values, the loudspeaker state and alert events. It keeps nothing else: the
set is a dumb terminal (`PROTOCOL.md`, first paragraph). The flash rhythms and the
sounds are made by the screen from what this model holds, as a real set makes them
from the static lamp value (P 4.2).

Standard library only.
"""
from . import words as W

MODELS = {
    # name: (idle code, 34 buttons, label). Idle codes [M] P 5.
    "10btn": (W.IDLE_PLAIN, False, "10-button"),
    "bis10": (W.IDLE_PLAIN, False, "BIS-10"),
    "34btn": (W.IDLE_PLAIN, True, "34-button"),
    "bis34d": (W.IDLE_DISPLAY, True, "BIS-34D"),
}


class SetModel:
    def __init__(self, model="10btn"):
        self.model = model
        self.idle_code, self.big, self.label = MODELS[model]
        self.plugged = True
        # inputs
        self.offhook = False
        self.tp = ""              # "", "P" or "T"
        self.key = None           # key code held down
        # what the control words have set
        self.lamps = {}           # address -> value
        self.phase = 0            # last phase bit seen
        self.speaker = W.SPK_OFF  # last value of address 18
        self.alert_seq = 0        # counts alert words, so the screen plays each once
        self.alert_code = 0
        self.steady = False       # a 05 / 01 tone sounding until the next 0x0000
        self.unknown = []         # words the model cannot interpret (flagged, not guessed)
        self.polls = 0

    # -- inputs
    def has_lamp(self, addr):
        if 0x81 <= addr <= 0x8A or addr in (W.L_SPEAKER, W.L_MESSAGE):
            return True
        return self.big and (0x91 <= addr <= 0x9C or 0xA1 <= addr <= 0xAC)

    def status(self):
        return W.status_word(self.idle_code, self.offhook, self.tp, self.key)

    # -- one poll
    def reply(self, word):
        """Take a control word, return the status word (None when unplugged)."""
        if not self.plugged or word is None:
            return None
        self.polls += 1
        self.phase = 1 if word & W.C_PHASE else 0
        addr, val = W.split(word)
        if addr < 0x10:
            code = word & 0xFF
            if code == 0:
                self.steady = False           # [M] 0x0000 ends a 05 / 01 tone
            else:
                self.alert_seq += 1           # [M] one word, one figure, at once
                self.alert_code = code
                self.steady = (code & 3) == 1 and code in (0x05, 0x01)
        elif addr == W.ADDR_FILLER:
            pass
        elif addr == W.ADDR_SPEAKER:
            self.speaker = val
        elif addr == W.ADDR_19:
            pass                              # [?] no known job
        elif addr in W.CLEAR_BLOCKS and val == 0:
            # [I] "clear lamp block": the lamps of that block go dark
            for a in list(self.lamps):
                if a & 0xF0 == addr:
                    self.lamps[a] = 0
        elif addr in W.LAMP_ADDRS:
            self.lamps[addr] = val
        else:
            self.unknown.append(word)
        return self.status()

    def unplug(self):
        """Power goes with the plug: the set forgets everything."""
        self.plugged = False
        self.lamps = {}
        self.speaker = W.SPK_OFF
        self.steady = False

    def snapshot(self):
        return dict(model=self.model, label=self.label, plugged=self.plugged,
                    offhook=self.offhook, tp=self.tp, key=self.key,
                    status=self.status(), phase=self.phase, speaker=self.speaker,
                    lamps={"%02X" % a: v for a, v in self.lamps.items() if v},
                    alert_seq=self.alert_seq, alert_code=self.alert_code,
                    steady=self.steady, unknown=len(self.unknown))

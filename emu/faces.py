"""Faces of the sets for the screen, and plain-language names for the words.

Key codes and lamp addresses are `PROTOCOL.md` 5.2 [M]. Button labels are the factory
assignments [D]: station 10 from the Administration Manual pp. 21-22 as copied into
`PROTOCOL.md` 5.2; stations 11-19 from p. 20 (`faceplates/AM-FP2_p20_...png`).
The fixed buttons are placed as the User's Guide p. 2 draws them [D]; the lamp-button
columns follow `PROTOCOL.md` 5.2. Which of a button's two lights is the red one is
not checked against a set [?] (drawn: red left, green right).
"""
from . import words as W
from .setmodel import MODELS

ATTENDANT = {   # factory names, for the word log only
    0x89: "Line D", 0x87: "Line C", 0x85: "Line B", 0x83: "Line A", 0x81: "Intercom",
    0x8A: "Privacy", 0x88: "(Line G)", 0x86: "(Line F)", 0x84: "(Line E)", 0x82: "Intercom 2",
    0x92: "Saved Number", 0x91: "Last Number", 0xA2: "Outside Auto Dial",
    0xA1: "Send Message / Administer",
}
for _i, _a in enumerate(range(0x93, 0x9D)):
    ATTENDANT[_a] = "Auto Dial %d" % (10 + _i)
for _i, _a in enumerate(range(0xA3, 0xAD)):
    ATTENDANT[_a] = "Auto Dial %d" % (20 + _i)

ORDINARY = {
    0x89: "Line D", 0x87: "Line C", 0x85: "Line B", 0x83: "Line A", 0x81: "Intercom",
    0x8A: "Privacy", 0x88: "Outside Auto Dial", 0x86: "Auto Dial 10",
    0x84: "Outside Auto Dial", 0x82: "Intercom 2",
    0x92: "Saved Number", 0x91: "Last Number",
}

# [D] User's Guide p. 2 (`faceplates/UG-FP2_p2_...png`): two by two, row by row
FIXED = [("Conference", W.K_CONFERENCE), ("Transfer", W.K_TRANSFER),
         ("Drop", W.K_DROP), ("Hold", W.K_HOLD)]
BOTTOM = [("Message", W.K_MESSAGE, W.L_MESSAGE), ("Recall", W.K_RECALL, None),
          ("Speaker", W.K_SPEAKER, W.L_SPEAKER)]
PAD_ROWS = ["123", "456", "789", "*0#"]

# Buttons whose job is fixed; the others are labelled from the control unit's
# programming (cu.snapshot, "buttons") and change when they are reprogrammed.
FIXED_LAMPS = {0x83: "Line A", 0x85: "Line B", 0x87: "Line C", 0x89: "Line D",
               0x81: "Intercom", 0x82: "Intercom 2"}

KEY_NAMES = {W.K_CONFERENCE: "Conference", W.K_DROP: "Drop", W.K_TRANSFER: "Transfer",
             W.K_HOLD: "Hold", W.K_SPEAKER: "Speaker", W.K_MESSAGE: "Message",
             W.K_RECALL: "Recall"}
KEY_NAMES.update({v: "dial " + k for k, v in W.DIALPAD.items()})

LAMP_VALUE = {  # [M] P 4.2, short form for the word log
    0: "off", 1: "green", 2: "red", 3: "red + green", 4: "green slow flash",
    5: "green wink", 6: "red + green slow flash", 7: "step, look [?]",
    8: "green rapid flash", 0xA: "red + green rapid flash",
    0xD: "red wink + green slow flash", 0xF: "red / green alternate",
}
ALERT_TYPES = {  # [M] P 4.4
    0x0F: "outside ring", 0x0B: "outside ring, quiet (call waiting)",
    0x17: "transfer ring", 0x13: "transfer ring, quiet",
    0x03: "program reminder", 0x16: "short ring", 0x12: "short ring, quiet",
    0x0E: "intercom ring", 0x0A: "intercom ring, quiet",
    0x05: "signal beep", 0x01: "signal beep, quiet", 0x1E: "reset confirmation",
}
RING_TYPES = (0x0F, 0x0B, 0x17, 0x13, 0x03)
SPEAKER_VALUE = {5: "loudspeaker off", 4: "speakerphone", 1: "voice announce", 3: "group page"}


def labels(station):
    return ATTENDANT if station == 10 else ORDINARY


def face(station, model):
    idle, big, label = MODELS[model]

    def col(pairs):
        return [dict(key=k, lamp=a, label=FIXED_LAMPS.get(a, ""), fixed=a in FIXED_LAMPS)
                for k, a in pairs]
    cols = [col(W.PAD_COL1), col(W.PAD_COL2)]
    if big:
        cols += [col(W.BIG_COL1), col(W.BIG_COL2)]
    return dict(station=station, model=model, label=label, idle="%02X" % idle, columns=cols,
                fixed=[dict(label=n, key=k) for n, k in FIXED],
                bottom=[dict(label=n, key=k, lamp=a) for n, k, a in BOTTOM],
                pad=[[dict(label=ch, key=W.DIALPAD[ch]) for ch in row] for row in PAD_ROWS])


def alert_name(code):
    if code == 0xD6:
        return "administration refusal"
    t = code & 0x1F
    name = ALERT_TYPES.get(t)
    if name is None:
        return "alert type %02X: never seen [?]" % t
    if t in RING_TYPES:
        return "%s, ring %d" % (name, code >> 5)
    return name


def control_text(word, station=10):
    """One control word in plain language."""
    flag = "not answered: " if word & W.C_UNANSWERED else ""
    addr, val = W.split(word)
    if addr < 0x10:
        code = word & 0xFF
        return flag + ("0000 stop / no alert" if code == 0 else "ALERT %02X %s" % (code, alert_name(code)))
    if addr == W.ADDR_FILLER:
        return flag + "filler"
    if addr == W.ADDR_SPEAKER:
        return flag + "18=%X %s" % (val, SPEAKER_VALUE.get(val, "never seen [?]"))
    if addr == W.ADDR_19:
        return flag + "19=%X (no known job)" % val
    if addr in W.CLEAR_BLOCKS:
        return flag + "%02X=%X clear lamp block" % (addr, val)
    name = {W.L_SPEAKER: "Speaker lamp", W.L_MESSAGE: "Message lamp"}.get(addr) \
        or labels(station).get(addr) or "lamp"
    return flag + "%02X=%X %s: %s" % (addr, val, name, LAMP_VALUE.get(val, "never sent [?]"))


def status_text(status, station=10):
    if status is None:
        return "no reply"
    parts = []
    if status & W.S_OFFHOOK:
        parts.append("off hook")
    if status & W.S_P:
        parts.append("T/P at P")
    if status & W.S_T:
        parts.append("T/P at T")
    key = W.key_of(status)
    if key is not None:
        lamp = W.KEY_TO_LAMP.get(key)
        parts.append("key %02X %s" % (key, KEY_NAMES.get(key) or labels(station).get(lamp) or ""))
    return ", ".join(parts) or "idle"

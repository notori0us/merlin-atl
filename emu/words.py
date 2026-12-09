"""The 16-bit words of the ATL link, as constants and helpers.

Everything here restates `PROTOCOL.md`; that file is the authority and this module
cites its sections. Tags as in the documents: [M] measured, [M1] measured once,
[I] inference, [D] documentation, [?] unknown. Standard library only.
"""

POLL_MS = 25.0            # [M] PROTOCOL 3: poll period 25.00 ms
PHASE_POLLS = 20          # [M] PROTOCOL 4: phase bit flips every 20 polls (500 ms)

# ---------------------------------------------------------------- control word (4)
C_UNANSWERED = 0x8000     # [I from M] 3.4: "my last poll was not answered"
C_PHASE = 0x1000          # [M] 4: phase bit
FILLER = 0x0100           # [M] 4: address 10, value 0
ZERO = 0x0000             # [M] 4.4: stop / no alert

ADDR_FILLER = 0x10
ADDR_SPEAKER = 0x18       # [M] 4.3 loudspeaker control
ADDR_19 = 0x19            # [?] 4.1 always 0, no known job
CLEAR_BLOCKS = (0x80, 0x90, 0xA0)   # [M] sent, [I] "clear lamp block"

SPK_OFF, SPK_CALL, SPK_ANNOUNCE, SPK_PAGE = 5, 4, 1, 3   # [M] 4.3

LAMP_ADDRS = (tuple(range(0x81, 0x8B)) + (0x8E, 0x8F)
              + tuple(range(0x91, 0x9D)) + tuple(range(0xA1, 0xAD)))   # [M] 4.1

# [M] 4.1 scan order: 44 slots of 50 ms, None = empty slot (a filler goes out).
# "ZERO" is the scan's own 0x0000 word.
SCAN = ([0xA0 + i for i in range(1, 13)] + [0x90 + i for i in range(1, 13)]
        + [0x8A, 0x88, 0x86, 0x84, 0x82, 0x89, 0x87, 0x85, 0x83, 0x81]
        + [None] * 4 + [0x8E, None, 0x8F, "ZERO", ADDR_SPEAKER, ADDR_19])
assert len(SCAN) == 44 and sum(x is not None for x in SCAN) == 39
SCAN_START_AFTER_ATTACH = SCAN.index(0xA1)   # [M] A.2: after 18, 19 the scan goes on at A1


def cword(addr, val):
    """Control word for address + 4-bit value (no phase bit)."""
    return ((addr & 0xFF) << 4) | (val & 0xF)


def alert_word(code):
    return code & 0xFF


def split(word):
    """Control word -> (addr, val) with the top four bits dropped."""
    return (word >> 4) & 0xFF, word & 0xF


def is_alert(word):
    """Alert family 0x00XY, XY != 0 (phase bit ignored). Same test as tools/timeline.py."""
    return (word & 0xEF00) == 0 and (word & 0xFF) != 0


def is_zero(word):
    return (word & 0xEFFF) == 0


def crc8(word):
    """[M] 3.1: CRC-8, poly 0x9B, init 0xFF, final XOR 0xFF, MSB first, 16 data bits.

    The emulators exchange bare words; the check byte is computed only for the word
    log, so that it has the format of a decoded capture.
    """
    crc = 0xFF
    for i in range(15, -1, -1):
        bit = (word >> i) & 1
        top = (crc >> 7) & 1
        crc = (crc << 1) & 0xFF
        if top ^ bit:
            crc ^= 0x9B
    return crc ^ 0xFF


# ---------------------------------------------------------------- status word (5)
S_OFFHOOK = 0x0100        # [M] 5: bit 8
S_P = 0x0400              # [M] 5: bit 10, T/P at P
S_T = 0x0800              # [M] 5: bit 11, T/P at T
IDLE_DISPLAY = 0x43       # [M] BIS-34D
IDLE_PLAIN = 0x42         # [M] the other three models
IDLE_CODES = (IDLE_PLAIN, IDLE_DISPLAY)

# [M] 5.2 fixed buttons
K_CONFERENCE, K_DROP, K_TRANSFER, K_HOLD = 0x6A, 0x6B, 0x62, 0x63
K_SPEAKER, K_MESSAGE, K_RECALL = 0x4C, 0x4D, 0x4E
# [M] 5.2 dial pad: 0x48 + 8 * (column - 1) + (row - 1)
DIALPAD = {"1": 0x48, "2": 0x50, "3": 0x58, "4": 0x49, "5": 0x51, "6": 0x59,
           "7": 0x4A, "8": 0x52, "9": 0x5A, "*": 0x4B, "0": 0x53, "#": 0x5B}

# [M] 5.2 lamp buttons: key code -> lamp address. Columns are listed top to bottom.
PAD_COL1 = [(0x7A, 0x89), (0x79, 0x87), (0x78, 0x85), (0x68, 0x83), (0x69, 0x81)]
PAD_COL2 = [(0x72, 0x8A), (0x71, 0x88), (0x70, 0x86), (0x60, 0x84), (0x61, 0x82)]
BIG_COL1 = [(0x67, 0x9C), (0x5F, 0x9B), (0x57, 0x9A), (0x56, 0x99), (0x5E, 0x98),
            (0x66, 0x97), (0x65, 0x96), (0x5D, 0x95), (0x55, 0x94), (0x54, 0x93),
            (0x5C, 0x92), (0x64, 0x91)]
BIG_COL2 = [(0x7F, 0xAC), (0x77, 0xAB), (0x6F, 0xAA), (0x6E, 0xA9), (0x76, 0xA8),
            (0x7E, 0xA7), (0x7D, 0xA6), (0x75, 0xA5), (0x6D, 0xA4), (0x6C, 0xA3),
            (0x74, 0xA2), (0x7C, 0xA1)]
KEY_TO_LAMP = dict(PAD_COL1 + PAD_COL2 + BIG_COL1 + BIG_COL2)
LAMP_TO_KEY = {v: k for k, v in KEY_TO_LAMP.items()}

LINE_KEYS = [0x68, 0x78, 0x79, 0x7A]          # Lines A to D (factory, all stations)
LINE_LAMPS = [0x83, 0x85, 0x87, 0x89]
K_INTERCOM, K_INTERCOM2 = 0x69, 0x61
L_INTERCOM, L_INTERCOM2 = 0x81, 0x82
L_SPEAKER, L_MESSAGE = 0x8E, 0x8F
OWN_BUSY_LAMP_ATTENDANT = 0x93                # [M] B.2: station 10's Auto Dial 10 lamp


def status_word(idle_code, offhook=False, tp="", key=None):
    """Compose a status word. tp is "", "P" or "T"; key a key code or None."""
    w = key if key is not None else idle_code
    if offhook:
        w |= S_OFFHOOK
    if tp == "P":
        w |= S_P
    elif tp == "T":
        w |= S_T
    return w


def key_of(status):
    """Key code held down in a status word, or None for an idle code."""
    low = status & 0xFF
    return None if low in IDLE_CODES else low


# ---------------------------------------------------------------- alert codes (4.4)
A_RING_OUTSIDE = 0x0F     # [M] type; ring choice in bits 7-5
A_RING_OUTSIDE_Q = 0x0B   # [M] call waiting, quiet form, once
A_RING_TRANSFER = 0x17
A_RING_TRANSFER_Q = 0x13
A_REMINDER_PROGRAM = 0x03  # [M] program-mode reminder, ring choice in bits 7-5
A_HOLD_REMINDER = 0x96     # [M] set on hook
A_HOLD_REMINDER_Q = 0x92   # [M1] set off hook
DEFAULT_RING = 4           # [M] factory ring choice


def with_ring(alert_type, ring):
    return ((ring & 7) << 5) | (alert_type & 0x1F)

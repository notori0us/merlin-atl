#!/usr/bin/env python3
"""Play a checked word file from the Analog Discovery 3's two generator outputs and
record what comes out with its scope. HARDWARE TOOL: run only in a bench session with
Chris, on his "go".

Only the loopback hookup exists (rung 1 of DRIVE-AD3-DRAFT.md): W1 to scope 1+, W2 to
scope 2+, both scope minus leads to an AD3 ground lead, NOTHING on the tap, no set, no
48 V anywhere near. The tool refuses to run without --hookup loopback. Connecting the
outputs to a set needs series resistors, a clamp and Chris's agreement; this file does
not cover it.

    .venv/bin/python tools/drive_atl.py FILE.words LABEL --hookup loopback

FILE.words comes from tools/atl_frames.py (which has already decoded it back). Each
output idles at the file's idle level (2.35 V) for 1 s, plays the frames in stream
("play") mode, then idles again; a 1 is W1 = idle + amp, W2 = idle - amp. The scope
records both outputs for the whole time at the same rate. If the generator reports one
lost or corrupt sample the run stops.

Writes captures/<stamp>_<LABEL>.csv (burst windows) and .txt (decoded polls) in the
format of capture_atl.py, then compares the decoded control words with the file.
"""
import argparse
import ctypes as C
import datetime
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode_atl  # noqa: E402
from atl_frames import FS, PER_BIT, PER_POLL, frame_bits  # noqa: E402
from capture_atl import ADEPT, compress_later  # noqa: E402

FUNC_PLAY = 31
IDLE_OFFSET = 1
ACQMODE_RECORD = 3
PARAM_ON_CLOSE = 4
ST_ARMED, ST_CONFIG, ST_PREFILL = 1, 4, 5
LEAD_IN, LEAD_OUT = 1.0, 0.5       # seconds of idle recorded before and after


def read_words(path):
    words, amp, idle = [], None, None
    for line in open(path):
        line = line.strip()
        if line.startswith("#"):
            if "amp" in line and "idle" in line:
                p = line.replace(",", " ").split()
                amp, idle = float(p[p.index("amp") + 1]), float(p[p.index("idle") + 1])
            continue
        if line:
            words.append(int(line, 16))
    if amp is None:
        sys.exit("no 'amp ... idle ...' header: not a file written by atl_frames.py")
    return words, amp, idle


def samples(words):
    """Normalised samples for W1 (+1, 0, -1); W2 is the negative."""
    s = np.zeros(len(words) * PER_POLL)
    for n, w in enumerate(words):
        bits = np.array([1.0 if b == "1" else -1.0 for b in frame_bits(w)])
        s[n * PER_POLL: n * PER_POLL + 24 * PER_BIT] = np.repeat(bits, PER_BIT)
    return s


def err(dwf):
    buf = C.create_string_buffer(512)
    dwf.FDwfGetLastErrorMsg(buf)
    return buf.value.decode(errors="replace").strip()


def run(s, amp, idle):
    """Play s on W1 and -s on W2, record both. Returns (v1, v2, info dict)."""
    dwf = C.cdll.LoadLibrary("libdwf.so")
    hdwf = C.c_int()
    dwf.FDwfParamSet(C.c_int(PARAM_ON_CLOSE), C.c_int(1))     # outputs stop on close
    dwf.FDwfDeviceOpen(C.c_int(-1), C.byref(hdwf))
    if hdwf.value == 0:
        sys.exit("could not open the AD3 (is WaveForms using it?): " + err(dwf))
    info = dict(play_lost=0, play_corrupt=0, rec_lost=0, rec_corrupt=0, stopped="")
    try:
        dwf.FDwfDeviceAutoConfigureSet(hdwf, C.c_int(0))
        n_play = len(s)
        data = [np.ascontiguousarray(s), np.ascontiguousarray(-s)]
        ptr = [d.ctypes.data_as(C.POINTER(C.c_double)) for d in data]

        seconds = LEAD_IN + n_play / FS + LEAD_OUT
        n_rec = int(seconds * FS)
        rec = [np.zeros(n_rec), np.zeros(n_rec)]
        rptr = [r.ctypes.data_as(C.POINTER(C.c_double)) for r in rec]
        for ch in (0, 1):
            dwf.FDwfAnalogInChannelEnableSet(hdwf, C.c_int(ch), C.c_int(1))
            dwf.FDwfAnalogInChannelRangeSet(hdwf, C.c_int(ch), C.c_double(50.0))
            dwf.FDwfAnalogInChannelOffsetSet(hdwf, C.c_int(ch), C.c_double(0.0))
        dwf.FDwfAnalogInAcquisitionModeSet(hdwf, C.c_int(ACQMODE_RECORD))
        dwf.FDwfAnalogInFrequencySet(hdwf, C.c_double(FS))
        dwf.FDwfAnalogInRecordLengthSet(hdwf, C.c_double(seconds))
        dwf.FDwfAnalogInConfigure(hdwf, C.c_int(1), C.c_int(0))
        got = C.c_double()
        dwf.FDwfAnalogInFrequencyGet(hdwf, C.byref(got))
        info["rec_rate"] = got.value

        sent = [0, 0]
        for ch in (0, 1):
            c = C.c_int(ch)
            dwf.FDwfAnalogOutNodeEnableSet(hdwf, c, C.c_int(0), C.c_int(1))
            dwf.FDwfAnalogOutNodeFunctionSet(hdwf, c, C.c_int(0), C.c_ubyte(FUNC_PLAY))
            dwf.FDwfAnalogOutNodeFrequencySet(hdwf, c, C.c_int(0), C.c_double(FS))
            dwf.FDwfAnalogOutNodeAmplitudeSet(hdwf, c, C.c_int(0), C.c_double(amp))
            dwf.FDwfAnalogOutNodeOffsetSet(hdwf, c, C.c_int(0), C.c_double(idle))
            dwf.FDwfAnalogOutIdleSet(hdwf, c, C.c_int(IDLE_OFFSET))
            dwf.FDwfAnalogOutWaitSet(hdwf, c, C.c_double(LEAD_IN))
            dwf.FDwfAnalogOutRunSet(hdwf, c, C.c_double(n_play / FS))
            dwf.FDwfAnalogOutRepeatSet(hdwf, c, C.c_int(1))
            size = C.c_int()
            dwf.FDwfAnalogOutNodeDataInfo(hdwf, c, C.c_int(0), None, C.byref(size))
            if not 256 <= size.value <= 1 << 20:
                raise RuntimeError("unexpected generator buffer size %d" % size.value)
            k = min(size.value, n_play)
            dwf.FDwfAnalogOutNodeDataSet(hdwf, c, C.c_int(0), ptr[ch], C.c_int(k))
            sent[ch] = k
            info["play_buffer"] = size.value
            f = C.c_double()
            dwf.FDwfAnalogOutNodeFrequencyGet(hdwf, c, C.c_int(0), C.byref(f))
            info["play_rate"] = f.value
        dwf.FDwfAnalogOutMasterSet(hdwf, C.c_int(1), C.c_int(0))

        time.sleep(2)                                   # input offset settles
        dwf.FDwfAnalogInConfigure(hdwf, C.c_int(0), C.c_int(1))
        if not dwf.FDwfAnalogOutConfigure(hdwf, C.c_int(-1), C.c_int(1)):
            raise RuntimeError("generator did not start: " + err(dwf))

        sts = C.c_ubyte()
        free, lost, cor = C.c_int(), C.c_int(), C.c_int()
        avail = C.c_int()
        done = 0
        deadline = time.time() + seconds + 10
        while done < n_rec:
            if time.time() > deadline:
                info["stopped"] = "timed out at %d of %d recorded samples" % (done, n_rec)
                break
            for ch in (0, 1):
                c = C.c_int(ch)
                dwf.FDwfAnalogOutStatus(hdwf, c, C.byref(sts))
                if sent[ch] >= n_play:
                    continue
                dwf.FDwfAnalogOutNodePlayStatus(hdwf, c, C.c_int(0), C.byref(free),
                                                C.byref(lost), C.byref(cor))
                info["play_lost"] += lost.value
                info["play_corrupt"] += cor.value
                k = min(free.value, n_play - sent[ch])
                if k > 0:
                    dwf.FDwfAnalogOutNodePlayData(
                        hdwf, c, C.c_int(0),
                        C.cast(C.addressof(ptr[ch].contents) + 8 * sent[ch],
                               C.POINTER(C.c_double)), C.c_int(k))
                    sent[ch] += k
            if info["play_lost"] or info["play_corrupt"]:
                info["stopped"] = "generator lost %d, corrupt %d samples" % (
                    info["play_lost"], info["play_corrupt"])
                break
            dwf.FDwfAnalogInStatus(hdwf, C.c_int(1), C.byref(sts))
            if done == 0 and sts.value in (ST_CONFIG, ST_PREFILL, ST_ARMED):
                continue
            dwf.FDwfAnalogInStatusRecord(hdwf, C.byref(avail), C.byref(lost), C.byref(cor))
            done += lost.value
            info["rec_lost"] += lost.value
            info["rec_corrupt"] += cor.value
            k = min(avail.value, n_rec - done)
            if k <= 0:
                continue
            for ch in (0, 1):
                dwf.FDwfAnalogInStatusData(
                    hdwf, C.c_int(ch),
                    C.cast(C.addressof(rptr[ch].contents) + 8 * done,
                           C.POINTER(C.c_double)), C.c_int(k))
            done += k
        info["recorded"] = done
        return rec[0][:done], rec[1][:done], info
    finally:
        dwf.FDwfAnalogOutReset(hdwf, C.c_int(-1))
        dwf.FDwfDeviceCloseAll()


def windows(d, thr, margin):
    """(start, end) index pairs around every stretch where |d| > thr."""
    hot = np.flatnonzero(np.abs(d) > thr)
    if hot.size == 0:
        return []
    cut = np.flatnonzero(np.diff(hot) > 2 * margin)
    starts = np.r_[hot[0], hot[cut + 1]]
    ends = np.r_[hot[cut], hot[-1]]
    return [(max(a - margin, 0), min(b + margin, len(d) - 1)) for a, b in zip(starts, ends)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("words", help="word file from atl_frames.py")
    ap.add_argument("label")
    ap.add_argument("--hookup", required=True, choices=["loopback"],
                    help="what the outputs are connected to; only 'loopback' exists")
    a = ap.parse_args()

    if ADEPT not in os.environ.get("LD_LIBRARY_PATH", "").split(":"):
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = ADEPT + ":" + env.get("LD_LIBRARY_PATH", "")
        os.execve(sys.executable, [sys.executable] + sys.argv, env)

    words, amp, idle = read_words(a.words)
    if idle - amp < 0 or idle + amp > 4.5:
        sys.exit("levels outside 0 to 4.5 V: refused")
    s = samples(words)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    print("# playing %d polls (%.1f s), idle %.2f V, amp %.2f V, hookup %s" % (
        len(words), len(words) * 0.025, idle, amp, a.hookup), flush=True)
    v1, v2, info = run(s, amp, idle)

    rate = info.get("rec_rate", FS)
    base = os.path.join(os.path.dirname(HERE), "captures", "%s_%s" % (stamp, a.label))
    d = v1 - v2
    spans = windows(d, 0.4, int(150e-6 * rate))
    head = "# %s  %s  %.2f s at %.3f MS/s  range 50 Vpp  ch1=W1 ch2=W2 vs AD3 ground (%s, no set)" % (
        stamp, a.label, len(v1) / rate, rate / 1e6, a.hookup)
    quiet = np.abs(d) < 0.2
    stats = "# idle W1 %.3f V, W2 %.3f V; W1 min %.2f max %.2f; W2 min %.2f max %.2f; lost %d, corrupt %d" % (
        np.median(v1[quiet]), np.median(v2[quiet]), v1.min(), v1.max(), v2.min(), v2.max(),
        info["rec_lost"], info["rec_corrupt"])
    gen = "# generator: %.1f S/s, device buffer %d samples, lost %d, corrupt %d%s; script %s" % (
        info.get("play_rate", 0), info.get("play_buffer", 0), info["play_lost"],
        info["play_corrupt"], ("; STOPPED: " + info["stopped"]) if info["stopped"] else "",
        os.path.basename(a.words))
    t, v = [], []
    with open(base + ".csv", "w") as f:
        f.write(head + "\n" + stats + "\n" + gen + "\n# time_s,ch1_V,ch2_V (burst windows only)\n")
        for b0, b1 in spans:
            for i in range(b0, b1 + 1):
                f.write("%.7f,%.4f,%.4f\n" % (i / rate, v1[i], v2[i]))
            t += [i / rate for i in range(b0, b1 + 1)]
            v += [float(x) for x in d[b0:b1 + 1]]
    polls = decode_atl.decode(t, v, 0.8)
    out = sys.stdout
    with open(base + ".txt", "w") as f:
        sys.stdout = f
        print(head)
        print(stats)
        print(gen)
        decode_atl.report(polls, True)
        sys.stdout = out
    print(head)
    print(stats)
    print(gen)

    got = [p[1] for p in polls]
    want = [frame_bits(w) for w in words]
    wrong = [i for i, (g, w) in enumerate(zip(got, want)) if g != w]
    dts = np.diff([p[0] for p in polls]) * 1e3
    flagged = [p for p in polls if p[3].replace(" no-reply", "").strip()]
    print("# decoded %d polls, script has %d; %d words differ; %d lines flagged" % (
        len(got), len(want), len(wrong) + abs(len(got) - len(want)), len(flagged)))
    if len(dts):
        print("# poll period %.4f ms mean, %.4f to %.4f" % (dts.mean(), dts.min(), dts.max()))
    hi = d[d > 0.8]
    lo = d[d < -0.8]
    if hi.size and lo.size:
        print("# W1 - W2 while driven: %+.3f V and %+.3f V (median); first frame at %.4f s" % (
            np.median(hi), np.median(lo), polls[0][0] if polls else float("nan")))
    for i in wrong[:10]:
        print("#   poll %d: sent %s, decoded %s" % (i, decode_atl.fmt(want[i]), decode_atl.fmt(got[i])))
    print("# wrote %s.csv and .txt" % os.path.relpath(base))
    compress_later(base + ".csv")
    ok = not wrong and len(got) == len(want) and not info["stopped"] and not (
        info["rec_lost"] or info["rec_corrupt"])
    print("# RESULT: %s" % ("every word came back as sent" if ok else "NOT clean, see above"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

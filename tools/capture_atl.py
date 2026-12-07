#!/usr/bin/env python3
"""Record the Merlin ATL control pair with the Analog Discovery 3 and decode it.

Hookup (see NOTES.md): AD3 ground -> pin 6, scope 1+ -> pin 1, scope 2+ -> pin 2,
1- and 2- -> pin 6. Nothing on pin 3 (-48 V).

    capture_atl.py NAME [--seconds 2] [--rate 1e6] [--uniq] [--quiet]

As used on this bench for every capture after the first two (the defaults are 2 s at 1 MS/s):

    python3 tools/capture_atl.py NAME --seconds N --rate 400000 --quiet

NAME is the stimulus, e.g. "bis34d_idle" or "bis34d_press-button-3". Writes into
captures/ (next to tools/):

    <date>_<time>_<NAME>.csv   t, ch1, ch2 -- only the samples around each burst;
                               compressed to .csv.zst in the background afterwards
                               (zstd -19 --rm, low priority; --keep-csv to skip)
    <date>_<time>_<NAME>.txt   decoded polls (same format as decode_atl.py)

WaveForms must not be holding the device (close it, or its Scope must be stopped
and the device released) -- only one program can open the AD3 at a time.

Notes (2026-12-07, see tools/README.md and captures/INDEX.md):
- <date>_<time> is taken before the AD3 is opened and before a fixed 2 s settling
  wait, so sample 0 is at least 2 s later than the name says; the wall-clock time of
  sample 0 is not stored anywhere.
- The header line always says "ch1=pin1 ch2=pin2 vs pin6", whatever is connected.
- NAME is typed before the take and describes the plan; captures/INDEX.md says what
  the file really holds. Files are never renamed afterwards.
- This tool drives hardware: run it only in a bench session with Chris.
"""
import argparse
import ctypes as C
import datetime
import os
import shutil
import subprocess
import sys
import time

ADEPT = "/usr/lib/digilent/adept"   # Adept runtime libs are not on the linker path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode_atl  # noqa: E402

ACQMODE_RECORD = 3
PARAM_ON_CLOSE = 4
ST_ARMED, ST_CONFIG, ST_PREFILL = 1, 4, 5


def die(dwf, msg):
    buf = C.create_string_buffer(512)
    dwf.FDwfGetLastErrorMsg(buf)
    dwf.FDwfDeviceCloseAll()
    sys.exit("%s: %s" % (msg, buf.value.decode(errors="replace").strip()))


def record(seconds, rate, vrange, offset):
    """Return (ch1, ch2, lost, corrupted) as lists of volts."""
    dwf = C.cdll.LoadLibrary("libdwf.so")
    hdwf = C.c_int()
    dwf.FDwfParamSet(C.c_int(PARAM_ON_CLOSE), C.c_int(0))
    dwf.FDwfDeviceOpen(C.c_int(-1), C.byref(hdwf))
    if hdwf.value == 0:
        die(dwf, "could not open the AD3 (is WaveForms still using it?)")
    n = int(seconds * rate)
    buf = [(C.c_double * n)(), (C.c_double * n)()]
    dwf.FDwfDeviceAutoConfigureSet(hdwf, C.c_int(0))
    for ch in (0, 1):
        dwf.FDwfAnalogInChannelEnableSet(hdwf, C.c_int(ch), C.c_int(1))
        dwf.FDwfAnalogInChannelRangeSet(hdwf, C.c_int(ch), C.c_double(vrange))
        dwf.FDwfAnalogInChannelOffsetSet(hdwf, C.c_int(ch), C.c_double(offset))
    dwf.FDwfAnalogInAcquisitionModeSet(hdwf, C.c_int(ACQMODE_RECORD))
    dwf.FDwfAnalogInFrequencySet(hdwf, C.c_double(rate))
    dwf.FDwfAnalogInRecordLengthSet(hdwf, C.c_double(seconds))
    dwf.FDwfAnalogInConfigure(hdwf, C.c_int(1), C.c_int(0))
    got_rate = C.c_double()
    dwf.FDwfAnalogInFrequencyGet(hdwf, C.byref(got_rate))
    time.sleep(2)                       # let the input offset settle (per Digilent)
    dwf.FDwfAnalogInConfigure(hdwf, C.c_int(0), C.c_int(1))

    sts = C.c_byte()
    avail, lost, corrupt = C.c_int(), C.c_int(), C.c_int()
    done = tot_lost = tot_corrupt = 0
    deadline = time.time() + seconds + 10
    while done < n:
        if time.time() > deadline:
            die(dwf, "recording timed out after %d of %d samples" % (done, n))
        if not dwf.FDwfAnalogInStatus(hdwf, C.c_int(1), C.byref(sts)):
            die(dwf, "status read failed")
        if done == 0 and sts.value in (ST_CONFIG, ST_PREFILL, ST_ARMED):
            continue
        dwf.FDwfAnalogInStatusRecord(hdwf, C.byref(avail), C.byref(lost), C.byref(corrupt))
        done += lost.value
        tot_lost += lost.value
        tot_corrupt += corrupt.value
        if avail.value == 0:
            continue
        k = min(avail.value, n - done)
        if k <= 0:
            break
        for ch in (0, 1):
            dwf.FDwfAnalogInStatusData(
                hdwf, C.c_int(ch),
                C.byref(buf[ch], C.sizeof(C.c_double) * done), C.c_int(k))
        done += k
    dwf.FDwfDeviceCloseAll()
    return list(buf[0]), list(buf[1]), tot_lost, tot_corrupt, got_rate.value


def gate(v1, v2, rate, thr, margin=150e-6):
    """Indices worth keeping: within `margin` of any sample where the pair is driven."""
    m = int(margin * rate)
    keep, last = [], -1
    i, n = 0, len(v1)
    while i < n:
        if abs(v1[i] - v2[i]) > thr:
            a = max(i - m, last + 1)
            j = i
            while j < n and (abs(v1[j] - v2[j]) > thr or j - i < m):
                if abs(v1[j] - v2[j]) > thr:
                    i = j
                j += 1
            b = min(i + m, n - 1)
            keep.append((a, b))
            last = b
            i = b + 1
        else:
            i += 1
    return keep


def compress_later(path):
    """Start `zstd -19 --rm` on path as a detached low-priority process and return at
    once (a 100 MB file takes a few minutes). Returns True if it was started; on any
    problem the .csv simply stays as it is, which every tool also accepts."""
    zstd = shutil.which("zstd")
    if not zstd:
        return False
    cmd = [zstd, "-19", "-q", "--rm", path]
    nice = shutil.which("nice")
    if nice:
        cmd = [nice, "-n", "19"] + cmd
    try:
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    except OSError:
        return False
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("name", help="stimulus label for the filename")
    ap.add_argument("--keep-csv", action="store_true",
                    help="leave the .csv uncompressed")
    ap.add_argument("--seconds", type=float, default=2.0)
    ap.add_argument("--rate", type=float, default=1e6, help="samples/s per channel")
    ap.add_argument("--range", type=float, default=50.0, dest="vrange",
                    help="input range, volts peak-to-peak (50 = the +/-25 V range)")
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--thr", type=float, default=0.8)
    ap.add_argument("--uniq", action="store_true", help="add unique-frame summary")
    ap.add_argument("--quiet", action="store_true", help="print the summary only")
    a = ap.parse_args()

    if ADEPT not in os.environ.get("LD_LIBRARY_PATH", "").split(":"):
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = ADEPT + ":" + env.get("LD_LIBRARY_PATH", "")
        os.execve(sys.executable, [sys.executable] + sys.argv, env)

    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    outdir = os.path.join(os.path.dirname(HERE), "captures")
    os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, "%s_%s" % (stamp, a.name))

    v1, v2, lost, corrupt, rate = record(a.seconds, a.rate, a.vrange, a.offset)
    t = [i / rate for i in range(len(v1))]
    idle = sorted(v1[:: max(1, len(v1) // 2000)])
    head = "# %s  %s  %.2f s at %.3f MS/s  range %g Vpp  ch1=pin1 ch2=pin2 vs pin6" % (
        stamp, a.name, a.seconds, rate / 1e6, a.vrange)
    stats = "# ch1 median %.2f V, min %.2f, max %.2f; ch2 min %.2f, max %.2f; lost %d, corrupt %d" % (
        idle[len(idle) // 2], min(v1), max(v1), min(v2), max(v2), lost, corrupt)

    spans = gate(v1, v2, rate, a.thr / 2)
    with open(base + ".csv", "w") as f:
        f.write(head + "\n" + stats + "\n# time_s,ch1_V,ch2_V (burst windows only)\n")
        for s, e in spans:
            for i in range(s, e + 1):
                f.write("%.7f,%.4f,%.4f\n" % (t[i], v1[i], v2[i]))

    diff = [x - y for x, y in zip(v1, v2)]
    polls = decode_atl.decode(t, diff, a.thr)
    out = sys.stdout
    with open(base + ".txt", "w") as f:
        for dest in (f,) if a.quiet else (f, out):
            sys.stdout = dest
            print(head)
            print(stats)
            decode_atl.report(polls, True if dest is f else a.uniq)
        sys.stdout = out
    if a.quiet:
        from collections import Counter
        cu = Counter(decode_atl.fmt(p[1]) for p in polls)
        su = Counter(decode_atl.fmt(p[2]) for p in polls)
        print(head)
        print(stats)
        print("# %d polls, %d bursts kept" % (len(polls), len(spans)))
        for name, c in (("control", cu), ("status", su)):
            print("# unique %s frames: %d" % (name, len(c)))
            for k, n in c.most_common(20):
                print("#  %6d  %s" % (n, k))
    print("# wrote %s.csv and .txt" % os.path.relpath(base))
    if not a.keep_csv and compress_later(base + ".csv"):
        print("# compressing the .csv to .csv.zst in the background")
    if lost or corrupt:
        print("# WARNING: samples lost/corrupt; lower --rate")
    return 0


if __name__ == "__main__":
    sys.exit(main())

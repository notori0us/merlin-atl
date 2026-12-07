#!/usr/bin/env python3
"""List the capture sets in captures/ and check them against captures/INDEX.md.

A capture set is the group of files that share a name up to the extension
(<id>_<label>.csv.zst + .txt, or .wav + .npz + .png, or one .wav). Its id is the
timestamp at the front of the name (YYYY-MM-DD_HHMMSS); a file without a time in its
name uses the whole name as its id. Reads file names and headers only (first line of
the .txt, header of the .wav), never the multi-GB .csv contents. Standard library only:

    python3 tools/captures_index.py            list every set: id, kind, seconds, files, label
    python3 tools/captures_index.py --check    compare with captures/INDEX.md (exit 1 if they differ)
    python3 tools/captures_index.py --rows     print skeleton INDEX.md rows for sets not yet in it
    python3 tools/captures_index.py ID ...     list only the sets whose id starts with ID

Kinds (the same words as the "kind" column of INDEX.md):
    data pair        .csv.zst (or a not yet compressed .csv) + .txt from capture_atl.py
                     (pins 1-2)
    audio pins 4-5   .wav + .npz + .png from capture_audio.py, "pins4-5" in the name
    audio pins 7-8   the same with "pins7-8" in the name
    microphone       a lone .wav with "mic-" in the name (pw-record)
    other            anything else (hand-cut clips, screenshots, the WaveForms workspace)

--check reports: sets with no row in INDEX.md, rows with no files, and rows whose
kind or seconds differ from the files. The other columns of INDEX.md are written by
hand and are not checked. A row is matched by id + kind, so a microphone file and a
data file started in the same second are two rows with the same id.
"""
import argparse
import os
import re
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
CAPTURES = os.path.join(os.path.dirname(HERE), "captures")
INDEX = os.path.join(CAPTURES, "INDEX.md")
STAMP = re.compile(r"(\d{4}-\d\d-\d\d_\d{6})_(.*)\Z")
EXTS = (".csv.zst", ".csv", ".txt", ".wav", ".npz", ".png")
RAW = (".csv.zst", ".csv")   # raw samples of a data-pair capture, compressed or not


def seconds_text(x):
    return ("%.1f" % x).rstrip("0").rstrip(".")


def scan(folder=CAPTURES):
    """Return the capture sets as a list of dicts, sorted by file name."""
    stems = {}
    for name in sorted(os.listdir(folder)):
        if name == "INDEX.md" or name.startswith("."):
            continue
        if name.endswith(".csv.zst"):
            stem, ext = name[:-8], ".csv.zst"
        else:
            stem, ext = os.path.splitext(name)
        stems.setdefault(stem, []).append(ext)
    sets = []
    for stem, exts in stems.items():
        m = STAMP.match(stem)
        cid, label = (m.group(1), m.group(2)) if m else (stem, "")
        if any(e in exts for e in RAW) and ".txt" in exts:
            kind = "data pair"
        elif ".npz" in exts:
            kind = "audio pins 7-8" if "pins7-8" in stem else (
                "audio pins 4-5" if "pins4-5" in stem else "other")
        elif exts == [".wav"] and "mic-" in stem:
            kind = "microphone"
        else:
            kind = "other"
        secs = None
        size = sum(os.path.getsize(os.path.join(folder, stem + e)) for e in exts)
        if ".txt" in exts:
            with open(os.path.join(folder, stem + ".txt")) as f:
                m2 = re.search(r"([\d.]+) s at", f.readline())
            if m2:
                secs = float(m2.group(1))
        elif ".wav" in exts:
            try:
                with wave.open(os.path.join(folder, stem + ".wav")) as w:
                    secs = w.getnframes() / w.getframerate()
            except (wave.Error, EOFError):
                pass
        sets.append(dict(id=cid, label=label, kind=kind, exts=sorted(exts), stem=stem,
                         seconds=secs, size=size,
                         csv=sum(os.path.getsize(os.path.join(folder, stem + e))
                                 for e in exts if e in RAW)))
    return sets


def index_rows(path=INDEX):
    """Rows of INDEX.md as {(id, kind): seconds text}; only table lines with an `id`."""
    rows = {}
    if not os.path.isfile(path):
        return None
    with open(path) as f:
        for line in f:
            if not line.startswith("| `"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4:
                continue
            rows[(cells[0].strip("`"), cells[1])] = cells[3]
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", metavar="ID", help="list only ids that start with ID")
    ap.add_argument("--check", action="store_true", help="compare with captures/INDEX.md")
    ap.add_argument("--rows", action="store_true",
                    help="print skeleton INDEX.md rows for sets that have none")
    a = ap.parse_args()
    sets = scan()
    if a.check or a.rows:
        rows = index_rows()
        if rows is None:
            sys.exit("no %s" % INDEX)
        have = {(s["id"], s["kind"]) for s in sets}
        missing = [s for s in sets if (s["id"], s["kind"]) not in rows]
        if a.rows:
            for s in missing:
                print("| `%s` | %s | TODO | %s | TODO | TODO | TODO |" % (
                    s["id"], s["kind"],
                    seconds_text(s["seconds"]) if s["seconds"] is not None else ""))
            return 0
        bad = 0
        dup = len(sets) - len(have)
        if dup:
            print("WARNING: %d sets share id + kind with another set" % dup)
        for s in missing:
            print("no row in INDEX.md: %s (%s)  %s" % (s["id"], s["kind"], s["label"]))
            bad += 1
        for key in sorted(rows):
            if key not in have:
                print("row without files: %s (%s)" % key)
                bad += 1
        for s in sets:
            want = seconds_text(s["seconds"]) if s["seconds"] is not None else ""
            got = rows.get((s["id"], s["kind"]))
            if got is not None and got != want:
                print("seconds differ: %s (%s) INDEX.md says %r, file says %r" % (
                    s["id"], s["kind"], got, want))
                bad += 1
        print("%d sets in captures/, %d rows in INDEX.md, %d problem(s)" % (
            len(sets), len(rows), bad))
        return 1 if bad else 0
    shown = [s for s in sets if not a.ids or any(s["id"].startswith(i) for i in a.ids)]
    for s in shown:
        print("%-17s  %-14s %6s  %-14s %s" % (
            s["id"], s["kind"],
            seconds_text(s["seconds"]) if s["seconds"] is not None else "-",
            "".join(s["exts"]), s["label"]))
    if not a.ids:
        kinds = {}
        for s in sets:
            kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
        print("# %d sets: %s" % (len(sets), ", ".join(
            "%d %s" % (n, k) for k, n in sorted(kinds.items()))))
        print("# raw sample files (.csv.zst, .csv): %.1f GB of %.1f GB in captures/" % (
            sum(s["csv"] for s in sets) / 1e9, sum(s["size"] for s in sets) / 1e9))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)

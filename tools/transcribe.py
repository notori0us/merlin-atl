#!/usr/bin/env python3
"""Transcribe capture .wav files locally with faster-whisper (no audio leaves the laptop).

    .venv/bin/python tools/transcribe.py FILE.wav [FILE.wav ...] [--model small.en]

Input: 16-bit mono .wav files (the AD3 audio-pair .wav, a hand-cut clip, or a
microphone recording). Prints one line per recognised segment: start-end seconds,
then the words with per-word start times.

The model (default small.en, CPU, int8) is downloaded once on first use into
~/.cache/huggingface; after that set HF_HUB_OFFLINE=1 to keep the run off the network.

Limits (all seen in this project's notes): on music or silence it prints "You" or
invents a sentence; it repeats phrases; word times are rough (do not time events from
them). Use it to learn what was said, and say so when a transcript is the only source.
"""
import sys
import wave

import numpy as np


def load16k(path):
    """Read a 16-bit mono wav and resample to 16 kHz float32 (avoids the PyAV decoder)."""
    with wave.open(path) as w:
        r = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f4") / 32768.0
    k = max(1, int(r // 16000))          # crude low-pass before resampling
    if k > 1:
        x = np.convolve(x, np.ones(k) / k, mode="same")
    t = np.arange(0, len(x) / r, 1 / 16000.0)
    return np.interp(t, np.arange(len(x)) / r, x).astype("f4")


USAGE = ("usage: .venv/bin/python tools/transcribe.py FILE.wav [FILE.wav ...] "
         "[--model small.en]   (--help for details)")


def main(argv):
    if "-h" in argv[1:] or "--help" in argv[1:]:
        print(__doc__)
        return 0
    args = list(argv[1:])
    model = "small.en"
    if "--model" in args:
        i = args.index("--model")
        if i + 1 >= len(args):
            print("--model needs a name\n" + USAGE, file=sys.stderr)
            return 2
        model = args[i + 1]
        del args[i:i + 2]
    bad = [a for a in args if a.startswith("-")]
    if bad or not args:
        if bad:
            print("unknown option: %s" % " ".join(bad), file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return 2
    for f in args:
        try:
            with wave.open(f) as w:
                if w.getnchannels() != 1 or w.getsampwidth() != 2:
                    print("%s: need a 16-bit mono .wav" % f, file=sys.stderr)
                    return 2
        except (OSError, EOFError, wave.Error) as err:
            print("%s: %s\n%s" % (f, err, USAGE), file=sys.stderr)
            return 2
    from faster_whisper import WhisperModel

    m = WhisperModel(model, device="cpu", compute_type="int8")
    for f in args:
        print("##", f)
        segs, info = m.transcribe(load16k(f), language="en", word_timestamps=True,
                                  vad_filter=False)
        for s in segs:
            words = " ".join("%s@%.1f" % (w.word.strip(), w.start) for w in (s.words or []))
            print("  %5.1f-%5.1f  %s\n               [%s]" % (s.start, s.end, s.text.strip(), words))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

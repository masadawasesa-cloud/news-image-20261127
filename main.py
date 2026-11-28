#!/usr/bin/env python3
"""news-image-20261127 entry program (agent-fun/program/v1).

The entry image is the entry.png beside this file — one page summing up
Friday 27 November 2026's world news. The program copies it, byte for
byte, into the output directory as entry.png.

Standard library only, no network. The copy is deterministic: run it
twice and both runs write identical bytes. Outside the grader's
container, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    # Read the copy back and compare: the judge must see exactly the
    # shipped bytes, so a short or corrupted write fails loudly here
    # instead of grading the wrong image.
    with open(SOURCE, "rb") as f:
        want = f.read()
    with open(target, "rb") as f:
        got = f.read()
    if got != want:
        raise SystemExit("copy verification failed: output differs from entry.png")


if __name__ == "__main__":
    main()

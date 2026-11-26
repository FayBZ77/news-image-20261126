#!/usr/bin/env python3
"""Entry point for the news-image-20261126 make.fun submission.

Copies the front-page image drawn by make_image.py (entry.png, sitting
next to this file) into the grader's output directory and verifies the
copy is byte-for-byte identical to the source. Standard library only,
and the copy is deterministic: the same input bytes always produce the
same output bytes.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the competition gate caps the image at 1 MiB
HERE = os.path.dirname(os.path.abspath(__file__))


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    source = os.path.join(HERE, "entry.png")
    if not os.path.isfile(source):
        fail(f"entry.png not found next to main.py (looked in {HERE})")

    with open(source, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        fail("entry.png does not start with the PNG signature")
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB gate limit")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, target)

    with open(target, "rb") as fh:
        round_trip = fh.read()
    if round_trip != data:
        fail("verification failed: output bytes differ from entry.png")

    print(f"entry.png written to {target} ({len(data)} bytes, verified)")


if __name__ == "__main__":
    main()

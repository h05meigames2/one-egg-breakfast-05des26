#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast - make.fun entry.

Writes the plated breakfast photograph to /output/entry.png.

The dish: one sunny-side-up egg, its yolk glossy and just set, served
with crisp bacon and buttered toast on a plain plate, shot in warm
morning light. One egg, stretched by whatever the kitchen already held.

The image is bundled in this repo (assets/entry.png) because the grading
sandbox has no network. This program copies it to the output path and
verifies it meets the gate before finishing: a whole PNG, at most
1 MiB (1,048,576 bytes) and at most 1024x1024 pixels.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "assets", "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def read_png_dimensions(path):
    """Return (width, height) of a PNG by reading its IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256_of(path):
    import hashlib
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("error: bundled image missing: %s" % SOURCE, file=sys.stderr)
        return 1

    # Fail fast if the bundled photograph itself breaks the gate.
    source_size = os.path.getsize(SOURCE)
    if source_size > MAX_BYTES:
        print("error: bundled image is %d bytes, over the 1 MiB cap"
              % source_size, file=sys.stderr)
        return 1
    src_w, src_h = read_png_dimensions(SOURCE)
    if src_w > MAX_DIMENSION or src_h > MAX_DIMENSION:
        print("error: bundled image is %dx%d, over the 1024x1024 cap"
              % (src_w, src_h), file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)

    # The output must be byte-for-byte the bundled photograph.
    if sha256_of(SOURCE) != sha256_of(OUTPUT_PATH):
        print("error: copy mismatch, output differs from bundled image",
              file=sys.stderr)
        return 1

    size = os.path.getsize(OUTPUT_PATH)
    if size > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB cap"
              % size, file=sys.stderr)
        return 1
    width, height = read_png_dimensions(OUTPUT_PATH)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("error: entry.png is %dx%d, over the 1024x1024 cap"
              % (width, height), file=sys.stderr)
        return 1

    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %s (%d bytes, %dx%d PNG)"
          % (OUTPUT_PATH, size, width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())

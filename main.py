#!/usr/bin/env python3
"""Copy the entry image to the output directory.

Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set).
Standard library only; no network. Deterministic: the same bytes every run.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = src.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a valid PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit("entry.png exceeds 1024x1024")
    out = out_dir / "entry.png"
    shutil.copyfile(src, out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

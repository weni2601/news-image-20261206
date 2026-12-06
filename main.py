#!/usr/bin/env python3
"""Copy entry.png to the output directory.

Standard library only (os, sys, pathlib): nothing is installed before
this runs, so no third-party imports are allowed.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1048576


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = SRC.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png too large: %d bytes" % len(data), file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

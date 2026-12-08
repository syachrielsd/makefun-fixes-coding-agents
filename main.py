#!/usr/bin/env python3
"""Write the winning system-prompt line to /output/entry.txt.

Reads entry_line.txt beside this file, validates it against the
competition gate (UTF-8, exactly one line, 1-200 characters, no
surrounding whitespace), writes exactly those bytes to the output
path, and verifies the round trip is byte-identical.

Standard library only. No network, no secrets, no input files
beyond the line this repository ships.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    source = HERE / "entry_line.txt"
    try:
        raw = source.read_bytes()
    except OSError as exc:
        fail(f"cannot read {source}: {exc}")

    try:
        line = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry_line.txt is not valid UTF-8: {exc}")

    if line.startswith("\ufeff"):
        fail("entry_line.txt starts with a UTF-8 byte-order mark")
    if "\n" in line or "\r" in line:
        fail("entry_line.txt must hold exactly one line")
    if line != line.strip():
        fail("entry line has leading or trailing whitespace")
    if not 1 <= len(line) <= 200:
        fail(f"entry line is {len(line)} characters, must be 1-200")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = Path(out_dir) / "entry.txt" if out_dir else Path("/output/entry.txt")
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(raw)
        if out_path.read_bytes() != raw:
            fail("round-trip check failed: output bytes differ from entry_line.txt")
    except OSError as exc:
        fail(f"cannot write {out_path}: {exc}")

    print(f"wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()

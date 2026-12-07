#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry writer (Python stdlib only).

Reads entry.txt shipped in this repository, validates the make.fun gate
(UTF-8 text, 1-800 characters, not only whitespace), then writes it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
verifies the copy is byte-identical.
"""

import hashlib
import os
import sys

ENTRY_FILE = "entry.txt"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_FILE)

    with open(src, "rb") as f:
        data = f.read()

    # Gate: must be valid UTF-8.
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # Gate: 1-800 characters, not only whitespace.
    if not (1 <= len(text) <= 800):
        print(f"error: entry is {len(text)} characters, must be 1-800",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as f:
        f.write(data)

    # Verify the copy is byte-identical.
    with open(out_path, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("error: output is not byte-identical to entry.txt",
              file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} characters, "
          f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

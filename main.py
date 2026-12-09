#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to entry.txt.
Stdlib only, no network, fully deterministic: every run writes
the exact same bytes.
"""

import os
import sys

LINE = (
    "Out until Monday, giving my inbox the holiday it earned. "
    "I'll reply when I'm back, rested and slightly sunburned."
)


def output_dir() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    # Self-check: read back what was written and enforce the gate
    # (UTF-8, 1-120 chars, one line, not only whitespace) so a bad
    # line fails loudly here instead of silently at grading time.
    with open(path, "rb") as f:
        written = f.read()
    text = written.decode("utf-8")
    assert written == data, "entry.txt bytes differ from LINE"
    assert 1 <= len(text) <= 120, "line must be 1-120 characters"
    assert "\n" not in text and text.strip(), "line must be a single non-blank line"


if __name__ == "__main__":
    main()

"""Cat's honest review of its human — make.fun entry.

Reads the winning one-liner from entry_line.txt (kept beside this file),
self-checks the competition gate (UTF-8 text, 1-120 chars, one line,
not only whitespace), and writes it to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python standard library only. The entrypoint only copies the committed
line; nothing is rendered at grade time.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry_line.txt")
    with open(src, "r", encoding="utf-8") as f:
        line = f.read()
    # Tolerate a single trailing newline in the source file; the line
    # itself is the entry.
    if line.endswith("\n"):
        line = line[:-1]
    # Gate self-check: 1-120 chars, single line, not only whitespace.
    if not line.strip():
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1
    if line != line.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in line):
        print("entry contains control characters", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 120:
        print(f"entry is {len(line)} chars, must be 1-120", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read-back: the graded file must be byte-identical to the line
    # we just validated; fail loudly instead of shipping a drift.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        print("read-back mismatch: output differs from validated line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

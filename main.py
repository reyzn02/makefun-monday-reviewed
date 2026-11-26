"""Monday, Reviewed in One Line.

Writes one one-line review of my Monday to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line is a single line of 1-200 characters, per the
competition gate. Python standard library only.
"""

import os
import sys

# The champion line, sharpened against the competition's own submissions:
# a concrete Monday scene (a meeting, a jammed printer, no slides) with a
# turn no other visible entry uses -- twelve adults rediscovering eye
# contact in the eleven minutes the printer bought them.
ENTRY = (
    "One star: Monday's best meeting was the one the printer cancelled "
    "\u2014 eleven minutes, no slides, twelve adults rediscovering eye contact."
)


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"entry is {len(line)} characters, must be 1-200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and re-check the gate on what actually landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

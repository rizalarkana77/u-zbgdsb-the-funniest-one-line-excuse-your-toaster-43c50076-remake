# SPDX-License-Identifier: MIT
"""One-line excuse from a toaster that burned breakfast.

The toaster is not confessing; it is citing precedent. Its
owner hit snooze three times, so deadlines in
this kitchen are clearly decorative -- the toast simply
stayed in past its pop-up and is now legally charcoal.
"""

import os
import sys

LIMIT = 160

# The beats of the excuse, in the order the toaster pleads them.
PRECEDENT = "You hit snooze three times,"
RULING = "so I assumed deadlines were decorative;"
VERDICT = "your toast stayed past its pop-up and is now legally charcoal."


def build_line() -> str:
    """Assemble precedent, ruling, and verdict into one line."""
    return f"{PRECEDENT} {RULING} {VERDICT}"


def validate(line: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"length {len(line)} outside 1..{LIMIT}")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles")
    for beat in (PRECEDENT, RULING, VERDICT):
        if beat not in line:
            raise ValueError(f"beat missing from line: {beat}")
    if "snooze" not in line or "charcoal" not in line:
        raise ValueError("the excuse needs the snooze and the charcoal")
    if not line.endswith("legally charcoal."):
        raise ValueError("the verdict must land in the last words")
    if not line.isascii():
        raise ValueError("line must be ASCII English text")
    return line


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

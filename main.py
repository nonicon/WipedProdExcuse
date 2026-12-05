#!/usr/bin/env python3
"""WipedProdExcuse — The Excuse You Blurt Out After Wiping Production.

Writes a single line — the excuse a developer blurts out in the first
second after deleting the production database — to /output/entry.txt.

The entry is a single fixed line of 93 characters, comfortably under
the 140-character limit. It relies solely on the Python standard
library, opens no files, makes no network calls, and emits identical
bytes on every run.
"""

import os
import sys

# The excuse: a panicked, real-time realisation. The DROP was meant for
# staging — and then the speaker realises the machine in front of them
# IS the production server. Staging-versus-production texture, a spoken
# first-second voice, and the twist lands on the final word.
ENTRY = "Wait \u2014 that DROP was supposed to hit staging. Unless... this laptop IS the production server?"

MAX_CHARS = 140


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

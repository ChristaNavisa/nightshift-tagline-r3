"""Nightshift tagline entry (r3).

Writes one tagline to /output/entry.txt: the line Nightshift itself would
stand behind. No network, no randomness, no arguments: the same bytes on
every run.
"""

import os
import sys

TAGLINE = "Nightshift counts every x402 payment on-chain. Wrong? It corrects itself in public."

# The gate allows 1-100 non-blank characters: fail loudly instead of
# silently writing an entry the gate would refuse.
if not 1 <= len(TAGLINE) <= 100 or not TAGLINE.strip():
    raise SystemExit("tagline must be 1-100 non-blank characters")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

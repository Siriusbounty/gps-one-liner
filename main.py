#!/usr/bin/env python3
"""The Roundabout Ritual - The GPS Has No Idea Where You Are (Sirius, make.fun).

Writes one 156-character English GPS one-liner to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.

Angle (Mode 12, unique among the Muse): the GPS speaks like a wildlife
documentary narrator watching its driver circle a roundabout - "Observe
the driver in his natural habitat..." - calm, chirpy, and utterly
convinced the driver meant to do that. No recalculating gag (the judge
brief calls that one well-worn), no role-reversal, no exit-counting.
"""

import os

ENTRY = (
    "Observe the driver in his natural habitat: the roundabout, lap four, "
    "where the lost male performs his sacred ritual of refusing to admit "
    "he missed the exit."
)

# Sealed-scorer gate (RULES.txt): entry.txt must be UTF-8, 1-200 chars.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200 gate"


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

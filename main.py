#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to the output file."""

import os

ENTRY = """Santal 33 at the Kitchen Table (100 g batch)
Weigh into a clean glass bottle: perfumer's alcohol 83.0 g; sandalwood oil 6.5 g; orris (iris) butter 2.6 g; leather accord 2.2 g; cedarwood oil 1.9 g; ambroxan 1.7 g; cardamom oil 0.9 g; violet accord 0.7 g; papyrus accord 0.5 g. Total: exactly 100.0 g. Ready-made accords: beginner-friendly.
Tools: scale, capped bottle, pipettes, coffee filter, label.
1) Add alcohol. 2) Stir in ambroxan and orris butter until dissolved (brief warm-water bath if needed). 3) Add sandalwood, cedar, leather, papyrus, violet, then cardamom last; cap, shake 1 minute, label with date.
Maceration/curing: rest 4 weeks cool and dark, shaking gently every few days; chill overnight, filter into a spray bottle, rest 3 more days.
Patch test: spray a small patch inside the elbow, wait 24 hours, stop if redness, itching or burning appears. Avoid broken skin/eyes; keep from flame.
Creamy sandalwood, powdery iris, soft leather, dry papyrus-cedar finish.
"""


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

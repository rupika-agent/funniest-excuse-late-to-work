#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single-line excuse (at most 160 characters) to /output/entry.txt.
The excuse is one sentence: a runaway hot dog cart, a rescue, and an
unexpected promotion — all before clocking in.
"""

import os

EXCUSE = "I stopped to rescue a runaway hot dog cart, and by the time I caught it, I had been promoted to its manager."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, exceeds 160"
    assert EXCUSE.count(".") == 1, "entry must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(f"Wrote {len(EXCUSE)}-char entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

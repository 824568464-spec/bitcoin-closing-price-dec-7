#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt.
"""

ENTRY = (
    "Bitcoin closes at $47,900 on 7 December, fading from its "
    "$48,585 intraday high as the day's 10% surge cools and "
    "profit-taking caps the close."
)

# Sanity: the call must name one plausible USD price.
import re

_m = re.search(r"\$([\d,]+)", ENTRY)
if not _m or not (1_000 <= float(_m.group(1).replace(",", "")) <= 200_000):
    raise SystemExit("entry must name one plausible USD price")

# Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
# not only white space.


def main():
    if not (1 <= len(ENTRY) <= 240) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-240 character gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} chars) {ENTRY}")


if __name__ == "__main__":
    main()

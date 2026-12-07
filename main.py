#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt.
"""

ENTRY = (
    "Bitcoin closes at $48,850 on 7 December, consolidating above its "
    "breakout after a 10% 24-hour surge on heavy spot buying into the "
    "daily close."
)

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

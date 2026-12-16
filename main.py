"""Bed Excuse — one-line entry for make.fun.

Writes the excuse the bed gives for not letting its owner get up,
in the bed's own voice, to /output/entry.txt. The joke rides on
bed mechanics: the bed popped its own fitted-sheet corner on
purpose, then negotiates — one foot down is a trial, two is a
commitment — and refuses to be made.
"""

import os

ENTRY = (
    "I popped my bottom-left fitted-sheet corner at 6:58 on "
    "purpose: one bare foot on the cold floor is a trial, two "
    "is a commitment — and I am not ready to be made."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace,
    # on one line with no links. Fail loudly here rather than
    # shipping an entry the sealed scorer would mark invalid.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    assert "\n" not in ENTRY and "http" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Goodnight-House Day: a tiny holiday for today.

The entry is one invented holiday, a name plus a one-line way to
celebrate it, inside the 140-character gate. It is written exactly
the same way on every run so the judged text never drifts.
"""

import os

HOLIDAY = (
    "Goodnight-House Day: name the fridge's hum, the kettle's sigh, "
    "and the floorboard's creak, then wish each goodnight by name."
)


def main() -> None:
    # Gate guard: one line only, 1..140 characters, never blank.
    assert HOLIDAY.strip() == HOLIDAY and "\n" not in HOLIDAY
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()

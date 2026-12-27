"""Monday excuse entry for the make.fun one-line bounty.

Monday itself is the thief in this excuse: it eats the 6:00 alarm,
hides the keys, steals one shoe on a five-minute clock, and leaves
the owner apologising to a meeting that has not even started.
"""

import os

EXCUSE = (
    "Monday ate my 6:00 alarm, hid my keys by 6:10, stole one shoe "
    "by 6:15, and by 6:20 I was apologising to a meeting that had "
    "not started."
)

MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the judged line against the kit gate before writing it."""
    assert line.strip(), "excuse must not be blank"
    assert "\n" not in line, "excuse must stay on one line"
    assert len(line) <= MAX_CHARACTERS, (
        f"excuse is {len(line)} characters, over the {MAX_CHARACTERS} cap"
    )


def main() -> None:
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()

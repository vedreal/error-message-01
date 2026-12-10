"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
(the morning alarm and the snooze button) to /output/entry.txt and prints
it to stdout. Standard library only.
"""

import os

ENTRY = (
    "ERROR 0x000000E4: Alarm dismissed, motivation not found; "
    "snooze has been rescheduled until you are late enough to panic."
)


def validate(entry: str) -> None:
    """Guard the competition gate: one sentence, at most 25 words,
    1 to 180 characters, and a realistic error code up front."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 180:
        raise ValueError("entry exceeds 180 characters")
    if entry.count(".") != 1 or not entry.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(entry.split()) > 25:
        raise ValueError("entry exceeds 25 words")
    if not entry.startswith("ERROR 0x"):
        raise ValueError("entry must open with a realistic error code")


def main() -> None:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

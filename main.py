"""The Plastic Fern Got Misted Twice.

Entry for Houseplant's One-Line Complaint: Comedy Sprint.
Writes one short text message -- the complaint a houseplant sends
after a week without water -- to /output/entry.txt.
"""

import os

# The betrayal is specific, not generic wilting: the owner found time
# to mist a plastic fern twice while the real plant went seven days
# dry. The closing image turns the pot into a desert with a view of
# the crime, which keeps the voice wounded, dry and quietly furious.
LINE = (
    "Seven days without water, and you misted the plastic fern twice. "
    "I watched both times from my pot, now legally a desert with a view."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160


def build_entry() -> str:
    """Return the single-line entry, checked against the gate."""
    line = " ".join(LINE.split())
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARACTERS}")
    if "\n" in line:
        raise ValueError("entry must be one line")
    return line


def main() -> None:
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()

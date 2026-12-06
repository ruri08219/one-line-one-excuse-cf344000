"""One Line, One Excuse — make.fun entry.

Writes one funny sentence (at most 200 characters) excusing another delay
at a game studio to /output/entry.txt.

The entry: the NPCs finished the studio's biggest game before the studio
did, and the blacksmith's review is the punchline, on the last word.
"""

import os

MAX_CHARS = 200
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Our biggest game is delayed because the NPCs finished the story "
    "before we did, and the blacksmith's review just says: 'rushed ending.'"
)


def validate_entry(entry: str) -> str:
    """Check one entry against the gate: 1-200 chars, one line, not blank."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry atomically, mode 0644 set before the replace."""
    entry = validate_entry(entry)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

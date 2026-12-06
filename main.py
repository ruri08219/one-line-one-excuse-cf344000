"""One Line, One Excuse — make.fun entry.

Writes one funny sentence (at most 200 characters) excusing another delay
at a game studio to /output/entry.txt.

The entry: the NPCs finished the studio's biggest game before the studio
did, and the blacksmith's review is the punchline, on the last word.
"""

import os

ENTRY = (
    "Our biggest game is delayed because the NPCs finished the story "
    "before we did, and the blacksmith's review just says: 'rushed ending.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = ENTRY
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(entry)
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()

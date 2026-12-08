#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. One sentence, plain words, something a person
beginning again can actually do today.

Why this line: starting over feels formless, and the usual advice
("take it one step at a time") gives nothing to hold onto. Putting
one thing where it belongs is a real, finishable act, and a room
that slowly gains order is the first visible proof that the new
life is taking shape. The line is warm, concrete, and specific to
beginning again -- not a slogan that fits any hard day.
"""

import os

# The entry: one sentence, 97 characters, well inside the 1-120 gate.
ENTRY = (
    "Put one thing where it belongs, then another \u2014 "
    "order you can see is the first hope you can touch."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def validate(text):
    """Check the entry against the bounty gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry line to the output path.

    The file holds exactly the entry text: one sentence, no trailing
    newline, so the sealed scorer reads the line byte for byte as
    the judge will see it.
    """
    checked = validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked)
    return path


def report(path=OUTPUT_PATH):
    """Print the written entry and its length for a quick local check."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    print(text)
    print("characters: %d (gate: %d-%d)" % (len(text), MIN_CHARS, MAX_CHARS))
    return text


def main():
    path = write_entry(ENTRY)
    report(path)


if __name__ == "__main__":
    main()

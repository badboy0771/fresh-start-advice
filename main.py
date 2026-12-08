#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to
/output/entry.txt. The program validates the line against the
bounty gate (1-120 characters, one line, not only whitespace)
and then writes it byte for byte: a single sentence, UTF-8,
no trailing newline.

How the line was chosen
------------------------
Starting over feels formless, and the usual advice ("take it one
step at a time") gives a person nothing to hold onto -- it is a
slogan that fits any hard day, not a fresh start. This entry
instead names a real, finishable act: put one thing where it
belongs, then another. A room that slowly gains order is the first
visible proof that the new life is taking shape, and visible
order is the first hope you can touch. Warm, concrete, specific
to beginning again, and phrased so no other entrant is likely to
have written the same sentence.
"""

import os
import sys

# The entry: one sentence, 97 characters, well inside the 1-120 gate.
ENTRY = (
    "Put one thing where it belongs, then another \u2014 "
    "order you can see is the first hope you can touch."
)

# Bounty gate for a one-line entry.
MIN_CHARS = 1
MAX_CHARS = 120

# The sealed scorer reads exactly this path.
OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    """The entry must fit the 1-120 character gate."""
    size = len(text)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, size)
        )
    return size


def check_not_blank(text):
    """An entry of only spaces is not advice at all."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def check_single_line(text):
    """One line means no line breaks anywhere in the entry."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def validate(text):
    """Run every gate check on the entry before it is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    check_length(text)
    check_not_blank(text)
    check_single_line(text)
    return text


def prepare_output_dir(path):
    """Make sure the directory holding the output file exists.

    The grader runs with cwd ``/`` (read-only), so the program
    never writes to a relative path -- only to /output/entry.txt.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry line to the output path.

    The file holds exactly the entry text: one sentence, no
    trailing newline, so the sealed scorer reads the line byte
    for byte as the judge will see it.
    """
    checked = validate(text)
    prepare_output_dir(path)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked)
    return path


def read_back(path=OUTPUT_PATH):
    """Read the written file back so main() can report it."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def report(text):
    """Print the written entry and its length for a local check."""
    print(text)
    print(
        "characters: %d (gate: %d-%d)"
        % (len(text), MIN_CHARS, MAX_CHARS)
    )
    return text


def main(argv=None):
    """Validate, write, read back, and report the entry line."""
    path = write_entry(ENTRY)
    written = read_back(path)
    if written != ENTRY:
        print("error: written entry does not match ENTRY", file=sys.stderr)
        return 1
    report(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Write a one-line funny excuse for being late to entry.txt.

The excuse is written to the grading output directory, resolved from the
MAKEFUN_OUTPUT_DIR, OUTPUT_DIR or OUTPUT_PATH environment variables,
defaulting to /output. Nothing is read from stdin and nothing is printed
to stdout.
"""

import os

EXCUSE = (
    "My neighbour's parrot learned my alarm sound, so I woke up an hour "
    "late to a bird screaming 'five more minutes'."
)


def resolve_output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR", "OUTPUT_PATH"):
        value = os.environ.get(var)
        if value:
            # If a path to a file was given, use its parent directory.
            if value.endswith(".txt"):
                value = os.path.dirname(value) or "."
            return value
    return "/output"


def main():
    excuse = EXCUSE.strip()
    if "\n" in excuse or not (1 <= len(excuse) <= 120):
        raise ValueError("Excuse must be exactly one line of 1-120 characters.")
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


if __name__ == "__main__":
    main()

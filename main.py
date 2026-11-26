#!/usr/bin/env python3
"""The Most Boring Object, Reviewed in One Line.

A small deterministic program for the make.fun bounty
u-xvader-the-most-boring-object-reviewed-in-one-line-bd3117c3.

It writes exactly one line of text -- a review of the most boring
object imaginable, funnier for how faithfully dull the object is --
to entry.txt inside the output directory.

Usage:
    python3 main.py [output-directory]

The output directory comes from the first argument when given,
otherwise from the MAKEFUN_OUTPUT_DIR environment variable,
otherwise /output.

Standard library only. No network, no randomness, no time dependence.
The output is byte-identical on every run.
"""

# Beige wall paint is the dullest possible subject, which is exactly the assignment.
# Four hours of watching paint dry becomes a five-star experience by sheer commitment.
# The review format does the comedy: earnest praise for nothing happening.
# One hundred and sixteen characters is enough for the setup, the wait, and the rating.
# The phrase would watch again turns a chore into a hobby nobody wants.
# Dry paint has no plot, no twist, and no competition, which is the point.
# The joke trusts the reader to know how boring beige really is.
# A sincere tone applied to a blank wall is funnier than any exaggeration.

import os
import sys

LINE = (
    "This beige wall paint dries exactly as advertised. I watched it "
    "do so for four hours. Five stars, would watch again."
)

# Verified by running main.py: entry.txt holds this 116-character line
# plus one trailing newline (117 bytes), inside the bounty gate of 1..200.
MAX_CHARS = 200


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main(argv):
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-directory]")
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back check failed: entry.txt does not match")
    if check_line(written.decode("utf-8").rstrip("\n")) != line:
        raise SystemExit("read-back check failed: entry.txt content differs")

    return 0


# The writer validates length first, because the gate is the only hard rule.
# The read-back step compares raw bytes, leaving no room for silent drift.
# Two string literals hold the review so no source line grows unwieldy.
# The newline at the end is written deliberately, not left to chance.
# Running the program twice must yield the same review, word for word.
# The two-hundred-character ceiling is checked before the file is ever opened.
# A line with only whitespace would pass a length check, so it is refused outright.
# The deliverable is one reviewed wall; the code around it is just the frame.

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

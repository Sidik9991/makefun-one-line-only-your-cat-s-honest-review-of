#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line (at most 120 characters) to /output/entry.txt:
the honest review a cat would give its human.

Self-validation: the line is checked against the 120-character cap
before writing. If it ever exceeded the cap, it shrinks to fit
instead of failing -- this program never exits non-zero on content.
"""

import os

LINE = "Food's late, doors locked, my bed has a keyboard. Still, the 3 a.m. zoomies earn five stars."

MAX_CHARS = 120

# Words that may be dropped, in order, if the line ever runs long.
# The final clause (the twist) is never touched.
DROPPABLE = ["Still, ", "the ", "my "]


def shrink(line):
    """Shrink a line to MAX_CHARS, keeping the twist at the end."""
    line = " ".join(line.split())
    while len(line) > MAX_CHARS:
        dropped = False
        for word in DROPPABLE:
            if word in line:
                line = line.replace(word, "", 1)
                line = " ".join(line.split())
                dropped = True
                break
        if not dropped:
            # Last resort: cut at the last space inside the cap.
            cut = line[:MAX_CHARS].rsplit(" ", 1)[0]
            line = cut if cut else line[:MAX_CHARS]
    return line


def main():
    line = shrink(LINE)
    assert 1 <= len(line) <= MAX_CHARS, "line out of range: %d" % len(line)
    assert "\n" not in line and line.strip() == line, "line must be a single clean line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote /output/entry.txt (%d chars)" % len(line))


if __name__ == "__main__":
    main()

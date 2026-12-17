"""Your Pillow Texts You at Midnight — one-line entry.

Writes the pillow's midnight text to /output/entry.txt.
The gate wants UTF-8 text of 1 to 140 characters, not only
white space; the judge brief wants one short funny line from
the pillow itself, ending with a period so the punchline snaps.
"""

import os

# The pillow has heard the unedited version of the night; the
# person then sends the polished one. That gap is the joke, and
# only the thing slept on could know both drafts.
LINE = (
    "12:00 a.m. — you buried your face in me to scream, "
    "then texted 'I'm fine'; I felt the draft version."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check(line: str) -> str:
    """Return the line if it passes the gate and the brief."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("."):
        raise ValueError("entry must finish with a period")
    return line


def main() -> None:
    text = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

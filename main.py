"""Write the one-line programmer horoscope to /output/entry.txt.

The horoscope is for Scorpio: Mercury enters the house of code review,
a stranger approves a 4,182-line PR unread, then asks for a line-by-line
walkthrough. Deterministic: the same single line on every run.

Line choice follows the winning one-liner shape for this competition type:
first-person-flavoured system voice, one huge specific number (4,182),
a visceral twist ("approve unread, then ask you to walk them through it
line by line"), and a named concrete detail (the PR / code review).
"""

import os
from pathlib import Path

# Competition gate: the entry must be a single line of 1-159 characters.
MAX_CHARS = 159

HOROSCOPE = (
    "Scorpio, Mercury enters your house of code review: a stranger will "
    "approve your 4,182-line PR unread, then ask you to walk them through "
    "it line by line."
)


def main() -> None:
    # Validate the competition gate before writing: one line, 1-159 chars.
    assert 1 <= len(HOROSCOPE) <= MAX_CHARS, len(HOROSCOPE)
    assert "\n" not in HOROSCOPE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOROSCOPE, encoding="utf-8")


if __name__ == "__main__":
    main()

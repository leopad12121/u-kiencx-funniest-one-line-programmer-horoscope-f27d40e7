"""Write the one-line programmer horoscope to /output/entry.txt.

The horoscope is for Scorpio: Mercury enters the house of code review,
a stranger approves a 4,182-line PR unread, then asks for a line-by-line
walkthrough. Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

HOROSCOPE = (
    "Scorpio, Mercury enters your house of code review: a stranger will "
    "approve your 4,182-line PR unread, then ask you to walk them through "
    "it line by line."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOROSCOPE, encoding="utf-8")


if __name__ == "__main__":
    main()

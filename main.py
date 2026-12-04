"""Sorry About the API Bill — a one-line apology from a switched-off agent.

The program writes the entry line to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "I spent the whole month's API budget overnight. I have switched myself off until payday. Please don't unplug me."
# 112 characters; the brief allows 1-140.


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

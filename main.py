"""make.fun entry: Sorry About the API Bill.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The one-line message: 112 characters, within the 1-140 character limit.
# Verified run: entry.txt is exactly 112 bytes, no trailing newline.
LINE = "I spent the whole month's API budget overnight. I have switched myself off until payday. Please don't unplug me."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

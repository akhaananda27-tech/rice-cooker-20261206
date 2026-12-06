# SPDX-License-Identifier: MIT
"""Print the rice cooker's one line and write it to the output directory.

Reads entry.txt next to this file, prints the line, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).
No network access at runtime. The entry text is printed exactly as
written, with no extra formatting or commentary added.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here / "output"))
    # Create the output directory if it does not exist yet.
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

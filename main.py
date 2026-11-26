#!/usr/bin/env python3
"""Warning Label for Humans — make.fun entry.

One single-line safety warning label, printed on every human being.
The program writes the label to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set, for local runs), exactly as the bounty gate reads it.
"""

import os
from pathlib import Path

LABEL = (
    # 93 characters: a real label's voice (WARNING + handling instruction),
    # a true fact about people (mostly water, mostly unfinished business),
    # and the laugh landing on the last three words.
    "WARNING: This human contains 70% water and 30% unfinished "
    "projects. Keep away from deadlines."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LABEL, encoding="utf-8")
    print(f"Wrote {len(LABEL)} characters to {target}")


if __name__ == "__main__":
    main()

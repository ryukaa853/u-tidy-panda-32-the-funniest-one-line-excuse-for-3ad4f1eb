#!/usr/bin/env python3
"""Write the one-line cat-hostage excuse to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, boss\u2014I promised last night I'd be early, so my cat "
    "sat on both my warm shoes and won't move, unblinking, like, "
    '"Bold plan. Try me."'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

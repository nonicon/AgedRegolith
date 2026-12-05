#!/usr/bin/env python3
"""Write the one-sentence Moon restaurant review to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Two stars for the cheese course: trusting the Moon to know its own "
    "mythology, I was served a plate of grey dust with such confidence that I finished "
    "it before noticing the bill called it aged."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one-line washing-machine excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "I kept your good merino hiking sock because you leave wet towels "
    "stewing in me for two days; consider it interest on the mildew."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

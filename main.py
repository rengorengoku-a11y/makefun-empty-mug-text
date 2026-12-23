#!/usr/bin/env python3
"""Write one text from an empty desk mug begging for a 3 PM refill."""

import os
from pathlib import Path

# One clean joke, tournament winner (0.84 of 24 candidates): the mug has
# secretly been spending its last sip watering Kevin the fern since Monday,
# so Kevin's fate — not just the mug's thirst — rides on the refill, and
# the last words carry the laugh.
ENTRY = (
    "3pm. empty mug here. i've been watering Kevin the fern "
    "with my last sip since Monday. refill me and Kevin lives."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, over 160"
    assert "\n" not in ENTRY, "entry must be one line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

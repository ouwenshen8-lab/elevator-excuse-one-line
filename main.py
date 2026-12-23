#!/usr/bin/env python3
"""Write the one-line elevator excuse required by the competition.

The entry is a single first-person line (<= 160 characters, no surrounding
quotation marks, no title or explanation) written to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 6 and 7 because the man in 7B mashes my Close Door "
    "button like a slot machine; congratulations, sir, today you win nothing, slowly."
)


def main() -> None:
    # Gate checks, mirrored locally: one clean line, 1-160 characters,
    # no surrounding quotation marks and no embedded newline.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    assert not (ENTRY.startswith('"') and ENTRY.endswith('"'))
    # The brief asks for the elevator speaking in the first person about
    # its own grudge, so pin those two facts down as well.
    assert ENTRY.startswith("I stopped between ")
    assert "my Close Door button" in ENTRY
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

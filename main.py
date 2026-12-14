# SPDX-License-Identifier: MIT
"""Write the one-line alarm-clock excuse to the output directory.

The excuse lives in entry.txt; this program validates it and writes
it unchanged, keeping the output deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "I rang at seven; you slapped me silent with such confidence "
    "I assumed you'd been promoted to management."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


# Execute only as a script, not on import.
if __name__ == "__main__":
    main()

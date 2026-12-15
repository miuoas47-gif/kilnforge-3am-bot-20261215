#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "[03:13] Status: down 4.1%, long still open, and I'm whispering "
    "to the chart again so I don't startle the recovery."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

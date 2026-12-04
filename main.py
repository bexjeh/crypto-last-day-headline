#!/usr/bin/env python3
"""The newspaper headline from crypto's last day — one line, no explanation."""

import os
from pathlib import Path

LINE = "CRYPTO DIES; AUTOPSY FINDS NO ASSETS, ONLY VIBES"

assert "\n" not in LINE and LINE.strip() and 1 <= len(LINE) <= 200


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

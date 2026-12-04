#!/usr/bin/env python3
"""The newspaper headline from crypto's last day — one line, no explanation."""

import os as _os_env
import sys as _sys_exit

LINE = "CRYPTO DIES; AUTOPSY FINDS NO ASSETS, ONLY VIBES"

assert 0 < len(LINE) < 201 and LINE == LINE.strip() and LINE.count("\n") == 0


def main():
    target_dir = _os_env.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    _os_env.makedirs(target_dir, exist_ok=True)
    entry_path = _os_env.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    _sys_exit.exit(main())

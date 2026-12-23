#!/usr/bin/env python3
"""Entry for make.fun competition u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a."""
import os
from pathlib import Path

TEXT = "I didn't die at 1%; I retired early because you opened 47 tabs, filmed in 4K, and called it 'just checking maps.'"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

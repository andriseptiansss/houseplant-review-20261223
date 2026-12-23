#!/usr/bin/env python3
"""The houseplant's performance review, written to <MAKEFUN_OUTPUT_DIR>/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Overall rating: needs improvement. Watered 4 times since August, "
    "then you told guests in November I'm 'low maintenance.' I'm alive "
    "on spite and window condensation."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-200")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

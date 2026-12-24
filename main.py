#!/usr/bin/env python3
"""A Cat Secretly Running a Christmas Bakery image entry: copies entry.png to the output dir."""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    assert source.exists(), source
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

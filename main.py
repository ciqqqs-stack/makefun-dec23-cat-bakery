#!/usr/bin/env python3
"""A cat secretly running a Christmas bakery: image entry.

The artwork itself ships as ``entry.png`` next to this file.  This
script verifies the picture really is a square 1024x1024 PNG (by
reading the PNG header directly, no imaging library needed) and then
copies it into the output directory the grader reads from.
"""

import os
import shutil
import struct
from pathlib import Path

EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: Path) -> tuple[int, int]:
    """Read width/height from the IHDR chunk of a PNG file."""
    header = path.read_bytes()[:24]
    if not header.startswith(PNG_SIGNATURE) or header[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.exists():
        raise FileNotFoundError(source)
    size = png_dimensions(source)
    if size != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {size}, expected {EXPECTED_SIZE}")

    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    shutil.copyfile(source, target)
    # Report the verified dimensions so a wrong-sized image is obvious
    # in the run log rather than failing silently at grading time.
    print(f"wrote {target} ({size[0]}x{size[1]} PNG, {target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

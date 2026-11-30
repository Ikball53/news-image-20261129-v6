#!/usr/bin/env python3
"""Preview helper (NOT the graded entrypoint).

Opens the committed ``entry.png`` next to this file and writes a 300px-wide
preview image (``preview-300.png``) for a quick visual check, then prints
the artwork size and SHA-256.  Requires Pillow; the graded entrypoint
``main.py`` is pure stdlib and never imports it.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent


def main() -> None:
    source = HERE / "entry.png"
    data = source.read_bytes()
    print(f"entry.png: {len(data)} bytes, sha256 {sha256(data).hexdigest()}")
    with Image.open(source) as picture:
        print(f"size: {picture.size[0]}x{picture.size[1]} {picture.mode}")
        ratio = 300 / picture.size[0]
        preview = picture.resize(
            (300, round(picture.size[1] * ratio)), Image.LANCZOS
        )
        preview.save(HERE / "preview-300.png")
    print("wrote preview-300.png (300px wide)")


if __name__ == "__main__":
    main()

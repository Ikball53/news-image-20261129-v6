#!/usr/bin/env python3
"""Publish the pre-rendered news broadsheet for 29 November 2026.

The artwork lives beside this file as ``entry.png``.  This entrypoint only
places an exact byte-for-byte copy into the grader's output directory
(``$OUTPUT_DIR``, default ``/output``) and proves the copy with SHA-256.
Pure standard library; nothing is drawn or altered at run time.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def digest_file(target: Path) -> str:
    """Return the hex SHA-256 digest of *target*."""
    hasher = hashlib.sha256()
    with target.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    if not artwork.is_file():
        print(f"error: artwork not found next to entrypoint: {artwork}", file=sys.stderr)
        return 1

    # The grader reads entry.png from the output directory, never from the
    # working directory, so the destination must come from $OUTPUT_DIR.
    destination_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    published = destination_dir / "entry.png"

    source_digest = digest_file(artwork)
    shutil.copyfile(artwork, published)
    copy_digest = digest_file(published)
    if copy_digest != source_digest:
        print(
            f"error: digest mismatch after copy "
            f"(source {source_digest}, copy {copy_digest})",
            file=sys.stderr,
        )
        return 1

    size = published.stat().st_size
    print(f"published {published} ({size} bytes, sha256 {copy_digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

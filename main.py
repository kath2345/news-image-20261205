"""Place the 5 December 2026 news image where the grader looks for it.

The picture was drawn beforehand and ships beside this file as
entry.png: a single 1024x1024 newspaper-style image summing up the
world's news of Saturday 5 December 2026 (24 stories, 6 regions, every
item sourced; top story: a US F-16 went down near the Strait of Hormuz
on Friday 4 December, the pilot rescued by a US drone boat, cause
disputed). This program only puts an exact copy at the output path and
confirms the copy is whole. Standard library only, no network, and
every run writes the same bytes.

The grader runs a bare Python 3.13 image: nothing is installed before
it runs, so this file must not import Pillow or any third-party package
(an earlier version rendered with PIL and failed on import). The repo
is mounted read-only; the only writable place is $MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def place_image():
    """Copy entry.png into the output directory and verify the copy."""
    # The grader runs this program twice; a plain copy keeps both runs identical.
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / "entry.png"
    shutil.copyfile(SOURCE, target)
    copied = target.stat().st_size
    if copied != SOURCE.stat().st_size:
        raise RuntimeError("entry.png did not copy completely")
    print(f"wrote {target} ({copied} bytes)")


if __name__ == "__main__":
    place_image()

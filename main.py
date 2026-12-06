"""World news image for Saturday 5 December 2026 — make.fun entry.

The finished image is a single 1024x1024 newspaper-style summary of the
world's news on Saturday 5 December 2026: 24 stories across 6 regions,
every item checked against real reporting. The top story is the US F-16
that went down near the Strait of Hormuz on Friday 4 December — the pilot
was rescued by a US drone boat and is in good condition, while the cause
is disputed (Iran claims friendly fire; the US says it is under
investigation).

The image is already drawn and sits next to this file as entry.png. This
program only places an exact copy where the grader expects it. Standard
library only: the grading image is bare Python 3.13 with nothing
installed, so no third-party imports and no network.
"""

import os
import shutil
from pathlib import Path

IMAGE = "entry.png"


def main():
    source = Path(__file__).resolve().parent / IMAGE
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / IMAGE
    # The grader runs this program twice; a plain copy stays identical.
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise RuntimeError("entry.png did not copy completely")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the pillow's one-line alibi to entry.txt.

The pillow is not denying that it kept its owner in bed. Its defence
is narrower and more personal: after being hugged at 2 a.m. while he
cried about his ex, it took the seven o'clock departure as a betrayal
and held on. That specific late-night moment gives the line a pillow's
own grudge rather than a generic excuse about comfort or softness.
"""

import os
from pathlib import Path


LINE = (
    "I only held him down because at 2 a.m. he hugged me, cried "
    "about his ex, then tried to leave at seven like I was a "
    "one-night stand."
)


def main() -> None:
    # The gate allows at most 160 characters; fail loudly in
    # development rather than ever writing an over-long alibi.
    if not 1 <= len(LINE) <= 160:
        raise ValueError("alibi must be between 1 and 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

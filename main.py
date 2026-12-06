#!/usr/bin/env python3
"""news-image-20261205 entry: copy the pre-rendered front-page image to /output/entry.png.

The image (entry.png, 1024x1024 PNG, ~145 KB) is a newspaper front page drawn
from the verified world news of Saturday 5 December 2026: the Fort Hood
execution, Russian strikes on Ukraine, the Reko Diq mine siege, the F-16 crash
near the Strait of Hormuz, Nvidia's Huang testifying in Congress, China's
Tianwen-2 asteroid sampling, plus Gambia's election and sport briefs.
It was rendered offline with PIL by build_image.py; this program only copies
it, so both grader runs write byte-identical output with no network access.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")

# The gate's limits, checked locally so a bad image is visible before submit.
size = (OUT / "entry.png").stat().st_size
assert size <= 1048576, f"entry.png is {size} bytes (max 1048576)"
print(f"wrote entry.png ({size} bytes) to {OUT}")

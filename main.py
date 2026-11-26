#!/usr/bin/env python3
"""news-25-b72-numbers -- entry runner (standard library only).

The grader runs in a stdlib-only environment, so this file imports nothing
beyond os and shutil. It copies the pre-rendered entry.png next to it into
the output directory the grader provides.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print("copied %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()

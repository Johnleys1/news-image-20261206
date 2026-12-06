#!/usr/bin/env python3
"""Copy entry.png to the output directory.

Standard library only. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable; when that variable is missing
or empty, a folder named "output" next to this file is used instead,
so the program never crashes on a missing variable. All paths are
resolved from this file's own location, so it works from any working
directory.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    out_dir = out_dir.strip()
    if not out_dir:
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    src_size = os.path.getsize(source)
    size = os.path.getsize(target)
    if size != src_size or size == 0:
        print("error: copy failed (source %d bytes, copy %d bytes)"
              % (src_size, size), file=sys.stderr)
        return 1
    print("copied entry.png -> %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

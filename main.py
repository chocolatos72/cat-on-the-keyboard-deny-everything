#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — make.fun one-image entry.

The picture ships openly in this repository as cat-keyboard.jpg
(1024x1024 JPEG): a chubby orange tabby caught sitting on a keyboard,
one paw still planted on the keys, the other raised in denial,
gibberish glowing on the monitor behind it. Running this program
writes that picture to entry.png in MAKEFUN_OUTPUT_DIR (or /output).
Standard library only, no network, deterministic byte-identical output.
"""

import os
import shutil
import sys

PICTURE = "cat-keyboard.jpg"
ENTRY_NAME = "entry.png"


def output_path(here):
    """Where the entry picture goes, falling back beside this file."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = here
    return os.path.join(folder, ENTRY_NAME)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, PICTURE)
    if not os.path.isfile(source):
        sys.exit(f"missing shipped picture: {source}")
    target = output_path(here)
    # Stage beside the target, then rename: a half-finished copy can
    # never be mistaken for the finished entry picture.
    staging = target + ".part"
    shutil.copyfile(source, staging)
    os.replace(staging, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()

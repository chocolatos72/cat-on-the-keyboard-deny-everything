#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — make.fun one-image entry.

The picture is a generated image shipped openly in this repository as
cat-keyboard.jpg (1024x1024 JPEG): a chubby orange tabby caught sitting
on a keyboard, one paw still planted on the keys, the other raised in
denial, gibberish glowing on the monitor behind it. This program writes
that picture to /output/entry.png, honoring MAKEFUN_OUTPUT_DIR when it
is set. Pure Python standard library, no network, no randomness:
repeated runs produce a byte-identical output file.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "cat-keyboard.jpg")
    if not os.path.isfile(asset):
        raise SystemExit(f"missing shipped picture: {asset}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
    except OSError:
        target = os.path.join(here, "entry.png")
    # Write via a temp name, then rename, so a partial copy can never be
    # mistaken for the finished entry.
    staging = target + ".part"
    shutil.copyfile(asset, staging)
    os.replace(staging, target)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the robot-baker picture to the output directory.

The artwork (asset.jpg, generated with an image model during the build)
ships beside this file. This program simply copies its bytes to
entry.png in the output directory: deterministic, offline, and using
only the Python standard library. The gate accepts PNG or JPEG bytes
at that path, and the asset is a 1024x1024 JPEG under 1 MiB.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "asset.jpg")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(asset, "rb") as source:
        data = source.read()
    if not data.startswith(b"\xff\xd8") or len(data) > 1_048_576:
        raise ValueError("asset.jpg is not a JPEG within the 1 MiB gate")
    with open(destination, "wb") as target:
        target.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

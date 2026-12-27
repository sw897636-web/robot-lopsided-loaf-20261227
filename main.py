"""Copy the finished entry image to the make.fun output directory.

The artwork (entry.png, 1024x1024) ships beside this script: a tiny
flour-dusted kitchen robot on a stool, proudly holding up a hilariously
lopsided sourdough loaf. This program uses only the standard library.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = os.path.join(output_dir, "entry.png")
    if not os.path.isfile(source):
        print("missing entry image: " + source, file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    print("wrote " + destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())

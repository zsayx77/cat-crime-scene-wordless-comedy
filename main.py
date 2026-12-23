"""Cat Crime Scene: Wordless Comedy.

Writes the finished wordless illustration to /output/entry.png.
The artwork ships beside this file as entry.png (1024x1024 PNG,
under the 1 MiB gate); this program verifies the PNG signature
and dimensions from the file header, then copies it into place,
using the standard library alone so it runs under
`python3 -P -s` with nothing installed.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED = (1024, 1024)
MAX_BYTES = 1_048_576


def check_png(path):
    """Fail loudly if the shipped artwork is not the gated image."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED:
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_png(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print("wrote /output/entry.png", file=sys.stderr)


if __name__ == "__main__":
    main()

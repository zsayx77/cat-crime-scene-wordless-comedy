"""Cat Crime Scene: Wordless Comedy.

Writes the finished wordless illustration to /output/entry.png.
The artwork ships beside this file as entry.png (1024x1024 PNG);
this program only copies it into place, using the standard
library alone so it runs under `python3 -P -s` with nothing
installed.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()

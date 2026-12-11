"""Write the entry line to /output/entry.txt.

make.fun runs this once in a fresh sandbox: the whole entry is the one line
below, placed at /output/entry.txt as UTF-8 text. An optional first argument
names a different output directory, which is only used to test it locally.
"""

import os
import sys

ENTRY = "Your session has expired. It waited. You didn't. Log in again."


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

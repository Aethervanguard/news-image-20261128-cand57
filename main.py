# Entry program for news-image-20261128, Kompas-style edition (Python 3.13, stdlib only).
# The front page is pre-rendered and shipped as entry.png; this program copies
# it into the directory the grader names via MAKEFUN_OUTPUT_DIR. No network
# access, no randomness: repeated runs write the same bytes every time.
import os
import shutil
import sys


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

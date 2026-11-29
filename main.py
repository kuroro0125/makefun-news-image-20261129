"""Copy the front-page image to the output directory.

The image is rendered offline by draw29.py (Pillow) and shipped as
entry.png beside this file. This program only copies those bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), using the
standard library alone, so both runs write identical bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


MAX_BYTES = 1048576


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        digest.update(handle.read())
    return digest.hexdigest()


def main():
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(DST) != size or _sha256(DST) != _sha256(SRC):
        raise SystemExit("copied entry.png differs from the shipped image")
    return 0


if __name__ == "__main__":
    sys.exit(main())

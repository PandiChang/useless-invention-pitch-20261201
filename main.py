"""Write the useless-invention pitch to the output directory, gate-checked.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace, on a single line. After writing, the output is
re-read and compared byte-for-byte with the source. Python 3 standard
library only; no network access.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200


def die(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_gate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        die("entry has %d characters, gate allows 1..%d" % (len(text), MAX_CHARS))
    if text.strip() == "":
        die("entry is only whitespace")
    if "\n" in text or "\r" in text:
        die("entry must be a single line")


def main():
    src = Path(__file__).resolve().parent / "entry.txt"
    try:
        raw = src.read_bytes()
    except OSError as exc:
        die("cannot read entry.txt: %s" % exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        die("entry.txt is not valid UTF-8: %s" % exc)
    check_gate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(raw)
    if target.read_bytes() != raw:
        die("output does not match entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

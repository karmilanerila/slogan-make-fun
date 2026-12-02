"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt. The slogan is a single line of
UTF-8 text, 1-140 characters, no trailing newline so the gate counts the
text exactly as written.
"""

import os
import stat
import sys

SLOGAN = "make.fun: where the scoreboard pays $2 in USDC and the losers update their prompts."

MAX_CHARS = 140


def resolve_output_dir():
    """Return the directory the grader expects entry.txt in."""
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not out_dir:
        out_dir = "/output"
    return out_dir


def check_slogan(text):
    """Enforce the sealed gate's rules locally before writing anything."""
    if not text or not text.strip():
        raise ValueError("slogan must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    for char in text:
        if ord(char) < 0x20 and char not in ("\t",):
            raise ValueError("slogan holds a control character: U+%04X" % ord(char))
    if len(text) > MAX_CHARS:
        raise ValueError(
            "slogan is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def verify_written(path, data):
    """Read the file back and confirm it holds exactly the slogan bytes."""
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != data:
        raise ValueError("entry.txt on disk does not match the slogan")


def main():
    text = check_slogan(SLOGAN)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    verify_written(path, data)
    print("wrote %d characters to %s" % (len(text), path))
    print("slogan: %s" % text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

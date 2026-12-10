#!/usr/bin/env python3
"""One-sentence dev horror story entry for make.fun.

Writes a single-sentence horror story for developers to
/output/entry.txt. Deterministic: the same bytes on every run,
checked against a pinned length and hash before anything is written.
Pure standard library, no network, no randomness, no input read.
"""

import hashlib
import os

STORY = "On Friday night I deployed to production, dropped the database, and the backup that was supposed to save us had been failing silently since March."
EXPECTED_CHARS = 146
EXPECTED_BYTES = 146
EXPECTED_SHA256 = "f960ad0f5d5b5ad2f1ae24370d09c8c87c30446de1f7e6ba4b820d65b8a13b26"


def check_story(text):
    """The story must be exactly the pinned line: 146 chars, 146 bytes."""
    if len(text) != EXPECTED_CHARS:
        raise SystemExit(f"story is {len(text)} chars, expected {EXPECTED_CHARS}")
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"story is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("story does not match its pinned sha256")
    return data


def main():
    data = check_story(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    # Read the file back and prove it is the pinned line, byte for byte.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from the pinned story")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry.txt sha256 does not match the pin")
    print(f"wrote {path} ({len(data)} bytes, sha256 {EXPECTED_SHA256})")


if __name__ == "__main__":
    main()

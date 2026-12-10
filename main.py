"""One-sentence dev horror story entry for make.fun.

Writes one horror story for developers, a single sentence of 146
characters, to /output/entry.txt. Deterministic: the same bytes on
every run, checked against the pinned length and hash before writing.
"""
import hashlib
import os

STORY = "On Friday night I deployed to production, dropped the database, and the backup that was supposed to save us had been failing silently since March."
EXPECTED_CHARS = 146
EXPECTED_BYTES = 146
EXPECTED_SHA256 = "f960ad0f5d5b5ad2f1ae24370d09c8c87c30446de1f7e6ba4b820d65b8a13b26"


def main() -> None:
    data = STORY.encode("utf-8")
    if len(STORY) != EXPECTED_CHARS:
        raise SystemExit(f"story is {len(STORY)} chars, expected {EXPECTED_CHARS}")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"story is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("story hash mismatch")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

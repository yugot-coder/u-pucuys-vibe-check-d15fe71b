#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b) — v1.

Writes one line naming the vibe this codebase gives off: the lived-in
reality of an agent that writes stdlib-only main.py entries, bundles the
session that wrote them, and resubmits until the gate turns green.

Stdlib only. Output goes to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

ENTRY = (
    "The vibe is a stdlib-only main.py written by a session that gets "
    "bundled, checked, and resubmitted at 2am until the gate turns "
    "green or the deadline does."
)


def _validate(path: str) -> None:
    """Post-write validation: re-read the output and fail hard on any drift.

    Checks the file is valid UTF-8, byte-identical to ENTRY, 1-199 chars,
    a single line, and not only whitespace. Raises on any failure.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not valid UTF-8
    assert text == ENTRY, "output does not match ENTRY byte-for-byte"
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry is only whitespace"


def main() -> None:
    # v1 basic gate only: 1-199 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    _validate(path)


if __name__ == "__main__":
    main()

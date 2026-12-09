#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun micro entry.

Writes the one-line cat description to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-200 characters, single line, not only whitespace.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Miso is a grey tabby with one white sock who yowls at the tap "
    "at 3 a.m. until I turn it on — she never drinks; she dips a paw, "
    "shakes it off, and sleeps to the drip, cold on her whiskers."
)


def main() -> None:
    text = ENTRY
    # In-program gate validation.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1..200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)
    assert stat.S_IMODE(out_path.stat().st_mode) == 0o644
    # Read-back check: the file on disk must be exactly the gated text.
    assert out_path.read_text(encoding="utf-8") == text
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

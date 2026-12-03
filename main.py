#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI - make.fun entry.

Writes one original group chat name to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate allows 1-140 UTF-8 characters; the name is two words.
"""
import os
from pathlib import Path

NAME = "Appeal Denied"
# Chosen over 5 sparring candidates (see candidates.md): two words hold a
# whole scene — you appealed, the judge said no. Setup + verdict in one
# line, a second beat built in, and 13 bytes wins the exact-tie break.

# The gate allows 1-140 UTF-8 characters; the name is 13 bytes, which also
# wins the exact-tie break (fewer bytes) against longer names.
MAX_CHARS = 140


def main() -> None:
    if not NAME.strip():
        raise SystemExit("chat name must not be only white space")
    if not 1 <= len(NAME) <= MAX_CHARS:
        raise SystemExit(
            f"chat name is {len(NAME)} characters, outside the 1-{MAX_CHARS} limit"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the tie-break
    # favours fewer bytes on an exact tie.
    (out_dir / "entry.txt").write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()

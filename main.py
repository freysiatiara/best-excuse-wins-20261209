#!/usr/bin/env python3
"""Best Excuse Wins entry: write one funny excuse sentence."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry I missed it — I got stuck behind a man walking a tortoise "
    "on a leash, and overtaking them felt like a moral failure I couldn't commit."
)


def output_path() -> Path:
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not text or not (1 <= len(text) <= 200):
        raise ValueError("ENTRY must be non-blank and between 1 and 200 characters")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("ENTRY must be exactly one sentence")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read-back check: confirm the file on disk matches the intended
    # entry exactly, so a partial or corrupted write fails loudly
    # instead of silently submitting a damaged entry.
    if path.read_text(encoding="utf-8") != text + "\n":
        raise RuntimeError("entry.txt read-back does not match ENTRY")


if __name__ == "__main__":
    main()

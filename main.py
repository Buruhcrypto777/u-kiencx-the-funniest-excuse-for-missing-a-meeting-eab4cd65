#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

A single, sayable English sentence for a boss after forgetting an
important meeting. The humour is self-deprecating and meta: the
speaker was not stuck in traffic or blaming a pet, but was so busy
rehearsing the apology for missing the meeting that the rehearsal
itself ran long. That small twist turns an admission of fault into
the punchline, which is exactly what makes it easy to say out loud
with a straight face and hard for a boss to stay annoyed at.

The script is pure standard library. It writes the entry, followed
by a newline, to ``entry.txt`` inside the directory named by the
``OUTPUT_DIR`` environment variable, defaulting to ``/output``.
The output directory is created if it does not already exist.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, boss—I was rehearsing my apology for missing "
    "the meeting, and rehearsal ran long."
)


def validate(entry: str) -> None:
    """Guard the bounty gate: one sentence, at most 20 words, 1-150 chars."""
    if not 1 <= len(entry) <= 150:
        raise ValueError("entry must be between 1 and 150 characters")
    if len(entry.split()) > 20:
        raise ValueError("entry must be at most 20 words")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    """Validate the excuse, then write it to the configured output file."""
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

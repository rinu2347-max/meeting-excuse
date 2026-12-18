#!/usr/bin/env python3
"""Write the make.fun meeting-excuse entry to the output directory.

Bounty: The Funniest Excuse for Missing a Meeting
Slug: u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65

The deliverable is a single English sentence of at most 150 characters and
at most 20 words. This script embeds that exact sentence, validates it
strictly, and writes it (plus one trailing newline) to ``entry.txt`` inside
the output directory:

* ``$MAKEFUN_OUTPUT_DIR`` when that environment variable is set, otherwise
* ``/output``.

Validation fails hard (non-zero exit, message on stderr, nothing written)
when any rule is violated, so a bad edit can never silently produce an
invalid submission:

* exactly one sentence (one terminal ``.``, ``!`` or ``?`` at the end, and
  no other sentence-ending punctuation inside),
* at most 150 characters (counted on the sentence itself, newline excluded),
* at most 20 words (whitespace-separated tokens),
* exactly one line (no embedded newlines or carriage returns),
* valid UTF-8 with no BOM and no control characters.

Troubleshooting
---------------
``PermissionError`` writing to ``/output``
    The default output directory is not writable in your environment.
    Point ``MAKEFUN_OUTPUT_DIR`` at a writable folder, e.g.
    ``MAKEFUN_OUTPUT_DIR=./out python3 main.py``.

``entry is N characters`` / ``entry is N words``
    The embedded sentence was edited past the bounty limits (150 characters,
    20 words). Shorten it; the validator reports the exact counts.

``entry must be exactly one sentence``
    An extra ``.``, ``!`` or ``?`` slipped in (abbreviations such as
    "e.g." count). Remove it or reword so only the final full stop remains.

Output looks empty or truncated
    Check you are reading ``entry.txt`` from the directory named by
    ``MAKEFUN_OUTPUT_DIR`` (the script prints the path it wrote). The file
    is one line plus a trailing newline, UTF-8 encoded.

Exit codes: 0 on success, 1 on validation failure, 2 on write failure.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "Apologies, I missed the meeting because our pre-meeting to decide "
    "if the meeting needed a meeting became the meeting."
)

MAX_CHARACTERS = 150
MAX_WORDS = 20
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

# Troubleshooting -- ENTRY/entry.txt drift (meeting-excuse):
# validate() only inspects ENTRY; the committed entry.txt beside this
# file is never opened. That makes drift quiet rather than fatal: edit
# entry.txt on its own and the next run still emits the old ENTRY, edit
# ENTRY on its own and the repo keeps advertising the previous excuse
# (with README counts -- 117 characters, 19 words -- to match). The
# word budget makes half-edits extra risky, since "pre-meeting" counts
# as one token and the line sits just one word under the 20-word cap.
# Repair: make both copies identical, rerun into a scratch
# MAKEFUN_OUTPUT_DIR, and diff the generated entry.txt against the
# committed one before submitting; empty diff, no drift.


def validate(entry: str) -> list[str]:
    """Return a list of rule violations for *entry* (empty means valid)."""
    problems: list[str] = []

    if not entry:
        return ["entry is empty"]
    if entry != entry.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be exactly one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        problems.append("entry contains control characters")
    if entry.startswith("\ufeff"):
        problems.append("entry must not start with a UTF-8 BOM")

    # Exactly one sentence: one terminal punctuation mark, at the very end,
    # and no other sentence-ending punctuation anywhere inside.
    if entry[-1] not in ".!?":
        problems.append("entry must end with '.', '!' or '?'")
    inner_terminators = [ch for ch in entry[:-1] if ch in ".!?"]
    if inner_terminators:
        problems.append(
            "entry must be exactly one sentence "
            f"(found extra {inner_terminators!r} before the end)"
        )

    if len(entry) > MAX_CHARACTERS:
        problems.append(
            f"entry is {len(entry)} characters, limit is {MAX_CHARACTERS}"
        )

    words = entry.split()
    if len(words) > MAX_WORDS:
        problems.append(f"entry is {len(words)} words, limit is {MAX_WORDS}")

    # Must round-trip as clean UTF-8 (rejects lone surrogates etc.).
    try:
        entry.encode("utf-8").decode("utf-8")
    except UnicodeError as exc:  # pragma: no cover - defensive
        problems.append(f"entry is not valid UTF-8 text: {exc}")

    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    output_path = output_dir / OUTPUT_FILENAME
    payload = (ENTRY + "\n").encode("utf-8")

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(payload)
    except OSError as exc:
        print(f"error: cannot write {output_path}: {exc}", file=sys.stderr)
        print(
            "hint: set MAKEFUN_OUTPUT_DIR to a writable directory",
            file=sys.stderr,
        )
        return 2

    print(
        f"wrote {output_path} "
        f"({len(ENTRY)} characters, {len(ENTRY.split())} words)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

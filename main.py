#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``): the single sentence an outage status
page posts at 3 A.M. when production is down. The line is fixed,
so every run produces byte-identical output. Before writing, it
is checked against the competition gate: UTF-8 text of 1-140
characters, a single line, not only whitespace.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, revised from a first draft ("We're experiencing
# some issues at 3 a.m. and our team is working hard to fix
# everything as soon as possible. Thank you for your
# patience."). That draft was calm but said nothing — the exact
# failure this bounty warns against. Four changes fixed it.
# "Some issues" became the plain truth, "production is down",
# so a tired engineer and a nervous customer both know where
# they stand. The humor is outage-specific, not generic: the
# status page itself is "the only thing up", and the culprit is
# the "'harmless' deploy" — scare quotes every on-call engineer
# has earned at 3 a.m. "Working hard" became a concrete action,
# "we're rolling back", which is honest about what is being
# done without pretending anything is fixed yet. And "as soon
# as possible" became a commitment, "update in 15 minutes", so
# the reader can stop refreshing and go back to sleep. One
# breath, 131 characters, calm because it is specific.
TEXT = (
    "3 a.m. status: production is down, this page is the only "
    "thing up, we're rolling back the 'harmless' deploy — "
    "update in 15 minutes."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(TEXT)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != TEXT:
        print("gate: entry.txt on disk is not the text", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

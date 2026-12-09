#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes one git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only: the grader's sandbox ships no third-party
packages, so this program imports nothing beyond os and pathlib.
No network, no input files, no clock, no randomness: the line is a
constant, so every run produces byte-identical output.

Final line (V2): the production login loop is fixed for everyone
except the engineer who fixed it — "users can log in, I cannot
log off". The reversal is the punchline: the fix works, the fixer
is still on call. "Log off" does double duty: sign out, and knock
off for the weekend. Friday 5 PM is in the line itself.
"""

import os
from pathlib import Path

LINE = (
    "fix: production login loop at 5pm Friday \u2014 "
    "users can log in, I cannot log off"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    _ = in_dir  # accepted for the kit driver; the line needs no input
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Self-check the sealed gate: UTF-8, 1-100 chars, not whitespace,
    # exactly one line. Fail loudly instead of shipping a bad entry.
    data = target.read_bytes()
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, gate is 1-100"
    assert text.strip(), "entry is whitespace only"
    assert "\n" not in text, "entry must be exactly one line"


if __name__ == "__main__":
    main()

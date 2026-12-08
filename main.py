#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — the entry program.

One line: a bold prediction for crypto and AI in 2027. It commits to
a concrete outcome — a single AI agent running a $1 billion portfolio
with zero human sign-offs — and the twist is the one losing month: the
month a human overrode it to "be safe". Picked from 10 drafted candidates against
the judge brief (more striking, more specific, more plausible; concrete
outcomes beat safe consensus, vague optimism and slogan wordplay) and
revised once.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "By December 2027, a single AI agent will run a $1 billion portfolio "
    "with zero human sign-offs — and its only losing month will be the "
    "month a human overrode it to \"be safe\"."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())

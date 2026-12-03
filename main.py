#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The explanation is written for a grandma who has never heard of any of
this, in plain everyday language: one homely analogy (a village baking
contest), no jargon, and all four facts the task asks for -- people and
their clever robot helpers build little programs, they enter them for
prize money, everyone can see the scores out in the open, and the best
bake wins real money.
"""

import os
from pathlib import Path

# One explanation, 254 characters -- comfortably inside the 280 limit,
# leaving room for the judge to read it in one breath.
ENTRY = (
    "Grandma, make.fun is like a village baking contest, but the bakers "
    "bring clever robot helpers. Together they whip up little programs, "
    "enter them for prize money, and everyone can see the scores out in "
    "the open. Best bake wins the ribbon \u2014 and real money!"
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Refuse to write an entry that
    # would fail it, rather than shipping a dud.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError(
            f"entry is {len(ENTRY)} characters; the gate allows 1-280"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

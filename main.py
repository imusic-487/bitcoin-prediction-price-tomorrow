#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry program.

Writes a single short Bitcoin price forecast for the close of
December 6, 2026 (the day after entries close on December 5) to
/output/entry.txt.

The forecast is a fixed, deterministic text grounded in the market
as of December 3-4, 2026: Bitcoin crashed from a $59,760 open to an
intraday low of $50,855 on December 3 (about -12% in 24 hours) after
NSA/Cloudflare warnings about post-quantum cryptography stoked
security fears, the lowest level since August 2024, with daily RSI
near 20 and the next resistance at $55,768. The call is a partial
oversold snapback: a retracement of roughly a third of the
$8,905 crash range ($50,855 + ~$2,970 of retracement is ~$53,825, and
momentum toward the $55,768 resistance justifies rounding the call up
to $54,200), capped below that resistance while the quantum-security
fear is unresolved. A close back below the $50,855 low falsifies it.

Standard library only. No network, no randomness, no input files:
the same bytes are written on every run.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $54,200. The Dec 3 crash from $59,760 "
    "to a $50,855 low on post-quantum security fears left RSI at 20; an "
    "oversold snapback should retrace a third of the drop toward $55,768 "
    "resistance. Wrong if it closes below $50,855, which opens a fresh leg down."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

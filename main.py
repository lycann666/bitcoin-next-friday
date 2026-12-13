# SPDX-License-Identifier: MIT
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one exact Bitcoin USD price call for Friday 18 Dec 2026 with the
single reason behind it to $MAKEFUN_OUTPUT_DIR/entry.txt (or
output/entry.txt when the env var is unset). Deterministic: no network,
no randomness, no input files.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "Bitcoin, Friday Dec 18: $51,800. ETFs snapped six weeks of outflows "
    "with $571M in while futures stayed net short, so shorts cover to "
    "the realized price."
)

# Exactly one exact USD price figure like $51,800 (thousands separators,
# no decimals, no ranges). Flow figures such as $571M are not prices.
PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?![\d,MmBbKk])")
DATE_RE = re.compile(r"Friday Dec 18")


def validate(text: str) -> None:
    """Fail hard if the line breaks the gate or the task shape."""
    if not (1 <= len(text) <= 160):
        raise ValueError(f"gate: length {len(text)} outside 1..160")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: entry must be a single line")
    if not text.strip():
        raise ValueError("gate: entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable
    prices = PRICE_RE.findall(text)
    if len(prices) != 1:
        raise ValueError(f"task: expected exactly one exact USD price, got {prices}")
    value = int(prices[0][1:].replace(",", ""))
    if not (10_000 <= value <= 200_000):
        raise ValueError(f"task: price {prices[0]} outside sane BTC range")
    if not DATE_RE.search(text):
        raise ValueError("task: entry must name the date (Friday Dec 18)")
    # Judge criteria 2 and 4: no ranges, percentages, or two-way hedging.
    lowered = text.lower()
    for banned in ("%", " or $", "either", "could go", "up or down", "range"):
        if banned in lowered:
            raise ValueError(f"task: banned hedge/range marker {banned!r}")


def main() -> int:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")  # no trailing newline

    # Round-trip check: what is on disk must equal the validated line.
    on_disk = out_path.read_text(encoding="utf-8")
    if on_disk != ENTRY:
        raise ValueError("round-trip: file content differs from ENTRY")
    validate(on_disk)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

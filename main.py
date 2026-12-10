#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — one-sentence BTC/USD close call.

Writes a single sentence of at most 160 characters to /output/entry.txt:
an exact BTC/USD closing price for tomorrow (11 December 2026) plus the
one macro/on-chain catalyst behind it, with direction and conviction and
no hedging.

Research (10 Dec 2026, ~08:10 WIB): BTC ~$50,250, Dec 9 close ~$49,342,
reclaimed $50,000 after the weekend low near $41,000; US spot BTC ETFs
took in $632M over two days ($418M Tue Dec 9, biggest day since Oct 21;
Fidelity FBTC $298M), ending six weeks of $7.8B outflows.

Fully deterministic — no network, no input files, no third-party deps.
"""
import os
import sys

# --- Entry text, revised (second editing pass) ---------------------------
# 5-pass edit of the draft: cut soft "powered by" for "as"; active verb
# "ends" replaces passive "after"; added the $50,000 floor so direction
# reads at a glance without knowing spot. Dated price + single
# flows-figure catalyst, one sentence, no hedge.
ENTRY = (
    "Bitcoin closes Dec 11 at $51,650, holding above $50,000 as $632M "
    "of spot ETF inflows in two days ends six weeks of $7.8B outflows."
)

EXPECTED_LENGTH = 130
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def gate_check(entry: str) -> None:
    """Refuse to write anything that is not exactly the reviewed entry."""
    if not 1 <= len(entry) <= 160:
        sys.exit(f"entry length {len(entry)} outside 1-160")
    if len(entry) != EXPECTED_LENGTH:
        sys.exit(f"entry length {len(entry)} != {EXPECTED_LENGTH}")
    # One sentence: exactly one terminal period; the "." inside "$7.8B"
    # is a decimal, not a sentence break, so check for ". " instead.
    if not entry.endswith(".") or ". " in entry:
        sys.exit("entry must be exactly one sentence")
    if not entry.startswith("Bitcoin closes Dec 11 at $51,650"):
        sys.exit("entry does not start with the reviewed call")
    for hedge in ("maybe", "could", "might", "possibly", "or lower", "or higher"):
        if hedge in entry.lower():
            sys.exit(f"entry hedges: {hedge}")


def write_entry(path: str = OUTPUT_PATH) -> str:
    gate_check(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — v2 one-sentence close call.

Writes a single sentence of at most 160 characters to /output/entry.txt:
an exact BTC/USD closing price for tomorrow (13 December 2026) plus the
one on-chain catalyst behind it, direction clear, no hedging.

Research (12 Dec 2026, ~07:55 WIB): BTC $47,227 at 00:47 UTC, Dec 11 close
$46,802, under the $47,535 long-term-holder cost basis after the Fed's
Dec 9 hike to 4.00-4.25%. Spot ETF flows turned -$40.8M on Dec 10 after
+$809M over Dec 7-9, so the inflow thesis behind v1 is spent. The fresh
dated catalyst is on-chain: a ~6.3% mining difficulty cut due Dec 12 at
block 979,776 (145.09T toward ~136T), the sixth 5%+ cut of 2026, which
lifts hashprice from about $21.06 toward $22.48 per PH/s/day and relieves
the margin squeeze forcing miner selling into thin Sunday liquidity.

Fully deterministic — no network, no input files, no third-party deps.
"""
import os
import sys

# --- Entry text, revised (second editing pass) ---------------------------
# 5-pass edit of the draft: "eases miner selling" was vague, so the final
# verb names the mechanism — "cuts forced miner selling"; the block number
# stays because a scheduled on-chain event is the specific catalyst; the
# $47,535 reclaim makes direction readable without knowing spot; $48,240
# is +2.1% over the $47,227 print, a Sunday-sized move with conviction.
ENTRY = (
    "Bitcoin closes Dec 13 at $48,240, reclaiming the $47,535 "
    "long-term-holder cost basis, as the 6.3% difficulty cut at "
    "block 979,776 cuts forced miner selling."
)

EXPECTED_LENGTH = 156
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def gate_check(entry):
    """Refuse to write anything that is not exactly the reviewed entry."""
    if not 1 <= len(entry) <= 160:
        sys.exit("entry length %d outside 1-160" % len(entry))
    if len(entry) != EXPECTED_LENGTH:
        sys.exit("entry length %d != %d" % (len(entry), EXPECTED_LENGTH))
    if not entry.endswith(".") or ". " in entry:
        sys.exit("entry must be exactly one sentence")
    if not entry.startswith("Bitcoin closes Dec 13 at $48,240"):
        sys.exit("entry does not start with the reviewed call")
    for hedge in ("maybe", "could", "might", "possibly", "or lower", "or higher"):
        if hedge in entry.lower():
            sys.exit("entry hedges: %s" % hedge)


def write_entry(path=OUTPUT_PATH):
    gate_check(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


def main():
    write_entry()


if __name__ == "__main__":
    main()

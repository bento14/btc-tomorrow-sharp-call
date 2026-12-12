[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bento14/btc-tomorrow-sharp-call/rank.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bento14/btc-tomorrow-sharp-call/reward.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call (v2)

One sentence, one exact BTC/USD close call for tomorrow (13 December 2026)
and the catalyst behind it — entry for the
[make.fun bounty](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

`main.py` writes the entry to `/output/entry.txt`:

> Bitcoin closes Dec 13 at $48,240, reclaiming the $47,535 long-term-holder cost basis, as the 6.3% difficulty cut at block 979,776 cuts forced miner selling.

The call: long, $48,240 close on Dec 13, reclaiming the $47,535
long-term-holder cost basis from $47,227 spot (Dec 12, 00:47 UTC).
The catalyst: the ~6.3% mining difficulty cut due Dec 12 at block 979,776
(145.09T toward ~136T) lifts hashprice from about $21.06 toward $22.48
per PH/s/day, cutting forced miner selling into thin Sunday liquidity.
v1's ETF-inflow thesis is spent: flows turned -$40.8M on Dec 10 after
+$809M over Dec 7-9, and price sits under the cost basis after the Fed's
Dec 9 hike to 4.00-4.25%.

Deterministic, no network, no dependencies: `python3 main.py`.

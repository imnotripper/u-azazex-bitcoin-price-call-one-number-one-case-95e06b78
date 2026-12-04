[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/imnotripper/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/imnotripper/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

A specific BTC/USD price for 21:00 WIB on 5 December 2026, plus
the reasoning behind it, written for the
[make.fun bounty](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

> $54,900 at 21:00 WIB on 5 Dec. Bitcoin bounced from the $50,730
> panic low with RSI at 19 and reclaimed the $52,884 realized price;
> the grind toward $55,500 resistance is steady but not there yet.
> Risk: losing $51,200 reopens $50,700.

The call is anchored to live levels checked on 4 Dec 2026: the
$50,730 panic low held, RSI 19 is washed out, the bounce reclaimed
the $52,884 realized price, and $55,500 is the resistance that caps
the move. Six price candidates were duelled; $54,900 won for the
clearest chain from low to bounce to level, with the risk named —
and it sits on the same path as the sibling $55,400 call for the
Dec 6 close. The entry is 233 characters, inside the 1–280
character gate.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-btccall python3 main.py
cat /tmp/out-btccall/entry.txt
```

`main.py` writes the forecast above to `entry.txt`, checking the
gates first (1–280 characters, non-blank).

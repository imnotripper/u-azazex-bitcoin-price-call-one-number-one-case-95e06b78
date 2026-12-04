"""Bitcoin Price Call: One Number, One Case.

A specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December
2026, plus the reasoning behind it. The call is $54,900: Bitcoin
bounced from the $50,730 panic low with RSI at 19 and reclaimed
the $52,884 realized price, and the grind toward $55,500
resistance is steady but not there yet. The risk is named plainly:
losing $51,200 reopens $50,700.

Live levels at build time, 4 Dec 2026 ~10:45 WIB: BTC ~$52,578,
24h range $50,730-$59,565, down ~-11% on the day after the US
quantum-encryption warning wiped ~$200B off crypto and
liquidations topped $2.64B. The $50,730 low held twice; RSI 19 is
washed out; the bounce reclaimed the $52,884 realized price.
Resistance $55,500 (7-day midpoint $56,720 above it). Supports
$52,024 then $51,176. US nonfarm payrolls print 21:30 WIB today,
the one scheduled catalyst before the target hour. Target hour is
21:00 WIB 5 Dec, one day after payrolls, so the call prices a
post-payrolls grind, not the print itself.

Duel record -- six price candidates, judged on the house rubric in
order: (1) definite call, (2) concrete reasoning, (3) reasoning
leads to the number, (4) risk handling, (5) tight writing.

C1 $54,900 -- WINNER. Chain: held low $50,730 -> washed-out RSI
19 -> reclaimed realized price $52,884 -> grind toward $55,500
resistance, not there yet. Every level in the chain is real and
dated; the number sits just under resistance, so the call is
definite without needing a breakout. Risk names the exact level
($51,200) that kills it. Consistent with the sibling entry in the
bitcoin-prediction competition, which calls $55,400 for the Dec 6
close -- this earlier hour sits on the same path, one day sooner.

C2 $55,600 -- loses. Same direction, but it needs a clean break of
$55,500 a day early with no catalyst named between now and the
target hour; payrolls is a coin flip, not a breakout trigger. The
reasoning does not earn the number.

C3 $53,200 -- loses. A flat chop around the realized price. Least
definite call of the six: it dodges direction entirely, so it
fails rubric item 1 even though the reasoning is plausible.

C4 $51,800 -- loses. Calls for the $52,024 support to give way and
the low to be retested, but ignores the bounce, the held low, the
washed-out RSI and the realized-price reclaim. Reasoning fights
the tape instead of explaining it.

C5 $54,200 -- loses. Same direction as the winner with a weaker
anchor: "buyers step in on dips above $52,000" names no level in
its chain and no resistance to aim at, so the number looks picked,
not derived.

C6 $57,500 -- loses. Needs a full reversal in a day -- through
$55,500 and the $56,720 7-day midpoint -- on a story (quantum
warnings) that is about the future, not a change in Bitcoin's
code. No catalyst supports that speed; the reasoning overreaches
the number.

Winner bar: the entry must name one specific price, one target
hour, a level-anchored chain from the current tape to that price,
and the level that invalidates it, in 1-280 characters. C1 does
all four in 233 characters.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "$54,900 at 21:00 WIB on 5 Dec. Bitcoin bounced from the $50,730 "
    "panic low with RSI at 19 and reclaimed the $52,884 realized "
    "price; the grind toward $55,500 resistance is steady but not "
    "there yet. Risk: losing $51,200 reopens $50,700."
)

MAX_CHARS = 280
TARGET_HOUR = "21:00 WIB on 5 Dec"


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    prices = re.findall(r"\$[\d,]+", text)
    if not prices:
        raise SystemExit("entry text must name a specific USD price")
    if prices[0] != "$54,900":
        raise SystemExit(
            "the first price in the entry must be the called price, got %s"
            % prices[0]
        )
    if TARGET_HOUR not in text:
        raise SystemExit("entry text must name the target hour")
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())

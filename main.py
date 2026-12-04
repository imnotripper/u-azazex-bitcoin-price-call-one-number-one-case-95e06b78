"""Bitcoin Price Call: One Number, One Case.

A specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December
2026, plus the reasoning behind it. The call is $54,900: Bitcoin
bounced off the $50,730 panic low with RSI at 19 and reclaimed
the $52,884 realized price, and the grind toward $55,500
resistance is steady but not there yet. The risk is named plainly:
losing $51,200 reopens $50,700.

Duel record (6 price candidates, judged on definiteness, concrete
reasoning, reasoning leading to the number, risk handling, tight
writing): C1 $54,900 won. It is consistent with the sibling entry
in the bitcoin-prediction competition, which calls $55,400 for the
Dec 6 close -- this earlier hour sits on the same path, just under
resistance. C2 $55,600 needs a clean break of $55,500 a day early
with no catalyst named. C3 $53,200 is the least definite call, a
flat chop that dodges the direction. C4 $51,800 ignores the bounce,
the held low, the washed-out RSI and the realized-price reclaim.
C5 $54,200 is the same direction with a weaker anchor and no level
in its chain. C6 $57,500 needs a full reversal in a day, which no
catalyst supports. C1's chain names a low, a bounce, a level and a
risk in one tight paragraph.
"""

import os
import sys

ENTRY_TEXT = (
    "$54,900 at 21:00 WIB on 5 Dec. Bitcoin bounced from the $50,730 "
    "panic low with RSI at 19 and reclaimed the $52,884 realized "
    "price; the grind toward $55,500 resistance is steady but not "
    "there yet. Risk: losing $51,200 reopens $50,700."
)

MAX_CHARS = 280


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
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

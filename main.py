"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt (gate: 1-240 chars of UTF-8 text).

Market context (checked 2026-12-06 ~04:30 CST, CoinGecko):
- BTC $43,327, down 9.45% in 24h.
- Past 7 days: high $61,243, low $41,334 - a ~30% flush from ~$59,000
  to ~$41,300 in one week.
- Target: Binance BTC/USDT daily close for 2026-12-07 (the daily candle
  closing at 00:00 UTC on 2026-12-08).

Three candidates, compared on the judge's five criteria in order
(format -> deliberate price -> specific reasoning -> price/reasoning
coupling -> clean and short):
- A) $44,227 - the $41,334 weekly low holds on its retest and the 7%
  dead-cat bounce off it reclaims $44,000. CHOSEN: the price is derived
  straight from the mechanism ($41,334 x 1.07 = $44,227), the reasoning
  names two verifiable levels (the tested low, the reclaimed round
  level), and a bounce is the highest-probability daily outcome after
  a 30% capitulation flush to a tested low.
- B) $40,507 - the $41,334 low breaks on its third test, a 2% follow-
  through day below the weekly low. Anchored and coupled too, but it
  needs a third straight panic day after a -9.45% day; the bounce call
  has the better base rate and the more checkable mechanism.
- C) $43,401 - sellers exhaust after the 9.45% drop, buyers hold
  $41,334, and the close settles at the midpoint of the low and a 10%
  bounce high of $45,467. The midpoint is the most arbitrary of the
  three derivations and the 10% bounce high is assumed, not tested -
  weakest on criteria 2 and 4.
"""

import os
import re

ENTRY = (
    "$44,227 \u2014 the $41,334 weekly low holds on its retest and the 7% "
    "dead-cat bounce off the 30% weekly flush reclaims $44,000, the round "
    "level lost in the sell-off, into the December 7 close."
)

# The call itself is the first price; the other figures are the reasoning's
# anchors (the tested weekly low, the reclaimed round level). Guard: the
# entry must open with exactly one call price and must not present a range
# or a second call.
PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?:\.\d+)?")


def main():
    # Competition gate: /output/entry.txt must be 1-240 chars of UTF-8 text,
    # exactly one price and one sentence of reasoning.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.startswith("$44,227"), "entry must open with the single call price"
    assert len(PRICE_RE.findall(ENTRY.split("\u2014", 1)[0])) == 1, (
        "call must be a single exact price, not a range"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()

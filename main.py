#!/usr/bin/env python3
"""ETH Tomorrow forecast entry.

Writes one short ETH forecast for the next day to /output/entry.txt.

Single clear view: ETH bounces to $1,420 tomorrow. Grounded in Dec 5
market facts: ETH near $1,310 after a ~15% crash day, a record $3.76B of
positions liquidated on Dec 4, and a flush to $1,243, the lowest since
January 2023. The mechanism is liquidation-cascade exhaustion: forced
selling is spent, open interest is reset, and the shorts who chased the
breakdown become the fuel for the rebound as dip buyers defend the $1,300
round number. Invalidation is a daily close below $1,243, today's low.

Deterministic, stdlib only, no network at runtime.
"""

import os

ENTRY = (
    "Call: ETH bounces to $1,420 tomorrow, from about $1,310 now. "
    "Thesis: today's 15% crash was a liquidation cascade, a record $3.76B "
    "wiped out on Dec 4, flushing ETH to $1,243, its lowest "
    "since January 2023. That forced selling is now spent: open interest "
    "is reset, and the shorts who chased the breakdown are the fuel for "
    "the rebound, forced to buy back as dip buyers defend the $1,300 "
    "round number. The path of least resistance is a relief rally toward "
    "$1,420, near the Dec 4 close. "
    "Wrong if: ETH closes the day below $1,243, today's low, which would "
    "show fresh selling rather than exhaustion."
)


def main() -> None:
    """Write the forecast to /output/entry.txt, enforcing the kit gate."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 600:
        raise SystemExit(
            "entry must be 1-600 characters, got %d" % len(text)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one exact Bitcoin price call plus one sentence of reasoning, to /output/entry.txt.

The call is "Bitcoin $43,780 on 7 December": Bitcoin closes 7 December 2026
at $43,780 on Binance BTC/USDT, with spot buying reclaiming the $43,600
supply shelf as the weekend's thin-book selling is absorbed into Monday's
session. 178 characters, inside the competition gate of 1-240 characters,
plain UTF-8 text, no trailing newline. Python 3, standard library only, no
network.
"""

import os

ENTRY = """Bitcoin closes 7 December 2026 at $43,780 on Binance BTC/USDT. Spot buying reclaims the $43,600 supply shelf as the weekend's thin-book selling is absorbed into Monday's session."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

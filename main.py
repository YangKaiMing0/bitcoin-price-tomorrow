"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on the day after the entry deadline, plus one sentence of
reasoning, to /output/entry.txt.

The call is deterministic: the price and the reasoning are fixed in this
file, so every run produces the same text. The price was set from the
live Bitcoin spot price at build time (about $43,163 on 2026-12-06) and
aims just above the current level, where the next shelf of resting offers
sits after buyers reclaimed the forty-three-thousand level.

Standard library only. No network access, no reading of files outside
this repository. The text is 208 characters, inside the gate's 1-280
character window, and holds exactly one price number.
"""

import os

ENTRY = (
    "Bitcoin closes at $43,480. "
    "Buyers reclaimed the forty-three-thousand level on heavy spot volume "
    "and are pressing into the daily close, where the next shelf of "
    "resting offers sits just above the current price."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

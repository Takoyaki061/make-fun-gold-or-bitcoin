#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

The program writes one line of plain text to /output/entry.txt: a pick
between gold and Bitcoin as the better store of value a year from today,
with the reasoning behind it. Stdlib only, no network, deterministic:
the same line on every run.
"""

import os

# Final line (v2, critique-picked): gold on record central-bank demand
# plus falling real yields, with the volatility contrast to Bitcoin and
# the no-yield trade-off faced head-on. 135 chars. Picked over 6 other
# candidates: DeepSeek's 3 gold lines dodged the gold-vs-Bitcoin pick
# (they compared gold to stocks/cash/bonds, failing criterion 1); the
# two longer drafts broke the 140-char gate; the Bitcoin supply-cap line
# was the runner-up but leans on the best-known Bitcoin fact, while this
# line carries two concrete drivers plus a volatility fact.
LINE = (
    "Gold: central banks bought ~1,000t a year as real yields fall, "
    "and it never halved in a year - the price is no yield and a quiet rally."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

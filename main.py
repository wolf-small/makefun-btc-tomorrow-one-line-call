#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call -- make.fun entry.

Writes a single researched BTC/USD closing-price call for 2026-12-11
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Python standard library only. No network access, no input files:
the call is a fixed researched sentence baked into this file.

Research (2026-12-10, ~01:30 UTC):
- BTC ~$50,200, +5-6% in 24h, reclaimed $50,000 after the Fed's
  25bp hike on Dec 9; 24h range $46,800-$51,100 (Coinbase/CoinGecko).
- US spot BTC ETFs took in $632M net over Dec 7-8 ($214M Mon + $418M
  Tue, biggest day since Oct 21), ending six weeks of $7.8B outflows;
  Fidelity FBTC led with ~$639M over the two days (SoSoValue via
  The Block / Cointelegraph, Dec 9).
- Named resistance just above: $50,680 (post-hike high area).
- The call: $51,400, just above the $51,100 24h high -- a continuation
  of the ETF-driven reclaim, not a wild leap.
"""

import os

CALL = (
    "BTC closes $51,400 tomorrow as the $632M two-day ETF inflow "
    "streak powers it through the $50,680 resistance."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1-160 characters, a single sentence, not only whitespace.
    sentence = CALL.strip()
    assert sentence and len(sentence) <= 160, "call fails the 160-char gate"
    assert sentence.count("\n") == 0, "call must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

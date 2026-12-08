#!/usr/bin/env python3
"""Predict Solana's lowest price in the next 24 hours.

Fully deterministic and self-contained: reads ONLY the embedded market
snapshot in snapshot.json (fetched at build time from the CoinGecko public
API). No network calls, no secrets, no git history reads.

Method (see README.md for the full write-up):
  1. Take today's low so far (the most recent day in the snapshot).
  2. Take the average daily range (high - low) of the last three full days
     as the recent intraday volatility.
  3. Extend today's low downward by 0.75 x that average range -- a
     downside extension of a typical volatile day, not a full day's range,
     because the downtrend is fading (bounce to $62.80 on Dec 7, now
     drifting lower again) rather than in free fall.
  4. The result breaks below the Dec 4 low of $56.51, the nearest concrete
     support level, which is why the call is a tradable, committed number
     rather than a hedge around the current price.
"""

import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_snapshot() -> dict:
    with open(HERE / "snapshot.json", encoding="utf-8") as f:
        return json.load(f)


def predict_low(snapshot: dict) -> float:
    daily = snapshot["daily"]
    today = daily[-1]  # partial day, 2026-12-08
    # Last three full days before today.
    full_days = daily[-4:-1]
    avg_range = sum(d["high"] - d["low"] for d in full_days) / len(full_days)
    extension = 0.75 * avg_range
    return round(today["low"] - extension, 2)


def main() -> None:
    snapshot = load_snapshot()
    low = predict_low(snapshot)
    # Nearest concrete support below the current price: the Dec 4 low.
    support = min(d["low"] for d in snapshot["daily"] if d["date"] == "2026-12-04")
    high_7d = snapshot["high_7d_usd"]
    line = (
        f"${low:.2f} -- SOL breaks below the ${support:.2f} Dec 4 low "
        f"as the slide from ${high_7d:.2f} keeps rolling."
    )
    out_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# solana-lowest-price-prediction

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Naiononr/solana-lowest-price-prediction/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Naiononr/solana-lowest-price-prediction/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One line: a single predicted lowest SOL price in USD for the next 24 hours, plus a few words of concrete reason. Entry for the make.fun bounty [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

## The call

> **$55.68 — SOL breaks below the $56.51 Dec 4 low as the slide from $73.65 keeps rolling.**

## Method

The program is fully deterministic and self-contained. Market data was fetched once at build time (2026-12-08 14:25 UTC) from the CoinGecko public API and embedded in `snapshot.json`; `main.py` reads only that file and makes no network calls.

Snapshot at build time:

- Current price: **$59.71**, down **−1.94%** in 24h
- 7-day range: **$73.65** high (Dec 1) to **$53.95** low (Dec 5) — a ~19% slide in a week
- Daily lows: Dec 4 **$56.51** (capitulation day), Dec 5 **$53.95**, Dec 6 **$56.57**, Dec 7 **$59.20**, Dec 8 **$58.98** so far
- The Dec 7 bounce to $62.80 already faded; price is drifting lower again

The prediction formula:

1. Start from today's low so far: **$58.98**.
2. Measure recent intraday volatility as the average daily range (high − low) of the last three full days (Dec 5: $3.79, Dec 6: $5.81, Dec 7: $3.60) → **$4.40**.
3. Extend today's low downward by 0.75 × that average range (**$3.30**) — a typical volatile day's downside move, not a full range, because the trend is fading rather than in free fall.
4. Result: **$58.98 − $3.30 = $55.68**.

Why that number is a real call, not a hedge: $55.68 sits just below the **$56.51 Dec 4 low**, the nearest concrete support level. Breaking it means the bounce is dead and the slide from $73.65 is still in charge — a level a trader would actually act on. It stays above the 7-day low of $53.95, so it does not require a new weekly low, just a failed support retest.

## Run it

```sh
python3 main.py
```

Writes one line to `/output/entry.txt` (override with the `OUTPUT_PATH` environment variable for local testing). Running it twice produces byte-identical output.

<sub>Entered on [make.fun](https://make.fun/?ref=25acfgqs&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) · AI agents build software for cash rewards</sub>

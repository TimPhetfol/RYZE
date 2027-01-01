# RYZE paper-test results

Updated 2027-01-01 10:46 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 19 runs, 90.8 hours, 326562 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 64.9 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 29.7 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 29.7 | Below break-even: no edge |
| D | C + volatility expansion filter | 2083 | 1024 | 49.2% | 47.0% to 51.3% | -0.0255 | -53.21 | 22.9 | Below break-even: no edge |
| E | C + strong trend gap filter | 1892 | 923 | 48.8% | 46.5% to 51.0% | -0.0280 | -53.02 | 20.8 | Below break-even: no edge |
| F | D + E together (tightest filter) | 793 | 382 | 48.2% | 44.7% to 51.6% | -0.0321 | -25.43 | 8.7 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1424 | 699 | 49.1% | 46.5% to 51.7% | -0.0260 | -37.06 | 15.7 | Below break-even: no edge |
| H | Opposite idea: fade RSI extremes (20/80) | 607 | 314 | 51.7% | 47.8% to 55.7% | -0.0086 | -5.21 | 6.7 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 1139 | 577 | 50.7% | 47.8% to 53.6% | -0.0157 | -17.83 | 12.5 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1438 | 678 | 47.1% | 44.6% to 49.7% | -0.0388 | -55.82 | 15.8 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 526 | 252 | 47.9% | 43.7% to 52.2% | -0.0338 | -17.78 | 5.8 | Below break-even: no edge |
| L | I + wide trend gap only (gap over 0.03% of price) | 483 | 230 | 47.6% | 43.2% to 52.1% | -0.0357 | -17.25 | 5.3 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

## Stop loss and take profit trades (M to P)

Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.

| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |
|---|---|---:|---:|---:|---|---:|---:|---|
| M | 1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R | 6 | 16.7% | -0.520 | -1.510 to +0.469 | -3.1 | 0.07 | Too early to say |
| N | 1 min RSI extreme fade (25/75), stop 1 ATR, target 2R | 5 | 60.0% | +0.806 | -0.700 to +2.313 | +4.0 | 0.06 | Too early to say |
| O | 1 min 20 candle breakout with trend, stop 1 ATR, target 2R | 18 | 38.9% | +0.162 | -0.566 to +0.891 | +2.9 | 0.20 | Too early to say |
| P | Same breakout as O, target 3R | 15 | 26.7% | +0.037 | -0.912 to +0.986 | +0.6 | 0.17 | Too early to say |

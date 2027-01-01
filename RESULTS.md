# RYZE paper-test results

Updated 2027-01-01 05:05 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 18 runs, 85.2 hours, 306177 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 69.2 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 31.7 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 31.7 | Below break-even: no edge |
| D | C + volatility expansion filter | 1962 | 976 | 49.7% | 47.5% to 52.0% | -0.0217 | -42.54 | 23.0 | Below break-even: no edge |
| E | C + strong trend gap filter | 1797 | 885 | 49.2% | 46.9% to 51.6% | -0.0250 | -44.85 | 21.1 | Below break-even: no edge |
| F | D + E together (tightest filter) | 750 | 365 | 48.7% | 45.1% to 52.2% | -0.0288 | -21.60 | 8.8 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1317 | 660 | 50.1% | 47.4% to 52.8% | -0.0192 | -25.35 | 15.5 | Below break-even: no edge |
| H | Opposite idea: fade RSI extremes (20/80) | 576 | 304 | 52.8% | 48.7% to 56.8% | -0.0017 | -0.96 | 6.8 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 1035 | 534 | 51.6% | 48.5% to 54.6% | -0.0095 | -9.81 | 12.2 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1288 | 608 | 47.2% | 44.5% to 49.9% | -0.0384 | -49.52 | 15.1 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 451 | 220 | 48.8% | 44.2% to 53.4% | -0.0280 | -12.65 | 5.3 | Inconclusive: still within chance |
| L | I + wide trend gap only (gap over 0.03% of price) | 437 | 210 | 48.1% | 43.4% to 52.7% | -0.0328 | -14.35 | 5.1 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

## Stop loss and take profit trades (M to P)

Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.

| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |
|---|---|---:|---:|---:|---|---:|---:|---|
| M | 1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R | 0 | | | | | | No data yet |
| N | 1 min RSI extreme fade (25/75), stop 1 ATR, target 2R | 0 | | | | | | No data yet |
| O | 1 min 20 candle breakout with trend, stop 1 ATR, target 2R | 0 | | | | | | No data yet |
| P | Same breakout as O, target 3R | 0 | | | | | | No data yet |

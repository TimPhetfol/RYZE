# RYZE paper-test results

Updated 2027-01-01 16:26 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 20 runs, 96.5 hours, 346947 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 61.1 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 28.0 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 28.0 | Below break-even: no edge |
| D (closed) | C + volatility expansion filter | 2221 | 1088 | 49.0% | 46.9% to 51.1% | -0.0267 | -59.27 | 23.0 | Below break-even: no edge |
| E | C + strong trend gap filter | 2012 | 986 | 49.0% | 46.8% to 51.2% | -0.0266 | -53.44 | 20.8 | Below break-even: no edge |
| F | D + E together (tightest filter) | 856 | 412 | 48.1% | 44.8% to 51.5% | -0.0323 | -27.68 | 8.9 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1537 | 756 | 49.2% | 46.7% to 51.7% | -0.0254 | -38.99 | 15.9 | Below break-even: no edge |
| H | Opposite idea: fade RSI extremes (20/80) | 649 | 336 | 51.8% | 47.9% to 55.6% | -0.0083 | -5.39 | 6.7 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 1223 | 619 | 50.6% | 47.8% to 53.4% | -0.0160 | -19.51 | 12.7 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1577 | 748 | 47.4% | 45.0% to 49.9% | -0.0369 | -58.27 | 16.3 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 569 | 277 | 48.7% | 44.6% to 52.8% | -0.0287 | -16.33 | 5.9 | Below break-even: no edge |
| L | I + wide trend gap only (gap over 0.03% of price) | 527 | 253 | 48.0% | 43.8% to 52.3% | -0.0331 | -17.47 | 5.5 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

## Stop loss and take profit trades (M to P)

Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.

| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |
|---|---|---:|---:|---:|---|---:|---:|---|
| M | 1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R | 9 | 22.2% | -0.348 | -1.228 to +0.533 | -3.1 | 0.09 | Too early to say |
| N | 1 min RSI extreme fade (25/75), stop 1 ATR, target 2R | 7 | 57.1% | +0.722 | -0.512 to +1.956 | +5.1 | 0.07 | Too early to say |
| O | 1 min 20 candle breakout with trend, stop 1 ATR, target 2R | 35 | 40.0% | +0.195 | -0.320 to +0.709 | +6.8 | 0.36 | Too early to say |
| P | Same breakout as O, target 3R | 30 | 26.7% | +0.037 | -0.623 to +0.696 | +1.1 | 0.31 | Too early to say |

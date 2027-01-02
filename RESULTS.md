# RYZE paper-test results

Updated 2027-01-02 01:24 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 21 runs, 102.2 hours, 367332 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 57.7 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 26.4 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 26.4 | Below break-even: no edge |
| D (closed) | C + volatility expansion filter | 2221 | 1088 | 49.0% | 46.9% to 51.1% | -0.0267 | -59.27 | 21.7 | Below break-even: no edge |
| E | C + strong trend gap filter | 2113 | 1037 | 49.1% | 46.9% to 51.2% | -0.0261 | -55.13 | 20.7 | Below break-even: no edge |
| F | D + E together (tightest filter) | 909 | 438 | 48.2% | 45.0% to 51.4% | -0.0320 | -29.07 | 8.9 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1627 | 802 | 49.3% | 46.9% to 51.7% | -0.0247 | -40.13 | 15.9 | Below break-even: no edge |
| H | Opposite idea: fade RSI extremes (20/80) | 698 | 364 | 52.1% | 48.4% to 55.8% | -0.0058 | -4.06 | 6.8 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 1317 | 666 | 50.6% | 47.9% to 53.3% | -0.0162 | -21.39 | 12.9 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1729 | 821 | 47.5% | 45.1% to 49.8% | -0.0366 | -63.29 | 16.9 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 613 | 300 | 48.9% | 45.0% to 52.9% | -0.0270 | -16.55 | 6.0 | Below break-even: no edge |
| L | I + wide trend gap only (gap over 0.03% of price) | 573 | 275 | 48.0% | 43.9% to 52.1% | -0.0332 | -19.05 | 5.6 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

## Stop loss and take profit trades (M to P)

Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.

| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |
|---|---|---:|---:|---:|---|---:|---:|---|
| M | 1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R | 16 | 37.5% | +0.117 | -0.633 to +0.867 | +1.9 | 0.16 | Too early to say |
| N | 1 min RSI extreme fade (25/75), stop 1 ATR, target 2R | 10 | 50.0% | +0.512 | -0.501 to +1.524 | +5.1 | 0.10 | Too early to say |
| O | 1 min 20 candle breakout with trend, stop 1 ATR, target 2R | 48 | 37.5% | +0.113 | -0.319 to +0.544 | +5.4 | 0.47 | Too early to say |
| P | Same breakout as O, target 3R | 41 | 22.0% | -0.157 | -0.683 to +0.370 | -6.4 | 0.40 | Too early to say |

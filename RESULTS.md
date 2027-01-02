# RYZE paper-test results

Updated 2027-01-02 11:31 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 22 runs, 107.8 hours, 387717 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 54.7 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 25.1 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 25.1 | Below break-even: no edge |
| D (closed) | C + volatility expansion filter | 2221 | 1088 | 49.0% | 46.9% to 51.1% | -0.0267 | -59.27 | 20.6 | Below break-even: no edge |
| E (closed) | C + strong trend gap filter | 2229 | 1093 | 49.0% | 47.0% to 51.1% | -0.0264 | -58.77 | 20.7 | Below break-even: no edge |
| F | D + E together (tightest filter) | 972 | 470 | 48.4% | 45.2% to 51.5% | -0.0309 | -30.00 | 9.0 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1733 | 852 | 49.2% | 46.8% to 51.5% | -0.0255 | -44.23 | 16.1 | Below break-even: no edge |
| H | Opposite idea: fade RSI extremes (20/80) | 747 | 382 | 51.1% | 47.6% to 54.7% | -0.0125 | -9.33 | 6.9 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 1398 | 701 | 50.1% | 47.5% to 52.8% | -0.0191 | -26.64 | 13.0 | Below break-even: no edge |
| J | I's logic, a bit faster (EMA 20/60/200) | 1855 | 885 | 47.7% | 45.4% to 50.0% | -0.0351 | -65.15 | 17.2 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 662 | 319 | 48.2% | 44.4% to 52.0% | -0.0320 | -21.16 | 6.1 | Below break-even: no edge |
| L | I + wide trend gap only (gap over 0.03% of price) | 606 | 288 | 47.5% | 43.6% to 51.5% | -0.0363 | -22.02 | 5.6 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

## Stop loss and take profit trades (M to P)

Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.

| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |
|---|---|---:|---:|---:|---|---:|---:|---|
| M | 1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R | 26 | 30.8% | -0.090 | -0.647 to +0.467 | -2.3 | 0.24 | Too early to say |
| N | 1 min RSI extreme fade (25/75), stop 1 ATR, target 2R | 12 | 50.0% | +0.514 | -0.411 to +1.438 | +6.2 | 0.11 | Too early to say |
| O | 1 min 20 candle breakout with trend, stop 1 ATR, target 2R | 59 | 33.9% | +0.001 | -0.379 to +0.381 | +0.1 | 0.55 | Too early to say |
| P | Same breakout as O, target 3R | 52 | 21.2% | -0.189 | -0.649 to +0.271 | -9.8 | 0.48 | Too early to say |

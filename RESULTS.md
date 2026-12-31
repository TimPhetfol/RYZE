# RYZE paper-test results

Updated 2026-12-31 19:58 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 17 runs, 79.5 hours, 285793 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 74.2 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 34.0 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 34.0 | Below break-even: no edge |
| D | C + volatility expansion filter | 1828 | 911 | 49.8% | 47.5% to 52.1% | -0.0211 | -38.54 | 23.0 | Below break-even: no edge |
| E | C + strong trend gap filter | 1688 | 835 | 49.5% | 47.1% to 51.9% | -0.0235 | -39.70 | 21.2 | Below break-even: no edge |
| F | D + E together (tightest filter) | 702 | 341 | 48.6% | 44.9% to 52.3% | -0.0294 | -20.64 | 8.8 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1209 | 613 | 50.7% | 47.9% to 53.5% | -0.0154 | -18.57 | 15.2 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 535 | 283 | 52.9% | 48.7% to 57.1% | -0.0009 | -0.47 | 6.7 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 950 | 494 | 52.0% | 48.8% to 55.2% | -0.0068 | -6.46 | 11.9 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1161 | 554 | 47.7% | 44.9% to 50.6% | -0.0351 | -40.71 | 14.6 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 404 | 198 | 49.0% | 44.2% to 53.9% | -0.0265 | -10.72 | 5.1 | Inconclusive: still within chance |
| L | I + wide trend gap only (gap over 0.03% of price) | 389 | 186 | 47.8% | 42.9% to 52.8% | -0.0344 | -13.39 | 4.9 | Below break-even: no edge |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

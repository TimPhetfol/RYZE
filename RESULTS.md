# RYZE paper-test results

Updated 2026-12-30 11:39 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 13 runs, 56.8 hours, 204258 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 103.7 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 47.5 | Below break-even: no edge |
| C | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 47.5 | Below break-even: no edge |
| D | C + volatility expansion filter | 1309 | 652 | 49.8% | 47.1% to 52.5% | -0.0213 | -27.83 | 23.0 | Below break-even: no edge |
| E | C + strong trend gap filter | 1216 | 602 | 49.5% | 46.7% to 52.3% | -0.0233 | -28.28 | 21.4 | Below break-even: no edge |
| F | D + E together (tightest filter) | 466 | 227 | 48.7% | 44.2% to 53.2% | -0.0285 | -13.28 | 8.2 | Inconclusive: still within chance |
| G | C + last 3 ticks confirm direction | 812 | 411 | 50.6% | 47.2% to 54.0% | -0.0159 | -12.94 | 14.3 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 368 | 198 | 53.8% | 48.7% to 58.8% | +0.0051 | +1.88 | 6.5 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 647 | 344 | 53.2% | 49.3% to 57.0% | +0.0009 | +0.59 | 11.4 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 643 | 308 | 47.9% | 44.1% to 51.8% | -0.0339 | -21.77 | 11.3 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 234 | 120 | 51.3% | 44.9% to 57.6% | -0.0115 | -2.70 | 4.1 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 221 | 107 | 48.4% | 41.9% to 55.0% | -0.0305 | -6.73 | 3.9 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

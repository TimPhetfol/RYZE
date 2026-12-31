# RYZE paper-test results

Updated 2026-12-31 05:09 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 15 runs, 68.2 hours, 245026 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 86.5 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 39.6 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 39.6 | Below break-even: no edge |
| D | C + volatility expansion filter | 1574 | 779 | 49.5% | 47.0% to 52.0% | -0.0234 | -36.76 | 23.1 | Below break-even: no edge |
| E | C + strong trend gap filter | 1445 | 707 | 48.9% | 46.4% to 51.5% | -0.0271 | -39.13 | 21.2 | Below break-even: no edge |
| F | D + E together (tightest filter) | 581 | 277 | 47.7% | 43.6% to 51.7% | -0.0353 | -20.53 | 8.5 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1011 | 508 | 50.2% | 47.2% to 53.3% | -0.0184 | -18.57 | 14.8 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 454 | 245 | 54.0% | 49.4% to 58.5% | +0.0062 | +2.80 | 6.7 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 799 | 423 | 52.9% | 49.5% to 56.4% | -0.0006 | -0.47 | 11.7 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 903 | 432 | 47.8% | 44.6% to 51.1% | -0.0343 | -30.93 | 13.2 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 324 | 160 | 49.4% | 44.0% to 54.8% | -0.0241 | -7.80 | 4.8 | Inconclusive: still within chance |
| L | I + wide trend gap only (gap over 0.03% of price) | 305 | 147 | 48.2% | 42.6% to 53.8% | -0.0319 | -9.73 | 4.5 | Inconclusive: still within chance |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

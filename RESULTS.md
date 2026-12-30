# RYZE paper-test results

Updated 2026-12-30 05:05 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 12 runs, 51.2 hours, 183875 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 5292 | 2621 | 49.5% | 48.2% to 50.9% | -0.0231 | -122.34 | 103.4 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 2421 | 1226 | 50.6% | 48.6% to 52.6% | -0.0158 | -38.19 | 47.3 | Below break-even: no edge |
| C | B + RSI filter (current v05b rules) | 2421 | 1226 | 50.6% | 48.6% to 52.6% | -0.0158 | -38.19 | 47.3 | Below break-even: no edge |
| D | C + volatility expansion filter | 1196 | 606 | 50.7% | 47.8% to 53.5% | -0.0156 | -18.64 | 23.4 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 1096 | 549 | 50.1% | 47.1% to 53.0% | -0.0194 | -21.26 | 21.4 | Inconclusive: still within chance |
| F | D + E together (tightest filter) | 411 | 203 | 49.4% | 44.6% to 54.2% | -0.0240 | -9.87 | 8.0 | Inconclusive: still within chance |
| G | C + last 3 ticks confirm direction | 703 | 358 | 50.9% | 47.2% to 54.6% | -0.0139 | -9.77 | 13.7 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 327 | 175 | 53.5% | 48.1% to 58.9% | +0.0032 | +1.05 | 6.4 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 570 | 302 | 53.0% | 48.9% to 57.0% | -0.0003 | -0.18 | 11.1 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 508 | 245 | 48.2% | 43.9% to 52.6% | -0.0317 | -16.10 | 9.9 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 180 | 91 | 50.6% | 43.3% to 57.8% | -0.0163 | -2.94 | 3.5 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 187 | 88 | 47.1% | 40.0% to 54.2% | -0.0394 | -7.37 | 3.7 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

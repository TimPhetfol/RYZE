# RYZE paper-test results

Updated 2026-12-28 03:50 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 7 runs, 22.8 hours, 81958 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 2347 | 1157 | 49.3% | 47.3% to 51.3% | -0.0246 | -57.83 | 102.8 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 1073 | 541 | 50.4% | 47.4% to 53.4% | -0.0172 | -18.49 | 47.0 | Inconclusive: still within chance |
| C | B + RSI filter (current v05b rules) | 1073 | 541 | 50.4% | 47.4% to 53.4% | -0.0172 | -18.49 | 47.0 | Inconclusive: still within chance |
| D | C + volatility expansion filter | 541 | 271 | 50.1% | 45.9% to 54.3% | -0.0194 | -10.49 | 23.7 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 485 | 237 | 48.9% | 44.4% to 53.3% | -0.0275 | -13.33 | 21.2 | Inconclusive: still within chance |
| F | D + E together (tightest filter) | 120 | 54 | 45.0% | 36.4% to 53.9% | -0.0530 | -6.36 | 5.3 | Too early to say |
| G | C + last 3 ticks confirm direction | 186 | 94 | 50.5% | 43.4% to 57.6% | -0.0165 | -3.06 | 8.1 | Too early to say |
| H | Opposite idea: fade RSI extremes (20/80) | 84 | 45 | 53.6% | 43.0% to 63.8% | +0.0036 | +0.30 | 3.7 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 145 | 88 | 60.7% | 52.6% to 68.3% | +0.0506 | +7.33 | 6.3 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

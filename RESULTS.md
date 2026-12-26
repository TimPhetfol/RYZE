# RYZE paper-test results

Updated 2026-12-26 23:17 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 5 runs, 11.5 hours, 41188 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 1177 | 574 | 48.8% | 45.9% to 51.6% | -0.0281 | -33.11 | 102.3 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 550 | 279 | 50.7% | 46.6% to 54.9% | -0.0152 | -8.36 | 47.8 | Inconclusive: still within chance |
| C | B + RSI filter (current v05b rules) | 550 | 279 | 50.7% | 46.6% to 54.9% | -0.0152 | -8.36 | 47.8 | Inconclusive: still within chance |
| D | C + volatility expansion filter | 292 | 152 | 52.1% | 46.3% to 57.7% | -0.0064 | -1.88 | 25.4 | Too early to say |
| E | C + strong trend gap filter | 249 | 123 | 49.4% | 43.2% to 55.6% | -0.0240 | -5.97 | 21.7 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

# RYZE paper-test results

Updated 2026-12-26 13:40 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 4 runs, 5.8 hours, 20803 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 586 | 299 | 51.0% | 47.0% to 55.1% | -0.0132 | -7.76 | 100.4 | Inconclusive: still within chance |
| B | A + trend filter (EMA 30 vs EMA 100) | 269 | 149 | 55.4% | 49.4% to 61.2% | +0.0156 | +4.19 | 46.1 | Too early to say |
| C | B + RSI filter (current v05b rules) | 269 | 149 | 55.4% | 49.4% to 61.2% | +0.0156 | +4.19 | 46.1 | Too early to say |
| D | C + volatility expansion filter | 144 | 79 | 54.9% | 46.7% to 62.8% | +0.0121 | +1.74 | 24.7 | Too early to say |
| E | C + strong trend gap filter | 120 | 63 | 52.5% | 43.6% to 61.2% | -0.0035 | -0.42 | 20.6 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

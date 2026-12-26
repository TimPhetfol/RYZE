# RYZE paper-test results

Updated 2026-12-26 07:54 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 2 runs, 0.1 hours, 177 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 4 | 3 | 75.0% | 30.1% to 95.4% | +0.1450 | +0.58 | 39.8 | Too early to say |
| B | A + trend filter (EMA 30 vs EMA 100) | 1 | 1 | 100.0% | 20.7% to 100.0% | +0.3100 | +0.31 | 9.9 | Too early to say |
| C | B + RSI filter (current v05b rules) | 1 | 1 | 100.0% | 20.7% to 100.0% | +0.3100 | +0.31 | 9.9 | Too early to say |
| D | C + volatility expansion filter | 1 | 1 | 100.0% | 20.7% to 100.0% | +0.3100 | +0.31 | 9.9 | Too early to say |
| E | C + strong trend gap filter | 0 | 0 | | | | | | No data yet |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

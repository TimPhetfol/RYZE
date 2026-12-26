# RYZE paper-test results

Updated 2026-12-26 07:59 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 3 runs, 0.2 hours, 418 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 12 | 7 | 58.3% | 32.0% to 80.7% | +0.0350 | +0.42 | 71.6 | Too early to say |
| B | A + trend filter (EMA 30 vs EMA 100) | 4 | 3 | 75.0% | 30.1% to 95.4% | +0.1450 | +0.58 | 23.9 | Too early to say |
| C | B + RSI filter (current v05b rules) | 4 | 3 | 75.0% | 30.1% to 95.4% | +0.1450 | +0.58 | 23.9 | Too early to say |
| D | C + volatility expansion filter | 4 | 3 | 75.0% | 30.1% to 95.4% | +0.1450 | +0.58 | 23.9 | Too early to say |
| E | C + strong trend gap filter | 2 | 1 | 50.0% | 9.5% to 90.5% | -0.0200 | -0.04 | 11.9 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

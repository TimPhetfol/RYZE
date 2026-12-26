# RYZE paper-test results

Updated 2026-12-26 07:50 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 1 runs, 0.1 hours, 0 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 0 | 0 | | | | | | No data yet |
| B | A + trend filter (EMA 30 vs EMA 100) | 0 | 0 | | | | | | No data yet |
| C | B + RSI filter (current v05b rules) | 0 | 0 | | | | | | No data yet |
| D | C + volatility expansion filter | 0 | 0 | | | | | | No data yet |
| E | C + strong trend gap filter | 0 | 0 | | | | | | No data yet |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95%% range sits above break-even.

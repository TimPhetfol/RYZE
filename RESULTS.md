# RYZE paper-test results

Updated 2026-12-27 22:10 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 6 runs, 17.2 hours, 61572 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 1792 | 856 | 47.8% | 45.5% to 50.1% | -0.0347 | -62.24 | 104.4 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 832 | 413 | 49.6% | 46.3% to 53.0% | -0.0224 | -18.62 | 48.5 | Inconclusive: still within chance |
| C | B + RSI filter (current v05b rules) | 832 | 413 | 49.6% | 46.3% to 53.0% | -0.0224 | -18.62 | 48.5 | Inconclusive: still within chance |
| D | C + volatility expansion filter | 427 | 219 | 51.3% | 46.6% to 56.0% | -0.0115 | -4.91 | 24.9 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 379 | 181 | 47.8% | 42.8% to 52.8% | -0.0348 | -13.19 | 22.1 | Below break-even: no edge |
| F | D + E together (tightest filter) | 64 | 30 | 46.9% | 35.2% to 58.9% | -0.0406 | -2.60 | 3.7 | Too early to say |
| G | C + last 3 ticks confirm direction | 100 | 48 | 48.0% | 38.5% to 57.7% | -0.0332 | -3.32 | 5.8 | Too early to say |
| H | Opposite idea: fade RSI extremes (20/80) | 39 | 24 | 61.5% | 45.9% to 75.1% | +0.0562 | +2.19 | 2.3 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 82 | 44 | 53.7% | 42.9% to 64.0% | +0.0041 | +0.34 | 4.8 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

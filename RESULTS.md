# RYZE paper-test results

Updated 2026-12-31 11:40 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 16 runs, 73.8 hours, 265407 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 79.9 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 36.6 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 36.6 | Below break-even: no edge |
| D | C + volatility expansion filter | 1689 | 839 | 49.7% | 47.3% to 52.1% | -0.0221 | -37.41 | 22.9 | Below break-even: no edge |
| E | C + strong trend gap filter | 1550 | 760 | 49.0% | 46.5% to 51.5% | -0.0264 | -40.90 | 21.0 | Below break-even: no edge |
| F | D + E together (tightest filter) | 636 | 307 | 48.3% | 44.4% to 52.2% | -0.0314 | -19.98 | 8.6 | Below break-even: no edge |
| G | C + last 3 ticks confirm direction | 1099 | 553 | 50.3% | 47.4% to 53.3% | -0.0179 | -19.67 | 14.9 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 497 | 266 | 53.5% | 49.1% to 57.9% | +0.0032 | +1.61 | 6.7 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 870 | 460 | 52.9% | 49.6% to 56.2% | -0.0010 | -0.90 | 11.8 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 1022 | 495 | 48.4% | 45.4% to 51.5% | -0.0303 | -31.00 | 13.8 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 365 | 176 | 48.2% | 43.1% to 53.3% | -0.0318 | -11.59 | 4.9 | Inconclusive: still within chance |
| L | I + wide trend gap only (gap over 0.03% of price) | 346 | 168 | 48.6% | 43.3% to 53.8% | -0.0295 | -10.22 | 4.7 | Inconclusive: still within chance |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

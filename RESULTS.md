# RYZE paper-test results

Updated 2026-12-30 19:41 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 14 runs, 62.5 hours, 224643 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A (closed) | EMA 10/30 cross only | 5896 | 2908 | 49.3% | 48.0% to 50.6% | -0.0245 | -144.32 | 94.3 | Below break-even: no edge |
| B (closed) | A + trend filter (EMA 30 vs EMA 100) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 43.2 | Below break-even: no edge |
| C (closed) | B + RSI filter (current v05b rules) | 2702 | 1349 | 49.9% | 48.0% to 51.8% | -0.0205 | -55.36 | 43.2 | Below break-even: no edge |
| D | C + volatility expansion filter | 1446 | 717 | 49.6% | 47.0% to 52.2% | -0.0227 | -32.88 | 23.1 | Below break-even: no edge |
| E | C + strong trend gap filter | 1330 | 655 | 49.2% | 46.6% to 51.9% | -0.0250 | -33.20 | 21.3 | Below break-even: no edge |
| F | D + E together (tightest filter) | 525 | 256 | 48.8% | 44.5% to 53.0% | -0.0282 | -14.79 | 8.4 | Inconclusive: still within chance |
| G | C + last 3 ticks confirm direction | 898 | 452 | 50.3% | 47.1% to 53.6% | -0.0178 | -15.98 | 14.4 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 414 | 222 | 53.6% | 48.8% to 58.4% | +0.0039 | +1.62 | 6.6 | Inconclusive: still within chance |
| I | C on a slower horizon (EMA 30/90/300) | 717 | 383 | 53.4% | 49.8% to 57.0% | +0.0026 | +1.83 | 11.5 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 761 | 369 | 48.5% | 45.0% to 52.0% | -0.0300 | -22.81 | 12.2 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 273 | 138 | 50.5% | 44.7% to 56.4% | -0.0164 | -4.47 | 4.4 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 262 | 130 | 49.6% | 43.6% to 55.6% | -0.0225 | -5.90 | 4.2 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

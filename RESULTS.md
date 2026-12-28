# RYZE paper-test results

Updated 2026-12-28 21:56 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 9 runs, 34.2 hours, 122729 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 3537 | 1746 | 49.4% | 47.7% to 51.0% | -0.0242 | -85.59 | 103.5 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 1609 | 807 | 50.2% | 47.7% to 52.6% | -0.0190 | -30.53 | 47.1 | Below break-even: no edge |
| C | B + RSI filter (current v05b rules) | 1609 | 807 | 50.2% | 47.7% to 52.6% | -0.0190 | -30.53 | 47.1 | Below break-even: no edge |
| D | C + volatility expansion filter | 801 | 408 | 50.9% | 47.5% to 54.4% | -0.0138 | -11.07 | 23.4 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 750 | 371 | 49.5% | 45.9% to 53.0% | -0.0235 | -17.64 | 21.9 | Inconclusive: still within chance |
| F | D + E together (tightest filter) | 244 | 121 | 49.6% | 43.4% to 55.8% | -0.0227 | -5.54 | 7.1 | Too early to say |
| G | C + last 3 ticks confirm direction | 388 | 198 | 51.0% | 46.1% to 56.0% | -0.0132 | -5.12 | 11.4 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 181 | 95 | 52.5% | 45.2% to 59.6% | -0.0036 | -0.65 | 5.3 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 309 | 172 | 55.7% | 50.1% to 61.1% | +0.0174 | +5.37 | 9.0 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 118 | 59 | 50.0% | 41.1% to 58.9% | -0.0200 | -2.36 | 3.5 | Too early to say |
| K | I's logic, slower (EMA 50/150/500) | 39 | 15 | 38.5% | 24.9% to 54.1% | -0.0962 | -3.75 | 1.1 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 38 | 18 | 47.4% | 32.5% to 62.7% | -0.0374 | -1.42 | 1.1 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

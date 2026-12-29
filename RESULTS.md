# RYZE paper-test results

Updated 2026-12-29 20:34 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 11 runs, 45.5 hours, 163489 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 4684 | 2326 | 49.7% | 48.2% to 51.1% | -0.0223 | -104.24 | 102.9 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 2143 | 1076 | 50.2% | 48.1% to 52.3% | -0.0186 | -39.89 | 47.1 | Below break-even: no edge |
| C | B + RSI filter (current v05b rules) | 2143 | 1076 | 50.2% | 48.1% to 52.3% | -0.0186 | -39.89 | 47.1 | Below break-even: no edge |
| D | C + volatility expansion filter | 1068 | 532 | 49.8% | 46.8% to 52.8% | -0.0212 | -22.68 | 23.5 | Below break-even: no edge |
| E | C + strong trend gap filter | 984 | 485 | 49.3% | 46.2% to 52.4% | -0.0247 | -24.30 | 21.6 | Below break-even: no edge |
| F | D + E together (tightest filter) | 361 | 174 | 48.2% | 43.1% to 53.3% | -0.0319 | -11.51 | 7.9 | Inconclusive: still within chance |
| G | C + last 3 ticks confirm direction | 592 | 303 | 51.2% | 47.2% to 55.2% | -0.0122 | -7.22 | 13.0 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 285 | 153 | 53.7% | 47.9% to 59.4% | +0.0043 | +1.23 | 6.3 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 485 | 262 | 54.0% | 49.6% to 58.4% | +0.0065 | +3.17 | 10.7 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 379 | 177 | 46.7% | 41.7% to 51.7% | -0.0418 | -15.83 | 8.3 | Below break-even: no edge |
| K | I's logic, slower (EMA 50/150/500) | 127 | 64 | 50.4% | 41.8% to 58.9% | -0.0174 | -2.21 | 2.8 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 137 | 66 | 48.2% | 40.0% to 56.5% | -0.0320 | -4.39 | 3.0 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

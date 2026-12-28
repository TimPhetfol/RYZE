# RYZE paper-test results

Updated 2026-12-28 11:38 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 8 runs, 28.5 hours, 102343 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 2933 | 1457 | 49.7% | 47.9% to 51.5% | -0.0221 | -64.93 | 102.9 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 1337 | 674 | 50.4% | 47.7% to 53.1% | -0.0173 | -23.11 | 46.9 | Inconclusive: still within chance |
| C | B + RSI filter (current v05b rules) | 1337 | 674 | 50.4% | 47.7% to 53.1% | -0.0173 | -23.11 | 46.9 | Inconclusive: still within chance |
| D | C + volatility expansion filter | 675 | 351 | 52.0% | 48.2% to 55.7% | -0.0068 | -4.59 | 23.7 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 617 | 299 | 48.5% | 44.5% to 52.4% | -0.0302 | -18.61 | 21.6 | Below break-even: no edge |
| F | D + E together (tightest filter) | 180 | 87 | 48.3% | 41.1% to 55.6% | -0.0310 | -5.58 | 6.3 | Too early to say |
| G | C + last 3 ticks confirm direction | 279 | 140 | 50.2% | 44.3% to 56.0% | -0.0188 | -5.25 | 9.8 | Too early to say |
| H | Opposite idea: fade RSI extremes (20/80) | 137 | 74 | 54.0% | 45.7% to 62.1% | +0.0065 | +0.89 | 4.8 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 231 | 134 | 58.0% | 51.6% to 64.2% | +0.0329 | +7.59 | 8.1 | Too early to say |
| J | I's logic, a bit faster (EMA 20/60/200) | 0 | 0 | | | | | | No data yet |
| K | I's logic, slower (EMA 50/150/500) | 0 | 0 | | | | | | No data yet |
| L | I + wide trend gap only (gap over 0.03% of price) | 0 | 0 | | | | | | No data yet |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

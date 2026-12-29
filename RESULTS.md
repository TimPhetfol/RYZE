# RYZE paper-test results

Updated 2026-12-29 07:25 UTC. Paper trades on real V75 (1s) ticks. No real money.

Data: 10 runs, 39.8 hours, 143105 live ticks, 0 voided trades (data gaps).

Break-even win rate at the payout used: **53.0%**.

| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| A | EMA 10/30 cross only | 4123 | 2051 | 49.7% | 48.2% to 51.3% | -0.0217 | -89.39 | 103.5 | Below break-even: no edge |
| B | A + trend filter (EMA 30 vs EMA 100) | 1873 | 945 | 50.5% | 48.2% to 52.7% | -0.0170 | -31.85 | 47.0 | Below break-even: no edge |
| C | B + RSI filter (current v05b rules) | 1873 | 945 | 50.5% | 48.2% to 52.7% | -0.0170 | -31.85 | 47.0 | Below break-even: no edge |
| D | C + volatility expansion filter | 931 | 469 | 50.4% | 47.2% to 53.6% | -0.0175 | -16.31 | 23.4 | Inconclusive: still within chance |
| E | C + strong trend gap filter | 864 | 429 | 49.7% | 46.3% to 53.0% | -0.0223 | -19.26 | 21.7 | Below break-even: no edge |
| F | D + E together (tightest filter) | 297 | 144 | 48.5% | 42.9% to 54.2% | -0.0300 | -8.91 | 7.5 | Too early to say |
| G | C + last 3 ticks confirm direction | 491 | 250 | 50.9% | 46.5% to 55.3% | -0.0140 | -6.85 | 12.3 | Inconclusive: still within chance |
| H | Opposite idea: fade RSI extremes (20/80) | 236 | 128 | 54.2% | 47.9% to 60.5% | +0.0080 | +1.88 | 5.9 | Too early to say |
| I | C on a slower horizon (EMA 30/90/300) | 396 | 215 | 54.3% | 49.4% to 59.1% | +0.0083 | +3.30 | 9.9 | Inconclusive: still within chance |
| J | I's logic, a bit faster (EMA 20/60/200) | 240 | 118 | 49.2% | 42.9% to 55.5% | -0.0255 | -6.12 | 6.0 | Too early to say |
| K | I's logic, slower (EMA 50/150/500) | 77 | 40 | 51.9% | 41.0% to 62.7% | -0.0071 | -0.55 | 1.9 | Too early to say |
| L | I + wide trend gap only (gap over 0.03% of price) | 89 | 40 | 44.9% | 35.0% to 55.3% | -0.0534 | -4.75 | 2.2 | Too early to say |

To confirm a true 56% win rate against break-even you need roughly 1741 trades per variant.
A variant only counts as promising when the whole 95% range sits above break-even.

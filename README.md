# RYZE paper tester

Paper trades the RYZEBOT rules on real Volatility 75 (1s) ticks, 24/7, without your phone.
No Deriv token, no account, no real money. Separate from BUFI.

## What it does
- Reads live ticks for `1HZ75V` from Deriv's public data feed (`wss://api.derivws.com/trading/v1/options/ws/public`, with the old feed as a fallback).
- Runs five rule sets side by side on the same ticks (see `ryze/strategy.py`):
  A cross only, B + trend, C + RSI (the current v05b rules), D + volatility filter, E + strong trend gap.
- Settles each 5-tick Rise/Fall contract the way Deriv does: entry on the tick after the signal, exit 5 ticks later, a tie loses.
- Uses the real payout from a Deriv price proposal when available, otherwise 0.35 stake and 0.66 payout.
- Writes `data/trades.csv` and `RESULTS.md`, so you can read the scoreboard on your phone.

## How to use it
1. Open the repo on GitHub, then **Actions**, then **paper-test**, then **Run workflow**.
2. Leave minutes at 340 for a full run (about 5 hours 40 minutes). Use 3 for a quick check.
3. When it finishes, open `RESULTS.md`.

Scheduled runs (every 6 hours) only start when the repo is **public**, because private repos get only 2,000 free Actions minutes a month. A public repo shows the code and results only. There are no secrets in it.

## Reading the results
- Break-even is about 53% at the 0.66 payout. Pure chance is about 50% and loses about 6% of stake per trade.
- A variant is only "promising" when its whole 95% range sits above break-even.
- Roughly 1,700 trades per variant are needed to confirm a true 56% win rate. Do not judge on 100 trades.
- Tests: `python -m pytest -q`. Sanity replay on pure chance: `python -m ryze.replay --synthetic 300000`.

## Known limits
- Paper entries assume the contract starts on the next tick. Real purchases can be a tick or two late.
- Anything that looks good here still has to be confirmed on a Deriv demo account before it is trusted.
- Real money is never used by this repo.

## Rule sets and the fair-testing rule
A to E started on 26 Dec 2026. F to I were added on 27 Dec 2026 and J to L on 28 Dec 2026. Each only has data from its start date on (see `ryze/strategy.py`).
With nine rule sets, one of them can look good by luck. So a "promising" result is never final: it has to hold on fresh data the rule set has never seen before anything else is done with it.
Rules are not tweaked to fit past results. A changed rule gets a new letter and starts from zero trades.

**Closed rule sets:** A, B and C were closed on 30 Dec 2026 after 5,896, 2,702 and 2,702 trades with no edge. D was closed on 1 Jan 2027 after 2,083 trades and E on 2 Jan 2027 after 2,113. They no longer collect trades. Their final results stay on the results page and their old trades stay in `data/`.

## Stop loss and take profit rule sets (M to P), added 1 Jan 2027
The Rise/Fall rule sets (A to L) need 53% wins just to break even. M to P trade with a stop loss and a take profit on
1 minute candles instead, so a win pays 2 or 3 times a loss and break-even is about 1 win in 3 (before costs).
Everything is measured in R (1R = the distance to the stop loss). See `ryze/rtrader.py`.

- M: 1 minute EMA 9/21 cross with the EMA 21/50 trend. N: RSI extreme fade (25/75). O: 20 candle breakout with trend. P: O with a 3R target.
- Pass rule, written before any results: at 300 or more trades, the whole 95% range of the average R must sit above
  +0.10R (a guess for costs). Below 100 trades there is no verdict. Rules are never edited once they have trades.
- Random data gives about 0R per trade (tested), so any edge has to come from the rules, not the machinery.

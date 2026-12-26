"""Replay stored ticks (or a clearly labelled synthetic random walk) through the paper trader.

Usage:
  python -m ryze.replay data/ticks/some_run.csv.gz
  python -m ryze.replay --synthetic 300000 --seed 11      # pure chance, for sanity checks only
"""
import argparse
import csv
import gzip
import math
import random

from .papertrader import PaperTrader
from .stats import wilson, breakeven
from .strategy import DESCRIPTIONS

SIGMA = 0.75 / math.sqrt(365 * 24 * 3600)  # 1HZ75V: 75% annual vol, one tick per second


def synthetic_ticks(n, seed):
    rnd = random.Random(seed)
    price = 400000.0
    for i in range(n):
        price *= math.exp(rnd.gauss(0.0, SIGMA))
        yield 1_700_000_000 + i, price


def file_ticks(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt") as f:
        for row in csv.DictReader(f):
            yield int(row["epoch"]), float(row["price"])


def replay(ticks, stake=0.35, payout=0.66):
    trades = []
    trader = PaperTrader(stake=stake, payout=payout, on_trade=trades.append)
    n = 0
    for e, p in ticks:
        trader.feed(e, p)
        n += 1
    return trades, n


def summarize(trades, ticks, stake=0.35, payout=0.66):
    hours = ticks / 3600.0
    print("break-even win rate: %.4f   ticks: %d (%.1f hours)" % (breakeven(stake, payout), ticks, hours))
    for v in sorted(DESCRIPTIONS):
        t = [x for x in trades if x["variant"] == v and x["result"] != "void"]
        w = sum(1 for x in t if x["result"] == "win")
        n = len(t)
        if n == 0:
            print(v, "no trades")
            continue
        lo, hi = wilson(w, n)
        ev = sum(x["profit"] for x in t) / n
        print("%s  trades %6d  per hr %6.1f  win %.2f%%  range [%.1f, %.1f]  per trade %+.4f  %s" % (
            v, n, n / hours, 100.0 * w / n, 100 * lo, 100 * hi, ev, DESCRIPTIONS[v]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--synthetic", type=int, default=0)
    ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    if a.synthetic:
        src = synthetic_ticks(a.synthetic, a.seed)
        print("SYNTHETIC random-walk data (chance only, not real V75)")
    elif a.file:
        src = file_ticks(a.file)
    else:
        ap.error("give a tick file or --synthetic N")
    trades, n = replay(src)
    summarize(trades, n)


if __name__ == "__main__":
    main()

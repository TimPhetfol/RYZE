"""Read data/trades.csv and write RESULTS.md with an honest scoreboard.

Usage: python -m ryze.summarize
"""
import csv
import glob
import os
from datetime import datetime, timezone

from .rtrader import RVARIANTS
from .stats import wilson, breakeven, trades_needed
from .strategy import DESCRIPTIONS, RETIRED


def _rows(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def _load(data_dir, legacy, folder):
    """Older runs wrote one shared file; newer runs write one file each."""
    rows = _rows(os.path.join(data_dir, legacy))
    for path in sorted(glob.glob(os.path.join(data_dir, folder, "*.csv"))):
        rows += _rows(path)
    return rows


def _union_hours(runs):
    spans = sorted((int(r["start_epoch"]), int(r["end_epoch"])) for r in runs)
    total, cur_s, cur_e = 0, None, None
    for a, b in spans:
        if cur_e is None or a > cur_e:
            if cur_e is not None:
                total += cur_e - cur_s
            cur_s, cur_e = a, b
        else:
            cur_e = max(cur_e, b)
    if cur_e is not None:
        total += cur_e - cur_s
    return total / 3600.0


def _dedupe(trades):
    """If two runs ever overlap in time they see the same ticks, so count each signal once."""
    seen, out = set(), []
    for t in trades:
        key = (t["variant"], t["signal_epoch"])
        if key not in seen:
            seen.add(key)
            out.append(t)
    return out


def verdict(n, lo, hi, be):
    if n < 300:
        return "Too early to say"
    if lo > be:
        return "Promising: confirm on fresh data before trusting"
    if hi < be:
        return "Below break-even: no edge"
    return "Inconclusive: still within chance"


def build(data_dir="data"):
    trades = _dedupe(_load(data_dir, "trades.csv", "trades"))
    runs = _load(data_dir, "runs.csv", "runs")
    hours = _union_hours(runs)
    ticks = sum(int(r["live_ticks"]) for r in runs)
    voids = sum(1 for t in trades if t["result"] == "void")
    lines = ["# RYZE paper-test results", "",
             "Updated %s UTC. Paper trades on real V75 (1s) ticks. No real money." %
             datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"), "",
             "Data: %d runs, %.1f hours, %d live ticks, %d voided trades (data gaps)." %
             (len(runs), hours, ticks, voids), ""]
    payouts = [float(t["payout"]) / float(t["stake"]) for t in trades if t["stake"] and float(t["stake"]) > 0]
    ratio = sum(payouts) / len(payouts) if payouts else 0.66 / 0.35
    be = 1.0 / ratio
    lines += ["Break-even win rate at the payout used: **%.1f%%**." % (100 * be), "",
              "| Variant | Rules | Trades | Wins | Win rate | 95% range | Result per trade | Total | Per hour | Verdict |",
              "|---|---|---:|---:|---:|---|---:|---:|---:|---|"]
    for v in sorted(DESCRIPTIONS):
        t = [x for x in trades if x["variant"] == v and x["result"] != "void"]
        n = len(t)
        w = sum(1 for x in t if x["result"] == "win")
        if n == 0:
            lines.append("| %s | %s | 0 | 0 | | | | | | No data yet |" % (v, DESCRIPTIONS[v]))
            continue
        lo, hi = wilson(w, n)
        total = sum(float(x["profit"]) for x in t)
        lines.append("| %s | %s | %d | %d | %.1f%% | %.1f%% to %.1f%% | %+.4f | %+.2f | %.1f | %s |" % (
            v + (" (closed)" if v in RETIRED else ""), DESCRIPTIONS[v], n, w, 100.0 * w / n, 100 * lo,
            100 * hi, total / n, total, n / hours if hours else 0.0, verdict(n, lo, hi, be)))
    lines += ["", "To confirm a true 56%% win rate against break-even you need roughly %d trades per variant." %
              round(trades_needed(be, 0.56)),
              "A variant only counts as promising when the whole 95% range sits above break-even."]
    lines += build_r(data_dir, hours)
    return "\n".join(lines) + "\n"


def _mean_ci(rs):
    n = len(rs)
    m = sum(rs) / n
    sd = (sum((x - m) ** 2 for x in rs) / (n - 1)) ** 0.5 if n > 1 else 0.0
    h = 1.96 * sd / n ** 0.5
    return m, m - h, m + h


def r_verdict(n, lo, hi, cost=0.10):
    if n < 100:
        return "Too early to say"
    if n < 300:
        return "Too early to promote (need 300 trades)"
    if lo > cost:
        return "Promising: confirm on fresh data before trusting"
    if hi < cost:
        return "Below break-even: no edge"
    return "Inconclusive: still within chance"


def build_r(data_dir, hours):
    """Second scoreboard: stop loss and take profit trades, measured in R (1R = the stop distance)."""
    rows = _dedupe(_load(data_dir, "rtrades.csv", "rtrades"))
    lines = ["", "## Stop loss and take profit trades (M to P)", "",
             "Each trade risks 1R (1 ATR of the 1 minute candles) and targets 2R or 3R. Results are in R, "
             "before costs, then after a 0.10R cost per trade (a guess for Deriv commission and slippage). "
             "Random chance gives about 0R per trade, so the test is whether the average sits clearly above the cost.", "",
             "| Variant | Rules | Trades | Win rate | Avg R | 95% range | Total R | Per hour | Verdict (0.10R cost) |",
             "|---|---|---:|---:|---:|---|---:|---:|---|"]
    for v, (_, rr, desc) in sorted(RVARIANTS.items()):
        t = [x for x in rows if x["variant"] == v and x["result"] != "void"]
        if not t:
            lines.append("| %s | %s | 0 | | | | | | No data yet |" % (v, desc))
            continue
        rs = [float(x["r"]) for x in t]
        m, lo, hi = _mean_ci(rs)
        wins = sum(1 for x in rs if x > 0)
        lines.append("| %s | %s | %d | %.1f%% | %+.3f | %+.3f to %+.3f | %+.1f | %.2f | %s |" % (
            v, desc, len(rs), 100.0 * wins / len(rs), m, lo, hi, sum(rs), len(rs) / hours if hours else 0.0,
            r_verdict(len(rs), lo, hi)))
    return lines


def main():
    text = build()
    with open("RESULTS.md", "w") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

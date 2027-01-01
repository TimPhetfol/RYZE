import math
import random

from ryze.rtrader import RTrader, RVARIANTS


def walk(n, seed, sigma=0.75 / math.sqrt(365 * 24 * 3600), start=400000.0, t0=1_700_000_000):
    rnd, p = random.Random(seed), start
    for i in range(n):
        p *= math.exp(rnd.gauss(0.0, sigma))
        yield t0 + i, p


def run(ticks, **kw):
    out = []
    tr = RTrader(on_trade=out.append, **kw)
    for e, p in ticks:
        tr.feed(e, p)
    return out, tr


def test_ticks_build_one_minute_candles_and_signal_waits_for_close():
    tr = RTrader(warmup=0)
    for i in range(59):
        tr.feed(1_700_000_040 + i, 100.0 + i * 0.01)
    assert tr.candles == 0                      # nothing closes inside a minute
    tr.feed(1_700_000_100, 101.0)
    assert tr.candles == 1


def test_stop_and_target_levels_and_result_in_R():
    out = []
    tr = RTrader(on_trade=out.append, warmup=0)
    tr.atr = 2.0
    from ryze.rtrader import _Open
    o = _Open("CALL", 1)
    tr.pending["M"] = o
    tr.feed(1000, 100.0)
    assert o.entry == 100.0 and o.sl == 98.0 and o.tp == 104.0   # RR 2, risk 2
    tr.feed(1001, 103.0)
    assert not out
    tr.feed(1002, 104.5)                                          # through the target
    assert out[0]["result"] == "tp" and abs(out[0]["r"] - 2.25) < 1e-9


def test_put_trade_loses_at_stop_and_can_lose_more_than_1R_on_a_jump():
    out = []
    tr = RTrader(on_trade=out.append, warmup=0)
    tr.atr = 2.0
    from ryze.rtrader import _Open
    tr.pending["M"] = _Open("PUT", 1)
    tr.feed(1000, 100.0)
    tr.feed(1001, 103.0)                                          # stop was 102, we exit at 103
    assert out[0]["result"] == "sl" and abs(out[0]["r"] + 1.5) < 1e-9


def test_gap_voids_open_trade():
    out = []
    tr = RTrader(on_trade=out.append, warmup=0)
    tr.atr = 2.0
    from ryze.rtrader import _Open
    tr.pending["M"] = _Open("CALL", 1)
    tr.feed(1000, 100.0)
    tr.feed(1020, 100.5)                                          # 20 s gap
    assert out[0]["result"] == "void" and out[0]["r"] == 0.0


def test_timeout_closes_at_market():
    out = []
    tr = RTrader(on_trade=out.append, warmup=0)
    tr.atr = 100.0
    from ryze.rtrader import _Open
    tr.pending["M"] = _Open("CALL", 1)
    tr.feed(1000, 100.0)
    for i in range(1, 5500):
        tr.feed(1000 + i, 100.0 + (i % 2) * 0.1)
    assert out and out[0]["result"] == "timeout"


def test_random_walk_is_a_coin_flip_not_an_edge():
    out, _ = run(walk(400_000, 5))
    for v, (_, rr, _) in RVARIANTS.items():
        rs = [t["r"] for t in out if t["variant"] == v and t["result"] != "void"]
        assert len(rs) > 50
        mean = sum(rs) / len(rs)
        sd = (sum((x - mean) ** 2 for x in rs) / len(rs)) ** 0.5
        assert abs(mean) < 4 * sd / math.sqrt(len(rs))          # no fake edge from the machinery


def test_no_lookahead_prefix_gives_same_early_trades():
    full, _ = run(walk(60_000, 9))
    part, _ = run(list(walk(60_000, 9))[:40_000])
    done = [t for t in part]
    assert done == [t for t in full if t["exit_epoch"] <= part[-1]["exit_epoch"]][:len(done)]

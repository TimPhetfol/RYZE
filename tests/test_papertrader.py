import random

from ryze.papertrader import PaperTrader


def make(stub, **kw):
    trades = []
    kw.setdefault("warmup", 0)
    t = PaperTrader(variants={"T": stub}, stake=0.35, payout=0.66, on_trade=trades.append, **kw)
    return t, trades


def feed_all(t, prices, start=1000):
    for i, p in enumerate(prices):
        t.feed(start + i, p)


def fire_at(n):
    return lambda s: "CALL" if s.n == n else None


def test_call_wins_when_exit_above_entry():
    t, trades = make(fire_at(4))          # signal on tick index 3
    feed_all(t, [1, 1, 1, 1, 2, 3, 4, 5, 6, 7, 8, 9])
    assert len(trades) == 1
    tr = trades[0]
    assert tr["entry_price"] == 2         # entry is the tick AFTER the signal
    assert tr["exit_price"] == 7          # exit is 5 ticks after entry
    assert tr["result"] == "win"
    assert abs(tr["profit"] - 0.31) < 1e-9


def test_call_loses_when_exit_not_above_entry_and_tie_loses():
    t, trades = make(fire_at(4))
    feed_all(t, [1, 1, 1, 1, 2, 3, 3, 3, 3, 2, 9])
    assert trades[0]["result"] == "loss" and trades[0]["profit"] == -0.35
    t3, trades3 = make(fire_at(4))
    feed_all(t3, [1, 1, 1, 1, 2, 1, 1, 1, 1, 2.0, 9])  # exit == entry
    assert trades3[0]["result"] == "loss"


def test_corrupted_price_ignored():
    t, trades = make(fire_at(4))
    t.feed(1000, 1.0)
    t.feed(1001, 0.0)
    t.feed(1002, float("nan"))
    assert t.idx == 1


def test_put_wins_when_exit_below_entry():
    t, trades = make(lambda s: "PUT" if s.n == 4 else None)
    feed_all(t, [5, 5, 5, 5, 4, 3, 3, 3, 3, 1, 9])
    assert trades[0]["result"] == "win"


def test_no_new_signal_until_after_settlement_tick():
    always = lambda s: "CALL"
    t, trades = make(always)
    feed_all(t, list(range(1, 40)))
    gaps = [b["signal_epoch"] - a["signal_epoch"] for a, b in zip(trades, trades[1:])]
    assert gaps and all(g == 7 for g in gaps)   # signal, entry, 5 hold ticks, then the next signal


def test_duplicate_and_out_of_order_ticks_ignored():
    t, trades = make(fire_at(4))
    feed_all(t, [1, 1, 1, 1])
    t.feed(1003, 99)  # duplicate epoch
    t.feed(900, 99)   # out of order
    assert t.idx == 4


def test_data_gap_voids_open_trade_and_blocks_new_ones():
    t, trades = make(fire_at(4))
    feed_all(t, [1, 1, 1, 1, 2])
    t.feed(1000 + 60, 3)   # 55 second jump
    assert trades and trades[0]["result"] == "void"
    assert t.block_until > t.idx


def test_warmup_blocks_signals_and_history_mode_never_trades():
    t, trades = make(lambda s: "CALL", warmup=50)
    for i in range(49):
        t.feed(1000 + i, 1.0 + i)
    assert trades == [] and all(p is None for p in t.pending.values())
    t2, trades2 = make(lambda s: "CALL")
    for i in range(30):
        t2.feed(1000 + i, 1.0 + i, trading=False)
    assert trades2 == []


def test_no_lookahead_prefix_gives_same_trades():
    rnd = random.Random(5)
    price, prices = 100.0, []
    for _ in range(4000):
        price *= 1 + rnd.gauss(0, 0.0005)
        prices.append(price)
    full, part = PaperTrader(warmup=200), PaperTrader(warmup=200)
    a, b = [], []
    full.on_trade, part.on_trade = a.append, b.append
    cut = 2500
    for i, p in enumerate(prices):
        full.feed(1000 + i, p)
        if i < cut:
            part.feed(1000 + i, p)
    done = [x for x in a if x["exit_epoch"] < 1000 + cut]
    assert done and done == b

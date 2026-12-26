import random

import pytest

from ryze.indicators import Indicators
from ryze.stats import breakeven, wilson


def test_breakeven_matches_deriv_numbers():
    assert abs(breakeven(0.35, 0.66) - 0.5303) < 1e-4


def test_wilson_range_contains_rate():
    lo, hi = wilson(11, 20)
    assert lo < 0.55 < hi and 0.33 < lo < 0.36 and 0.73 < hi < 0.75


def test_streaming_matches_pandas():
    pd = pytest.importorskip("pandas")
    rnd = random.Random(1)
    price, prices = 100.0, []
    for _ in range(3000):
        price *= 1 + rnd.gauss(0, 0.001)
        prices.append(price)
    ind = Indicators()
    snaps = [ind.update(p) for p in prices]
    s = pd.Series(prices)
    d = s.diff()
    up = d.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    rsi = 100 - 100 / (1 + up / dn)
    for k, span in (("fast", 10), ("slow", 30), ("trend", 100)):
        ref = s.ewm(span=span, adjust=False).mean()
        for i in (50, 1000, 2999):
            assert abs(getattr(snaps[i], k) - ref[i]) < 1e-9
    for i in (50, 1000, 2999):
        assert abs(snaps[i].rsi - rsi[i]) < 1e-6
    assert snaps[0].fast_prev is None and snaps[5].fast_prev == snaps[4].fast

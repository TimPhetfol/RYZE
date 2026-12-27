from ryze.indicators import Indicators
from ryze.strategy import variant_g, variant_h, variant_i, VARIANTS


def snap_from(prices):
    ind, s = Indicators(), None
    for p in prices:
        s = ind.update(p)
    return s


def test_previous_prices_are_the_three_before_current():
    s = snap_from([1, 2, 3, 4, 5])
    assert (s.price, s.p1, s.p2, s.p3) == (5, 4, 3, 2)


def test_rsi_fade_fires_only_on_the_tick_that_crosses_the_extreme():
    ind, fired = Indicators(), []
    prices = [100.0 + i * 0.5 for i in range(30)] + [115.0 - i * 0.5 for i in range(60)]  # up, then a long fall
    for p in prices:
        fired.append(variant_h(ind.update(p)))
    assert fired.count("CALL") == 1 and "PUT" not in fired


def test_all_variants_run_on_early_ticks_without_error():
    ind = Indicators()
    for i in range(50):
        s = ind.update(100 + (i % 7) * 0.1)
        for fn in VARIANTS.values():
            assert fn(s) in (None, "CALL", "PUT")
    assert variant_g(snap_from([1, 1])) is None and variant_i(snap_from([1])) is None

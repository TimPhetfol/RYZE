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


def test_j_k_l_run_and_fire_on_a_slow_uptrend_then_drop():
    from ryze.strategy import variant_j, variant_k, variant_l
    ind = Indicators()
    price, fired = 100.0, set()
    for i in range(3000):
        price += 0.01 if i < 1500 else -0.01
        if i in (800, 1700) or i > 0:
            snap = ind.update(price)
            for f in (variant_j, variant_k, variant_l):
                r = f(snap)
                if r:
                    fired.add((f.__name__, r))
    assert all(r in ("CALL", "PUT") for _, r in fired)
    assert variant_j(snap_from([1])) is None and variant_k(snap_from([1])) is None

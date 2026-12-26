"""Streaming indicators. Each update() sees only the ticks up to now, so there is no lookahead."""
from collections import deque, namedtuple

Snapshot = namedtuple(
    "Snapshot",
    "n price fast slow trend rsi fast_prev slow_prev vol_fast vol_slow",
)


class Ema:
    def __init__(self, span):
        self.alpha = 2.0 / (span + 1)
        self.v = None

    def update(self, x):
        self.v = x if self.v is None else self.alpha * x + (1 - self.alpha) * self.v
        return self.v


class Rsi:
    """Wilder RSI, same maths as pandas ewm(alpha=1/n, adjust=False)."""

    def __init__(self, n=14):
        self.alpha = 1.0 / n
        self.prev = None
        self.up = None
        self.dn = None

    def update(self, x):
        if self.prev is None:
            self.prev = x
            return None
        d = x - self.prev
        self.prev = x
        gain, loss = max(d, 0.0), max(-d, 0.0)
        if self.up is None:
            self.up, self.dn = gain, loss
        else:
            self.up = self.alpha * gain + (1 - self.alpha) * self.up
            self.dn = self.alpha * loss + (1 - self.alpha) * self.dn
        if self.dn == 0:
            return 100.0 if self.up > 0 else 50.0
        return 100.0 - 100.0 / (1.0 + self.up / self.dn)


class Indicators:
    def __init__(self, fast=10, slow=30, trend=100, rsi=14, vol_fast=60, vol_slow=600):
        self.fast = Ema(fast)
        self.slow = Ema(slow)
        self.trend = Ema(trend)
        self.rsi = Rsi(rsi)
        self._vf = deque(maxlen=vol_fast)
        self._vs = deque(maxlen=vol_slow)
        self._last = None
        self.n = 0

    def update(self, price):
        fast_prev, slow_prev = self.fast.v, self.slow.v
        fast = self.fast.update(price)
        slow = self.slow.update(price)
        trend = self.trend.update(price)
        rsi = self.rsi.update(price)
        if self._last is not None:
            r = abs(price / self._last - 1.0)
            self._vf.append(r)
            self._vs.append(r)
        self._last = price
        self.n += 1
        vf = sum(self._vf) / self._vf.maxlen if len(self._vf) == self._vf.maxlen else None
        vs = sum(self._vs) / self._vs.maxlen if len(self._vs) == self._vs.maxlen else None
        return Snapshot(self.n, price, fast, slow, trend, rsi, fast_prev, slow_prev, vf, vs)

"""R-trades: paper trades with a stop loss and a take profit, built on 1 minute candles.

Unlike the 5 tick Rise/Fall test, a win here pays RR times what a loss costs, so break-even is far lower
(1 in 3 at RR 2). Every result is measured in R: 1R is the distance from entry to the stop loss.

Rules that keep the test honest:
- Candles are built from ticks. A signal is read only when a candle has CLOSED.
- Entry is the first tick after that close. Stop and target are checked on every later tick, in order,
  and the exit price is the real tick price (so a jump past the stop costs more than 1R).
- Stop = 1 x ATR(14) of the 1 minute candles. Target = RR x that. One open trade per rule set.
- A data gap over 5 seconds voids any open trade. A trade still open after 90 minutes is closed at market.
- No lookahead: indicators only ever see candles that have already closed.
"""
from collections import deque

from .indicators import Ema, Rsi

CANDLE_SECONDS = 60
WARMUP_CANDLES = 60
MAX_GAP = 5
GAP_COOLDOWN_CANDLES = 5
MAX_HOLD_SECONDS = 90 * 60
ATR_PERIOD = 14
BREAKOUT_LOOKBACK = 20


class Bar:
    """What the signal functions see after a candle closes."""

    def __init__(self, **kw):
        self.__dict__.update(kw)


def sig_m(b):
    """EMA 9 crosses EMA 21 on 1 minute closes, and EMA 21 agrees with EMA 50 (trend)."""
    if b.e9_prev is None:
        return None
    if b.e9_prev <= b.e21_prev and b.e9 > b.e21 and b.e21 > b.e50:
        return "CALL"
    if b.e9_prev >= b.e21_prev and b.e9 < b.e21 and b.e21 < b.e50:
        return "PUT"
    return None


def sig_n(b):
    """Fade an extreme: RSI 14 turns back up through 25 (buy) or back down through 75 (sell)."""
    if b.rsi is None or b.rsi_prev is None:
        return None
    if b.rsi_prev < 25 <= b.rsi:
        return "CALL"
    if b.rsi_prev > 75 >= b.rsi:
        return "PUT"
    return None


def sig_o(b):
    """Breakout: close beats the highest high (lowest low) of the last 20 candles, with the EMA 21/50 trend."""
    if b.hh is None:
        return None
    if b.close > b.hh and b.e21 > b.e50:
        return "CALL"
    if b.close < b.ll and b.e21 < b.e50:
        return "PUT"
    return None


# name: (signal function, reward to risk, description)
RVARIANTS = {
    "M": (sig_m, 2.0, "1 min EMA 9/21 cross with trend (EMA 21 vs 50), stop 1 ATR, target 2R"),
    "N": (sig_n, 2.0, "1 min RSI extreme fade (25/75), stop 1 ATR, target 2R"),
    "O": (sig_o, 2.0, "1 min 20 candle breakout with trend, stop 1 ATR, target 2R"),
    "P": (sig_o, 3.0, "Same breakout as O, target 3R"),
}


class _Open:
    def __init__(self, side, signal_epoch):
        self.side = side
        self.signal_epoch = signal_epoch
        self.entry_epoch = None
        self.entry = None
        self.risk = None
        self.sl = None
        self.tp = None


class RTrader:
    def __init__(self, variants=None, on_trade=None, warmup=WARMUP_CANDLES, max_gap=MAX_GAP):
        self.variants = variants or RVARIANTS
        self.on_trade = on_trade
        self.warmup = warmup
        self.max_gap = max_gap
        self.e9, self.e21, self.e50 = Ema(9), Ema(21), Ema(50)
        self.rsi = Rsi(14)
        self._rsi_prev = None
        self.atr = None
        self._prev_close = None
        self._highs = deque(maxlen=BREAKOUT_LOOKBACK)
        self._lows = deque(maxlen=BREAKOUT_LOOKBACK)
        self.candles = 0
        self._bucket = None
        self._o = self._h = self._l = self._c = None
        self.open = {name: None for name in self.variants}
        self.pending = {name: None for name in self.variants}   # signalled, waiting for the next tick
        self.last_epoch = None
        self.block_until = 0

    # ---- recording -------------------------------------------------------------------------
    def _record(self, name, o, epoch, price, result):
        r = 0.0
        if result != "void":
            move = (price - o.entry) if o.side == "CALL" else (o.entry - price)
            r = move / o.risk
        t = {"variant": name, "direction": o.side, "signal_epoch": o.signal_epoch,
             "entry_epoch": o.entry_epoch, "entry_price": o.entry, "sl": o.sl, "tp": o.tp,
             "exit_epoch": epoch, "exit_price": price, "result": result,
             "risk": o.risk, "r": round(r, 4)}
        if self.on_trade:
            self.on_trade(t)
        return t

    # ---- candles and indicators -------------------------------------------------------------
    def _close_candle(self, trading, epoch):
        o, h, l, c = self._o, self._h, self._l, self._c
        e9p, e21p = self.e9.v, self.e21.v
        e9, e21, e50 = self.e9.update(c), self.e21.update(c), self.e50.update(c)
        rsi = self.rsi.update(c)
        rsi_prev, self._rsi_prev = self._rsi_prev, rsi
        tr = (h - l) if self._prev_close is None else max(h - l, abs(h - self._prev_close), abs(l - self._prev_close))
        self.atr = tr if self.atr is None else (self.atr * (ATR_PERIOD - 1) + tr) / ATR_PERIOD
        hh = max(self._highs) if len(self._highs) == BREAKOUT_LOOKBACK else None
        ll = min(self._lows) if len(self._lows) == BREAKOUT_LOOKBACK else None
        self._highs.append(h)
        self._lows.append(l)
        self._prev_close = c
        self.candles += 1
        if not trading or self.candles < self.warmup or self.candles < self.block_until:
            return
        bar = Bar(close=c, e9=e9, e21=e21, e50=e50, e9_prev=e9p, e21_prev=e21p,
                  rsi=rsi, rsi_prev=rsi_prev, hh=hh, ll=ll)
        for name, (fn, rr, _) in self.variants.items():
            if self.open[name] is None and self.pending[name] is None:
                side = fn(bar)
                if side:
                    self.pending[name] = _Open(side, epoch)

    # ---- main entry point -------------------------------------------------------------------
    def feed(self, epoch, price, trading=True):
        """Feed one tick. Returns the trades that closed on this tick."""
        closed = []
        if not (price > 0) or price == float("inf"):
            return closed
        if self.last_epoch is not None:
            if epoch <= self.last_epoch:
                return closed
            if epoch - self.last_epoch > self.max_gap:
                for name in self.variants:
                    if self.open[name] is not None:
                        closed.append(self._record(name, self.open[name], epoch, price, "void"))
                        self.open[name] = None
                    self.pending[name] = None
                self.block_until = self.candles + GAP_COOLDOWN_CANDLES
                self._bucket = None   # do not stitch a candle across a gap
        self.last_epoch = epoch

        # 1. trades already open: check stop and target on this tick
        for name, (fn, rr, _) in self.variants.items():
            o = self.open[name]
            if o is None:
                continue
            hit_sl = price <= o.sl if o.side == "CALL" else price >= o.sl
            hit_tp = price >= o.tp if o.side == "CALL" else price <= o.tp
            if hit_sl:
                closed.append(self._record(name, o, epoch, price, "sl"))
                self.open[name] = None
            elif hit_tp:
                closed.append(self._record(name, o, epoch, price, "tp"))
                self.open[name] = None
            elif epoch - o.entry_epoch >= MAX_HOLD_SECONDS:
                closed.append(self._record(name, o, epoch, price, "timeout"))
                self.open[name] = None

        # 2. signals waiting for their entry tick: this tick is the entry
        for name, (fn, rr, _) in self.variants.items():
            p = self.pending[name]
            if p is None:
                continue
            self.pending[name] = None
            risk = self.atr
            if not risk or risk <= 0 or risk / price < 1e-6:
                continue
            p.entry_epoch, p.entry, p.risk = epoch, price, risk
            sign = 1 if p.side == "CALL" else -1
            p.sl = price - sign * risk
            p.tp = price + sign * rr * risk
            self.open[name] = p

        # 3. candle bookkeeping (a candle closes when the first tick of the next one arrives)
        bucket = epoch // CANDLE_SECONDS
        if self._bucket is None:
            self._bucket, self._o = bucket, price
            self._h = self._l = self._c = price
        elif bucket != self._bucket:
            self._close_candle(trading, epoch)
            self._bucket, self._o = bucket, price
            self._h = self._l = self._c = price
        else:
            self._h, self._l, self._c = max(self._h, price), min(self._l, price), price
        return closed

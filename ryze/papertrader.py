"""Paper trader: replays ticks through the strategy variants and settles 5-tick Rise/Fall contracts.

Timing, matching how the Deriv bot behaves:
  signal on tick i  ->  contract starts at the next tick (entry = tick i+1)
  contract settles at entry tick + HOLD ticks (exit = tick i+1+HOLD)
  CALL wins if exit > entry, PUT wins if exit < entry, a tie loses
  the next signal can only come on the tick after settlement, one contract per variant at a time.
"""
from .indicators import Indicators
from .strategy import VARIANTS

HOLD = 5
WARMUP = 1000       # ticks of history before any signal is allowed
MAX_GAP = 5         # seconds; a bigger jump between ticks means the data is not continuous
GAP_COOLDOWN = 60   # ticks to wait after a data gap


class _Pending:
    def __init__(self, signal_idx, signal_epoch, direction, hold):
        self.signal_epoch = signal_epoch
        self.direction = direction
        self.entry_idx = signal_idx + 1
        self.exit_idx = signal_idx + 1 + hold
        self.entry_epoch = None
        self.entry_price = None


class PaperTrader:
    def __init__(self, variants=None, stake=0.35, payout=0.66, hold=HOLD, warmup=WARMUP,
                 max_gap=MAX_GAP, on_trade=None):
        self.variants = variants or VARIANTS
        self.stake = stake
        self.payout = payout
        self.hold = hold
        self.warmup = warmup
        self.max_gap = max_gap
        self.on_trade = on_trade
        self.ind = Indicators()
        self.pending = {name: None for name in self.variants}
        self.idx = 0
        self.last_epoch = None
        self.block_until = 0

    def _record(self, name, p, exit_epoch, exit_price, result):
        win = None
        profit = 0.0
        if result != "void":
            win = exit_price > p.entry_price if p.direction == "CALL" else exit_price < p.entry_price
            result = "win" if win else "loss"
            profit = (self.payout - self.stake) if win else -self.stake
        trade = {
            "variant": name,
            "direction": p.direction,
            "signal_epoch": p.signal_epoch,
            "entry_epoch": p.entry_epoch,
            "entry_price": p.entry_price,
            "exit_epoch": exit_epoch,
            "exit_price": exit_price,
            "result": result,
            "stake": self.stake,
            "payout": self.payout,
            "profit": round(profit, 4),
        }
        if self.on_trade:
            self.on_trade(trade)
        return trade

    def feed(self, epoch, price, trading=True):
        """Feed one tick. Returns the list of trades that closed on this tick."""
        closed = []
        if not (price > 0) or price == float("inf"):
            return closed  # corrupted tick: ignore it
        if self.last_epoch is not None:
            if epoch <= self.last_epoch:
                return closed  # duplicate or out-of-order tick
            if epoch - self.last_epoch > self.max_gap:
                for name, p in self.pending.items():
                    if p is not None:
                        closed.append(self._record(name, p, epoch, price, "void"))
                        self.pending[name] = None
                self.block_until = self.idx + GAP_COOLDOWN
        self.last_epoch = epoch
        snap = self.ind.update(price)
        idx = self.idx
        self.idx += 1

        for name, fn in self.variants.items():
            p = self.pending[name]
            if p is not None:
                if idx == p.entry_idx:
                    p.entry_epoch, p.entry_price = epoch, price
                elif idx == p.exit_idx:
                    closed.append(self._record(name, p, epoch, price, "settled"))
                    self.pending[name] = None
                continue
            if not trading or idx < self.warmup or idx < self.block_until:
                continue
            side = fn(snap)
            if side:
                self.pending[name] = _Pending(idx, epoch, side, self.hold)
        return closed

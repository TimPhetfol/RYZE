"""Small statistics helpers used by the summary and the tests."""
import math


def wilson(wins, n, z=1.96):
    """95% Wilson confidence range for a win rate."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = wins / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    a = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - a) / d, (c + a) / d)


def breakeven(stake, payout):
    """Win rate needed to break even when a win returns `payout` for `stake`."""
    return stake / payout


def trades_needed(p0, p1, z_alpha=1.645, z_beta=0.842):
    """Trades needed to tell a true win rate p1 from break-even p0 (one-sided 5%, 80% power)."""
    num = z_alpha * math.sqrt(p0 * (1 - p0)) + z_beta * math.sqrt(p1 * (1 - p1))
    return (num / (p1 - p0)) ** 2

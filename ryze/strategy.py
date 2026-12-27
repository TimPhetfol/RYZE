"""Strategy variants. Each takes an indicator Snapshot and returns "CALL", "PUT" or None (no trade).

A is the plain EMA cross. B to E add one filter at a time, so we can see which filters help.
C is the current RYZEBOT v05b rule set. Nothing here is assumed to be profitable.
"""


def _cross(s):
    if s.fast_prev is None:
        return None
    if s.fast_prev <= s.slow_prev and s.fast > s.slow:
        return "CALL"
    if s.fast_prev >= s.slow_prev and s.fast < s.slow:
        return "PUT"
    return None


def _trend_ok(s, side):
    return s.slow > s.trend if side == "CALL" else s.slow < s.trend


def _rsi_ok(s, side):
    if s.rsi is None:
        return False
    return s.rsi < 70 if side == "CALL" else s.rsi > 30


def variant_a(s):
    return _cross(s)


def variant_b(s):
    side = _cross(s)
    return side if side and _trend_ok(s, side) else None


def variant_c(s):
    side = variant_b(s)
    return side if side and _rsi_ok(s, side) else None


def variant_d(s):
    side = variant_c(s)
    if side and s.vol_fast is not None and s.vol_slow is not None and s.vol_fast > s.vol_slow:
        return side
    return None


def variant_e(s):
    side = variant_c(s)
    if side and abs(s.slow - s.trend) / s.price > 2e-4:
        return side
    return None


def variant_f(s):
    """Tightest filter: volatility expansion AND strong trend gap."""
    side = variant_d(s)
    if side and abs(s.slow - s.trend) / s.price > 2e-4:
        return side
    return None


def variant_g(s):
    """C, but the last three ticks must also move in the trade direction (momentum confirmation)."""
    side = variant_c(s)
    if not side or s.p1 is None or s.p2 is None or s.p3 is None:
        return None
    if side == "CALL":
        return side if s.price > s.p1 > s.p2 > s.p3 else None
    return side if s.price < s.p1 < s.p2 < s.p3 else None


def variant_h(s):
    """Opposite idea: fade the extreme. Buy Rise when RSI drops below 20, Fall when it rises above 80."""
    if s.rsi is None or s.rsi_prev is None:
        return None
    if s.rsi_prev >= 20 > s.rsi:
        return "CALL"
    if s.rsi_prev <= 80 < s.rsi:
        return "PUT"
    return None


def variant_i(s):
    """C's logic on a slower horizon: EMA 30/90 cross with a 300 EMA trend filter."""
    if s.fast2_prev is None or s.rsi is None:
        return None
    if s.fast2_prev <= s.slow2_prev and s.fast2 > s.slow2 and s.slow2 > s.trend2 and s.rsi < 70:
        return "CALL"
    if s.fast2_prev >= s.slow2_prev and s.fast2 < s.slow2 and s.slow2 < s.trend2 and s.rsi > 30:
        return "PUT"
    return None


VARIANTS = {
    "A": variant_a,
    "B": variant_b,
    "C": variant_c,
    "D": variant_d,
    "E": variant_e,
    "F": variant_f,
    "G": variant_g,
    "H": variant_h,
    "I": variant_i,
}

DESCRIPTIONS = {
    "A": "EMA 10/30 cross only",
    "B": "A + trend filter (EMA 30 vs EMA 100)",
    "C": "B + RSI filter (current v05b rules)",
    "D": "C + volatility expansion filter",
    "E": "C + strong trend gap filter",
    "F": "D + E together (tightest filter)",
    "G": "C + last 3 ticks confirm direction",
    "H": "Opposite idea: fade RSI extremes (20/80)",
    "I": "C on a slower horizon (EMA 30/90/300)",
}

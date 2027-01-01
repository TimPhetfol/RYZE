"""Live paper trading on real Deriv ticks. Public tick data only: no token, no account, no real money.

Usage:  python -m ryze.live --minutes 340
"""
import argparse
import csv
import gzip
import json
import os
import signal
import time
from datetime import datetime, timezone

from .papertrader import PaperTrader
from .rtrader import RTrader

WS_URLS = [
    "wss://api.derivws.com/trading/v1/options/ws/public",   # current public data feed, no login
    "wss://ws.derivws.com/websockets/v3?app_id={app_id}",    # legacy fallback
]
TRADE_FIELDS = ["run_id", "variant", "direction", "signal_epoch", "entry_epoch", "entry_price",
                "exit_epoch", "exit_price", "result", "stake", "payout", "profit"]
RTRADE_FIELDS = ["run_id", "variant", "direction", "signal_epoch", "entry_epoch", "entry_price", "sl", "tp",
                 "exit_epoch", "exit_price", "result", "risk", "r"]
RUN_FIELDS = ["run_id", "start_epoch", "end_epoch", "live_ticks", "stake", "payout", "payout_source"]


def _append(path, fields, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in fields})


class _Stop(Exception):
    pass


def _on_signal(signum, frame):
    raise _Stop()


def run(minutes, symbol, app_id, stake, payout, data_dir):
    import websocket  # imported here so the unit tests do not need it

    for sub in ("ticks", "trades", "rtrades", "runs"):
        os.makedirs(os.path.join(data_dir, sub), exist_ok=True)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    trades_path = os.path.join(data_dir, "trades", run_id + ".csv")
    rtrades_path = os.path.join(data_dir, "rtrades", run_id + ".csv")
    state = {"payout_source": "config"}

    def on_trade(t):
        t = dict(t, run_id=run_id)
        _append(trades_path, TRADE_FIELDS, t)
        print("trade", t["variant"], t["direction"], t["result"], t["profit"], flush=True)

    def on_rtrade(t):
        t = dict(t, run_id=run_id)
        _append(rtrades_path, RTRADE_FIELDS, t)
        print("rtrade", t["variant"], t["direction"], t["result"], t["r"], flush=True)

    trader = PaperTrader(stake=stake, payout=payout, on_trade=on_trade)
    rtrader = RTrader(on_trade=on_rtrade)
    live_ticks = []
    start = time.time()
    deadline = start + minutes * 60
    signal.signal(signal.SIGTERM, _on_signal)
    signal.signal(signal.SIGINT, _on_signal)
    backoff = 1
    attempt = 0

    try:
        while time.time() < deadline:
            ws = None
            try:
                url = WS_URLS[attempt % len(WS_URLS)].format(app_id=app_id)
                attempt += 1
                print("connecting:", url, flush=True)
                ws = websocket.create_connection(url, timeout=20)
                ws.send(json.dumps({"ticks_history": symbol, "end": "latest", "count": 5000,
                                    "style": "ticks", "subscribe": 1}))
                ws.send(json.dumps({"proposal": 1, "amount": stake, "basis": "stake",
                                    "contract_type": "CALL", "currency": "USD",
                                    "duration": 5, "duration_unit": "t", "underlying_symbol": symbol}))
                backoff = 1
                last_ping = time.time()
                while time.time() < deadline:
                    if time.time() - last_ping >= 30:
                        ws.send(json.dumps({"ping": 1}))  # keeps the connection from going idle
                        last_ping = time.time()
                    msg = json.loads(ws.recv())
                    if msg.get("error"):
                        print("api error:", msg["error"].get("code"), msg["error"].get("message"), flush=True)
                        if "ticks_history" in (msg.get("echo_req") or {}):
                            # no history on this feed: fall back to a plain tick stream (slower warm-up)
                            ws.send(json.dumps({"ticks": symbol, "subscribe": 1}))
                        continue  # keep going; the 20 second read timeout reconnects if ticks stop
                    kind = msg.get("msg_type")
                    if kind == "history":
                        h = msg["history"]
                        for e, p in zip(h["times"], h["prices"]):
                            trader.feed(int(e), float(p), trading=False)
                            rtrader.feed(int(e), float(p), trading=False)
                        print("warm-up ticks:", len(h["times"]), flush=True)
                    elif kind == "tick":
                        e, p = int(msg["tick"]["epoch"]), float(msg["tick"]["quote"])
                        trader.feed(e, p, trading=True)
                        rtrader.feed(e, p, trading=True)
                        live_ticks.append((e, p))
                    elif kind == "proposal":
                        pr = msg["proposal"]
                        trader.stake = float(pr["ask_price"])
                        trader.payout = float(pr["payout"])
                        state["payout_source"] = "deriv proposal"
                        print("contract: stake", trader.stake, "payout", trader.payout, flush=True)
            except _Stop:
                raise
            except Exception as exc:  # reconnect; trader keeps its state and refills from history
                print("connection problem:", repr(exc)[:200], flush=True)
                time.sleep(backoff)
                backoff = min(backoff * 2, 30)
            finally:
                if ws is not None:
                    try:
                        ws.close()
                    except Exception:
                        pass
    except _Stop:
        print("stopped by signal", flush=True)
    finally:
        if live_ticks:
            with gzip.open(os.path.join(data_dir, "ticks", run_id + ".csv.gz"), "wt") as f:
                f.write("epoch,price\n")
                for e, p in live_ticks:
                    f.write("%d,%s\n" % (e, p))
        _append(os.path.join(data_dir, "runs", run_id + ".csv"), RUN_FIELDS, {
            "run_id": run_id, "start_epoch": int(start), "end_epoch": int(time.time()),
            "live_ticks": len(live_ticks), "stake": trader.stake, "payout": trader.payout,
            "payout_source": state["payout_source"]})
        print("run finished, live ticks:", len(live_ticks), flush=True)
    if not live_ticks:
        raise SystemExit("no live ticks received: failing the run on purpose")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=340)
    ap.add_argument("--symbol", default="1HZ75V")
    ap.add_argument("--app-id", default="1089")
    ap.add_argument("--stake", type=float, default=0.35)
    ap.add_argument("--payout", type=float, default=0.66, help="fallback total payout for the stake")
    ap.add_argument("--data-dir", default="data")
    a = ap.parse_args()
    run(a.minutes, a.symbol, a.app_id, a.stake, a.payout, a.data_dir)


if __name__ == "__main__":
    main()

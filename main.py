#!/usr/bin/env python3
"""Grok Meme Coin Trading Desk – CLI"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from loguru import logger
import config
from backend.engine import engine
from backend.database import init_db, seed_bots


def setup_logging():
    logger.remove()
    logger.add(sys.stderr, level=config.LOG_LEVEL,
               format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | {message}")
    logger.add(config.LOGS_DIR / "desk_{time:YYYY-MM-DD}.log", rotation="1 day", retention="14 days", level="DEBUG")


def cmd_init(_):
    init_db()
    seed_bots()
    engine.bootstrap()
    print("Ready.")


def cmd_cycle(args):
    engine.bootstrap()
    result = engine.run_cycle(do_cut_check=args.cut, run_pipeline=args.pipeline)
    print(result)
    state = engine.get_desk_state()
    print(f"Equity: ${state['summary']['current_total']:.2f}")
    for s in state["standings"]:
        print(f"  {s['name']}: ${s['equity']:.2f} {'OUT' if s['is_eliminated'] else 'IN'}")


def cmd_cut(_):
    engine.bootstrap()
    engine.fetch_market()
    print(engine.force_royale_cut() or "No cut")


def cmd_dashboard(_):
    import subprocess
    app = ROOT / "dashboard" / "app.py"
    subprocess.run([sys.executable, "-m", "streamlit", "run", str(app), "--server.headless", "true"])


def main():
    setup_logging()
    p = argparse.ArgumentParser(description="Grok Meme Coin Trading Desk")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("init").set_defaults(func=cmd_init)
    c = sub.add_parser("cycle")
    c.add_argument("--cut", action="store_true")
    c.add_argument("--pipeline", action="store_true")
    c.set_defaults(func=cmd_cycle)
    sub.add_parser("cut").set_defaults(func=cmd_cut)
    sub.add_parser("dashboard").set_defaults(func=cmd_dashboard)
    args = p.parse_args()
    if not args.command:
        p.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()

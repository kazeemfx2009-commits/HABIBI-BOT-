"""
Configuration for Grok Meme Coin Trading Desk.
Loads from environment variables with sensible defaults.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

DATABASE_PATH = os.getenv("DATABASE_PATH", str(DATA_DIR / "trading_desk.db"))

# xAI / Grok
XAI_API_KEY = os.getenv("XAI_API_KEY", "")
XAI_BASE_URL = "https://api.x.ai/v1"
XAI_MODEL = os.getenv("XAI_MODEL", "grok-4-1-fast-reasoning")

# Market Data - DexScreener (free, no key)
DEXSCREENER_BASE = "https://api.dexscreener.com/latest/dex"

# Virtual Trading / Royale
STARTING_BALANCE_PER_BOT = float(os.getenv("STARTING_BALANCE_PER_BOT", "50.0"))
ROYALE_CUT_INTERVAL_HOURS = int(os.getenv("ROYALE_CUT_INTERVAL_HOURS", "1"))
ROYALE_START_HOUR = int(os.getenv("ROYALE_START_HOUR", "10"))  # local or UTC decide later
ROYALE_END_HOUR = int(os.getenv("ROYALE_END_HOUR", "18"))
MAX_POSITION_PCT = float(os.getenv("MAX_POSITION_PCT", "0.60"))  # max % of cash per trade
MIN_LIQUIDITY_USD = 5000.0  # filter low liquidity
MIN_VOLUME_24H = 1000.0

# Bot names matching the video style
BOT_NAMES = [
    "Runner",
    "Sniper",
    "Momentum",
    "Grad",
    "Dip Buyer",
    "Trending",
]

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Safety: never allow real wallet keys
ALLOW_REAL_TRADING = False  # Hardcoded false. Virtual only.

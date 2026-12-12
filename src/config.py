from pathlib import Path

# ==================================================
# PROJECT INFORMATION
# ==================================================

PROJECT_NAME = "US Multi-Asset Quantitative Research"

PROJECT_VERSION = "0.1.0"

DATABASE_NAME = "us_multi_asset_quant_db"


# ==================================================
# PROJECT DIRECTORIES
# ==================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

NOTEBOOK_DIR = BASE_DIR / "notebooks"

REPORT_DIR = BASE_DIR / "reports"

# ==================================================
# RESEARCH CONFIGURATION
# ==================================================

START_DATE = "2015-01-01"

END_DATE = None

FREQUENCY = "1d"

TARGET_ASSET = "SPY"

# ==================================================
# RESEARCH UNIVERSE
# ==================================================

YAHOO_TICKERS = {
    "SPY": "SPY",
    "TLT": "TLT",
    "GLD": "GLD",
    "VIX": "^VIX",
}

FRED_SERIES = {
    "US10Y": "DGS10",
}

RESEARCH_UNIVERSE = {
    **YAHOO_TICKERS,
    **FRED_SERIES,
}
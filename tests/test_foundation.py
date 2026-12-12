import sys
import importlib
from pathlib import Path

from src.config import (
    BASE_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    NOTEBOOK_DIR,
    REPORT_DIR,
    PROJECT_NAME,
    DATABASE_NAME,
    RESEARCH_UNIVERSE,
    START_DATE,
    FREQUENCY,
    TARGET_ASSET,
)


# ==================================================
# TEST 01 - VIRTUAL ENVIRONMENT
# ==================================================

def test_virtual_environment():

    assert sys.prefix != sys.base_prefix

    assert Path(sys.prefix).resolve() == (
        BASE_DIR / ".venv"
    ).resolve()


# ==================================================
# TEST 02 - PROJECT DIRECTORIES
# ==================================================

def test_project_directories():

    directories = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        NOTEBOOK_DIR,
        REPORT_DIR,
        BASE_DIR / "src",
        BASE_DIR / "tests",
        BASE_DIR / "docs",
    ]

    for directory in directories:

        assert directory.is_dir(), (
            f"Directory not found: {directory}"
        )


# ==================================================
# TEST 03 - RESEARCH CONFIGURATION
# ==================================================

def test_research_configuration():

    assert PROJECT_NAME

    assert DATABASE_NAME == "us_multi_asset_quant_db"

    assert START_DATE == "2015-01-01"

    assert FREQUENCY == "1d"

    assert TARGET_ASSET == "SPY"

    expected_universe = {
        "SPY": "SPY",
        "TLT": "TLT",
        "GLD": "GLD",
        "VIX": "^VIX",
        "US10Y": "DGS10",
    }

    assert RESEARCH_UNIVERSE == expected_universe


# ==================================================
# TEST 04 - DEPENDENCIES
# ==================================================

def test_required_libraries():

    libraries = [
        "pandas",
        "numpy",
        "yfinance",
        "requests",
        "sqlalchemy",
        "pymysql",
        "dotenv",
        "matplotlib",
        "seaborn",
        "sklearn",
        "streamlit",
        "ipykernel",
        "pytest",
    ]

    for library in libraries:

        module = importlib.import_module(library)

        assert module is not None


# ==================================================
# TEST 05 - PROJECT FILES
# ==================================================

def test_required_files():

    files = [
        "README.md",
        "requirements.in",
        "requirements.txt",
        ".gitignore",
        ".env.example",
        "main.py",
        "src/config.py",
        "src/__init__.py",
        "docs/research_design.md",
        "notebooks/01_foundation.ipynb",
    ]

    for file in files:

        path = BASE_DIR / file

        assert path.is_file(), (
            f"File not found: {path}"
        )

    assert (
        BASE_DIR / "requirements.txt"
    ).stat().st_size > 0


# ==================================================
# TEST 06 - APPLICATION ENTRY POINT
# ==================================================

def test_application_entry_point():

    application = importlib.import_module("main")

    assert callable(application.main)
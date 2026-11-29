
import json
from pathlib import Path

import pandas as pd


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Gold data directory
GOLD_DIR = BASE_DIR / "lakehouse" / "gold"


def load_executive_kpis():
    """Load pre-computed executive KPIs."""
    file_path = GOLD_DIR / "gold_executive_kpis.json"

    if not file_path.exists():
        raise FileNotFoundError(f"KPI file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_pharma_catalog():
    """Load pharmaceutical catalog analytics."""
    file_path = GOLD_DIR / "gold_pharma_catalog_analytics.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"Catalog file not found: {file_path}")

    return pd.read_parquet(file_path)


def load_recall_analytics():
    """Load pharmaceutical recall risk analytics."""
    file_path = GOLD_DIR / "gold_recall_supply_risk_kpis.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"Recall file not found: {file_path}")

    return pd.read_parquet(file_path)

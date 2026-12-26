
import json
from pathlib import Path

import pandas as pd


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Medallion & RAG data directories
GOLD_DIR = BASE_DIR / "lakehouse" / "gold"
SILVER_DIR = BASE_DIR / "lakehouse" / "silver"
RAG_DIR = BASE_DIR / "rag"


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


def load_silver_ndc():
    """Load Silver validated openFDA NDC products."""
    file_path = SILVER_DIR / "silver_openfda_ndc.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"Silver NDC file not found: {file_path}")

    return pd.read_parquet(file_path)


def load_silver_enforcement():
    """Load Silver validated openFDA recall enforcement records."""
    file_path = SILVER_DIR / "silver_openfda_enforcement.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"Silver enforcement file not found: {file_path}")

    return pd.read_parquet(file_path)


def load_quarantine_records():
    """Load Silver quarantined records with explicit reason codes."""
    file_path = SILVER_DIR / "silver_quarantine_records.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"Quarantine file not found: {file_path}")

    return pd.read_parquet(file_path)


def load_data_quality_report():
    """Load Silver data quality audit report."""
    file_path = SILVER_DIR / "data_quality_report.json"

    if not file_path.exists():
        raise FileNotFoundError(f"Data quality report not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_rag_metadata():
    """Load verified RAG extraction, chunking, embedding, and evaluation metadata."""
    paths = {
        "extraction": RAG_DIR / "extraction" / "extraction_report.json",
        "chunking": RAG_DIR / "chunking" / "chunking_report.json",
        "embeddings": RAG_DIR / "chunking" / "embeddings_report.json",
        "evaluation": RAG_DIR / "evaluation" / "rag_evaluation_report.json",
    }
    metadata = {}
    for key, path in paths.items():
        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                metadata[key] = json.load(file)
    if not metadata:
        raise FileNotFoundError(f"RAG metadata reports not found under: {RAG_DIR}")
    return metadata


import pytest
from fastapi.testclient import TestClient

from api.main import app
import api.main as api_main
import api.data_loader as data_loader

client = TestClient(app)


# -------------------------
# Basic API Tests
# -------------------------

def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_dashboard_kpis_endpoint():
    response = client.get("/api/v1/dashboard/kpis")

    assert response.status_code == 200

    data = response.json()

    assert "catalog_kpis" in data
    assert "recall_kpis" in data


def test_catalog_endpoint():
    response = client.get("/api/v1/catalog")

    assert response.status_code == 200

    data = response.json()

    assert data["total_records"] > 0
    assert len(data["data"]) > 0


def test_recalls_endpoint():
    response = client.get("/api/v1/recalls")

    assert response.status_code == 200

    data = response.json()

    assert data["total_records"] > 0
    assert len(data["data"]) > 0


def test_rag_endpoint():
    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?",
            "top_k": 3,
            "min_score": 0.25
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "answered"
    assert data["answer"]
    assert data["sources"]


# -------------------------
# API Error Handling Tests
# -------------------------

def test_dashboard_kpis_error(monkeypatch):

    def raise_error():
        raise RuntimeError("Test error")

    monkeypatch.setattr(
        api_main,
        "load_executive_kpis",
        raise_error
    )

    response = client.get("/api/v1/dashboard/kpis")

    assert response.status_code == 500
    assert "Could not load dashboard KPIs" in response.json()["detail"]


def test_catalog_error(monkeypatch):

    def raise_error():
        raise RuntimeError("Test error")

    monkeypatch.setattr(
        api_main,
        "load_pharma_catalog",
        raise_error
    )

    response = client.get("/api/v1/catalog")

    assert response.status_code == 500
    assert "Could not load pharma catalog" in response.json()["detail"]


def test_recalls_error(monkeypatch):

    def raise_error():
        raise RuntimeError("Test error")

    monkeypatch.setattr(
        api_main,
        "load_recall_analytics",
        raise_error
    )

    response = client.get("/api/v1/recalls")

    assert response.status_code == 500
    assert "Could not load recall analytics" in response.json()["detail"]


def test_rag_error(monkeypatch):

    def raise_error(**kwargs):
        raise RuntimeError("Test error")

    monkeypatch.setattr(
        api_main,
        "ask_question",
        raise_error
    )

    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "Test question",
            "top_k": 3,
            "min_score": 0.25
        }
    )

    assert response.status_code == 500
    assert "RAG question failed" in response.json()["detail"]


# -------------------------
# Data Loader Error Tests
# -------------------------

def test_missing_executive_kpis_file(monkeypatch, tmp_path):

    monkeypatch.setattr(data_loader, "GOLD_DIR", tmp_path)

    with pytest.raises(FileNotFoundError):
        data_loader.load_executive_kpis()


def test_missing_catalog_file(monkeypatch, tmp_path):

    monkeypatch.setattr(data_loader, "GOLD_DIR", tmp_path)

    with pytest.raises(FileNotFoundError):
        data_loader.load_pharma_catalog()


def test_missing_recalls_file(monkeypatch, tmp_path):

    monkeypatch.setattr(data_loader, "GOLD_DIR", tmp_path)

    with pytest.raises(FileNotFoundError):
        data_loader.load_recall_analytics()

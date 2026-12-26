
import pytest
import requests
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


# -------------------------
# RAG Guardrails & Gemini Synthesis Tests
# -------------------------

def test_rag_medical_advice_guardrail():
    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "What is the best drug for face acne?",
            "top_k": 3,
            "min_score": 0.25,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "no_answer"
    assert data["generation_mode"] == "guardrail"
    assert data["sources"] == []
    assert "does not provide personal medical recommendations" in data["answer"]


def test_rag_gemini_synthesis_mocked(monkeypatch):
    captured = {}

    class FakeResponse:
        status_code = 200

        def json(self):
            return {
                "candidates": [
                    {
                        "content": {
                            "parts": [
                                {
                                    "text": (
                                        "Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016) "
                                        "was recalled due to lack of sterility assurance "
                                        "[DOC-FDA-ENF-20261102, p. 1]."
                                    )
                                }
                            ]
                        }
                    }
                ]
            }

    def fake_post(url, headers=None, json=None, timeout=None):
        captured["url"] = url
        captured["headers"] = headers or {}
        captured["json"] = json
        captured["timeout"] = timeout
        return FakeResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?",
            "top_k": 3,
            "min_score": 0.25,
            "gemini_api_key": "fake-valid-gemini-key",
            "use_llm": True,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "answered"
    assert data["generation_mode"] == "gemini"
    assert data["llm_notice"] is None
    assert "[DOC-FDA-ENF-20261102, p. 1]" in data["answer"]
    assert len(data["sources"]) >= 1
    assert captured["headers"].get("x-goog-api-key") == "fake-valid-gemini-key"
    assert ":generateContent" in captured["url"]


def test_rag_gemini_vertex_express_aq_key_routing(monkeypatch):
    captured = {}

    class FakeResponse:
        status_code = 200

        def json(self):
            return {
                "candidates": [
                    {
                        "content": {
                            "parts": [
                                {
                                    "text": (
                                        "Progesterone recall (D-321-2016) was caused by lack of "
                                        "sterility assurance [DOC-FDA-ENF-20261102, p. 1]."
                                    )
                                }
                            ]
                        }
                    }
                ]
            }

    def fake_post(url, headers=None, json=None, timeout=None):
        captured["url"] = url
        captured["headers"] = headers or {}
        return FakeResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?",
            "top_k": 3,
            "min_score": 0.25,
            "gemini_api_key": "AQ.FakeVertexExpressKey123",
            "use_llm": True,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "answered"
    assert data["generation_mode"] == "gemini"
    assert data["llm_notice"] is None
    assert "aiplatform.googleapis.com/v1/publishers/google/models/" in captured["url"]
    assert captured["headers"].get("x-goog-api-key") == "AQ.FakeVertexExpressKey123"


def test_rag_gemini_invalid_key_graceful_fallback(monkeypatch):
    class FakeErrorResponse:
        status_code = 400

        def json(self):
            return {"error": {"code": 400, "message": "API key not valid."}}

    def fake_post(url, headers=None, json=None, timeout=None):
        return FakeErrorResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    response = client.post(
        "/api/v1/rag/ask",
        json={
            "query": "What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?",
            "top_k": 3,
            "min_score": 0.25,
            "gemini_api_key": "invalid-gemini-key",
            "use_llm": True,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "answered"
    assert data["generation_mode"] == "extractive"
    assert data["llm_notice"] is not None
    assert "Gemini API unavailable" in data["llm_notice"]
    assert "Sterility" in data["answer"]
    assert len(data["sources"]) >= 1


# -------------------------
# Silver Lakehouse & RAG Metadata Endpoints
# -------------------------

def test_ndc_products_endpoint():
    response = client.get("/api/v1/ndc-products")

    assert response.status_code == 200
    data = response.json()
    assert data["total_records"] == 97
    assert len(data["data"]) == 97


def test_enforcement_endpoint():
    response = client.get("/api/v1/enforcement")

    assert response.status_code == 200
    data = response.json()
    assert data["total_records"] == 100
    assert len(data["data"]) == 100


def test_data_quality_endpoint():
    response = client.get("/api/v1/data-quality")

    assert response.status_code == 200
    data = response.json()
    assert data["report"]["zero_silent_drop_policy_verified"] is True
    assert len(data["quarantine_records"]) == 3


def test_rag_metadata_endpoint():
    response = client.get("/api/v1/rag/metadata")

    assert response.status_code == 200
    data = response.json()
    assert data["chunking"]["total_chunks_generated"] == 390
    assert data["evaluation"]["metrics"]["overall_status_accuracy"] == 1.0

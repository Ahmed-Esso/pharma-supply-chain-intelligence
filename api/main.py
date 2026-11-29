
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from rag.retrieval import ask_question

from api.data_loader import (
    load_executive_kpis,
    load_pharma_catalog,
    load_recall_analytics,
)

class RAGQuestion(BaseModel):
    query: str
    top_k: int = Field(default=3, ge=1, le=10)
    min_score: float = Field(default=0.25, ge=0, le=1)
    gemini_api_key: str | None = None
    use_llm: bool = True

app = FastAPI(
    title="Pharma Supply Chain Intelligence API",
    description="Backend API for Pharma Supply Chain Analytics",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Pharma Supply Chain Intelligence API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is working successfully!"
    }


@app.get("/api/v1/dashboard/kpis")
def get_dashboard_kpis():
    try:
        return load_executive_kpis()
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not load dashboard KPIs: {str(error)}"
        )


@app.get("/api/v1/catalog")
def get_pharma_catalog():
    try:
        df = load_pharma_catalog()
        return {
            "total_records": len(df),
            "data": df.to_dict(orient="records")
        }
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not load pharma catalog: {str(error)}"
        )


@app.get("/api/v1/recalls")
def get_recall_analytics():
    try:
        df = load_recall_analytics()
        return {
            "total_records": len(df),
            "data": df.to_dict(orient="records")
        }
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not load recall analytics: {str(error)}"
        )




@app.post("/api/v1/rag/ask")
def ask_rag_question(request: RAGQuestion):
    try:
        return ask_question(
            query=request.query,
            top_k=request.top_k,
            min_score=request.min_score,
            gemini_api_key=request.gemini_api_key,
            use_llm=request.use_llm,
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"RAG question failed: {str(error)}"
        )

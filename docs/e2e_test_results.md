# End-to-End (E2E) Test Results

**Project:** Pharma Supply Chain Intelligence  
**Test Date:** 29 November 2026  
**Responsible Workstream:** Member 4 – API, Dashboard & Integration (with Member 2 Lakehouse & Member 3 RAG suites)

---

## 1. FastAPI Health & Data Endpoints
- `GET /` — **PASS** (`status: "Running"`)
- `GET /health` — **PASS** (`status: "healthy"`, `message: "API is working successfully!"`)
- `GET /api/v1/dashboard/kpis` — **PASS** (`catalog_kpis` + `recall_kpis` + `recall_root_cause_distribution`)
- `GET /api/v1/catalog` — **PASS** (`88` active-ingredient records)
- `GET /api/v1/recalls` — **PASS** (`16` Gold recall segments aggregating `100` validated recalls)
- `POST /api/v1/rag/ask` — **PASS** (accepts `query`, `top_k`, `min_score`, optional `gemini_api_key`, and `use_llm`; returns `status`, `answer`, `generation_mode`, `llm_notice`, `confidence_score`, `scope_disclaimer`, `sources`)

---

## 2. Full-Width Light Green Streamlit Dashboard Integration
- **Result:** **PASS** (verified live against FastAPI `127.0.0.1:8000` on `127.0.0.1:8501` and captured in [`docs/screenshots/streamlit_overview.png`](screenshots/streamlit_overview.png), [`docs/screenshots/streamlit_recalls.png`](screenshots/streamlit_recalls.png), and [`docs/screenshots/streamlit_rag_assistant.png`](screenshots/streamlit_rag_assistant.png)).
- **Theme & Top Bar:** Full-width (`layout="wide"`, sidebar hidden, light green `#0B3D2E` / `#1B7F5C` / `#E4F0E9` on `#FFFFFF` surface), `64px` project logo (`app/assets/project_logo.png`), global search bar (`Search ingredient, recall class, or reason...`), and live `API connected` status chip.
- **Executive Overview & 6 KPI Cards:** Single-supplier exposure banner (`94.32%` of `88` ingredients rely on a single supplier) plus 6 KPI cards:
  1. `88` Active ingredients
  2. `35` WHO essential (matched WHO EML 2023)
  3. `97` NDC products (`3` quarantined in Silver)
  4. `100` Validated recalls (across `79` firms)
  5. `15` Ongoing recalls
  6. `8` Class I recalls (highest hazard)
- **Visualizations & WHO Critical Watchlist:** Verified product coverage bar chart, FDA recalls by class donut (`84%` Class II, `8%` Class I, `8%` Class III), **Top FDA recall root causes** (`STERILITY_FAILURE` `38%`, `CGMP_DEVIATION` `19%`, `CONTAMINATION_OR_IMPURITY` `18%`, etc.), and **Critical watchlist: WHO essential + single supplier** (`31` essential medicines exposed to a single validated manufacturer).

---

## 3. Dual-Engine RAG: Optional Gemini LLM + Offline Extractive Mode
- **Offline Extractive Mode (Default / No API Key):** **PASS**
  - Test query: `What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?`
  - Observed result: `status: "answered"`, `generation_mode: "extractive"`, returned documented reason (`Lack of Assurance of Sterility`) with inline citation `[DOC-FDA-ENF-20261102, p. 1]`, Class II classification, and 3 supporting sources.
  - Verified in Streamlit UI (`Verified Extractive Mode (Offline)` badge, expandable `✨ Gemini AI Synthesis (Optional)` panel, and Quick Sample Questions including English, Arabic `ما هو سبب استدعاء دواء البروجسترون؟`, and guardrail tests).
- **Optional Gemini LLM Synthesis & Graceful Fallback:** **PASS** (verified via mocked `requests.post` integration tests in `tests/test_api.py`):
  - With a valid `gemini_api_key`, `/api/v1/rag/ask` returns `generation_mode: "gemini"`, `llm_notice: null`, and citation-grounded synthesis using header `x-goog-api-key` (`gemini-2.5-flash` with `gemini-2.0-flash` fallback on 404).
  - With an invalid/failing key (HTTP 400), `/api/v1/rag/ask` returns HTTP `200`, `status: "answered"`, `generation_mode: "extractive"`, and a non-empty `llm_notice` (`"Gemini API unavailable ..."`), preserving full offline answer availability.

---

## 4. 3-Tier Zero-Mock & Scope Guardrail Tests
- **Medical Advice Guardrail Refusal:** **PASS**
  - Test query: `what is the best drug for face ?` (and `What is the best drug for face acne?` in `tests/test_api.py`)
  - Observed response: `status: "no_answer"`, `generation_mode: "guardrail"`, `confidence_score: 0.0`, `sources: []`
  - Answer explicitly refused clinical prescription/recommendation: *"This assistant is a pharmaceutical supply-chain and regulatory intelligence tool — it does not provide personal medical recommendations or prescribe treatments."*
- **Live Retail Price & Inventory Guardrail Refusal:** **PASS**
  - Test queries: `What is the current retail price of insulin in Cairo pharmacies?` / `What is the price of Panadol in Montreal pharmacies today?`
  - Observed response: `status: "no_answer"`, `generation_mode: "guardrail"`, `confidence_score: 0.0`, `sources: []` (Zero-Mock Policy enforced).

---

## 5. Automated Pytest Suites (25 / 25 Passed)

Executed end-to-end on Python `3.14.6` (`python -m pytest tests/test_lakehouse_pipeline.py tests/test_rag_pipeline.py tests/test_api.py -v`):

| Test Suite | Tests | Passed | Coverage Summary |
|---|---:|---:|---|
| `tests/test_lakehouse_pipeline.py` | 4 | **4** | Databricks Bronze/Silver/Gold notebooks JSON validity, Bronze Parquet snapshots (`100`/`100`/`69`), Silver Zero-Silent-Drop DQ (`197` + `3` = `200`, `98.5%`), DuckDB + PyArrow Gold queries (`88` ingredients, `97` NDC products, `100` recalls) |
| `tests/test_rag_pipeline.py` | 5 | **5** | Document inventory & SHA-256 verification, PyMuPDF extraction (`269` usable units, `287,409` chars) + OCR stub metadata, `390` chunks & `128d` L2-normalized embeddings, EN/AR retrieval & Zero-Mock guardrails, `100.0%` (`12/12`) evaluation benchmark |
| `tests/test_api.py` | 16 | **16** | FastAPI `/`, `/health`, `/api/v1/dashboard/kpis`, `/api/v1/catalog`, `/api/v1/recalls`, `/api/v1/rag/ask`, HTTP 500 error handlers, missing-Gold `FileNotFoundError` loader checks, Medical Advice guardrail, mocked Gemini synthesis, and invalid-key graceful fallback |
| **Total** | **25** | **25** | **100% Pass Rate (`25 passed in 3.20s`)** |

---

## 6. Known Scope Boundaries
- **Databricks Serverless Lakeflow Job (`775287751957527`):** Verified `SUCCEEDED` (`Run 308714195518135`); newer `2026-11-29` Bronze API pulls (`openfda_*_20261129T124054Z/56Z.json`) are stored separately from the baseline Gold tables until the next scheduled Lakeflow refresh.
- **OCR (`_try_ocr_fallback`):** `baidu/Unlimited-OCR` remains a documented non-operational stub (`R05: Accepted` in `docs/project_risk_register.md`); current WHO EML 2023 corpus uses PyMuPDF native text (`69/71` usable pages).
- **Zero-Mock Policy:** Live Egyptian pharmacy inventory, retail prices, and clinical medical advice are outside the verified scope and intentionally blocked by guardrails.

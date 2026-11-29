# End-to-End (E2E) Test Results

**Project:** Pharma Supply Chain Intelligence  
**Test Date:** 29 November 2026  
**Responsible Workstream:** Member 4 – API, Dashboard & Integration

## 1. FastAPI Health Check
- Endpoint: `GET /health`
- Result: PASS
- Observed response: `healthy`
- Message: `API is working successfully!`

## 2. Dashboard and Data API
- `GET /api/v1/dashboard/kpis` — PASS
- `GET /api/v1/catalog` — PASS (88 records)
- `GET /api/v1/recalls` — PASS (16 Gold segments)

## 3. Streamlit to FastAPI Integration
- Result: PASS
- The Streamlit dashboard successfully retrieved data from the running FastAPI service.
- Dashboard charts, theme switching, responsive layout, catalog search/filters, and recall class filters were manually checked.

## 4. RAG Supported-Question Test
- Result: PASS
- Test question: `What caused the recall of Progesterone 100 mg/mL in Corn Oil Injection (D-321-2016)?`
- The assistant returned the documented reason: Lack of Assurance of Sterility.
- Recall classification: Class II.
- Confidence: 72%.
- Three supporting sources were displayed, including the primary recall document and page citation.

## 5. Zero-Mock / Out-of-Scope Test
- Result: PASS
- Test question: `What is the current retail price of insulin in Cairo pharmacies?`
- The assistant returned no fabricated price or inventory information.
- Confidence: 0%.
- Supporting sources: None.
- The response explicitly stated that the verified WHO EML 2023 and U.S. openFDA snapshots do not provide live pharmacy inventory or retail prices.

## 6. API Error-Handling Tests
- Result: PASS
- Seven targeted API error-handling and missing-Gold-file tests passed.
- Observed result: `7 passed, 6 deselected`.

## 7. Scope and Limitations
- The tests validate the current API, dashboard integration, and RAG behavior against the available project snapshots.
- They do not establish that the Databricks Bronze-to-Silver-to-Gold workflow was freshly executed on the 29 November ingestion snapshots.
- Live Egyptian pharmacy prices and stock levels are outside the verified data scope.
- OCR implementation is not included in the current delivery.

## 8. Overall Result
The Member 4 API, dashboard, and integration checks passed for the tested scenarios. Remaining cross-team data-pipeline and RAG quality risks must be tracked separately in the project risk register.

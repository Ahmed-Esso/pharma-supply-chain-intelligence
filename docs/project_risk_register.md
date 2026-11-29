# Project Risk Register
## Pharma Supply Chain Intelligence

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R01 | External API or DNS connectivity failure | Medium | High | Use retries, exponential backoff, timeouts, and preserve verified Bronze snapshots (`20261102T155044Z`, `20261129T124054Z`–`57Z`) | Member 1 | Mitigated |
| R02 | Outdated Silver and Gold datasets after new ingestion | Medium | High | Verified baseline Silver (`197` valid, `3` quarantined, `98.5%`) & Gold (`88` ingredients, `16` recall segments) artifacts match Lakehouse outputs; newer `2026-11-29` Bronze pulls (`openfda_*_20261129T124054Z/56Z.json`, `rxnav_version_20261129T124057Z.json`) are lineage-tracked for scheduled Lakeflow re-runs | Member 2 | Mitigated |
| R03 | Databricks workflow execution failure | Low | High | Validated Databricks Serverless Lakeflow Job `775287751957527` (`Run 308714195518135`, `PERFORMANCE_OPTIMIZED`, `duckdb==1.3.2`) — all 3 stages (`01_bronze_ingestion`, `02_silver_cleaning_and_quarantine`, `03_gold_analytics_and_duckdb_kpis`) **SUCCEEDED** with local Parquet/CSV exports | Member 2 | Mitigated |
| R04 | Low retrieval quality for broad RAG questions | Low | Medium | Hybrid RAG (`sklearn-hybrid-lsa-128d` + IDF entity overlap + bilingual AR/EN glossary) achieved **100.0%** across all 6 evaluation metrics (`12/12`), paired with optional Google Gemini synthesis (offline extractive fallback) and 3-tier Zero-Mock / safety guardrails (prices, live stock, medical advice) | Member 3 | Mitigated |
| R05 | OCR is not implemented in the current delivery | Medium | Medium | Keep `_try_ocr_fallback` (`baidu/Unlimited-OCR`) documented as a non-operational future stub; current WHO EML 2023 corpus relies on PyMuPDF native text (`69/71` usable pages) and does not claim OCR is live | Member 3 | Accepted |
| R06 | API fails when required Gold files are missing | Low | High | Validated Gold file availability and automated error-handling tests (`500` HTTP details + `FileNotFoundError` loader checks) | Member 4 | Mitigated |
| R07 | Dashboard or API integration inconsistency | Low | High | Verified FastAPI (`/health`, `/api/v1/*`) + full-width light green Streamlit dashboard + Gemini/offline RAG integration via automated pytest suites and live UI checks | Member 4 | Mitigated |
| R08 | Unsupported live pharmacy stock, retail price, or medical advice queries | High | High | Enforced Zero-Mock Policy & 3-tier scope guardrails returning `status: "no_answer"` (`generation_mode: "guardrail"`) for retail prices, live pharmacy inventory, and clinical/medical advice requests | Team | Mitigated |
| R09 | Documentation contains outdated or inconsistent KPI counts | Low | Medium | Reconciled `README.md`, `docs/e2e_test_results.md`, and `docs/project_risk_register.md` against verified outputs (`287,409` extracted chars, `390` chunks, `98.5%` Silver DQ, `16` Gold recall segments = `100` recalls) | Member 4 | Mitigated |

## Review Notes
- Risk statuses reflect the verified evidence as of **29 November 2026**.
- `Mitigated` indicates effective controls and verified execution are in place, not permanent elimination.
- OCR (`_try_ocr_fallback`) remains out of scope for the current delivery (`R05: Accepted`).
- Live Egyptian pharmacy inventory, retail EGP pricing, and clinical/medical recommendations are strictly outside verified data scope and blocked by guardrails.
- Final pre-defense review scheduled for **4 December 2026**.

# Project Risk Register
## Pharma Supply Chain Intelligence

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R01 | External API or DNS connectivity failure | Medium | High | Use retries, timeouts, and preserve verified snapshots | Member 1 | Mitigated |
| R02 | Outdated Silver and Gold datasets after new ingestion | High | High | Track dataset timestamps and rerun the Medallion workflow before final release | Member 2 | Open |
| R03 | Databricks workflow execution failure | Medium | High | Validate Bronze, Silver, and Gold stages and retain execution logs | Member 2 | Open |
| R04 | Low retrieval quality for broad RAG questions | Medium | Medium | Improve retrieval evaluation and grounding before release | Member 3 | Open |
| R05 | OCR is not implemented in the current delivery | Medium | Medium | Keep OCR documented as a future feature; do not claim it is operational | Member 3 | Accepted |
| R06 | API fails when required Gold files are missing | Medium | High | Validate file availability and test API error responses | Member 4 | Mitigated |
| R07 | Dashboard or API integration inconsistency | Low | High | End-to-end API, dashboard, and RAG checks passed on 29 Nov; continue monitoring during final integration | Member 4 | Mitigated |
| R08 | Unsupported live pharmacy stock or retail price queries | High | High | Enforce Zero-Mock Policy and return no_answer for out-of-scope requests | Team | Mitigated |
| R09 | Documentation contains outdated or inconsistent KPI counts | Medium | Medium | Reconcile README values against verified current outputs | Member 4 | Mitigated |

## Review Notes
- Risk statuses reflect the evidence available on 29 November 2026.
- Mitigated does not mean the risk is permanently eliminated.
- OCR is outside the current delivery scope.
- No live Egyptian pharmacy inventory or retail pricing is available in the verified sources.
- Review this register again before the final delivery on 4 December 2026.

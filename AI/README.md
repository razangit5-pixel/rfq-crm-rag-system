# RFQ→CRM + Quotation Microservice + RAG — Starter Repo

This repository is a starter kit to implement three tasks:

1. **RFQ → CRM Automation (No-Code / Low-Code)** — blueprint for Zapier/Make automation that ingests incoming RFQ emails and creates records in Google Sheets, Drive and CRM; sends auto-replies and internal alerts.
2. **Quotation Microservice** — FastAPI service exposing `POST /quote` to compute line/prices and produce email drafts (EN/AR). Includes tests and Dockerfile.
3. **RAG Knowledge Base** — Minimal pipeline to ingest documents, index with FAISS (mock embeddings), and query with citations.

## Quick start (local)

### Prerequisites
- Python 3.10+
- pip
- (Optional) Docker

### Run Quotation service locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn quote_service.main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs to see OpenAPI.

### Run tests

```bash
pytest -q
```

### RAG demo (CLI)

```bash
python rag/query.py "What is Tarsheed?" --lang en
```

### Files of interest
- `task1_blueprint.md` — Zapier/Make blueprint and sample JSON templates
- `quote_service/main.py` — FastAPI app
- `rag/` — ingest/query scripts with mock embeddings
- `mocks/` — sample email, sheet rows, CRM mock JSON
- `.env.example` — example environment variables

## Video walkthrough
Record a 3–7 minute walkthrough showing:
1. Start the FastAPI service and call `POST /quote` with the sample payload.
2. Show the sample RFQ email and the mapping to the Google Sheet columns (images/screenshots OK).
3. Run the RAG CLI to answer a question and show citations.

## Notes
- All external integrations are mocked for local runs. When moving to production, replace mocks with real credentials and secure them properly.
- See `SECURITY.md` for a short checklist.

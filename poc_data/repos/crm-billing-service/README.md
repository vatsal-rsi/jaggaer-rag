# crm-billing-service

Internal billing API for CRM deal closure workflows.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8082
```

## Key endpoint

- `POST /internal/v1/invoices/draft` — creates draft invoice for a converted deal.
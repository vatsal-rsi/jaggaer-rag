# crm-deals-api

Node.js/Express service for lead-to-deal conversion.

## Run locally

```bash
npm install
cp .env.example .env
npm run dev
```

Billing service must be running on port 8082 when `autoInvoice` is true.

## Seed leads

| ID | Status |
|----|--------|
| `lead_7f3a9c` | QUALIFIED (happy path) |
| `lead_b2e881` | CONVERTED (409) |
| `lead_91dd04` | DISQUALIFIED (409) |
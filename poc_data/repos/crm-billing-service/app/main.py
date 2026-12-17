"""
CRM Billing Service — internal invoice drafting.

See BILL-088: enterprise high-value deals bypass auto-draft path.
"""

from fastapi import FastAPI, HTTPException

from app.models import (
    CreditNoteRecord,
    CreditNoteRequest,
    DraftInvoiceRequest,
    DraftInvoiceResponse,
    InvoiceStatus,
    PaymentIntentRequest,
    PaymentRecord,
    SubscriptionRecord,
    SubscriptionRequest,
    new_credit_note_id,
    new_invoice_id,
    new_payment_id,
    new_subscription_id,
)

app = FastAPI(title="crm-billing-service", version="1.6.0")

_invoices: dict[str, DraftInvoiceResponse] = {}
_payments: dict[str, PaymentRecord] = {}
_subscriptions: dict[str, SubscriptionRecord] = {}
_credit_notes: dict[str, CreditNoteRecord] = {}

TAX_RATES = [
    {"region": "US-CA", "rate": 0.0725},
    {"region": "US-NY", "rate": 0.08875},
    {"region": "EU-DE", "rate": 0.19},
]


def resolve_invoice_status(account_tier: str, deal_value: float) -> InvoiceStatus:
    tier = account_tier.strip().upper()
    # Not documented in legacy specs (pre-2023): finance gate for large enterprise deals.
    if tier == "ENTERPRISE" and deal_value > 50_000:
        return InvoiceStatus.PENDING_FINANCE_APPROVAL
    return InvoiceStatus.DRAFT


@app.get("/health")
def health():
    return {"status": "ok", "service": "crm-billing-service"}


@app.get("/internal/v1/invoices")
def list_invoices():
    return list(_invoices.values())


@app.post("/internal/v1/invoices/draft", response_model=DraftInvoiceResponse)
def create_draft_invoice(body: DraftInvoiceRequest) -> DraftInvoiceResponse:
    if body.currency.upper() not in {"USD", "EUR", "GBP"}:
        raise HTTPException(status_code=422, detail="Unsupported currency for drafting")

    status = resolve_invoice_status(body.account_tier, body.deal_value)
    invoice_id = new_invoice_id()
    record = DraftInvoiceResponse(
        invoiceId=invoice_id,
        dealId=body.deal_id,
        status=status,
        amount=body.deal_value,
        currency=body.currency.upper(),
    )
    _invoices[invoice_id] = record
    return record


@app.get("/internal/v1/invoices/{invoice_id}", response_model=DraftInvoiceResponse)
def get_invoice(invoice_id: str) -> DraftInvoiceResponse:
    record = _invoices.get(invoice_id)
    if not record:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return record


@app.post("/internal/v1/invoices/{invoice_id}/finalize", response_model=DraftInvoiceResponse)
def finalize_invoice(invoice_id: str) -> DraftInvoiceResponse:
    record = _invoices.get(invoice_id)
    if not record:
        raise HTTPException(status_code=404, detail="Invoice not found")
    if record.status == InvoiceStatus.PENDING_FINANCE_APPROVAL:
        raise HTTPException(
            status_code=409,
            detail="Invoice requires finance approval before finalize",
        )
    record.status = InvoiceStatus.FINALIZED
    _invoices[invoice_id] = record
    return record


@app.post("/internal/v1/invoices/{invoice_id}/approve", response_model=DraftInvoiceResponse)
def approve_invoice(invoice_id: str) -> DraftInvoiceResponse:
    """BILL-102 — finance queue release (still draft until finalize)."""
    record = _invoices.get(invoice_id)
    if not record:
        raise HTTPException(status_code=404, detail="Invoice not found")
    if record.status != InvoiceStatus.PENDING_FINANCE_APPROVAL:
        raise HTTPException(status_code=409, detail="Invoice is not pending approval")
    record.status = InvoiceStatus.DRAFT
    _invoices[invoice_id] = record
    return record


@app.post("/internal/v1/payments/intent", response_model=PaymentRecord)
def create_payment_intent(body: PaymentIntentRequest) -> PaymentRecord:
    invoice = _invoices.get(body.invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    if invoice.status != InvoiceStatus.FINALIZED:
        raise HTTPException(status_code=422, detail="Invoice must be finalized before payment")
    payment_id = new_payment_id()
    record = PaymentRecord(
        paymentId=payment_id,
        invoiceId=invoice.invoice_id,
        status="REQUIRES_CONFIRMATION",
        amount=invoice.amount,
        currency=invoice.currency,
    )
    _payments[payment_id] = record
    return record


@app.get("/internal/v1/payments/{payment_id}", response_model=PaymentRecord)
def get_payment(payment_id: str) -> PaymentRecord:
    record = _payments.get(payment_id)
    if not record:
        raise HTTPException(status_code=404, detail="Payment not found")
    return record


@app.get("/internal/v1/subscriptions")
def list_subscriptions():
    return list(_subscriptions.values())


@app.post("/internal/v1/subscriptions", response_model=SubscriptionRecord)
def create_subscription(body: SubscriptionRequest) -> SubscriptionRecord:
    sub_id = new_subscription_id()
    record = SubscriptionRecord(
        subscriptionId=sub_id,
        accountId=body.account_id,
        planCode=body.plan_code,
        mrr=body.mrr,
        status="ACTIVE",
    )
    _subscriptions[sub_id] = record
    return record


@app.post("/internal/v1/credit-notes", response_model=CreditNoteRecord)
def create_credit_note(body: CreditNoteRequest) -> CreditNoteRecord:
    if body.invoice_id not in _invoices:
        raise HTTPException(status_code=404, detail="Invoice not found")
    cn_id = new_credit_note_id()
    record = CreditNoteRecord(
        creditNoteId=cn_id,
        invoiceId=body.invoice_id,
        amount=body.amount,
        reason=body.reason,
    )
    _credit_notes[cn_id] = record
    return record


@app.get("/internal/v1/tax-rates")
def get_tax_rates():
    return {"items": TAX_RATES}


@app.get("/internal/v1/usage/{account_id}")
def get_account_usage(account_id: str):
    """BILL-115 — synthetic metered usage for expansion revenue stories."""
    return {
        "accountId": account_id,
        "period": "2025-12",
        "apiCalls": 128_400,
        "storageGb": 42.5,
        "overageUsd": 890.0,
    }
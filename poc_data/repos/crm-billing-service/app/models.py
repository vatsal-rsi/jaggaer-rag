from enum import Enum
from typing import Optional
from uuid import uuid4

from pydantic import BaseModel, Field


class InvoiceStatus(str, Enum):
    DRAFT = "DRAFT"
    PENDING_FINANCE_APPROVAL = "PENDING_FINANCE_APPROVAL"
    FINALIZED = "FINALIZED"


class DraftInvoiceRequest(BaseModel):
    deal_id: str = Field(..., alias="dealId")
    lead_id: str = Field(..., alias="leadId")
    deal_value: float = Field(..., gt=0, alias="dealValue")
    currency: str = Field(..., min_length=3, max_length=3)
    account_tier: str = Field(..., alias="accountTier")
    auto_invoice: bool = Field(default=True, alias="autoInvoice")

    model_config = {"populate_by_name": True}


class DraftInvoiceResponse(BaseModel):
    invoice_id: str = Field(..., alias="invoiceId")
    deal_id: str = Field(..., alias="dealId")
    status: InvoiceStatus
    amount: float
    currency: str

    model_config = {"populate_by_name": True}


class PaymentIntentRequest(BaseModel):
    invoice_id: str = Field(..., alias="invoiceId")
    method: str = "ACH"

    model_config = {"populate_by_name": True}


class PaymentRecord(BaseModel):
    payment_id: str = Field(..., alias="paymentId")
    invoice_id: str = Field(..., alias="invoiceId")
    status: str
    amount: float
    currency: str

    model_config = {"populate_by_name": True}


class SubscriptionRequest(BaseModel):
    account_id: str = Field(..., alias="accountId")
    plan_code: str = Field(..., alias="planCode")
    mrr: float = Field(..., gt=0)

    model_config = {"populate_by_name": True}


class SubscriptionRecord(BaseModel):
    subscription_id: str = Field(..., alias="subscriptionId")
    account_id: str = Field(..., alias="accountId")
    plan_code: str = Field(..., alias="planCode")
    mrr: float
    status: str

    model_config = {"populate_by_name": True}


class CreditNoteRequest(BaseModel):
    invoice_id: str = Field(..., alias="invoiceId")
    amount: float = Field(..., gt=0)
    reason: str

    model_config = {"populate_by_name": True}


class CreditNoteRecord(BaseModel):
    credit_note_id: str = Field(..., alias="creditNoteId")
    invoice_id: str = Field(..., alias="invoiceId")
    amount: float
    reason: str

    model_config = {"populate_by_name": True}


def new_invoice_id() -> str:
    return f"inv_{uuid4().hex[:12]}"


def new_payment_id() -> str:
    return f"pay_{uuid4().hex[:12]}"


def new_subscription_id() -> str:
    return f"sub_{uuid4().hex[:12]}"


def new_credit_note_id() -> str:
    return f"cn_{uuid4().hex[:12]}"
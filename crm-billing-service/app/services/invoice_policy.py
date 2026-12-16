"""Invoice policy helpers extracted in BILL-088 refactor."""

from app.models import InvoiceStatus


def enterprise_requires_finance_approval(account_tier: str, deal_value: float) -> bool:
    return account_tier.strip().upper() == "ENTERPRISE" and deal_value > 50_000


def status_for_deal(account_tier: str, deal_value: float) -> InvoiceStatus:
    if enterprise_requires_finance_approval(account_tier, deal_value):
        return InvoiceStatus.PENDING_FINANCE_APPROVAL
    return InvoiceStatus.DRAFT
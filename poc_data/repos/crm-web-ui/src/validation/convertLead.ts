import type { AccountTier } from "../api/leads";

export interface ConvertLeadFormValues {
  dealValue: string;
  currency: string;
  accountTier: AccountTier;
  autoInvoice: boolean;
  taxId: string;
}

export type FieldErrors = Partial<Record<keyof ConvertLeadFormValues, string>>;

const SUPPORTED_CURRENCIES = new Set(["USD", "EUR", "GBP"]);

/** CRM-312 — client-side rules mirror deals-api enterprise policy */
export function validateConvertLeadForm(values: ConvertLeadFormValues): FieldErrors {
  const errors: FieldErrors = {};
  const dealValue = Number(values.dealValue);

  if (values.dealValue.trim() === "" || Number.isNaN(dealValue)) {
    errors.dealValue = "Deal value is required";
  } else if (dealValue <= 0) {
    errors.dealValue = "Deal value must be greater than zero";
  }

  const currency = values.currency.trim().toUpperCase();
  if (!SUPPORTED_CURRENCIES.has(currency)) {
    errors.currency = "Currency must be USD, EUR, or GBP";
  }

  if (values.accountTier === "Enterprise") {
    if (!Number.isNaN(dealValue) && dealValue < 10_000) {
      errors.dealValue = "Enterprise deals require a minimum value of 10,000";
    }
    if (!values.taxId.trim()) {
      errors.taxId = "Tax ID is required for Enterprise accounts";
    }
  }

  return errors;
}
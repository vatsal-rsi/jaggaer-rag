import { Request, Response, NextFunction } from "express";
import { v4 as uuidv4 } from "uuid";
import { z } from "zod";

import { dealsDb } from "../data/deals";
import { leadsDb } from "../data/leads";
import { requestDraftInvoice } from "../services/billingClient";
import type { ConvertLeadResponse, Deal } from "../types";
import { resolveAccountIdForCompany } from "../utils/resolveAccount";

const convertBodySchema = z.object({
  dealValue: z.number().positive(),
  currency: z.string().length(3),
  accountTier: z.enum(["SMB", "Enterprise"]),
  autoInvoice: z.boolean(),
  taxId: z.string().optional(),
});

/**
 * POST /api/v2/leads/:id/convert
 * CRM-215 — orchestrates deal creation and optional billing draft.
 */
export async function convertLead(
  req: Request,
  res: Response,
  next: NextFunction,
): Promise<void> {
  try {
    const leadId = String(req.params.id);
    const lead = leadsDb.get(leadId);
    if (!lead) {
      res.status(404).json({ error: "LEAD_NOT_FOUND", message: `Lead ${leadId} not found` });
      return;
    }

    if (lead.status === "CONVERTED" || lead.status === "DISQUALIFIED") {
      res.status(409).json({
        error: "LEAD_NOT_CONVERTIBLE",
        message: `Lead is ${lead.status} and cannot be converted`,
        currentStatus: lead.status,
      });
      return;
    }

    if (lead.status !== "QUALIFIED") {
      res.status(422).json({
        error: "LEAD_NOT_QUALIFIED",
        message: "Only QUALIFIED leads can be converted to deals",
        currentStatus: lead.status,
      });
      return;
    }

    const parsed = convertBodySchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
      return;
    }

    const { dealValue, currency, accountTier, autoInvoice, taxId } = parsed.data;

    if (accountTier === "Enterprise") {
      if (dealValue < 10_000) {
        res.status(422).json({
          error: "ENTERPRISE_MIN_DEAL_VALUE",
          message: "Enterprise tier requires deal value >= 10000",
        });
        return;
      }
      if (!taxId?.trim()) {
        res.status(422).json({
          error: "ENTERPRISE_TAX_ID_REQUIRED",
          message: "Enterprise tier requires a Tax ID",
        });
        return;
      }
    }

    const deal: Deal = {
      id: `deal_${uuidv4().replace(/-/g, "").slice(0, 12)}`,
      leadId: lead.id,
      accountId: resolveAccountIdForCompany(lead.company),
      name: `${lead.company} — New business`,
      dealValue,
      currency: currency.toUpperCase(),
      accountTier,
      autoInvoice,
      stage: "PROPOSAL",
      createdAt: new Date().toISOString(),
    };

    lead.status = "CONVERTED";
    leadsDb.set(lead.id, lead);
    dealsDb.set(deal.id, deal);

    const response: ConvertLeadResponse = {
      leadId: lead.id,
      leadStatus: lead.status,
      deal,
    };

    if (autoInvoice) {
      const invoice = await requestDraftInvoice(lead, deal);
      response.invoice = {
        invoiceId: invoice.invoiceId,
        status: invoice.status,
        amount: invoice.amount,
        currency: invoice.currency,
      };
    }

    res.status(201).json(response);
  } catch (err) {
    next(err);
  }
}
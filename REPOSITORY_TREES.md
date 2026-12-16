# Repository folder trees

## crm-web-ui

```
crm-web-ui/
├── COMMITS.md
├── README.md
├── index.html
├── package.json
├── tsconfig.json
├── tsconfig.node.json
├── vite.config.ts
└── src/
    ├── App.tsx
    ├── main.tsx
    ├── styles.css
    ├── vite-env.d.ts
    ├── api/
    │   ├── client.ts
    │   ├── leads.ts
    │   ├── deals.ts
    │   ├── accounts.ts
    │   ├── contacts.ts
    │   ├── tasks.ts
    │   ├── invoices.ts
    │   └── dashboard.ts
    ├── components/
    │   ├── AppLayout.tsx
    │   ├── ConvertLeadModal.tsx
    │   └── DataTable.tsx
    ├── pages/
    │   ├── DashboardPage.tsx
    │   ├── LeadsListPage.tsx
    │   ├── LeadDetailPage.tsx
    │   ├── ConvertLeadPage.tsx
    │   ├── DealsPipelinePage.tsx
    │   ├── DealDetailPage.tsx
    │   ├── AccountsPage.tsx
    │   ├── AccountDetailPage.tsx
    │   ├── ContactsPage.tsx
    │   ├── TasksPage.tsx
    │   ├── InvoicesPage.tsx
    │   ├── SettingsPage.tsx
    │   └── HomePage.tsx
    └── validation/
        └── convertLead.ts
```

## crm-deals-api

```
crm-deals-api/
├── COMMITS.md
├── README.md
├── .env.example
├── package.json
├── tsconfig.json
└── src/
    ├── index.ts
    ├── types.ts
    ├── controllers/
    │   └── leadConversionController.ts
    ├── data/
    │   ├── leads.ts
    │   ├── deals.ts
    │   ├── accounts.ts
    │   ├── contacts.ts
    │   ├── tasks.ts
    │   └── activities.ts
    ├── routes/
    │   ├── leads.ts
    │   ├── deals.ts
    │   ├── accounts.ts
    │   ├── contacts.ts
    │   ├── tasks.ts
    │   ├── pipeline.ts
    │   ├── reports.ts
    │   ├── users.ts
    │   ├── invoices.ts
    │   └── webhooks.ts
    ├── services/
    │   ├── billingClient.ts
    │   ├── pipelineService.ts
    │   └── reportingService.ts
    └── utils/
        └── resolveAccount.ts
```

## crm-billing-service

```
crm-billing-service/
├── COMMITS.md
├── README.md
├── requirements.txt
└── app/
    ├── __init__.py
    ├── main.py
    ├── models.py
    └── services/
        ├── __init__.py
        └── invoice_policy.py
```
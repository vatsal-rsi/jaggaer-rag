import { Navigate, Route, Routes } from "react-router-dom";

import { AppLayout } from "./components/AppLayout";
import { AccountDetailPage } from "./pages/AccountDetailPage";
import { AccountsPage } from "./pages/AccountsPage";
import { ContactsPage } from "./pages/ContactsPage";
import { ConvertLeadPage } from "./pages/ConvertLeadPage";
import { DashboardPage } from "./pages/DashboardPage";
import { DealDetailPage } from "./pages/DealDetailPage";
import { DealsPipelinePage } from "./pages/DealsPipelinePage";
import { HomePage } from "./pages/HomePage";
import { InvoicesPage } from "./pages/InvoicesPage";
import { LeadDetailPage } from "./pages/LeadDetailPage";
import { LeadsListPage } from "./pages/LeadsListPage";
import { SettingsPage } from "./pages/SettingsPage";
import { TasksPage } from "./pages/TasksPage";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route element={<AppLayout />}>
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/leads" element={<LeadsListPage />} />
        <Route path="/leads/:id" element={<LeadDetailPage />} />
        <Route path="/leads/:id/convert" element={<ConvertLeadPage />} />
        <Route path="/deals" element={<DealsPipelinePage />} />
        <Route path="/deals/:id" element={<DealDetailPage />} />
        <Route path="/accounts" element={<AccountsPage />} />
        <Route path="/accounts/:id" element={<AccountDetailPage />} />
        <Route path="/contacts" element={<ContactsPage />} />
        <Route path="/tasks" element={<TasksPage />} />
        <Route path="/invoices" element={<InvoicesPage />} />
        <Route path="/settings" element={<SettingsPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}
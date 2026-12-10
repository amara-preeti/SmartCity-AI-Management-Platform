import api from './api';

export interface AuditLogEntry {
  id: string;
  user_id?: string | null;
  action: string;
  resource: string;
  resource_id?: string | null;
  changes?: Record<string, unknown> | null;
  ip_address?: string | null;
  created_at?: string | null;
}

export const auditService = {
  list: (params?: { action?: string; resource?: string; page?: number; page_size?: number }) =>
    api.get<{ items: AuditLogEntry[]; total: number; page: number; pages: number }>('/audit-logs', { params }).then(r => r.data),
};

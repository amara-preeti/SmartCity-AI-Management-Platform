import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import AuditLogs from '../pages/admin/AuditLogs';
import { auditService } from '../services/auditService';

describe('AuditLogs', () => {
  it('renders audit entries from auditService.list', async () => {
    vi.spyOn(auditService, 'list').mockResolvedValueOnce({
      total: 1,
      page: 1,
      pages: 1,
      items: [
        {
          id: 'a1',
          action: 'UPDATE_USER',
          resource: 'user',
          resource_id: 'u-99',
          ip_address: '10.0.0.5',
          created_at: '2026-12-01T12:00:00Z',
        },
      ],
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <AuditLogs />
      </QueryClientProvider>
    );
    expect(await screen.findByText('UPDATE_USER')).toBeInTheDocument();
    expect(screen.getByText('10.0.0.5')).toBeInTheDocument();
  });
});

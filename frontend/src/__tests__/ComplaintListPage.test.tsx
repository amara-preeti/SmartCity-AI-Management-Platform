import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter } from 'react-router-dom';
import ComplaintListPage from '../pages/complaints/ComplaintListPage';
import { complaintService } from '../services/complaintService';

describe('ComplaintListPage', () => {
  it('renders complaint rows from complaintService.list', async () => {
    vi.spyOn(complaintService, 'list').mockResolvedValueOnce({
      total: 1,
      page: 1,
      pages: 1,
      items: [
        {
          id: 'cmp-1',
          reference_number: 'CMP-2026-10001',
          title: 'Streetlight flicker',
          category: 'electricity',
          status: 'submitted',
          priority: 'medium',
          created_at: '2026-12-01T10:00:00Z',
        },
      ],
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <MemoryRouter>
          <ComplaintListPage />
        </MemoryRouter>
      </QueryClientProvider>
    );
    expect(await screen.findByText('CMP-2026-10001')).toBeInTheDocument();
    expect(screen.getByText('Streetlight flicker')).toBeInTheDocument();
  });
});

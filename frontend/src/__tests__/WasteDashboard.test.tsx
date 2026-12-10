import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter } from 'react-router-dom';
import WasteDashboard from '../pages/waste/WasteDashboard';
import { wasteService } from '../services/wasteService';

describe('WasteDashboard', () => {
  it('flags bins >= 80% full as needing immediate collection', async () => {
    vi.spyOn(wasteService, 'listBins').mockResolvedValueOnce({
      items: [
        { id: 'b1', bin_code: 'BIN-09', address: 'Market Square', fill_level_percent: 92 },
        { id: 'b2', bin_code: 'BIN-10', address: 'Park Ave', fill_level_percent: 30 },
      ],
      total: 2,
    });
    vi.spyOn(wasteService, 'listRoutes').mockResolvedValueOnce([]);
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });

    render(
      <QueryClientProvider client={qc}>
        <MemoryRouter>
          <WasteDashboard />
        </MemoryRouter>
      </QueryClientProvider>
    );
    expect(await screen.findByText(/1 bins require immediate collection/i)).toBeInTheDocument();
  });
});

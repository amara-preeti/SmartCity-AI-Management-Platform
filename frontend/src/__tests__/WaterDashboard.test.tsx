import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import WaterDashboard from '../pages/water/WaterDashboard';
import { waterService } from '../services/waterService';

describe('WaterDashboard', () => {
  it('computes average quality score from water readings', async () => {
    vi.spyOn(waterService, 'listMeters').mockResolvedValueOnce([{ id: 'm1' }]);
    vi.spyOn(waterService, 'listReadings').mockResolvedValueOnce({
      items: [
        { id: 'r1', consumption_liters: 120, quality_score: 90, is_anomaly: false, recorded_at: '2026-12-01T10:00:00Z' },
        { id: 'r2', consumption_liters: 140, quality_score: 80, is_anomaly: false, recorded_at: '2026-12-01T11:00:00Z' },
      ],
      total: 2,
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <WaterDashboard />
      </QueryClientProvider>
    );
    expect(await screen.findByText('85.0')).toBeInTheDocument();
  });
});

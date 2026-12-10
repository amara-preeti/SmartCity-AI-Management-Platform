import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import EnvironmentDashboard from '../pages/environment/EnvironmentDashboard';
import { environmentService } from '../services/environmentService';

describe('EnvironmentDashboard', () => {
  it('renders AQI severity badge for high AQI reading', async () => {
    vi.spyOn(environmentService, 'listSensors').mockResolvedValueOnce([{ id: 's1' }]);
    vi.spyOn(environmentService, 'listAirQuality').mockResolvedValueOnce({
      items: [{ id: 'r1', aqi: 165, pm25: 62, temperature_c: 29, recorded_at: '2026-12-01T10:00:00Z' }],
      total: 1,
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <EnvironmentDashboard />
      </QueryClientProvider>
    );
    expect(await screen.findByText(/Very Unhealthy \(AQI: 165\)/i)).toBeInTheDocument();
  });
});

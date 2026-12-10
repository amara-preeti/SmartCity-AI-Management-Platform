import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import IncidentDetailPage from '../pages/incidents/IncidentDetailPage';
import { AuthContext } from '../context/AuthContext';
import { incidentService } from '../services/incidentService';

describe('IncidentDetailPage', () => {
  it('renders incident details and response timeline entries', async () => {
    vi.spyOn(incidentService, 'getById').mockResolvedValueOnce({
      id: 'inc-1',
      reference_number: 'INC-2026-0001',
      title: 'Substation Transformer Fire',
      incident_type: 'Fire',
      severity: 'critical',
      status: 'responding',
      description: 'Crews dispatched to Sector 4 substation.',
      address: 'Sector 4 Grid Station',
      created_at: '2026-12-01T08:00:00Z',
    });
    vi.spyOn(incidentService, 'listUpdates').mockResolvedValueOnce([
      { id: 'u1', content: 'Fire engine arrived on scene.', status_changed_to: 'responding', created_at: '2026-12-01T08:10:00Z' },
    ]);

    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <AuthContext.Provider
        value={{
          user: { id: 'u1', email: 'resp@smartcity.gov', full_name: 'Resp', role: 'emergency', is_active: true, is_verified: true },
          accessToken: 'tok',
          isAuthenticated: true,
          isLoading: false,
          login: vi.fn(),
          logout: vi.fn(),
          refreshUser: vi.fn(),
        }}
      >
        <QueryClientProvider client={qc}>
          <MemoryRouter initialEntries={['/incidents/inc-1']}>
            <Routes>
              <Route path="/incidents/:id" element={<IncidentDetailPage />} />
            </Routes>
          </MemoryRouter>
        </QueryClientProvider>
      </AuthContext.Provider>
    );

    expect(await screen.findByText('Substation Transformer Fire')).toBeInTheDocument();
    expect(await screen.findByText('Fire engine arrived on scene.')).toBeInTheDocument();
  });
});

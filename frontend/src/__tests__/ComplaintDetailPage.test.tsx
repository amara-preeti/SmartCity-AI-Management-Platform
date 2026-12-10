import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import ComplaintDetailPage from '../pages/complaints/ComplaintDetailPage';
import { AuthContext } from '../context/AuthContext';
import { complaintService } from '../services/complaintService';

describe('ComplaintDetailPage', () => {
  it('displays AI suggested category and confidence badge when present', async () => {
    vi.spyOn(complaintService, 'getById').mockResolvedValueOnce({
      id: 'c1',
      reference_number: 'CMP-2026-88888',
      title: 'Burst main pipe',
      description: 'Water flooding street',
      category: 'water_supply',
      status: 'submitted',
      priority: 'high',
      ai_suggested_category: 'water_supply',
      ai_confidence: 0.91,
      created_at: '2026-12-01T10:00:00Z',
      comments: [],
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <AuthContext.Provider
          value={{
            user: { id: 'u1', email: 'c@b.com', full_name: 'Citizen', role: 'citizen' },
            accessToken: 'tok',
            isAuthenticated: true,
            isLoading: false,
            login: vi.fn(),
            logout: vi.fn(),
            refreshUser: vi.fn(),
          }}
        >
          <MemoryRouter initialEntries={['/complaints/c1']}>
            <Routes>
              <Route path="/complaints/:id" element={<ComplaintDetailPage />} />
            </Routes>
          </MemoryRouter>
        </AuthContext.Provider>
      </QueryClientProvider>
    );
    expect(await screen.findByText(/water supply \(91%\)/i)).toBeInTheDocument();
  });
});

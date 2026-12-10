import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import ComplaintEditPage from '../pages/complaints/ComplaintEditPage';
import { complaintService } from '../services/complaintService';

describe('ComplaintEditPage', () => {
  it('loads complaint details and submits PATCH update', async () => {
    vi.spyOn(complaintService, 'getById').mockResolvedValueOnce({
      id: 'c-1',
      title: 'Broken Drain',
      description: 'Drainage blocked near park gate',
    });
    const updateSpy = vi.spyOn(complaintService, 'update').mockResolvedValueOnce({ id: 'c-1' });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });

    render(
      <QueryClientProvider client={qc}>
        <MemoryRouter initialEntries={['/complaints/c-1/edit']}>
          <Routes>
            <Route path="/complaints/:id/edit" element={<ComplaintEditPage />} />
            <Route path="/complaints/:id" element={<div>Detail View</div>} />
          </Routes>
        </MemoryRouter>
      </QueryClientProvider>
    );

    const titleInput = await screen.findByDisplayValue('Broken Drain');
    fireEvent.change(titleInput, { target: { value: 'Broken Storm Drain' } });
    fireEvent.click(screen.getByRole('button', { name: /save changes/i }));

    await waitFor(() => {
      expect(updateSpy).toHaveBeenCalledWith('c-1', {
        title: 'Broken Storm Drain',
        description: 'Drainage blocked near park gate',
      });
    });
    updateSpy.mockRestore();
  });
});

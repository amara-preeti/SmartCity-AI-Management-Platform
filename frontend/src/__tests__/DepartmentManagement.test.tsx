import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import DepartmentManagement from '../pages/admin/DepartmentManagement';
import { departmentService } from '../services/departmentService';

describe('DepartmentManagement', () => {
  it('renders fetched departments', async () => {
    vi.spyOn(departmentService, 'list').mockResolvedValueOnce([
      { id: 'd1', name: 'Roads & Bridges', code: 'ROADS', head_name: 'Chief Engineer', is_active: true },
    ]);
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <DepartmentManagement />
      </QueryClientProvider>
    );
    expect(await screen.findByText('Roads & Bridges')).toBeInTheDocument();
    expect(screen.getByText('ROADS')).toBeInTheDocument();
  });
});

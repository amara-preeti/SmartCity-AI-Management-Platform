import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import UserManagement from '../pages/admin/UserManagement';
import { userService } from '../services/userService';

describe('UserManagement', () => {
  it('renders users loaded from userService.list', async () => {
    vi.spyOn(userService, 'list').mockResolvedValueOnce({
      total: 1,
      page: 1,
      page_size: 25,
      items: [
        {
          id: 'u1',
          email: 'officer@smartcity.gov',
          full_name: 'Officer One',
          role: 'officer',
          is_active: true,
          is_verified: true,
        },
      ],
    });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <UserManagement />
      </QueryClientProvider>
    );

    expect(await screen.findByText('Officer One')).toBeInTheDocument();
    expect(screen.getByText('officer@smartcity.gov')).toBeInTheDocument();
  });
});

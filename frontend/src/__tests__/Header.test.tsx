import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter } from 'react-router-dom';
import Header from '../components/layout/Header';
import { AuthContext } from '../context/AuthContext';
import { notificationService } from '../services/notificationService';

describe('Header', () => {
  it('displays unread notification badge count', async () => {
    vi.spyOn(notificationService, 'getUnreadCount').mockResolvedValueOnce({ unread_count: 5 });
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    render(
      <QueryClientProvider client={qc}>
        <AuthContext.Provider
          value={{
            user: { id: '1', email: 'a@b.com', full_name: 'Alice', role: 'citizen' },
            accessToken: 'tok',
            isAuthenticated: true,
            isLoading: false,
            login: vi.fn(),
            logout: vi.fn(),
            refreshUser: vi.fn(),
          }}
        >
          <MemoryRouter>
            <Header />
          </MemoryRouter>
        </AuthContext.Provider>
      </QueryClientProvider>
    );

    expect(await screen.findByText('5')).toBeInTheDocument();
  });
});

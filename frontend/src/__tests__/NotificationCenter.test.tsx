import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import NotificationCenter from '../pages/notifications/NotificationCenter';
import { notificationService } from '../services/notificationService';

describe('NotificationCenter', () => {
  it('invalidates unread count cache after marking all read', async () => {
    vi.spyOn(notificationService, 'list').mockResolvedValue({
      unread_count: 1,
      items: [
        {
          id: 'n1',
          title: 'Status Updated',
          message: 'Your complaint is in progress',
          notification_type: 'info',
          is_read: false,
          created_at: '2026-12-01T10:00:00Z',
        },
      ],
    });
    const markAllSpy = vi.spyOn(notificationService, 'markAllRead').mockResolvedValueOnce(undefined);
    const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
    const invSpy = vi.spyOn(qc, 'invalidateQueries');

    render(
      <QueryClientProvider client={qc}>
        <NotificationCenter />
      </QueryClientProvider>
    );

    const btn = await screen.findByRole('button', { name: /mark all read/i });
    fireEvent.click(btn);
    await waitFor(() => {
      expect(markAllSpy).toHaveBeenCalled();
      expect(invSpy).toHaveBeenCalledWith({ queryKey: ['notifications-unread-count'] });
    });
    markAllSpy.mockRestore();
  });
});

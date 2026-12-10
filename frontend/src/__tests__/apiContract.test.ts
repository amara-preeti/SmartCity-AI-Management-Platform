import { describe, it, expect, vi, beforeEach } from 'vitest';
import axios from 'axios';
import { api } from '../services/api';
import { useAuthStore } from '../store/authStore';

describe('api token refresh interceptor', () => {
  beforeEach(() => {
    useAuthStore.getState().setTokens('expired-token', 'valid-refresh-token');
  });

  it('calls /auth/refresh with refresh_token and saves access_token', async () => {
    const postSpy = vi.spyOn(axios, 'post').mockResolvedValueOnce({
      data: { access_token: 'new-access', refresh_token: 'new-refresh' },
    });

    const responseHandlers = (api.interceptors.response as unknown as {
      handlers: Array<{ rejected: (err: unknown) => Promise<unknown> }>;
    }).handlers;
    const rejected = responseHandlers[0].rejected;

    const fakeAdapterError = {
      response: { status: 401 },
      config: { headers: {}, url: '/complaints' },
    };

    try {
      await rejected(fakeAdapterError);
    } catch {
      // Subsequent replay fails without live HTTP backend; we assert refresh call + store update
    }

    expect(postSpy).toHaveBeenCalledWith(
      expect.stringMatching(/\/auth\/refresh$/),
      { refresh_token: 'valid-refresh-token' }
    );
    expect(useAuthStore.getState().accessToken).toBe('new-access');
    expect(useAuthStore.getState().refreshToken).toBe('new-refresh');
    postSpy.mockRestore();
  });
});

import { describe, it, expect, beforeEach } from 'vitest';
import { useAuthStore } from '../store/authStore';

describe('useAuthStore', () => {
  beforeEach(() => {
    localStorage.clear();
    useAuthStore.getState().logout();
  });

  it('persists tokens and user state cleanly across login/logout', () => {
    const store = useAuthStore.getState();
    expect(store.isAuthenticated).toBe(false);

    store.setTokens('access-123', 'refresh-456');
    expect(useAuthStore.getState().accessToken).toBe('access-123');
    expect(useAuthStore.getState().isAuthenticated).toBe(true);
    expect(localStorage.getItem('access_token')).toBe('access-123');

    store.setUser({ id: 'u1', email: 'a@b.com', full_name: 'Alice', role: 'admin' });
    expect(useAuthStore.getState().user?.email).toBe('a@b.com');

    store.logout();
    expect(useAuthStore.getState().accessToken).toBeNull();
    expect(useAuthStore.getState().user).toBeNull();
    expect(useAuthStore.getState().isAuthenticated).toBe(false);
    expect(localStorage.getItem('access_token')).toBeNull();
  });
});

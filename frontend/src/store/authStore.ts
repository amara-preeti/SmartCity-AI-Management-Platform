import { create } from 'zustand';
import type { User } from '../types';

export interface AuthStoreState {
  user: User | null;
  accessToken: string | null;
  refreshToken: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  setTokens: (accessToken: string, refreshToken: string) => void;
  setUser: (user: User | null) => void;
  setAuthState: (state: { user?: User | null; accessToken?: string | null; refreshToken?: string | null }) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthStoreState>((set) => {
  const accessToken = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
  const refreshToken = typeof window !== 'undefined' ? localStorage.getItem('refresh_token') : null;

  return {
    user: null,
    accessToken,
    refreshToken,
    isAuthenticated: Boolean(accessToken),
    isLoading: false,
    setTokens: (accessToken: string, refreshToken: string) => {
      if (typeof window !== 'undefined') {
        localStorage.setItem('access_token', accessToken);
        localStorage.setItem('refresh_token', refreshToken);
      }
      set({
        accessToken,
        refreshToken,
        isAuthenticated: true,
      });
    },
    setUser: (user: User | null) => set({ user }),
    setAuthState: ({ user, accessToken, refreshToken }) => {
      if (typeof window !== 'undefined') {
        if (accessToken) localStorage.setItem('access_token', accessToken);
        if (refreshToken) localStorage.setItem('refresh_token', refreshToken);
      }
      set((prev) => ({
        user: user !== undefined ? user : prev.user,
        accessToken: accessToken !== undefined ? accessToken : prev.accessToken,
        refreshToken: refreshToken !== undefined ? refreshToken : prev.refreshToken,
        isAuthenticated: Boolean(accessToken !== undefined ? accessToken : prev.accessToken),
      }));
    },
    logout: () => {
      if (typeof window !== 'undefined') {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
      }
      set({
        user: null,
        accessToken: null,
        refreshToken: null,
        isAuthenticated: false,
      });
    },
  };
});

export default useAuthStore;

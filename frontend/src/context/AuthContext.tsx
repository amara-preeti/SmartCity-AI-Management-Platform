import React, { createContext, useCallback, useEffect, useState } from 'react';
import { authService } from '../services/authService';
import { useAuthStore } from '../store/authStore';
import type { AuthState, User } from '../types';

interface AuthContextValue extends AuthState {
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  refreshUser: () => Promise<void>;
}

export const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState<AuthState>({
    user: null,
    accessToken: typeof window !== 'undefined' ? localStorage.getItem('access_token') : null,
    isAuthenticated: false,
    isLoading: true,
  });

  const loadUser = useCallback(async () => {
    const token = localStorage.getItem('access_token');
    if (!token) {
      setState({ user: null, accessToken: null, isAuthenticated: false, isLoading: false });
      useAuthStore.getState().logout();
      return;
    }
    try {
      const user = await authService.getMe();
      setState({ user, accessToken: token, isAuthenticated: true, isLoading: false });
      useAuthStore.getState().setUser(user);
    } catch {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      setState({ user: null, accessToken: null, isAuthenticated: false, isLoading: false });
      useAuthStore.getState().logout();
    }
  }, []);

  useEffect(() => {
    loadUser();
  }, [loadUser]);

  const login = async (email: string, password: string) => {
    const response = await authService.login(email, password);
    localStorage.setItem('access_token', response.access_token);
    localStorage.setItem('refresh_token', response.refresh_token);
    useAuthStore.getState().setTokens(response.access_token, response.refresh_token);

    const user: User = {
      id: response.user_id,
      email: response.email,
      full_name: response.full_name,
      role: response.role as User['role'],
      is_active: true,
      is_verified: true,
    };
    useAuthStore.getState().setUser(user);

    setState({
      user,
      accessToken: response.access_token,
      isAuthenticated: true,
      isLoading: false,
    });
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    useAuthStore.getState().logout();
    setState({ user: null, accessToken: null, isAuthenticated: false, isLoading: false });
  };

  const refreshUser = loadUser;

  return (
    <AuthContext.Provider value={{ ...state, login, logout, refreshUser }}>
      {children}
    </AuthContext.Provider>
  );
}

import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import LoginPage from '../pages/auth/LoginPage';
import { AuthContext } from '../context/AuthContext';

describe('LoginPage', () => {
  it('fills demo credentials and invokes login handler on submit', async () => {
    const loginMock = vi.fn().mockResolvedValue(undefined);
    render(
      <AuthContext.Provider
        value={{
          user: null,
          accessToken: null,
          isAuthenticated: false,
          isLoading: false,
          login: loginMock,
          logout: vi.fn(),
          refreshUser: vi.fn(),
        }}
      >
        <MemoryRouter>
          <LoginPage />
        </MemoryRouter>
      </AuthContext.Provider>
    );

    fireEvent.click(screen.getByRole('button', { name: /admin/i }));
    expect(screen.getByLabelText(/email address/i)).toHaveValue('admin@smartcity.gov');

    fireEvent.click(screen.getByRole('button', { name: /sign in/i }));
    await waitFor(() => {
      expect(loginMock).toHaveBeenCalledWith('admin@smartcity.gov', 'Admin@123456');
    });
  });
});

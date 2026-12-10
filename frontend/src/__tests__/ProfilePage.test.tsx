import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { AuthContext } from '../context/AuthContext';
import ProfilePage from '../pages/profile/ProfilePage';
import { authService } from '../services/authService';

describe('ProfilePage', () => {
  it('saves updated profile name via authService.updateProfile', async () => {
    const updateSpy = vi.spyOn(authService, 'updateProfile').mockResolvedValueOnce({ full_name: 'New Name' });
    const refreshUser = vi.fn().mockResolvedValue(undefined);
    render(
      <AuthContext.Provider
        value={{
          user: { id: '1', email: 'u@smartcity.gov', full_name: 'Old Name', role: 'citizen' },
          accessToken: 'tok',
          isAuthenticated: true,
          isLoading: false,
          login: vi.fn(),
          logout: vi.fn(),
          refreshUser,
        }}
      >
        <ProfilePage />
      </AuthContext.Provider>
    );

    const input = screen.getByDisplayValue('Old Name');
    fireEvent.change(input, { target: { value: 'New Name' } });
    fireEvent.click(screen.getByRole('button', { name: /save changes/i }));

    await waitFor(() => {
      expect(updateSpy).toHaveBeenCalledWith({ full_name: 'New Name', phone: undefined });
      expect(refreshUser).toHaveBeenCalled();
    });
    updateSpy.mockRestore();
  });
});

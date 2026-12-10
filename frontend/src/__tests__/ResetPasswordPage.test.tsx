import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import ResetPasswordPage from '../pages/auth/ResetPasswordPage';
import { authService } from '../services/authService';

describe('ResetPasswordPage', () => {
  it('prefills token from URL and calls confirmPasswordReset', async () => {
    const spy = vi.spyOn(authService, 'confirmPasswordReset').mockResolvedValueOnce({ message: 'ok' });
    render(
      <MemoryRouter initialEntries={['/reset-password?token=abc-123']}>
        <ResetPasswordPage />
      </MemoryRouter>
    );

    expect(screen.getByPlaceholderText('Reset token')).toHaveValue('abc-123');
    fireEvent.change(screen.getByPlaceholderText('New password'), { target: { value: 'StrongPass123' } });
    fireEvent.change(screen.getByPlaceholderText('Confirm new password'), { target: { value: 'StrongPass123' } });
    fireEvent.click(screen.getByRole('button', { name: /reset password/i }));

    await waitFor(() => {
      expect(spy).toHaveBeenCalledWith('abc-123', 'StrongPass123');
    });
    spy.mockRestore();
  });
});

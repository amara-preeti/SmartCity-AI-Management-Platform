import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import ForgotPasswordPage from '../pages/auth/ForgotPasswordPage';
import { authService } from '../services/authService';

describe('ForgotPasswordPage', () => {
  it('submits email to authService.requestPasswordReset', async () => {
    const spy = vi.spyOn(authService, 'requestPasswordReset').mockResolvedValueOnce({ message: 'sent' });
    render(
      <BrowserRouter>
        <ForgotPasswordPage />
      </BrowserRouter>
    );

    fireEvent.change(screen.getByPlaceholderText('your@email.com'), {
      target: { value: 'citizen@smartcity.gov' },
    });
    fireEvent.click(screen.getByRole('button', { name: /send reset link/i }));

    await waitFor(() => {
      expect(spy).toHaveBeenCalledWith('citizen@smartcity.gov');
      expect(screen.getByText(/check your inbox/i)).toBeInTheDocument();
    });
    spy.mockRestore();
  });
});

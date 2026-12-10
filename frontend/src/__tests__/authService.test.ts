import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { authService } from '../services/authService';

describe('authService endpoints', () => {
  it('calls profile update, change password, and password reset routes', async () => {
    const patchSpy = vi.spyOn(api, 'patch').mockResolvedValueOnce({ data: { full_name: 'Ada' } });
    const postSpy = vi.spyOn(api, 'post').mockResolvedValue({ data: { message: 'ok' } });

    await authService.updateProfile({ full_name: 'Ada' });
    expect(patchSpy).toHaveBeenCalledWith('/auth/me', { full_name: 'Ada' });

    await authService.changePassword('Old12345', 'New12345');
    expect(postSpy).toHaveBeenCalledWith('/auth/change-password', {
      current_password: 'Old12345',
      new_password: 'New12345',
    });

    await authService.requestPasswordReset('ada@smartcity.gov');
    expect(postSpy).toHaveBeenCalledWith('/auth/reset-password', { email: 'ada@smartcity.gov' });

    await authService.confirmPasswordReset('tok', 'New12345');
    expect(postSpy).toHaveBeenCalledWith('/auth/reset-password/confirm', {
      token: 'tok',
      new_password: 'New12345',
    });

    patchSpy.mockRestore();
    postSpy.mockRestore();
  });
});

import api from './api';

export const authService = {
  login: async (email: string, password: string) => {
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);
    const r = await api.post('/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });
    return r.data;
  },
  register: (data: Record<string, unknown>) => api.post('/auth/register', data).then(r => r.data),
  getMe: () => api.get('/auth/me').then(r => r.data),
  updateProfile: (data: { full_name?: string; phone?: string }) =>
    api.patch('/auth/me', data).then(r => r.data),
  changePassword: (currentPassword: string, newPassword: string) =>
    api.post('/auth/change-password', {
      current_password: currentPassword,
      new_password: newPassword,
    }).then(r => r.data),
  requestPasswordReset: (email: string) =>
    api.post('/auth/reset-password', { email }).then(r => r.data),
  confirmPasswordReset: (token: string, newPassword: string) =>
    api.post('/auth/reset-password/confirm', { token, new_password: newPassword }).then(r => r.data),
  logout: () => api.post('/auth/logout').then(r => r.data),
  refresh: (refreshToken: string) =>
    api.post('/auth/refresh', { refresh_token: refreshToken }).then(r => r.data),
};

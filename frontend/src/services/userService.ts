import api from './api';

export interface AdminUserItem {
  id: string;
  email: string;
  full_name: string;
  role: string;
  is_active: boolean;
  is_verified: boolean;
  department_id?: string | null;
  created_at?: string | null;
}

export const userService = {
  list: (params?: { role?: string; search?: string; page?: number; page_size?: number }) =>
    api.get<{ items: AdminUserItem[]; total: number; page: number; page_size: number }>('/users', { params }).then(r => r.data),
  update: (id: string, data: { role?: string; is_active?: boolean; full_name?: string }) =>
    api.patch(`/users/${id}`, data).then(r => r.data),
  deactivate: (id: string) => api.delete(`/users/${id}`).then(r => r.data),
};

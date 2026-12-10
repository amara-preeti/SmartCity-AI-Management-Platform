import api from './api';

export interface DepartmentItem {
  id: string;
  name: string;
  code: string;
  description?: string | null;
  head_name?: string | null;
  email?: string | null;
  phone?: string | null;
  is_active: boolean;
}

export const departmentService = {
  list: () => api.get<DepartmentItem[]>('/departments').then(r => r.data),
  create: (data: { name: string; code: string; head_name?: string; email?: string }) =>
    api.post<DepartmentItem>('/departments', data).then(r => r.data),
  update: (id: string, data: Partial<DepartmentItem>) =>
    api.patch<DepartmentItem>(`/departments/${id}`, data).then(r => r.data),
};

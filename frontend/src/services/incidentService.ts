import api from './api';
export const incidentService = {
  list: (params?: any) => api.get('/incidents', { params }).then(r => r.data),
  getById: (id: string) => api.get(`/incidents/${id}`).then(r => r.data),
  create: (data: any) => api.post('/incidents', data).then(r => r.data),
  addUpdate: (id: string, content: string, statusChangedTo?: string) =>
    api.post(`/incidents/${id}/updates`, { content, status_changed_to: statusChangedTo }).then(r => r.data),
};

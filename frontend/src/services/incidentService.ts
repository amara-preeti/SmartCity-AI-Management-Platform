import api from './api';

export const incidentService = {
  list: (params?: Record<string, unknown>) => api.get('/incidents', { params }).then(r => r.data),
  getById: (id: string) => api.get(`/incidents/${id}`).then(r => r.data),
  create: (data: Record<string, unknown>) => api.post('/incidents', data).then(r => r.data),
  update: (id: string, data: { status?: string; severity?: string }) =>
    api.patch(`/incidents/${id}`, data).then(r => r.data),
  listUpdates: (id: string) => api.get(`/incidents/${id}/updates`).then(r => r.data),
  addUpdate: (id: string, content: string, statusChangedTo?: string) =>
    api.post(`/incidents/${id}/updates`, { content, status_changed_to: statusChangedTo }).then(r => r.data),
};

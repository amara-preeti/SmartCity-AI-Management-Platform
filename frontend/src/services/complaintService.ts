import api from './api';

export const complaintService = {
  list: (params?: Record<string, any>) => api.get('/complaints', { params }).then(r => r.data),
  getById: (id: string) => api.get(`/complaints/${id}`).then(r => r.data),
  create: (data: Record<string, any>) => api.post('/complaints', data).then(r => r.data),
  update: (id: string, data: Record<string, any>) => api.patch(`/complaints/${id}`, data).then(r => r.data),
  addComment: (id: string, content: string, isInternal = false) =>
    api.post(`/complaints/${id}/comments`, { content, is_internal: isInternal }).then(r => r.data),
  rate: (id: string, rating: number, comment?: string) =>
    api.post(`/complaints/${id}/rate`, { rating, rating_comment: comment }).then(r => r.data),
  listAttachments: (id: string) =>
    api.get(`/complaints/${id}/attachments`).then(r => r.data),
  uploadAttachment: (id: string, file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post(`/complaints/${id}/attachments`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }).then(r => r.data);
  },
};

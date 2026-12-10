import api from './api';

export const notificationService = {
  list: (params?: Record<string, unknown>) => api.get('/notifications', { params }).then(r => r.data),
  getUnreadCount: () => api.get<{ unread_count: number }>('/notifications/unread-count').then(r => r.data),
  markRead: (id: string) => api.patch(`/notifications/${id}/read`).then(r => r.data),
  markAllRead: () => api.post('/notifications/mark-all-read').then(r => r.data),
};

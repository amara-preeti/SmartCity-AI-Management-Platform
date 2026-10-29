import api from './api';

export const analyticsService = {
  getDashboardStats: () => api.get('/analytics/dashboard').then(r => r.data),
  getComplaintTrend: (days = 30) => api.get('/analytics/complaints/trend', { params: { days } }).then(r => r.data),
  getTrafficSummary: () => api.get('/analytics/traffic/summary').then(r => r.data),
};

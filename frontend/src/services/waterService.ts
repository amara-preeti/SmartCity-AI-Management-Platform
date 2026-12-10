import api from './api';

export const waterService = {
  listMeters: () => api.get('/water/meters').then(r => r.data),
  listReadings: (params?: { meter_id?: string; is_anomaly?: boolean; page?: number; page_size?: number }) =>
    api.get('/water/readings', { params }).then(r => r.data),
  createReading: (data: Record<string, unknown>) => api.post('/water/readings', data).then(r => r.data),
};

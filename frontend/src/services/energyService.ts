import api from './api';

export const energyService = {
  listMeters: () => api.get('/energy/meters').then(r => r.data),
  listReadings: (params?: { meter_id?: string; is_anomaly?: boolean; page?: number; page_size?: number }) =>
    api.get('/energy/readings', { params }).then(r => r.data),
  createReading: (data: Record<string, unknown>) => api.post('/energy/readings', data).then(r => r.data),
};

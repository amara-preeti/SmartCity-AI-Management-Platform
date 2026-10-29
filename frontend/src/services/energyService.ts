import api from './api';
export const energyService = {
  listMeters: () => api.get('/energy/meters').then(r => r.data),
  listReadings: (params?: any) => api.get('/energy/readings', { params }).then(r => r.data),
  createReading: (data: any) => api.post('/energy/readings', data).then(r => r.data),
};

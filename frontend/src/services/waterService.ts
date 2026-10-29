import api from './api';
export const waterService = {
  listMeters: () => api.get('/water/meters').then(r => r.data),
  listReadings: (params?: any) => api.get('/water/readings', { params }).then(r => r.data),
  createReading: (data: any) => api.post('/water/readings', data).then(r => r.data),
};

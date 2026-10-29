import api from './api';
export const environmentService = {
  listSensors: () => api.get('/environment/sensors').then(r => r.data),
  listAirQuality: (params?: any) => api.get('/environment/air-quality', { params }).then(r => r.data),
};

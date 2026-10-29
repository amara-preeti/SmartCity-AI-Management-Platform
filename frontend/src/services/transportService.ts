import api from './api';
export const transportService = {
  listRoutes: () => api.get('/transport/routes').then(r => r.data),
  getStops: (routeId: string) => api.get(`/transport/routes/${routeId}/stops`).then(r => r.data),
  listDisruptions: () => api.get('/transport/disruptions').then(r => r.data),
};

import api from './api';

export const transportService = {
  listRoutes: () => api.get('/transport/routes').then(r => r.data),
  getStops: (routeId: string) => api.get(`/transport/routes/${routeId}/stops`).then(r => r.data),
  listDisruptions: () => api.get('/transport/disruptions').then(r => r.data),
  createDisruption: (data: {
    route_id: string;
    title: string;
    description: string;
    disruption_type?: string;
  }) => api.post('/transport/disruptions', data).then(r => r.data),
  resolveDisruption: (disruptionId: string) =>
    api.patch(`/transport/disruptions/${disruptionId}/resolve`).then(r => r.data),
};

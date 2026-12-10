import api from './api';
export const trafficService = {
  listObservations: (params?: any) => api.get('/traffic/observations', { params }).then(r => r.data),
  createObservation: (data: any) => api.post('/traffic/observations', data).then(r => r.data),
  listIncidents: (params?: any) => api.get('/traffic/incidents', { params }).then(r => r.data),
  createIncident: (data: any) => api.post('/traffic/incidents', data).then(r => r.data),
  resolveIncident: (incidentId: string) =>
    api.patch(`/traffic/incidents/${incidentId}/resolve`).then(r => r.data),
  listAlerts: () => api.get('/traffic/alerts').then(r => r.data),
};

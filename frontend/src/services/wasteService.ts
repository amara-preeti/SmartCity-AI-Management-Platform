import api from './api';
export const wasteService = {
  listBins: (params?: any) => api.get('/waste/bins', { params }).then(r => r.data),
  createBin: (data: any) => api.post('/waste/bins', data).then(r => r.data),
  updateFillLevel: (id: string, level: number) => api.patch(`/waste/bins/${id}/fill-level`, { fill_level_percent: level }).then(r => r.data),
  recordCollection: (id: string, notes?: string) =>
    api.post(`/waste/bins/${id}/collect`, notes ? { notes } : undefined).then(r => r.data),
  listCollections: (params?: any) => api.get('/waste/collections', { params }).then(r => r.data),
  listRoutes: () => api.get('/waste/routes').then(r => r.data),
};

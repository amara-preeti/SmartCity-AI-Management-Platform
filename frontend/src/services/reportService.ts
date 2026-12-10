import api from './api';

export const reportService = {
  getSummary: (reportType: string) =>
    api.get('/reports/summary', { params: { report_type: reportType } }).then(r => r.data),
  exportCsv: (reportType: string) =>
    api.get('/reports/export', { params: { report_type: reportType }, responseType: 'blob' }).then(r => r.data),
};

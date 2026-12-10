import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { reportService } from '../services/reportService';

describe('reportService', () => {
  it('requests CSV export blob for selected report type', async () => {
    const spy = vi.spyOn(api, 'get').mockResolvedValueOnce({ data: new Blob(['a,b']) });
    await reportService.exportCsv('traffic');
    expect(spy).toHaveBeenCalledWith('/reports/export', {
      params: { report_type: 'traffic' },
      responseType: 'blob',
    });
    spy.mockRestore();
  });
});

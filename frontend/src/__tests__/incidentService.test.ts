import { describe, it, expect, vi } from 'vitest';
import api from '../services/api';
import { incidentService } from '../services/incidentService';

describe('incidentService', () => {
  it('calls PATCH /incidents/{id} and GET /incidents/{id}/updates', async () => {
    const patchSpy = vi.spyOn(api, 'patch').mockResolvedValueOnce({ data: { status: 'resolved' } });
    const getSpy = vi.spyOn(api, 'get').mockResolvedValueOnce({ data: [{ id: 'u1' }] });

    await incidentService.update('inc-1', { status: 'resolved', severity: 'high' });
    expect(patchSpy).toHaveBeenCalledWith('/incidents/inc-1', { status: 'resolved', severity: 'high' });

    const updates = await incidentService.listUpdates('inc-1');
    expect(getSpy).toHaveBeenCalledWith('/incidents/inc-1/updates');
    expect(updates).toHaveLength(1);
    patchSpy.mockRestore();
    getSpy.mockRestore();
  });
});
